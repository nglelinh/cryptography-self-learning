---
layout: post
title: "Tấn công Pohlig–Hellman và Tấn công Nhóm con nhỏ"
chapter: '09'
order: 6
lang: vi
categories:
- chapter09
excerpt: "Thuật toán Pohlig–Hellman (1978) tách DLP theo phân tích thừa số bậc nhóm n = ∏ q_i^{e_i} bằng CRT, và tấn công nhóm con nhỏ ép bí mật tĩnh lộ từng phần."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả thuật toán **Pohlig–Hellman** giải DLP trong thời gian $O\big(\sum e_i (\log n + \sqrt{q_i})\big)$ khi bậc nhóm $n$ mượt;
- thực hiện từng bước giải DLP trên từng nhân tử $q_i^{e_i}$ và ghép kết quả bằng **Định lý Phần dư Trung Hoa (CRT)**;
- giải thích **Tấn công Nhóm con nhỏ (Small-Subgroup Attack)** trên Diffie–Hellman tĩnh khi không kiểm tra tư cách thành viên nhóm con.

</div>

## Bài toán mở đầu

Giả sử một kỹ sư chọn số nguyên tố $p$ rất lớn dài $2048$ bit nhưng không để ý rằng $p - 1 = 2^5 \cdot 3^4 \cdot 5^2 \cdots$ chỉ toàn thừa số nguyên tố nhỏ (số trơn / smooth number)! Dù $p$ khổng lồ, bậc của nhóm lại phân rã được thành nhiều mảnh nhỏ!

**Câu hỏi:** Thuật toán **Pohlig–Hellman** khai thác phân tích thừa số của bậc nhóm $n = \prod q_i^{e_i}$ để bẻ gãy DLP nhanh như thế nào, và kẻ tấn công chủ động còn lợi dụng các nhóm con nhỏ để đánh cắp khoá tĩnh Diffie–Hellman ra sao?

## Trực giác và Khám phá

Nếu $n = \prod q_i^{e_i}$, ta chỉ cần tìm $x \bmod q_i^{e_i}$ cho từng luỹ thừa nguyên tố $q_i^{e_i}$ rồi dùng **CRT (Bài 08.04)** ghép lại thành $x \bmod n$!
Để tìm $x \bmod q_i$: nâng cả hai vế của $h = g^x$ lên luỹ thừa $n / q_i$:
$$h^{n/q_i} = (g^{n/q_i})^x!$$
Phần tử $g_i = g^{n/q_i}$ chỉ có bậc đúng bằng **$q_i$** (rất nhỏ!). Dùng BSGS trên nhóm bậc $q_i$ mất có $O(\sqrt{q_i})$ bước là tìm ngay được $x \bmod q_i$! Tương tự, trích từng chữ số cơ số $q_i$ của $x$ sẽ khôi phục đủ $x \bmod q_i^{e_i}$!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Pohlig–Hellman 1978).** Nếu bậc $n = \operatorname{ord}(g)$ có phân tích thừa số nguyên tố $n = \prod_{i=1}^r q_i^{e_i}$, thì bài toán DLP $g^x = h$ có thể giải được trong thời gian:
$$O\!\left(\sum_{i=1}^r e_i \big(\log n + \sqrt{q_i}\big)\right).$$
Nói cách khác, độ khó thực sự của DLP chỉ phụ thuộc vào **ước nguyên tố lớn nhất** $q_{\max}$ của $n$, chứ không phụ thuộc vào $\lvert n \rvert$!
</div>

<div class="textbook-statement" markdown="1">
**Tấn công Nhóm con nhỏ (Lim–Lee 1997).** Trong Diffie–Hellman dùng khoá tĩnh $A = g^a \bmod p$: nếu máy chủ không kiểm tra $B^q \stackrel{?}{\equiv} 1 \pmod p$, kẻ tấn công gửi một phần tử $B$ nằm trong nhóm con nhỏ bậc $r \mid (p-1)$ (ví dụ $r = 3, 5, 7, \dots$). Khi máy chủ trả về một thông điệp hoặc MAC phụ thuộc vào $B^a \bmod p$, kẻ tấn công vét cạn $r$ khả năng để đọc ngay $a \bmod r$, rồi ghép bằng CRT khôi phục toàn bộ khoá bí mật $a$!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải DLP trên $p = 2593$ với $p - 1 = 2^5 \cdot 3^4$).**
Trong `labs/chapter09/lab09_dlp_attacks.py`, với $p = 2593, g = 7$ ($p - 1 = 2592 = 32 \times 81$) và $h = 7^{1987} \bmod 2593$:
- Nhánh $q = 2, e = 5$: trích từng bit từ $d_0$ đến $d_4$ (chỉ cần BSGS bậc $2$!) cho ra $x \equiv 1987 \equiv \mathbf{3} \pmod{32}$.
- Nhánh $q = 3, e = 4$: trích từng chữ số cơ số $3$ (BSGS bậc $3$!) cho ra $x \equiv 1987 \equiv \mathbf{43} \pmod{81}$.
- Ghép CRT $\begin{cases} x \equiv 3 \pmod{32} \\ x \equiv 43 \pmod{81} \end{cases}$ thu được chính xác $x = \mathbf{1987}$ chỉ trong vài chục phép tính!
</div>

## Ứng dụng

- **Chọn nhóm con bậc nguyên tố $q$ (DSA, Schnorr, ECDHE):** Luôn đảm bảo $q$ là số nguyên tố lớn ($q \ge 2^{256}$) và kiểm tra tư cách thành viên nhóm con ($1 < B < p-1$ và $B^q \equiv 1 \pmod p$) trước khi tính $B^a$.
- **X25519 (Curve25519) & Cofactor $8$:** Đường cong Curve25519 có tổng số điểm $8 \cdot q$ (cofactor $h = 8$). Thay vì ép kiểm tra nhóm con phức tạp, thiết kế X25519 xoá 3 bit thấp của khoá bí mật (*clamping*: `k &= ~7`) để $8 \mid k$, vô hiệu hoá hoàn toàn mọi điểm bậc $2, 4, 8$!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Cho $p = 29$ ($p - 1 = 28 = 4 \times 7$), $g = 2$ (bậc $28$) và $h = 2^x \equiv 18 \pmod{29}$. Dùng Pohlig–Hellman tính $x \bmod 4$ và $x \bmod 7$ rồi ghép CRT tìm $x$.

<details markdown="1">
<summary>Đáp án</summary>

- Modulo $4$: tính $g_1 = 2^{28/4} = 2^7 \equiv 12 \pmod{29}$ (bậc 4) và $h_1 = 18^7 \equiv 17 \pmod{29}$. Thử $12^0=1, 12^1=12, 12^2=28, 12^3=17 \implies x \equiv 3 \pmod 4$.
- Modulo $7$: tính $g_2 = 2^{28/7} = 2^4 = 16 \pmod{29}$ (bậc 7) và $h_2 = 18^4 \equiv 25 \pmod{29}$. Thử $16^1=16, 16^2=24, 16^3=7, 16^4=25 \implies x \equiv 4 \pmod 7$.
- CRT: $x \equiv 3 \pmod 4$ và $x \equiv 4 \pmod 7 \implies x = \mathbf{11}$ ($2^{11} = 2048 \equiv 18 \pmod{29}$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong chuẩn **Safe Prime ($p = 2q + 1$)** với $q$ nguyên tố lớn, thuật toán Pohlig–Hellman hoàn toàn bất lực (không nhanh hơn BSGS/Rho trên $q$)?

<details markdown="1">
<summary>Đáp án</summary>

Vì $p - 1 = 2q$ chỉ có đúng một ước nguyên tố nhỏ là $2$ và một ước nguyên tố khổng lồ là $q$! Pohlig–Hellman chỉ tìm được $1$ bit ($x \bmod 2$), còn $x \bmod q$ vẫn phải tốn $\Omega(\sqrt{q})$ bước!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng ở bước $k$ của vòng lặp Pohlig–Hellman cho luỹ thừa $q^e$, nếu đã biết $x_k = \sum_{j=0}^{k-1} d_j q^j$, thì $(h \cdot g^{-x_k})^{n / q^{k+1}}$ bằng $(g^{n/q})^{d_k}$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $x = x_k + d_k q^k + q^{k+1} y$. Khi đó $h \cdot g^{-x_k} = g^{d_k q^k + q^{k+1} y}$. Nâng lên luỹ thừa $n / q^{k+1}$:
$$(h \cdot g^{-x_k})^{n/q^{k+1}} = g^{d_k \frac{n}{q} + n y} = (g^{n/q})^{d_k} \cdot (g^n)^y = (g^{n/q})^{d_k}$$
vì $g^n = 1$!

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai cách phòng chống tấn công nhóm con nhỏ: (a) **kiểm tra tường minh** $B^q \equiv 1 \pmod p$ khi nhận khoá công khai $B$, và (b) **clamping** của X25519 (xoá $3$ bit thấp của khoá bí mật). Cách nào phù hợp với đường cong Elliptic có cofactor nhỏ, và trường hợp nào kiểm tra tường minh là bắt buộc?

<details markdown="1">
<summary>Đáp án</summary>

Clamping chỉ triệt tiêu được các nhóm con cực nhỏ cỡ cofactor ($h = 8$), rất gọn nhẹ cho X25519 (không cần tính $B^q$). Tuy nhiên trong nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ nơi $p - 1 = 2 q r$ (DSA-style, với $r$ có thể chứa nhiều ước nhỏ lớn hơn 8), clamping không đủ mà **bắt buộc phải kiểm tra tường minh** $B^q \equiv 1 \pmod p$ (hoặc dùng Safe Prime $p = 2q + 1$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu lỗ hổng thực tế **CVE-2017-5715 / Bluetooth Low Energy Invalid Curve Attack** (tương tự tấn công nhóm con nhỏ trên đường cong Elliptic khi thiết bị không kiểm tra điểm nhận được có thực sự nằm trên đường cong hay không).

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_pohlig_hellman()` trong `labs/chapter09/test_lab09.py` để xác nhận `pohlig_hellman_prime_powers` tìm ra đúng `secret = 1987` modulo $p = 2593$.

<details markdown="1">
<summary>Đáp án</summary>

`pohlig_hellman_prime_powers(g, h, 2593, [(2, 5), (3, 4)])` trả về đúng `1987`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Pohlig–Hellman** giải DLP theo từng ước nguyên tố $q_i^{e_i}$ của bậc nhóm $n$ rồi ghép bằng CRT: độ khó phụ thuộc vào $q_{\max}$ chứ không phải $n$.
- Để chống Pohlig–Hellman và tấn công nhóm con nhỏ, luôn dùng nhóm con bậc nguyên tố lớn $q$ (hoặc Safe Prime) và xác thực điểm/khoá nhận được.

</div>

## Tài liệu tham khảo

- S. Pohlig, M. Hellman. "An Improved Algorithm for Computing Logarithms over GF(p) and Its Cryptographic Significance", *IEEE Trans. Info. Theory*, 1978.
- C. H. Lim, P. J. Lee. "A Key Recovery Attack on Discrete Log-based Schemes Using a Prime Order Subgroup", *CRYPTO 1997*.

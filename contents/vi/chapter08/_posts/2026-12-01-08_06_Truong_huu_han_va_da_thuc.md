---
layout: post
title: "Trường hữu hạn F_p, F_{p^k} và Số học Đa thức"
chapter: '08'
order: 6
lang: vi
categories:
- chapter08
excerpt: "Trường nguyên tố F_p, trường mở rộng F_{p^k} = F_p[x]/(f(x)) với đa thức bất khả quy f(x), nhóm nhân cyclic F_q* và nền tảng của AES, GHASH và mật mã hậu lượng tử."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân biệt vành $\mathbb{Z}/n\mathbb{Z}$ (khi $n$ hợp số) với **trường hữu hạn** $\mathbb{F}_p$ (khi $p$ nguyên tố);
- xây dựng **trường mở rộng** $\mathbb{F}_{p^k} \cong \mathbb{F}_p[x]/(f(x))$ từ một đa thức bất khả quy bậc $k$, và thực hiện cộng, nhân, nghịch đảo đa thức;
- giải thích vì sao mọi trường hữu hạn có lực lượng $p^k$ là duy nhất sai khác đẳng cấu và nhóm nhân $\mathbb{F}_q^\times$ luôn là cyclic bậc $q - 1$.

</div>

## Bài toán mở đầu

Trong Bài 05.04 ta từng dùng trường $\mathrm{GF}(2^8)$ cho AES S-box và trong Bài 06.06 dùng $\mathrm{GF}(2^{128})$ cho GHASH của AES-GCM. Nhưng tại sao số phần tử của trường hữu hạn luôn phải là luỹ thừa của một số nguyên tố ($p^k$ như $2^8 = 256$ hoặc $p$ nguyên tố như $2^{255}-19$), chứ **không bao giờ** tồn tại trường có $6$ hay $10$ phần tử?

**Câu hỏi:** Cấu trúc **trường hữu hạn $\mathbb{F}_{p^k}$** được dựng từ vành đa thức $\mathbb{F}_p[x]/(f(x))$ như thế nào, và vai trò của **đa thức bất khả quy** $f(x)$ giống hệt số nguyên tố $p$ ra sao?

## Trực giác và Khám phá

Để tạo một **trường** (nơi mọi phần tử khác $0$ đều chia được!), nếu chỉ lấy $\mathbb{Z}/n\mathbb{Z}$, $n$ bắt buộc phải nguyên tố (vì nếu $n = a \cdot b$ thì $a \cdot b \equiv 0$, $a$ và $b$ không có nghịch đảo). Tương tự hệt như vậy, muốn xây trường cỡ $p^k$, ta thay số nguyên $\mathbb{Z}$ bằng vành đa thức $\mathbb{F}_p[x]$ và thay số nguyên tố $p$ bằng một **đa thức bất khả quy** $f(x)$ bậc $k$ (đa thức không thể tách thành tích hai đa thức bậc nhỏ hơn trên $\mathbb{F}_p$)! Khi lấy phần dư modulo $f(x)$, mọi đa thức khác $0$ đều có nghịch đảo tìm bằng Euclid mở rộng cho đa thức.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Trường hữu hạn $\mathbb{F}_q$).** Một **trường** là tập đóng với phép cộng và nhân giao hoán, có đơn vị $0, 1$ ($1 \ne 0$), phép nhân phân phối với cộng, và **mọi phần tử khác $0$ đều có nghịch đảo nhân**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân loại Trường hữu hạn — Galois).**
1. Mọi trường hữu hạn đều có số phần tử $q = p^k$ với $p$ nguyên tố (gọi là đặc số của trường) và $k \ge 1$.
2. Với mỗi $q = p^k$, tồn tại duy nhất (sai khác đẳng cấu) một trường có $q$ phần tử, dựng bằng $\mathbb{F}_p[x]/(f(x))$ với $f(x) \in \mathbb{F}_p[x]$ bất khả quy bậc $k$.
3. Nhóm nhân $\mathbb{F}_q^\times = \mathbb{F}_q \setminus \{0\}$ luôn là **nhóm cyclic** bậc $q - 1$.
</div>

<div class="textbook-statement" markdown="1">
**Phép tự đẳng cấu Frobenius.** Trong trường đặc số $p$, $(a + b)^p = a^p + b^p$ ("giấc mơ sinh viên năm nhất" trở thành sự thật!) vì mọi hệ số nhị thức $\binom{p}{i}$ ($1 \le i \le p-1$) đều chia hết cho $p$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xây dựng trường $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$).**
Trên $\mathbb{F}_2 = \{0, 1\}$, đa thức $f(x) = x^2 + x + 1$ bất khả quy vì $f(0) = 1 \ne 0$ và $f(1) = 1+1+1 = 1 \ne 0$.
Bốn phần tử của $\mathbb{F}_4$ là $\{0, 1, x, x+1\}$:
- Cộng (XOR): $(x) + (x + 1) = 2x + 1 = 1$.
- Nhân: $x \cdot (x + 1) = x^2 + x \equiv (x + 1) + x = \mathbf{1} \pmod{x^2 + x + 1}$ (vì $x^2 \equiv x + 1$ trong $\mathbb{F}_2[x]$)! Vậy $x$ và $x+1$ là nghịch đảo của nhau.
</div>

## Ứng dụng

- **AES ($\mathbb{F}_{2^8}$) & GHASH ($\mathbb{F}_{2^{128}}$):** Dùng đa thức bất khả quy $x^8 + x^4 + x^3 + x + 1$ và $x^{128} + x^7 + x^2 + x + 1$.
- **Mật mã Hậu lượng tử (ML-KEM / ML-DSA):** Hoạt động trên vành đa thức $\mathbb{Z}_q[X]/(X^{256} + 1)$ (ở đây $X^{256}+1$ cố tình *tách được* thành 128 hoặc 256 nhân tử tuyến tính để chạy Biến đổi Số học NTT trong $O(n \log n)$!).
- **Đường cong Elliptic ghép cặp (Pairing-based Cryptography):** Dùng tháp trường mở rộng $\mathbb{F}_{p^{12}}$ cho chữ ký BLS12-381 trong Ethereum và ZK-SNARKs.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong $\mathbb{F}_2[x]/(x^3 + x + 1)$ (trường $\mathbb{F}_8$), tính tích $(x^2 + 1)(x + 1)$ và chứng minh $x^3 + x + 1$ bất khả quy trên $\mathbb{F}_2$.

<details markdown="1">
<summary>Đáp án</summary>

Với $f(x) = x^3 + x + 1$ bậc $3$: $f(0) = 1 \ne 0$ và $f(1) = 1 + 1 + 1 = 1 \ne 0$, nên $f$ không có nghiệm bậc $1 \implies f$ bất khả quy trên $\mathbb{F}_2$. Tích $(x^2 + 1)(x + 1) = x^3 + x^2 + x + 1 \equiv (x + 1) + x^2 + x + 1 = x^2 \pmod{x^3 + x + 1}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao $\mathbb{Z}/4\mathbb{Z} = \{0, 1, 2, 3\}$ **không** phải là một trường, mặc dù $4 = 2^2$ là luỹ thừa của số nguyên tố và ta vừa dựng được trường $\mathbb{F}_4$ ở Ví dụ 1?

<details markdown="1">
<summary>Đáp án</summary>

Trong $\mathbb{Z}/4\mathbb{Z}$, $2 \times 2 \equiv 0 \pmod 4$, nên $2$ là ước của $0$ và không có nghịch đảo. Ngược lại, trong $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2+x+1)$, mọi phần tử khác $0$ ($1, x, x+1$) đều khả nghịch và $1 + 1 = 0$ (đặc số $2$). $\mathbb{Z}/4\mathbb{Z}$ và $\mathbb{F}_4$ là hai cấu trúc đại số hoàn toàn khác nhau!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng trong bất kỳ trường hữu hạn $\mathbb{F}_q$ nào có đặc số $p$, hàm $F(a) = a^p$ là một tự đẳng cấu (bảo toàn phép cộng và nhân): $F(a + b) = F(a) + F(b)$ và $F(ab) = F(a)F(b)$.

<details markdown="1">
<summary>Đáp án</summary>

Hiển nhiên $(ab)^p = a^p b^p$. Với phép cộng, khai triển nhị thức Newton $(a + b)^p = \sum_{i=0}^p \binom{p}{i} a^{p-i} b^i$. Vì $p$ nguyên tố nên với mọi $1 \le i \le p-1$, tử số $p!$ chia hết cho $p$ còn mẫu số $i!(p-i)!$ không chia hết cho $p$, do đó $p \mid \binom{p}{i}$ và mọi số hạng giữa đều bằng $0$ trong đặc số $p$, chỉ còn $a^p + b^p$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai lựa chọn trường hữu hạn cho Đường cong Elliptic: **trường nguyên tố $\mathbb{F}_p$** (như Curve25519, secp256k1) so với **trường nhị phân $\mathbb{F}_{2^m}$** (như NIST B-283). Tại sao ngành mật mã hiện đại gần như chuyển hẳn sang $\mathbb{F}_p$?

<details markdown="1">
<summary>Đáp án</summary>

Trường $\mathbb{F}_{2^m}$ từng được ưa chuộng trên phần cứng chuyên dụng vì phép cộng không có nhớ (XOR), nhưng các thuật toán logarit rời rạc mới (như quasi-polynomial time cho trường đặc số nhỏ) làm giảm an toàn lý thuyết của $\mathbb{F}_{2^m}$, trong khi CPU 64 bit hiện đại nhân số nguyên $\mathbb{F}_p$ cực nhanh và an toàn hơn nhiều.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cách **Biến đổi Số học (NTT — Number Theoretic Transform)** chọn mô-đun $q = 3329$ trong chuẩn hậu lượng tử ML-KEM (Kyber) sao cho $q - 1 = 256 \times 13$, giúp $\mathbb{F}_q$ chứa căn nguyên thủy bậc $256$ của đơn vị để tăng tốc nhân đa thức từ $O(n^2)$ xuống $O(n \log n)$.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm chứng trong $\mathbb{F}_2[x]/(x^2 + x + 1)$ rằng bình phương của $x$ bằng $x + 1$ và lập phương của $x$ bằng $1$ (tức $x$ là phần tử sinh của $\mathbb{F}_4^\times$ bậc $3$).

<details markdown="1">
<summary>Đáp án</summary>

$x^2 \equiv x + 1$ và $x^3 = x(x+1) = x^2 + x \equiv (x+1) + x = 1 \pmod{x^2+x+1}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Trường hữu hạn tồn tại khi và chỉ khi kích thước có dạng $q = p^k$ ($p$ nguyên tố, $k \ge 1$).
- Trường mở rộng $\mathbb{F}_{p^k}$ được xây dựng từ vành thương $\mathbb{F}_p[x]/(f(x))$ với $f(x)$ bất khả quy bậc $k$.
- Nhóm nhân $\mathbb{F}_q^\times$ luôn cyclic bậc $q - 1$, làm nền tảng cho AES, GHASH, ECC và mật mã ghép cặp.

</div>

## Tài liệu tham khảo

- R. Lidl, H. Niederreiter. *Finite Fields*, 2nd ed., Cambridge University Press, 1997.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chương 17–20.

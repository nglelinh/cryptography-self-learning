---
layout: post
title: "Định lý Phần dư Trung Hoa (CRT) và Tăng tốc tính toán"
chapter: '08'
order: 4
lang: vi
categories:
- chapter08
excerpt: "Đẳng cấu vành Z/(m1...mk)Z ≅ Z/m1Z × ... × Z/mkZ, công thức dựng nghiệm Garner/CRT, và ứng dụng tăng tốc giải mã RSA-CRT lên gần 4 lần cùng bẫy tấn công lỗi Bellcore."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và chứng minh **Định lý Phần dư Trung Hoa (CRT)** dưới dạng đẳng cấu vành $\mathbb{Z}/M\mathbb{Z} \cong \prod_i \mathbb{Z}/m_i\mathbb{Z}$;
- giải hệ đồng dư nhiều mô-đun nguyên tố cùng nhau đôi một bằng công thức CRT trực tiếp và thuật toán Garner;
- phân tích cơ chế **RSA-CRT** tăng tốc ký/giải mã lên gần $4\times$ và giải thích **tấn công lỗi Bellcore** khi tính RSA-CRT không kiểm tra lại kết quả.

</div>

## Bài toán mở đầu

Tính $c^d \bmod n$ cho RSA-2048 đòi hỏi nhân các số nguyên $2048$ bit với nhau hàng nghìn lần — khá nặng trên thẻ thông minh hoặc thiết bị nhúng. Nhưng vì máy chủ sở hữu $n = p \cdot q$, liệu có thể tách một phép tính nặng trên $2048$ bit thành **hai phép tính nhẹ trên $1024$ bit** rồi ghép lại không? Đó chính là phép màu của **Định lý Phần dư Trung Hoa (CRT)**!

**Câu hỏi:** Tại sao chia bài toán modulo $p q$ thành hai bài toán riêng modulo $p$ và modulo $q$ qua CRT lại giúp giải mã RSA nhanh hơn tới gần $4$ lần, và cái giá phải trả về an toàn vật lý là gì?

## Trực giác và Khám phá

Xét hai mô-đun $3$ và $5$. Mọi số từ $0$ đến $14$ đều tương ứng **1-1** với một cặp số dư $(\bmod\ 3,\ \bmod\ 5)$: chẳng hạn $8 \leftrightarrow (2, 3)$ và $14 \leftrightarrow (2, 4)$. Không chỉ tương ứng tập hợp, phép cộng và phép nhân cũng bảo toàn hoàn toàn theo từng thành phần! Khi $n = p q$ ($2048$ bit), nhân hai số $1024$ bit nhanh gấp $4$ lần nhân hai số $2048$ bit (độ phức tạp $O(k^2)$), và số mũ $d_p = d \bmod (p-1)$ chỉ dài bằng một nửa $d$ (giảm thêm một nửa số phép nhân): tổng mức tăng tốc lý thuyết là $2 \times 4 / 2 = \mathbf{4\times}$!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Định lý Phần dư Trung Hoa — CRT).** Cho $m_1, \dots, m_k \ge 2$ nguyên tố cùng nhau đôi một ($\gcd(m_i, m_j) = 1$ với $i \ne j$) và đặt $M = \prod_{i=1}^k m_i$. Khi đó ánh xạ:
$$\Phi : \mathbb{Z}/M\mathbb{Z} \longrightarrow \mathbb{Z}/m_1\mathbb{Z} \times \cdots \times \mathbb{Z}/m_k\mathbb{Z}, \qquad x \bmod M \longmapsto (x \bmod m_1, \dots, x \bmod m_k)$$
là một **đẳng cấu vành** (và thu hẹp thành đẳng cấu nhóm nhân $(\mathbb{Z}/M\mathbb{Z})^\times \cong \prod_{i=1}^k (\mathbb{Z}/m_i\mathbb{Z})^\times$).
</div>

<div class="textbook-statement" markdown="1">
**Công thức dựng nghiệm trực tiếp.** Đặt $M_i = M / m_i$ và $y_i = M_i^{-1} \bmod m_i$ (tồn tại vì $\gcd(M_i, m_i) = 1$). Nghiệm duy nhất modulo $M$ của hệ $x \equiv r_i \pmod{m_i}$ là:
$$x \equiv \sum_{i=1}^k r_i M_i y_i \pmod M.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Để ý rằng $M_i y_i \equiv 1 \pmod{m_i}$ và $M_i \equiv 0 \pmod{m_j}$ với mọi $j \ne i$. Do đó khi lấy modulo $m_j$, mọi số hạng $i \ne j$ đều triệt tiêu, chỉ còn $r_j \cdot 1 = r_j \pmod{m_j}$. Tính duy nhất suy ra từ việc nếu $x \equiv x' \pmod{m_i}$ với mọi $i$ thì mọi $m_i \mid (x - x')$, kéo theo $M \mid (x - x')$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải hệ CRT cổ điển & Tăng tốc RSA-CRT).**
Giải $x \equiv 2 \pmod 3,\ x \equiv 3 \pmod 5,\ x \equiv 2 \pmod 7$ ($M = 105$):
- $M_1 = 35,\ y_1 = 35^{-1} \equiv 2^{-1} \equiv 2 \pmod 3$
- $M_2 = 21,\ y_2 = 21^{-1} \equiv 1^{-1} \equiv 1 \pmod 5$
- $M_3 = 15,\ y_3 = 15^{-1} \equiv 1^{-1} \equiv 1 \pmod 7$
$$\implies x \equiv 2(35)(2) + 3(21)(1) + 2(15)(1) = 140 + 63 + 30 = 233 \equiv \mathbf{23} \pmod{105}.$$

Với **RSA-CRT** ($p=61, q=53, n=3233, d=2753$): tính trước $d_p = d \bmod 60 = 53$, $d_q = d \bmod 52 = 49$, $q_{\text{inv}} = q^{-1} \bmod p = 53^{-1} \bmod 61 = 53$. Khi nhận $c$, chỉ cần tính $m_p = c^{53} \bmod 61$, $m_q = c^{49} \bmod 53$ rồi ghép bằng **công thức Garner**:
$$h = q_{\text{inv}} \cdot (m_p - m_q) \bmod p, \qquad m = m_q + h \cdot q.$$
</div>

## Ứng dụng

- **Tăng tốc RSA-CRT trong OpenSSL & TLS:** Mọi máy chủ ký chứng chỉ/bắt tay TLS đều dùng công thức Garner để tăng tốc ký RSA gần $4\times$.
- **Tấn công lỗi Bellcore (Boneh–DeMillo–Lipton 1997):** Nếu một tia laser hoặc nhiễu điện áp làm sai chỉ riêng $m_q$ (trong khi $m_p$ vẫn đúng) để máy chủ trả về chữ ký lỗi $\tilde{s}$, thì $\tilde{s} \equiv s \pmod p$ nhưng $\tilde{s} \not\equiv s \pmod q$. Kẻ tấn công chỉ cần lấy $\gcd(\tilde{s}^e - m, n) = \mathbf{p}$ để phân tích đứt đôi khoá RSA trong $O(1)$! Vì thế chuẩn hiện đại **bắt buộc kiểm tra lại** $\tilde{s}^e \equiv m \pmod n$ trước khi xuất chữ ký.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Giải hệ phương trình đồng dư: $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 5$, $x \equiv 3 \pmod 7$.

<details markdown="1">
<summary>Đáp án</summary>

$M = 140$. $M_1 = 35 \equiv 3 \pmod 4 \implies y_1 = 3$; $M_2 = 28 \equiv 3 \pmod 5 \implies y_2 = 2$; $M_3 = 20 \equiv 6 \pmod 7 \implies y_3 = 6$. Vậy $x \equiv 1(35)(3) + 2(28)(2) + 3(20)(6) = 105 + 112 + 360 = 577 \equiv 17 \pmod{140}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Kiểm chứng đẳng thức $\varphi(15) = \varphi(3)\varphi(5)$ thông qua định lý CRT: liệt kê các cặp $(a \bmod 3, a \bmod 5)$ tương ứng với $(\mathbb{Z}/15\mathbb{Z})^\times$.

<details markdown="1">
<summary>Đáp án</summary>

$(\mathbb{Z}/3\mathbb{Z})^\times = \{1, 2\}$ (2 phần tử) và $(\mathbb{Z}/5\mathbb{Z})^\times = \{1, 2, 3, 4\}$ (4 phần tử). Tổng số cặp có cả hai thành phần khác $0$ là $2 \times 4 = 8$, khớp chính xác với 8 phần tử của $(\mathbb{Z}/15\mathbb{Z})^\times = \{1, 2, 4, 7, 8, 11, 13, 14\}$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng nếu $m = q_{\text{inv}} (m_p - m_q) \bmod p \cdot q + m_q$ (công thức Garner với $q_{\text{inv}} = q^{-1} \bmod p$), thì $m \equiv m_p \pmod p$ và $m \equiv m_q \pmod q$.

<details markdown="1">
<summary>Đáp án</summary>

Rõ ràng $m = m_q + h q \equiv m_q \pmod q$. Khi lấy modulo $p$: $m \equiv m_q + q_{\text{inv}} q (m_p - m_q) \equiv m_q + 1 \cdot (m_p - m_q) = m_p \pmod p$. Vì $0 \le m_q < q$ và $0 \le h < p$, ta có $0 \le m < p q$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao trong công thức **Garner**, việc ghép kết quả chỉ cần 1 phép nghịch đảo $q^{-1} \bmod p$ có kích thước $k/2$ bit và không cần giữ $M = pq$ ở bước trung gian? Điều này có lợi gì khi mở rộng lên CRT nhiều mô-đun (ví dụ Multi-Prime RSA $n = p q r$)?

<details markdown="1">
<summary>Đáp án</summary>

Công thức trực tiếp phải nhân các số lớn $M_i$ gần bằng $M$ và cộng modulo $M$, còn Garner chỉ làm việc trên số dư cỡ từng $m_i$ nhỏ hơn nhiều. Với Multi-Prime RSA ($n = pqr$), độ phức tạp nhân giảm từ $O(k^2)$ xuống $O(3 \cdot (k/3)^2) = O(k^2 / 3)$ cùng số mũ giảm $1/3$, tăng tốc tới gần $9\times$!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu ứng dụng của CRT trong **lược đồ chia sẻ bí mật Asmuth–Bloom** và trong **tấn công Håstad** phá vỡ RSA có số mũ nhỏ $e = 3$ khi gửi cùng một thông điệp cho $3$ người nhận khác nhau không dùng đệm.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_crt()` trong `labs/chapter08/test_lab08.py` để xác nhận thuật toán `crt()` trong `lab08_euclid_crt.py` giải mã thành công thông điệp RSA `m = 65` từ cặp $(m_p, m_q)$.

<details markdown="1">
<summary>Đáp án</summary>

`crt([mp, mq], [p, q])` trả về `(65, 3233)`, khôi phục chính xác `m = 65`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- CRT thiết lập đẳng cấu vành $\mathbb{Z}/M\mathbb{Z} \cong \prod \mathbb{Z}/m_i\mathbb{Z}$ khi các $m_i$ nguyên tố cùng nhau đôi một.
- **RSA-CRT** tách phép lũy thừa $n$-bit thành hai phép lũy thừa $(n/2)$-bit và ghép bằng công thức Garner, tăng tốc gần $4\times$.
- Luôn phải kiểm tra lại chữ ký $\tilde{s}^e \equiv m \pmod n$ để chống **tấn công lỗi Bellcore**.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.
- D. Boneh, R. DeMillo, R. Lipton. "On the Importance of Checking Cryptographic Protocols for Faults", *EUROCRYPT 1997*.

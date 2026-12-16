---
layout: post
title: "Chữ ký ECDSA và Sự cố Nonce lặp ở PlayStation 3"
chapter: '11'
order: 5
lang: vi
categories:
- chapter11
excerpt: "Thuật toán ký và xác minh chữ ký số ECDSA, vai trò sống còn của số ngẫu nhiên k (nonce), giải mã toán học vụ hack PlayStation 3 (2010) khi Sony dùng hằng số k, và giải pháp RFC 6979."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện chính xác các bước ký và xác minh chữ ký **ECDSA** trên nhóm điểm bậc nguyên tố $n$;
- chứng minh công thức khôi phục trực tiếp khoá bí mật $d$ khi hai chữ ký ECDSA dùng **cùng một nonce $k$**;
- hiểu các sự cố thực tế (Sony PlayStation 3 năm 2010, ví Bitcoin trên Android năm 2013) và cách **RFC 6979 (Deterministic ECDSA)** khắc phục hoàn toàn.

</div>

## Bài toán mở đầu

Năm 2010, Sony bảo vệ máy chơi game PlayStation 3 bằng chữ ký số ECDSA: chỉ phần mềm có chữ ký hợp lệ của Sony mới được phép chạy. Hệ thống toán học của ECDSA có độ an toàn $128$-bit, nhưng tại hội nghị CCC 2010, nhóm hacker `fail0verflow` tuyên bố đã trích xuất được **chính xác khoá bí mật gốc của Sony** chỉ từ hai bản cập nhật game hợp lệ.

**Câu hỏi:** Một sai lầm nhỏ trong việc sinh số ngẫu nhiên $k$ đã làm sụp đổ toàn bộ hệ thống bảo mật của PS3 như thế nào?

## Trực giác và Khám phá

ECDSA là phiên bản đường cong elliptic của thuật toán chữ ký DSA (và ElGamal). Khi ký thông điệp $m$ (có giá trị băm $z = H(m) \bmod n$), người ký chọn một **nonce ngẫu nhiên $k \xleftarrow{\$} [1, n-1]$**, tính $R = [k]G = (x_R, y_R)$, đặt $r = x_R \bmod n$ và:

$$
s = k^{-1}(z + r \cdot d) \bmod n.
$$

Nếu $k$ thực sự ngẫu nhiên và chỉ dùng $1$ lần, phương trình này có $2$ ẩn $(k, d)$ nên hoàn toàn an toàn. Nhưng nếu người ký **dùng lặp cùng một $k$** cho hai thông điệp khác nhau $m_1, m_2$, hai chữ ký $(r, s_1)$ và $(r, s_2)$ sẽ có **cùng giá trị $r$**, biến bài toán thành hệ $2$ phương trình tuyến tính $2$ ẩn modulo $n$:

$$
s_1 k \equiv z_1 + rd \pmod n, \qquad s_2 k \equiv z_2 + rd \pmod n.
$$

Trừ vế theo vế làm triệt tiêu $rd$, lộ ngay $k$, và từ $k$ lộ ngay $d$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Thuật toán ECDSA).** Cho $E(\mathbb{F}_p)$, điểm cơ sở $G$ cấp nguyên tố $n$, khoá bí mật $d \in [1, n-1]$, khoá công khai $Q = [d]G$:

- **Ký $(d, m)$:** Tính $z = \operatorname{Trunc}_n(\mathsf{Hash}(m))$. Chọn $k \xleftarrow{\$} [1, n-1]$, tính $(x_R, y_R) = [k]G$, $r = x_R \bmod n$ (nếu $r=0$ chọn lại). Tính $s = k^{-1}(z + rd) \bmod n$ (nếu $s=0$ chọn lại). Xuất $(r, s)$.
- **Xác minh $(Q, m, (r, s))$:** Kiểm tra $1 \le r, s < n$. Tính $w = s^{-1} \bmod n$, $u_1 = zw \bmod n$, $u_2 = rw \bmod n$, và $X = [u_1]G + [u_2]Q$. Hợp lệ khi và chỉ khi $X \neq \mathcal{O}$ và $x_X \bmod n == r$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Phá vỡ ECDSA khi lặp Nonce).** Nếu hai chữ ký hợp lệ $(r, s_1)$ trên $z_1$ và $(r, s_2)$ trên $z_2$ ($z_1 \not\equiv z_2 \pmod n$) dùng cùng nonce $k$ (nhận biết ngay qua $r_1 = r_2$), khoá bí mật $d$ bị khôi phục tức thì:

$$
k = (z_1 - z_2)(s_1 - s_2)^{-1} \bmod n, \qquad d = (s_1 k - z_1) r^{-1} \bmod n.
$$

</div>

<div class="textbook-proof" markdown="1">

*Chứng minh.* Vì $s_1 \equiv k^{-1}(z_1 + rd)$ và $s_2 \equiv k^{-1}(z_2 + rd) \pmod n$, ta có $k(s_1 - s_2) \equiv z_1 - z_2 \pmod n$, suy ra công thức của $k$. Thay $k$ trở lại phương trình thứ nhất cho $rd \equiv s_1 k - z_1 \pmod n$, chia cho $r \not\equiv 0 \pmod n$ thu được $d$. $\blacksquare$

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Minh hoạ sự cố PS3 trên đường cong nhỏ).** Dùng $E(\mathbb{F}_{17})$: $y^2 \equiv x^3 + 2x + 2 \pmod{17}$, $G = (5, 1)$, $n = 19$. Khoá bí mật $d = 13$. Kẻ tấn công thấy hai chữ ký dùng cùng $k = 5$ ($R = [5]G = (9, 16) \implies r = 9$):

- Thông điệp 1 ($z_1 = 5$): $s_1 = 5^{-1}(5 + 9 \cdot 13) \equiv 4 \cdot 122 \equiv 4 \cdot 8 = 32 \equiv 13 \pmod{19}$.
- Thông điệp 2 ($z_2 = 14$): $s_2 = 5^{-1}(14 + 9 \cdot 13) \equiv 4 \cdot 131 \equiv 4 \cdot 17 = 68 \equiv 11 \pmod{19}$.
- Khôi phục $k = (5 - 14)(13 - 11)^{-1} \equiv (-9) \cdot 2^{-1} \equiv 10 \cdot 10 = 100 \equiv 5 \pmod{19}$.
- Khôi phục $d = (13 \cdot 5 - 5) \cdot 9^{-1} \equiv 60 \cdot 17 \equiv 3 \cdot 17 = 51 \equiv 13 \pmod{19}$!

</div>

## Ứng dụng

Ngoài sự cố PS3 (2010), năm 2013 lỗi bộ sinh số ngẫu nhiên `SecureRandom` trên Android khiến hàng loạt ví Bitcoin dùng lặp $k$ khi ký giao dịch trên mạng lưới P2P, bị bot tự động quét blockchain và rút sạch tiền chỉ trong vài giây! Thậm chí chỉ cần rò rỉ vài bit của $k$ qua kênh kề cũng đủ để thuật toán lưới LLL khôi phục $d$. Giải pháp chuẩn công nghiệp hiện nay là **Deterministic ECDSA (RFC 6979)**: sinh $k = \mathsf{HMAC\text{-}DRBG}(d, \mathsf{Hash}(m))$ tất định từ khoá bí mật và thông điệp, loại bỏ hoàn toàn sự phụ thuộc vào RNG lúc ký.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Kiểm tra tính đúng đắn của phép xác minh ECDSA trong Ví dụ 1 cho chữ ký $(r, s_1) = (9, 13)$ với $z_1 = 5$, $n = 19$, $Q = [13]G$: tính $w = s_1^{-1} \bmod 19$, $u_1, u_2$.

<details markdown="1">
<summary>Đáp án</summary>

$w = 13^{-1} \bmod 19 = 3$ (vì $13 \cdot 3 = 39 \equiv 1 \pmod{19}$). $u_1 = 5 \cdot 3 = 15$, $u_2 = 9 \cdot 3 = 27 \equiv 8 \pmod{19}$. Khi đó $[15]G + [8]([13]G) = [15 + 104]G = [119]G = [5]G = (9, 16)$, có $x_X \bmod 19 = 9 = r$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao dùng `Deterministic ECDSA (RFC 6979)` lại không bị trùng $k$ khi ký hai thông điệp khác nhau, nhưng nếu ký **cùng một thông điệp** hai lần thì vẫn an toàn?

<details markdown="1">
<summary>Đáp án</summary>

Với hai thông điệp khác nhau $m_1 \neq m_2$, hàm giả ngẫu nhiên `HMAC-DRBG(d, H(m))` cho hai giá trị $k_1, k_2$ hoàn toàn độc lập. Nếu ký cùng một $m$ hai lần, $k$ giống nhau nhưng $z_1 = z_2$ và $s_1 = s_2$ nên hai chữ ký giống hệt nhau — không tạo ra hệ phương trình mới để giải $d$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh tính đúng đắn của bước xác minh ECDSA: nếu chữ ký $(r, s)$ được tạo hợp lệ thì $X = [u_1]G + [u_2]Q$ luôn bằng $[k]G$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $s \equiv k^{-1}(z + rd) \pmod n$, nhân nghịch đảo cho $k \equiv s^{-1}(z + rd) = zw + rdw \equiv u_1 + u_2 d \pmod n$. Do $G$ có cấp $n$, $X = [u_1]G + [u_2]([d]G) = [u_1 + u_2 d]G = [k]G$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu hai người dùng khác nhau $A$ ($d_A$) và $B$ ($d_B$) vô tình dùng cùng một nonce $k$ để ký hai thông điệp $m_1, m_2$, kẻ tấn công có thể khôi phục $d_A$ không? Còn nếu $A$ biết $k$ của $B$ (hoặc một người biết $d_A$ và cả hai dùng chung $k$) thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $d_A \neq d_B$ độc lập và không ai biết khoá của ai, hệ hai phương trình có $3$ ẩn $(k, d_A, d_B)$ nên kẻ ngoài chưa giải được ngay. Tuy nhiên, nếu $A$ nhìn thấy chữ ký của $B$ có $r_B = r_A$, chính $A$ biết ngay $k$ của mình và suy ra lập tức khoá bí mật $d_B = (s_B k - z_B) r_B^{-1} \bmod n$!

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu **ECDSA Malleability** trên Bitcoin (trước SegWit BIP-141): vì $(r, s)$ và $(r, n - s)$ đều là chữ ký hợp lệ cho cùng một thông điệp, người ta đã chuẩn hoá quy tắc "Low-S" ($s \le n/2$) như thế nào?

**Luyện tập thêm.** Chạy `test_ecdsa_and_ps3_attack()` trong `labs/chapter11/test_lab11.py` và thử nghiệm với Tab 2 của Minh hoạ tương tác ở Bài 8.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- ECDSA đòi hỏi mỗi lần ký phải dùng một nonce $k$ hoàn toàn mới, bí mật và phân phối đều.
- Lặp nonce $k$ ($r_1 = r_2$) làm lộ ngay $k$ và $d$ chỉ bằng hai phép tính modulo $n$ (sự cố PS3 2010, Android Bitcoin 2013).
- RFC 6979 (Deterministic ECDSA) loại bỏ rủi ro RNG bằng cách dẫn xuất $k$ từ $(d, H(m))$.

</div>

## Tài liệu tham khảo

- D. Johnson, A. Menezes, S. Vanstone, *The Elliptic Curve Digital Signature Algorithm (ECDSA)*, IJIS, 2001.
- RFC 6979, *Deterministic Usage of the Digital Signature Algorithm (DSA) and Elliptic Curve Digital Signature Algorithm (ECDSA)*.

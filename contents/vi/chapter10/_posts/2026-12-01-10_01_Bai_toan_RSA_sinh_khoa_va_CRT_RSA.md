---
layout: post
title: "Bài toán RSA, Sinh khoá và CRT-RSA"
chapter: '10'
order: 1
lang: vi
categories:
- chapter10
excerpt: "Định nghĩa bài toán RSA trên vành Z/nZ, quy trình sinh cặp khoá (e, d) với hai số nguyên tố lớn p, q, và kỹ thuật tăng tốc giải mã CRT-RSA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu chính xác **Bài toán RSA** và mối quan hệ với bài toán phân tích thừa số nguyên (Factoring);
- thực hiện quy trình sinh khoá RSA, chọn $e$, tính $\varphi(n)$ (hoặc $\lambda(n)$) và nghịch đảo $d = e^{-1} \bmod \varphi(n)$;
- triển khai và chứng minh thuật toán giải mã nhanh **CRT-RSA** (nhanh hơn khoảng $4$ lần so với luỹ thừa trực tiếp modulo $n$).

</div>

## Bài toán mở đầu

Mùa thu năm 1977, ba nhà nghiên cứu Ron Rivest, Adi Shamir và Leonard Adleman tại MIT công bố một cơ chế cho phép bất kỳ ai cũng có thể gửi thư mật cho Bob chỉ bằng một chiếc ổ khoá công khai $(n, e)$, trong khi chỉ mình Bob giữ chìa khoá bí mật $d$ để mở thư. Trái tim của cơ chế đó dựa trên sự chênh lệch khổng lồ giữa hai phép tính: nhân hai số nguyên tố $1024$-bit mất chưa tới một phần triệu giây, nhưng tách tích $n = p \cdot q$ trở lại thành $p$ và $q$ lại vượt quá khả năng của mọi siêu máy tính hiện tại.

**Câu hỏi:** Vì sao chỉ biết $(n, e)$ và $c = m^e \bmod n$ lại không đủ để tìm $m$, và làm thế nào Bob giải mã nhanh khi $d$ là một số nguyên tới $2048$ bit?

## Trực giác và Khám phá

Ý tưởng cốt lõi của RSA là phép luỹ thừa modulo $n = pq$ tạo ra một **hoán vị cửa sập (trapdoor permutation)** trên $(\mathbb{Z}/n\mathbb{Z})^\times$:

- **Chiều xuôi (dễ):** Với $e$ nhỏ (thường chọn $e = 65537 = 2^{16}+1$), tính $c = m^e \bmod n$ chỉ cần $17$ phép nhân modulo.
- **Chiều ngược không có cửa sập (khó):** Tìm căn bậc $e$ modulo hợp số $n$ đòi hỏi biết cấu trúc của nhóm nhân $(\mathbb{Z}/n\mathbb{Z})^\times$, tức biết cấp $\varphi(n) = (p-1)(q-1)$ — điều tương đương với việc phân tích $n = pq$.
- **Chiều ngược có cửa sập (CRT-RSA):** Thay vì tính $c^d \bmod n$ với số mũ và modulus cỡ $2048$-bit, Bob tách bài toán về hai modulus nhỏ $1024$-bit là $p$ và $q$, giảm $d$ xuống $d_p = d \bmod (p-1)$ và $d_q = d \bmod (q-1)$, rồi ghép lại bằng Định lý Thặng dư Trung Hoa (CRT).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Sinh khoá RSA).** Với tham số bảo mật $k$ (ví dụ $\log_2 n \approx 2048$):

1. Chọn ngẫu nhiên hai số nguyên tố phân biệt $p, q$ có kích thước xấp xỉ $k/2$ bit, tính $n = pq$.
2. Tính $\varphi(n) = (p-1)(q-1)$ (hoặc hàm Carmichael $\lambda(n) = \operatorname{lcm}(p-1, q-1)$).
3. Chọn số mũ công khai $e$ thoả $1 < e < \varphi(n)$ và $\gcd(e, \varphi(n)) = 1$.
4. Tính $d = e^{-1} \bmod \varphi(n)$ (tức $ed \equiv 1 \pmod{\varphi(n)}$).

Khoá công khai là $pk = (n, e)$; khoá bí mật là $sk = (n, d)$ (hoặc bộ CRT $(p, q, d_p, d_q, q_{\mathrm{inv}})$).

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Tính đúng đắn của RSA).** Với mọi $m \in \mathbb{Z}/n\mathbb{Z}$ và $ed \equiv 1 \pmod{\lambda(n)}$, ta luôn có

$$
(m^e)^d \equiv m \pmod{n}.
$$

</div>

<div class="textbook-proof" markdown="1">

*Chứng minh.* Vì $ed - 1 = t \cdot \lambda(n)$ là bội của cả $p-1$ và $q-1$, ta kiểm tra modulo $p$: nếu $p \nmid m$, theo Định lý nhỏ Fermat thì $m^{p-1} \equiv 1 \pmod p$, suy ra $m^{ed} = m \cdot (m^{p-1})^{t'} \equiv m \pmod p$. Nếu $p \mid m$, cả hai vế đều đồng dư $0 \pmod p$. Lập luận tương tự cho $q$, suy ra $m^{ed} \equiv m \pmod{pq}$ vì $\gcd(p, q) = 1$. $\blacksquare$

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (Bài toán RSA).** Cho bộ khoá công khai hợp lệ $(n, e)$ và $y \xleftarrow{\$} (\mathbb{Z}/n\mathbb{Z})^\times$, **Bài toán RSA** yêu cầu tìm $x \in (\mathbb{Z}/n\mathbb{Z})^\times$ sao cho $x^e \equiv y \pmod n$.

</div>

<div class="textbook-statement" markdown="1">

**Thuật toán CRT-RSA (Giải mã nhanh).** Tiền tính $d_p = d \bmod (p-1)$, $d_q = d \bmod (q-1)$ và $q_{\mathrm{inv}} = q^{-1} \bmod p$. Khi nhận bản mã $c$:

1. $m_p = c^{d_p} \bmod p$ và $m_q = c^{d_q} \bmod q$.
2. $h = q_{\mathrm{inv}} \cdot (m_p - m_q) \bmod p$.
3. $m = m_q + h \cdot q$.

Vì phép nhân mô-đun $k$-bit tốn $O(k^2)$ (hoặc $O(k^{1.585})$ với Karatsuba) và số mũ giảm một nửa độ dài, hai luỹ thừa cỡ $k/2$-bit nhanh hơn luỹ thừa cỡ $k$-bit khoảng $4$ lần.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1.** Chọn $p = 61$, $q = 53$, $e = 17$, bản rõ $m = 65$.

1. $n = 61 \cdot 53 = 3233$, $\varphi(n) = 60 \cdot 52 = 3120$.
2. Dùng Euclid mở rộng giải $17d \equiv 1 \pmod{3120}$: ta có $d = 2753$ (vì $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$).
3. Mã hoá: $c = 65^{17} \bmod 3233 = 2790$.
4. Giải mã bằng CRT-RSA:
   - $d_p = 2753 \bmod 60 = 53$, $d_q = 2753 \bmod 52 = 49$, $q_{\mathrm{inv}} = 53^{-1} \bmod 61 = 38$ (vì $53 \cdot 38 = 2014 = 33 \cdot 61 + 1$).
   - $m_p = 2790^{53} \bmod 61 = 45^{53} \bmod 61 = 4$.
   - $m_q = 2790^{49} \bmod 53 = 34^{49} \bmod 53 = 12$.
   - $h = 38 \cdot (4 - 12) \bmod 61 = 38 \cdot 53 \bmod 61 = 1$.
   - $m = 12 + 1 \cdot 53 = 65$. Khớp hoàn toàn với bản rõ ban đầu!

</div>

## Ứng dụng

Trong các thư viện mật mã thực tế như OpenSSL, BoringSSL hay PKCS#1 v2.2 (RFC 8017), khoá bí mật RSA luôn được lưu dưới dạng bộ $5$ tham số CRT $(p, q, d_p, d_q, q_{\mathrm{inv}})$ (bên cạnh $n, e, d$). Ngoài tốc độ tăng gấp $4$ lần trên CPU, khi triển khai trên thẻ thông minh hoặc chip phần cứng, kỹ sư còn phải bảo vệ CRT-RSA trước **tấn công lỗi Bellcore (Bellcore fault attack)**: nếu kẻ tấn công gây lỗi điện áp làm sai $m_p$ trong khi $m_q$ đúng, thì $\gcd(m' - m, n) = q$ sẽ làm lộ ngay thừa số $q$. Do đó các thư viện chuẩn luôn kiểm tra lại $m'^e \equiv c \pmod n$ trước khi trả về kết quả giải mã.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Cho $p = 11$, $q = 17$, $e = 7$. Tính $n$, $\varphi(n)$, $d$, và mã hoá bản rõ $m = 9$.

<details markdown="1">
<summary>Đáp án</summary>

$n = 187$, $\varphi(n) = 10 \cdot 16 = 160$. Giải $7d \equiv 1 \pmod{160}$ được $d = 23$ (vì $7 \cdot 23 = 161$). Mã hoá: $c = 9^7 \bmod 187$: $9^2 = 81$, $9^4 \equiv 81^2 = 6561 \equiv 16 \pmod{187}$, $9^7 \equiv 9 \cdot 81 \cdot 16 \equiv 11664 \equiv 70 \pmod{187}$.

</details>

### Bậc 2: Hiểu khái niệm

Vì sao trong thực tế người ta hay chọn $e = 65537$, trong khi tuyệt đối không chọn $d$ nhỏ (ví dụ $d = 3$)?

<details markdown="1">
<summary>Đáp án</summary>

$e$ là công khai nên chọn $e = 65537 = 2^{16}+1$ (chỉ có $2$ bit $1$) giúp phép mã hoá và kiểm tra chữ ký cực nhanh mà vẫn tránh được một số bẫy của $e=3$ khi padding yếu. Ngược lại, $d$ là bí mật: nếu $d$ nhỏ (như $d < n^{1/4}/3$), kẻ tấn công có thể dùng liên phân số của $e/n$ (tấn công Wiener) để khôi phục $d$ trong thời gian đa thức.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng biết cả $n$ và $\varphi(n)$ là đủ để phân tích $n = pq$ trong thời gian đa thức.

<details markdown="1">
<summary>Đáp án</summary>

Từ $\varphi(n) = (p-1)(q-1) = n - (p+q) + 1$, ta tính được tổng $S = p + q = n - \varphi(n) + 1$. Khi đó $p$ và $q$ là hai nghiệm của phương trình bậc hai $x^2 - Sx + n = 0$, giải trực tiếp bằng công thức $p, q = \frac{S \pm \sqrt{S^2 - 4n}}{2}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai lựa chọn $\varphi(n) = (p-1)(q-1)$ và hàm Carmichael $\lambda(n) = \operatorname{lcm}(p-1, q-1)$ khi tính $d = e^{-1} \bmod (\cdot)$. Lựa chọn nào cho nhiều giá trị $d$ nhỏ hơn và chuẩn FIPS 186-5 khuyến nghị dùng hàm nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\lambda(n) \mid \varphi(n)$ và luôn có $\gcd(p-1, q-1) \ge 2$ (do $p, q$ lẻ), $\lambda(n) \le \varphi(n)/2$. Mọi $d$ thoả $ed \equiv 1 \pmod{\lambda(n)}$ đều làm RSA hoạt động đúng, nhưng cho phép tìm được $d' = d \bmod \lambda(n)$ nhỏ hơn. Chuẩn FIPS 186-5 và PKCS#1 v2.2 đều định nghĩa chuẩn khoá theo $\lambda(n)$ (hoặc $\varphi(n)$ miễn sao tương thích), và luôn yêu cầu $d > 2^{n_{\text{bits}}/2}$ để an toàn.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu xem chuyện gì xảy ra nếu trong phép giải mã CRT-RSA ở Ví dụ 1, một lỗi phần cứng khiến $m_p$ bị thay bằng $\tilde{m}_p = m_p + 1$ trong khi $m_q$ vẫn đúng. Hãy tính $\tilde{m}$ và kiểm tra $\gcd(\tilde{m}^e - c, n)$.

**Luyện tập thêm.** Viết hàm Python kiểm chứng tính chất $(\tilde{m}^e - c)$ chia hết cho $q$ nhưng không chia hết cho $p$ khi chỉ $m_p$ bị lỗi trong `labs/chapter10/lab10_rsa_oaep.py`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- RSA xây dựng hàm hoán vị cửa sập trên $(\mathbb{Z}/n\mathbb{Z})^\times$ với $n = pq$, $ed \equiv 1 \pmod{\lambda(n)}$.
- Độ an toàn dựa trên giả thiết Bài toán RSA (tìm căn bậc $e$ modulo $n$); nếu phân tích được $n$ thì phá được RSA.
- CRT-RSA tách giải mã modulo $n$ thành hai phép tính modulo $p$ và $q$, tăng tốc độ khoảng $4$ lần nhưng cần kiểm tra lại đầu ra để chống tấn công lỗi Bellcore.

</div>

## Tài liệu tham khảo

- R. Rivest, A. Shamir, L. Adleman, *A Method for Obtaining Digital Signatures and Public-Key Cryptosystems*, Communications of the ACM, 1978.
- D. Boneh, V. Shoup, *A Graduate Course in Applied Cryptography*, Chapter 10 (RSA Trapdoor Permutation).
- RFC 8017, *PKCS #1: RSA Cryptography Specifications Version 2.2*.

---
layout: post
title: "Thuật toán phân tích thừa số: Pollard's Rho, p-1 và GNFS"
chapter: '10'
order: 4
lang: vi
categories:
- chapter10
excerpt: "Khảo sát các thuật toán phân tích hợp số n = pq từ Pollard's Rho, Pollard p-1 đến Quadratic Sieve và General Number Field Sieve (GNFS), cùng chuẩn kích thước khoá RSA hiện đại."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- triển khai và phân tích độ phức tạp của thuật toán **Pollard's Rho** ($O(n^{1/4})$) và **Pollard $p-1$**;
- hiểu nguyên lý bình phương đồng dư $x^2 \equiv y^2 \pmod n$ đứng sau **Quadratic Sieve (QS)** và **General Number Field Sieve (GNFS)**;
- giải thích vì sao khoá RSA phải dài tối thiểu $2048$ bit (thay vì $256$ bit như ECC) để đạt mức bảo mật $112$–$128$ bit.

</div>

## Bài toán mở đầu

Để chọn kích thước khoá $n$ cho RSA, ta không thể chỉ ước lượng bằng phép chia thử $O(\sqrt{n})$. Các nhà toán học đã phát triển những thuật toán phân tích thừa số nhanh hơn phép chia thử hàng tỷ lần — đỉnh cao là **General Number Field Sieve (GNFS)**, công cụ từng phá vỡ các kỷ lục RSA-$768$ ($2009$), RSA-$240$ ($2019$) và RSA-$250$ ($2020$, $829$ bit).

**Câu hỏi:** Các thuật toán phân tích thừa số hiện đại khai thác cấu trúc gì của $n$, và vì sao độ dài khoá RSA phải nhảy vọt lên $2048$–$3072$ bit?

## Trực giác và Khám phá

Các thuật toán phân tích $n = pq$ chia làm hai họ lớn:

1. **Họ tìm thừa số theo nhóm (phụ thuộc kích thước ước $p$):**
   - **Pollard's Rho:** Dùng hàm giả ngẫu nhiên $x_{i+1} = (x_i^2 + c) \bmod n$ kết hợp dò chu trình Floyd. Theo nghịch lý ngày sinh modulo $p$, hai giá trị $x_i, x_j$ trùng nhau modulo $p$ sau khoảng $O(\sqrt{p}) \le O(n^{1/4})$ bước, khi đó $\gcd(\lvert x_i - x_j \rvert, n) = p$.
   - **Pollard $p-1$:** Nếu $p-1$ chỉ gồm các ước nguyên tố nhỏ ($B$-smooth), thì $B!$ chia hết cho $p-1$, nên $a^{B!} \equiv 1 \pmod p$ trong khi thường $\not\equiv 1 \pmod q$, giúp $\gcd(a^{B!} - 1, n)$ tách ngay ra $p$.
2. **Họ sàng bình phương đồng dư (chỉ phụ thuộc kích thước $n$):**
   - Nếu tìm được $x \not\equiv \pm y \pmod n$ mà $x^2 \equiv y^2 \pmod n$, thì $n \mid (x-y)(x+y)$ nhưng không chia hết từng thừa số, nên $\gcd(x-y, n)$ cho ngay một ước không tầm thường của $n$. **QS** và **GNFS** thu thập thật nhiều quan hệ $B$-trơn rồi dùng đại số tuyến tính trên $\mathbb{F}_2$ để ghép thành $x^2 \equiv y^2 \pmod n$.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Thuật toán 1 (Pollard's Rho với dò chu trình Floyd).** Khởi tạo $x = y = 2$, chọn $f(x) = (x^2 + 1) \bmod n$. Lặp:

$$
x \leftarrow f(x), \qquad y \leftarrow f(f(y)), \qquad d \leftarrow \gcd(\lvert x - y \rvert, n).
$$

Nếu $1 < d < n$, trả về $d$. Nếu $d = n$, thử lại với hằng số khác. Độ phức tạp kỳ vọng là $O(\sqrt{p}) = O(n^{1/4})$ phép tính.

</div>

<div class="textbook-statement" markdown="1">

**Thuật toán 2 (Pollard $p-1$).** Chọn cận trơn $B$ và cơ số $a = 2$. Tính $M = \prod_{q \le B,\; q\text{ nguyên tố}} q^{\lfloor \log_q B \rfloor}$ và $g = \gcd(a^M - 1 \bmod n, n)$. Nếu $p-1$ là $B$-trơn mà $q-1$ không phải, thuật toán trả về $p$ trong thời gian $O(B \log n)$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Độ phức tạp dưới hàm mũ $L_n[\alpha, c]$ của GNFS).** Đặt $L_n[\alpha, c] = \exp\!\big((c + o(1))(\ln n)^\alpha (\ln\ln n)^{1-\alpha}\big)$. Độ phức tạp tiệm cận của các phương pháp sàng tốt nhất là:

| Thuật toán | Loại độ phức tạp | Giá trị $\alpha$ | Hằng số $c$ |
| :--- | :--- | :--- | :--- |
| Chia thử | Hàm mũ theo $\ln n$ | $1$ | $1/2$ |
| Pollard's Rho | Hàm mũ theo $\ln n$ | $1$ | $1/4$ |
| Quadratic Sieve (QS) | Dưới hàm mũ | $1/2$ | $1$ |
| General Number Field Sieve (GNFS) | Dưới hàm mũ | $1/3$ | $(64/9)^{1/3} \approx 1.923$ |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Minh hoạ Pollard $p-1$).** Phân tích $n = 1403 = 23 \cdot 61$. Quan sát $p - 1 = 22 = 2 \cdot 11$, còn $q - 1 = 60 = 2^2 \cdot 3 \cdot 5$ ($5$-smooth!). Chọn $B = 5$, ta có $M = 2^2 \cdot 3 \cdot 5 = 60$.

Tính $2^{60} \bmod 1403$: vì $60$ chia hết cho $q - 1 = 60$, nên $2^{60} \equiv 1 \pmod{61}$; trong khi $2^{60} \equiv 2^{16} \equiv 12 \not\equiv 1 \pmod{23}$. Thực tế $2^{60} \bmod 1403 = 1221$, và $\gcd(1221 - 1, 1403) = \gcd(1220, 1403) = 61$.

</div>

## Ứng dụng

Vì GNFS có độ phức tạp dưới hàm mũ $L_n[1/3, 1.923]$ tương đồng với Index Calculus trên $\mathbb{F}_p^\times$, NIST (SP 800-57) quy đổi mức bảo mật tương đương giữa RSA và mã đối xứng / ECC như sau: RSA-$2048$ tương đương $\approx 112$-bit, RSA-$3072$ tương đương $128$-bit, và RSA-$7680$ tương đương $192$-bit. Cũng vì Pollard $p-1$ (và biến thể ECM), các chuẩn sinh khoá RSA hiện đại kiểm tra rằng $p, q$ có kích thước bit cân bằng và không có $p-1$ quá trơn (hoặc sinh "số nguyên tố mạnh").

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Dùng Pollard's Rho với $f(x) = (x^2 + 1) \bmod n$, $x_0 = y_0 = 2$ để phân tích $n = 91$. Liệt kê các bước $(x, y, \gcd(\lvert x-y \rvert, 91))$ cho tới khi tìm thấy ước không tầm thường.

<details markdown="1">
<summary>Đáp án</summary>

Bước 1: $x = 5$, $y = 26$, $\gcd(21, 91) = 7$. Thuật toán dừng ngay ở bước 1 và trả về $7$ ($91 = 7 \cdot 13$).

</details>

### Bậc 2: Hiểu khái niệm

Tại sao tìm được một cặp $x \not\equiv \pm y \pmod{pq}$ thoả $x^2 \equiv y^2 \pmod{pq}$ luôn tách được $n = pq$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $pq \mid (x-y)(x+y)$ nhưng $pq \nmid (x-y)$ và $pq \nmid (x+y)$, nên một trong hai số $p, q$ phải chia hết $(x-y)$ và số còn lại chia hết $(x+y)$. Do đó $\gcd(x-y, n) \in \{p, q\}$.

</details>

### Bậc 3: Phân tích và Chứng minh

Với $n \approx 2^{2048}$, ước lượng $\ln n$ và so sánh bậc tăng của $\sqrt[4]{n}$ (Pollard's Rho) với $L_n[1/3, 1.923]$ (GNFS).

<details markdown="1">
<summary>Đáp án</summary>

Với $n = 2^{2048}$, $\ln n \approx 1419.6$ và $\ln\ln n \approx 7.26$. Pollard's Rho cần $2^{512}$ bước, hoàn toàn bất khả thi; trong khi $(\ln n)^{1/3}(\ln\ln n)^{2/3} \approx 11.24 \cdot 3.75 \approx 42.15$, suy ra $L_n[1/3, 1.923] \approx e^{81.05} \approx 2^{117}$, khớp với mức bảo mật $\approx 112$ bit.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu một doanh nghiệp dùng RSA-$2048$ nhưng sinh $p$ chỉ dài $256$ bit còn $q$ dài $1792$ bit (để $n$ vẫn dài $2048$ bit), hệ thống có an toàn không? Thuật toán nào phá vỡ nó nhanh nhất?

<details markdown="1">
<summary>Đáp án</summary>

Không an toàn. Thuật toán **Elliptic Curve Method (ECM)** của Lenstra có độ phức tạp chỉ phụ thuộc vào thừa số nhỏ nhất $p$: $L_p[1/2, \sqrt{2}]$, dễ dàng tách một thừa số $256$-bit trong thực tế (chỉ vài giây đến vài phút), bất kể $n$ dài bao nhiêu.

</details>

### Bậc 5: Khám phá mở rộng

Chạy hàm `pollard_rho_factor` trong `labs/chapter10/lab10_rsa_attacks.py` trên một tích hai số nguyên tố $40$-bit và đo thời gian thực thi bằng Python.

**Luyện tập thêm.** Viết thêm hàm `pollard_p_minus_1(n, B)` trong Python và thử nghiệm với hai số nguyên tố sao cho $p-1$ là $100$-smooth.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Pollard's Rho phân tích $n$ trong $O(n^{1/4})$, còn Pollard $p-1$ phá nhanh khi $p-1$ trơn.
- Các phương pháp sàng (QS, GNFS) tìm $x^2 \equiv y^2 \pmod n$ qua đại số tuyến tính trên $\mathbb{F}_2$; GNFS đạt độ phức tạp $L_n[1/3, 1.923]$.
- Vì GNFS mạnh hơn nhiều so với tìm kiếm cạn kiệt, khoá RSA hiện đại cần ít nhất $2048$–$3072$ bit.

</div>

## Tài liệu tham khảo

- R. Crandall, C. Pomerance, *Prime Numbers: A Computational Perspective*, Chapters 5–6.
- NIST SP 800-57 Part 1 Rev. 5, *Recommendation for Key Management*.

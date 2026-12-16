---
layout: post
title: "Phương pháp Coppersmith và Padding Oracle của Bleichenbacher"
chapter: '10'
order: 6
lang: vi
categories:
- chapter10
excerpt: "Tìm nghiệm nhỏ của phương trình đa thức modulo n bằng thuật toán rút gọn lưới LLL (Coppersmith) và cơ chế tấn công thích nghi thu hẹp khoảng của Bleichenbacher lên PKCS#1 v1.5."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu **Định lý Coppersmith** về tìm nghiệm nguyên nhỏ của phương trình đa thức $f(x) \equiv 0 \pmod n$ bằng rút gọn lưới LLL;
- giải thích hai hệ quả nổi tiếng: bản rõ biết một phần với $e = 3$ (stereotyped messages) và phân tích $n$ khi lộ $1/2$ số bit cao của $p$;
- mô tả cơ chế thu hẹp khoảng $[a, b]$ của **tấn công Bleichenbacher (1998)** lên RSA PKCS#1 v1.5.

</div>

## Bài toán mở đầu

Giả sử bạn biết gần như toàn bộ một thông điệp RSA với $e = 3$, chỉ thiếu đúng $40$ byte bí mật ở cuối (ví dụ: `"Mật khẩu ngày hôm nay là: <secret>"`). Hay trong một máy chủ TLS đời cũ, máy chủ chỉ trả lời đúng một bit: bản mã gửi tới có đúng định dạng `0x00 0x02 ...` của PKCS#1 v1.5 hay không. Thoạt nhìn, cả hai đều chỉ rò rỉ một phần thông tin rất nhỏ — nhưng đủ để phá tan toàn bộ bản rõ.

**Câu hỏi:** Vì sao phương pháp lưới của Coppersmith lại giải được phương trình modulo hợp số $n$ khi nghiệm nhỏ, và một bit phản hồi "hợp lệ / không hợp lệ" giúp Bleichenbacher giải mã RSA như thế nào?

## Trực giác và Khám phá

1. **Ý tưởng Coppersmith (1996):** Giải đa thức $f(x) \equiv 0 \pmod n$ với $n = pq$ ẩn là bài toán khó, nhưng giải $g(x) = 0$ trên $\mathbb{Z}$ lại cực kỳ dễ! Coppersmith biến bài toán modulo $n$ thành bài toán trên $\mathbb{Z}$ bằng cách tìm một đa thức tổ hợp tuyến tính $g(x)$ (từ các đa thức $x^j n^{m-i} f(x)^i$ đều có nghiệm $x_0$ modulo $n^m$) sao cho **các hệ số của $g$ đủ nhỏ**: nếu $\lvert g(x_0) \rvert < n^m$ và $g(x_0) \equiv 0 \pmod{n^m}$, thì bắt buộc $g(x_0) = 0$ trên $\mathbb{Z}$! Thuật toán rút gọn lưới **LLL** tìm ra đúng đa thức $g(x)$ ngắn này trong thời gian đa thức.
2. **Ý tưởng Bleichenbacher ("Cuộc tấn công triệu thông điệp", 1998):** Với PKCS#1 v1.5 trên modulus $k$-byte, một khối hợp lệ bắt đầu bằng `0x00 0x02`, tức giá trị số nguyên $m$ nằm trong khoảng $[2B, 3B - 1]$ với $B = 2^{8(k-2)}$. Kẻ tấn công chọn các thừa số $s$, gửi $c' = c \cdot s^e \bmod n$ tới oracle; mỗi lần oracle báo "hợp lệ", kẻ tấn công biết $m \cdot s \bmod n \in [2B, 3B - 1]$, qua đó cắt đôi dần khoảng ứng viên cho $m$ cho tới khi chỉ còn đúng $1$ giá trị!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Coppersmith, 1996).** Cho $n$ là số nguyên và $f(x) \in (\mathbb{Z}/n\mathbb{Z})[x]$ là đa thức monic bậc $d$. Nếu tồn tại nghiệm $x_0$ sao cho $f(x_0) \equiv 0 \pmod n$ và

$$
\lvert x_0 \rvert < n^{1/d - \varepsilon},
$$

thì có thể tìm ra $x_0$ trong thời gian đa thức theo $\log n$ và $d$ (bằng rút gọn lưới LLL).

</div>

**Hệ quả nổi tiếng của Coppersmith:**

- **Thông điệp rập khuôn (Stereotyped messages):** Với $e = 3$, nếu biết phần đầu $M_0$ của bản rõ ($m = M_0 + x_0$) và phần bí mật $x_0$ nhỏ hơn $n^{1/3}$ (khoảng $682$ bit trên RSA-$2048$), ta giải $(M_0 + x)^3 - c \equiv 0 \pmod n$ tìm ngay $x_0$.
- **Lộ nửa bit cao của $p$:** Nếu biết $n/2$ bit cao của thừa số nguyên tố $p$ (ví dụ qua tấn công kênh kề hoặc sinh số ngẫu nhiên lỗi — như lỗ hổng ROCA 2017 trên chip Infineon), đặt $p = \tilde{p} + x_0$ với $\lvert x_0 \rvert < n^{1/4}$, Coppersmith tìm ra $x_0$ và phân tích ngay $n$.

<div class="textbook-statement" markdown="1">

**Thuật toán Bleichenbacher (Tóm tắt cơ chế thu hẹp khoảng).** Cho $c = m^e \bmod n$ với $B = 2^{8(k-2)}$:

1. Nhân $c$ với $s_1^e \bmod n$ (tìm $s_1 \ge \lceil n / (3B) \rceil$ nhỏ nhất khiến oracle báo hợp lệ).
2. Với mỗi khoảng $[a, b]$ hiện tại của $m$, và mỗi $s_i$ hợp lệ, $m \cdot s_i - r n \in [2B, 3B-1]$ ép $m$ vào hợp các khoảng hẹp hơn:

$$
\max\!\left(a,\; \left\lceil \frac{2B + rn}{s_i} \right\rceil\right) \le m \le \min\!\left(b,\; \left\lfloor \frac{3B - 1 + rn}{s_i} \right\rfloor\right).
$$

3. Lặp lại phép tìm kiếm nhị phân theo $s_i$ (khoảng $2^{19}$–$2^{20}$ truy vấn với RSA-$1024$) cho đến khi $a = b$, trả về $m = a$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Ước lượng ngưỡng Coppersmith).** Trên khoá RSA-$2048$ ($\log_2 n = 2048$):

- Với $e = 3$: mọi phần chưa biết $x_0$ có độ dài nhỏ hơn $\frac{2048}{3} \approx 682$ bit ($85$ byte) trong một thông điệp rập khuôn đều có thể bị khôi phục bằng Coppersmith.
- Với $e = 65537$: ngưỡng là $2048 / 65537 < 1$ bit — đó là thêm một lý do $e = 65537$ an toàn hơn hẳn $e = 3$ trước lỗi triển khai padding.

</div>

## Ứng dụng

Tấn công Bleichenbacher từng gây chấn động với hàng loạt biến thể thực tế: **DROWN (2016)** (khai thác SSLv2 còn bật để giải mã phiên TLS 1.2 dùng chung chứng chỉ RSA) và **ROBOT (2017)** (tái phát hiện oracle PKCS#1 v1.5 trên thiết bị cân bằng tải của F5, Citrix, Cisco...). Vì rất khó ngăn mọi rò rỉ thời gian/lỗi của PKCS#1 v1.5 trong C/C++, **TLS 1.3 (2018)** đã **loại bỏ hoàn toàn** trao đổi khoá RSA và chỉ giữ lại chữ ký số RSA-PSS.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với khoá RSA-$2048$ ($k = 256$ byte), tính giá trị $B = 2^{8(k-2)}$ theo luỹ thừa của $2$ và cho biết xác suất một số nguyên ngẫu nhiên trong $[0, n-1]$ tình cờ bắt đầu bằng hai byte `0x00 0x02` xấp xỉ bao nhiêu.

<details markdown="1">
<summary>Đáp án</summary>

$B = 2^{8 \cdot 254} = 2^{2032}$. Khoảng $[2B, 3B-1]$ có độ rộng $B = 2^{2032}$, trong khi $n \in [2^{2047}, 2^{2048})$, nên xác suất rơi vào khoảng hợp lệ xấp xỉ $B/n \approx 2^{-16} \approx \frac{1}{65536}$ (nếu $n \approx 2^{2048}$, chính xác từ $2^{-16}$ đến $2^{-15}$).

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong phương pháp Coppersmith, điều kiện $\lvert g(x_0) \rvert < n^m$ lại biến phương trình đồng dư thành phương trình đẳng thức trên $\mathbb{Z}$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu một số nguyên $z = g(x_0)$ thoả đồng thời $z \equiv 0 \pmod{n^m}$ (tức $z$ là bội của $n^m$) và $\lvert z \rvert < n^m$, thì bội duy nhất của $n^m$ nằm trong khoảng $(-n^m, n^m)$ chính là $z = 0$.

</details>

### Bậc 3: Phân tích và Chứng minh

Từ $2B \le m s_i - r n \le 3B - 1$, suy ra khoảng chặn cho $m$ theo $r$ và $s_i$ trong Bước 2 của thuật toán Bleichenbacher.

<details markdown="1">
<summary>Đáp án</summary>

Cộng $rn$ vào cả ba vế: $2B + rn \le m s_i \le 3B - 1 + rn$. Chia cho $s_i > 0$ và lấy phần nguyên phù hợp vì $m \in \mathbb{Z}$: $\left\lceil \frac{2B + rn}{s_i} \right\rceil \le m \le \left\lfloor \frac{3B - 1 + rn}{s_i} \right\rfloor$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh tấn công **Bleichenbacher (1998)** trên PKCS#1 v1.5 với tấn công **Manger (2001)** trên RSA-OAEP: điểm giống và khác nhau về loại thông tin rò rỉ từ oracle là gì?

<details markdown="1">
<summary>Đáp án</summary>

Cả hai đều dùng oracle rò rỉ khoảng giá trị của $m \cdot s \bmod n$ để thu hẹp khoảng nhị phân. Khác biệt: Bleichenbacher kiểm tra định dạng hai byte đầu `0x00 0x02` (rất dễ rò qua thông báo lỗi giải mã hoặc độ dài padding), còn Manger khai thác riêng kiểm tra byte đầu tiên `Y == 0x00` của OAEP (tức $m < B_1 = 2^{8(k-1)}$) nếu máy giải mã trả về lỗi khác nhau giữa bước kiểm tra `Y != 0x00` và bước kiểm tra `lHash' != lHash`.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu lỗ hổng **ROCA (Return of Coppersmith's Attack, 2017)**: thư viện sinh khoá trên thẻ thông minh Infineon đã sinh số nguyên tố $p$ theo cấu trúc đặc biệt nào khiến thuật toán Coppersmith có thể phân tích khoá RSA-$2048$ chỉ từ khoá công khai?

**Luyện tập thêm.** Viết một đoạn Python nhỏ mô phỏng ý tưởng thu hẹp khoảng khi biết oracle $m \cdot s \bmod n < B_1$ (mô hình Manger đơn giản hoá) với $n = 3233$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phương pháp Coppersmith dùng LLL tìm nghiệm $\lvert x_0 \rvert < n^{1/d}$ của $f(x) \equiv 0 \pmod n$, phá vỡ thông điệp rập khuôn ($e=3$) và khoá bị lộ $1/4$–$1/2$ bit của $p$.
- Tấn công Bleichenbacher dùng phản hồi hợp lệ PKCS#1 v1.5 (`0x00 0x02`) để thu hẹp khoảng giá trị $m$ và giải mã bất kỳ bản mã nào mà không cần $d$.
- TLS 1.3 đã loại bỏ hoàn toàn trao đổi khoá RSA để chấm dứt nhóm lỗ hổng này.

</div>

## Tài liệu tham khảo

- D. Coppersmith, *Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities*, J. Cryptology, 1997.
- D. Bleichenbacher, *Chosen Ciphertext Attacks Against Protocols Based on the RSA Encryption Standard PKCS #1*, CRYPTO 1998.
- H. Böck, J. Somorovsky, C. Young, *Return Of Bleichenbacher's Oracle Threat (ROBOT)*, USENIX Security 2018.

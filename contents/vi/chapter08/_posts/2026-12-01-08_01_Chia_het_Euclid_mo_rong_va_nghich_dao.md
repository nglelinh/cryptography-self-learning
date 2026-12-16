---
layout: post
title: "Chia hết, Thuật toán Euclid mở rộng và Nghịch đảo mô-đun"
chapter: '08'
order: 1
lang: vi
categories:
- chapter08
excerpt: "Phép chia có dư, ước chung lớn nhất, đồng nhất thức Bézout, thuật toán Euclid mở rộng và điều kiện tồn tại nghịch đảo nhân trong Z/mZ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu tính chất chia hết, ước chung lớn nhất $\gcd(a, b)$ và đồng nhất thức Bézout;
- chạy **thuật toán Euclid mở rộng (Extended Euclidean Algorithm)** bằng tay và bằng mã nguồn trong thời gian $O(\log b)$;
- xác định điều kiện tồn tại và tính chính xác **nghịch đảo mô-đun** $a^{-1} \bmod m$ để sinh khoá bí mật RSA $d \equiv e^{-1} \pmod{\varphi(n)}$.

</div>

## Bài toán mở đầu

Trong mật mã khoá công khai RSA, khoá công khai $e$ được chọn công khai (ví dụ $e = 65537$), còn khoá bí mật $d$ phải thoả mãn $e \cdot d \equiv 1 \pmod{\varphi(n)}$, với $\varphi(n)$ dài tới $2048$ bit! Không thể "thử từng số" vì không gian $2^{2048}$ lớn hơn số nguyên tử trong vũ trụ. Ta cần một thuật toán tìm $d$ chỉ trong vài trăm bước chia số nguyên.

**Câu hỏi:** Làm thế nào thuật toán có tuổi đời hơn $2300$ năm của Euclid không những tìm ra $\gcd(a, m)$ trong vài mili-giây mà còn giải trực tiếp phương trình Bézout $a x + m y = 1$ để cho ra nghịch đảo mô-đun $a^{-1} \bmod m$?

## Trực giác và Khám phá

Mấu chốt nằm ở bất biến đơn giản: nếu $a = q b + r$, thì mọi ước chung của $(a, b)$ cũng là ước chung của $(b, r)$, nên $\gcd(a, b) = \gcd(b, r)$. Vì số dư $r$ giảm ít nhất một nửa sau mỗi hai bước chia, quá trình kết thúc sau tối đa $O(\log b)$ bước. Khi theo dõi đồng thời cách biểu diễn từng số dư dưới dạng tổ hợp tuyến tính của $a$ và $b$, ở bước cuối cùng ta nhận ngay cặp hệ số $(x, y)$ thoả $a x + b y = \gcd(a, b)$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đồng dư và Nghịch đảo mô-đun).** Với $m \ge 1$, ta viết $a \equiv b \pmod m$ nếu $m \mid (a - b)$. Số nguyên $x$ là **nghịch đảo nhân của $a$ modulo $m$** (ký hiệu $a^{-1} \bmod m$) nếu $a x \equiv 1 \pmod m$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Bézout và Tiêu chuẩn Nghịch đảo).** Với mọi $a, b \in \mathbb{Z}$ không đồng thời bằng $0$, tồn tại $x, y \in \mathbb{Z}$ sao cho:
$$a x + b y = \gcd(a, b).$$
Hệ quả trực tiếp: $a$ có nghịch đảo modulo $m$ **khi và chỉ khi** $\gcd(a, m) = 1$, và nghịch đảo đó là duy nhất trong $\{0, 1, \dots, m - 1\}$.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Xét tập các tổ hợp dương $S = \{a x + b y > 0 : x, y \in \mathbb{Z}\}$. Theo nguyên lý sắp thứ tự tốt, $S$ có phần tử nhỏ nhất $d = a x_0 + b y_0$. Chia $a$ cho $d$: $a = q d + r$ với $0 \le r < d$. Nếu $r > 0$ thì $r = a(1 - q x_0) + b(-q y_0) \in S$ nhỏ hơn $d$ (vô lý), nên $d \mid a$ và tương tự $d \mid b$. Ngược lại, mọi ước chung của $a, b$ đều chia hết $a x_0 + b y_0 = d$, do đó $d = \gcd(a, b)$. Khi $\gcd(a, m) = 1$, phương trình $a x + m y = 1$ kéo theo $a x \equiv 1 \pmod m$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm khoá bí mật RSA bằng Euclid mở rộng).** Cho $e = 17$ và $\varphi(n) = 3120$. Ta giải $17x + 3120y = 1$:
- $3120 = 183 \times 17 + 9$
- $17 = 1 \times 9 + 8$
- $9 = 1 \times 8 + 1$
- $8 = 8 \times 1 + 0$

Truy ngược từ dưới lên:
$$1 = 9 - 8 = 9 - (17 - 9) = 2 \times 9 - 17 = 2(3120 - 183 \times 17) - 17 = 2 \times 3120 - 367 \times 17.$$
Vậy $x = -367 \equiv 3120 - 367 = \mathbf{2753} \pmod{3120}$. Kiểm tra: $17 \times 2753 = 46801 = 15 \times 3120 + 1 \equiv 1 \pmod{3120}$.
</div>

Trong `labs/chapter08/lab08_euclid_crt.py`, hàm `egcd(a, b)` và `modinv(a, m)` thực hiện phép tính trên trong $O(\log m)$ phép toán.

## Ứng dụng

- **Sinh khoá RSA:** Tính $d = e^{-1} \bmod \varphi(n)$ và hệ số tăng tốc CRT $q_{\text{inv}} = q^{-1} \bmod p$.
- **Số học Đường cong Elliptic (ECC):** Mọi phép cộng điểm trên đường cong Weierstrass $y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$ đều cần tính độ dốc $\lambda = \Delta y \cdot (\Delta x)^{-1} \bmod p$ bằng Euclid mở rộng (hoặc định lý Fermat nhỏ).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Dùng thuật toán Euclid mở rộng để tính $\gcd(240, 46)$ và tìm nghịch đảo $19^{-1} \bmod 997$.

<details markdown="1">
<summary>Đáp án</summary>

$\gcd(240, 46) = 2$ (với $240(-9) + 46(47) = 2$). Với $19^{-1} \bmod 997$: $997 = 52 \times 19 + 9$, $19 = 2 \times 9 + 1 \implies 1 = 19 - 2(997 - 52 \times 19) = 105 \times 19 - 2 \times 997$, vậy $19^{-1} \equiv 105 \pmod{997}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Giải thích vì sao $6$ không có nghịch đảo nhân modulo $15$, và phương trình $6x \equiv 3 \pmod{15}$ có bao nhiêu nghiệm trong $\{0, 1, \dots, 14\}$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\gcd(6, 15) = 3 \ne 1$, nên $6x + 15y$ luôn chia hết cho $3$, không thể bằng $1$. Tuy nhiên $3 \mid 3$, nên phương trình $6x \equiv 3 \pmod{15}$ chia cả hai vế và mô-đun cho $3$ thành $2x \equiv 1 \pmod 5 \implies x \equiv 3 \pmod 5$, cho đúng $\gcd(6, 15) = 3$ nghiệm modulo $15$ là $\{3, 8, 13\}$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng trong định nghĩa $d = \gcd(a, m) = 1$, nghịch đảo $x \in \{0, \dots, m-1\}$ của $a$ modulo $m$ là **duy nhất**.

<details markdown="1">
<summary>Đáp án</summary>

Giả sử $a x_1 \equiv 1 \pmod m$ và $a x_2 \equiv 1 \pmod m$. Suy ra $a(x_1 - x_2) \equiv 0 \pmod m$, tức $m \mid a(x_1 - x_2)$. Vì $\gcd(a, m) = 1$, theo bổ đề Euclid ta có $m \mid (x_1 - x_2)$, suy ra $x_1 \equiv x_2 \pmod m$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Để tính $a^{-1} \bmod p$ với $p$ nguyên tố, có hai cách: dùng **Euclid mở rộng** hoặc dùng **Fermat nhỏ** $a^{p-2} \bmod p$. So sánh ưu nhược điểm của hai phương pháp về tốc độ và tính chống tấn công kênh kề (constant-time).

<details markdown="1">
<summary>Đáp án</summary>

Euclid mở rộng chạy nhanh hơn với số lớn (không cần $O(\log p)$ phép nhân mô-đun nặng), nhưng bản chuẩn có nhánh rẽ phụ thuộc dữ liệu dễ lộ qua thời gian. $a^{p-2} \bmod p$ (dùng thang Montgomery) rất dễ viết **hằng thời gian (constant-time)** nên thường được dùng trong thư viện ECC/RSA bảo mật khi $p$ công khai, dù chậm hơn một chút (hoặc dùng Euclid nhị phân hằng thời gian như thuật toán Bernstein–Yang).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **Định lý Lamé** về trường hợp xấu nhất của thuật toán Euclid: cặp số liên tiếp nào buộc thuật toán chạy nhiều bước chia nhất và mối liên hệ với dãy số Fibonacci $F_k$.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `egcd` và `modinv` trong `labs/chapter08/lab08_euclid_crt.py` để kiểm tra nghịch đảo của $e = 65537$ modulo $\varphi(n) = (10^{9}+7-1)(10^{9}+9-1)$.

<details markdown="1">
<summary>Đáp án</summary>

`modinv(65537, 1000000006 * 1000000008)` trả về kết quả duy nhất `206126120263480961` trong tích tắc.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $\gcd(a, b)$ có thể viết thành tổ hợp tuyến tính $a x + b y = \gcd(a, b)$ (Bézout) và tìm trong $O(\log b)$ bước bằng Euclid mở rộng.
- $a^{-1} \bmod m$ tồn tại và duy nhất khi và chỉ khi $\gcd(a, m) = 1$.
- Đây là viên gạch nền tảng để tính khoá bí mật RSA và phép chia trên trường hữu hạn.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chương 4.

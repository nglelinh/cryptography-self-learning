---
layout: post
title: "Chia sẻ bí mật Shamir và mật mã ngưỡng"
chapter: '14'
order: 4
lang: vi
categories:
- chapter14
excerpt: "Lược đồ ngưỡng (t, n) của Shamir dựa trên nội suy đa thức Lagrange trên trường hữu hạn GF(p), tính an toàn lý thuyết thông tin và mật mã ngưỡng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- xây dựng lược đồ chia sẻ bí mật ngưỡng **$(t, n)$ của Shamir** trên $\mathbb{F}_p$;
- khôi phục bí mật từ $t$ phần chia bất kỳ bằng **nội suy Lagrange** tại $x = 0$;
- chứng minh tính **bảo mật tuyệt đối (perfect secrecy)** khi kẻ tấn công chỉ nắm $t - 1$ phần chia.

</div>

## Bài toán mở đầu

Một công ty quản lý khoá gốc ký chứng thư SSL trị giá hàng tỷ đồng. Nếu chỉ lưu trên một máy chủ, kẻ tấn công chiếm được máy là mất khoá; nhưng nếu chép giống hệt nhau ra $5$ máy chủ, nguy cơ lộ khoá lại tăng gấp $5$ lần. Làm sao chia khoá thành $n = 5$ mảnh sao cho **bất kỳ $t = 3$ mảnh nào cũng khôi phục được khoá**, còn $2$ mảnh trở xuống thì hoàn toàn vô nghĩa?

## Trực giác và Khám phá

Trên mặt phẳng, $2$ điểm xác định duy nhất một đường thẳng (đa thức bậc $1$); $3$ điểm xác định duy nhất một parabol (đa thức bậc $2$). Nếu chỉ biết $2$ điểm thì có **vô số** parabol đi qua chúng — tung độ giao điểm với trục tung $x = 0$ có thể là **bất kỳ giá trị nào** với xác suất bằng nhau. Adi Shamir (1979) đưa trực giác hình học đó sang trường hữu hạn $\mathbb{F}_p$ để triệt tiêu mọi sai số làm tròn và đạt bảo mật lý thuyết thông tin.

## Định nghĩa và Kết quả chính

Với số nguyên tố $p > n$ và bí mật $s \in \mathbb{F}_p$, lược đồ **Shamir $(t, n)$** gồm hai thuật toán:

- **Chia sẻ (Share):** chọn ngẫu nhiên độc lập $a_1, \dots, a_{t-1} \xleftarrow{\$} \mathbb{F}_p$, lập đa thức bậc tối đa $t - 1$:

$$f(x) = s + a_1 x + a_2 x^2 + \dots + a_{t-1} x^{t-1} \pmod p.$$

Gửi phần chia $(i, y_i) = (i, f(i))$ cho người thứ $i$ ($i = 1, \dots, n$).

- **Khôi phục (Reconstruct):** với bất kỳ tập $S$ gồm $|S| = t$ phần chia phân biệt $(x_i, y_i)$, khôi phục bí mật $s = f(0)$ bằng công thức nội suy Lagrange:

$$s = \sum_{i \in S} y_i \cdot L_i(0) \pmod p, \qquad L_i(0) = \prod_{\substack{j \in S \\ j \ne i}} \frac{-x_j}{x_i - x_j} \pmod p.$$

**Định lý (An toàn hoàn hảo):** với mọi tập gồm $t - 1$ phần chia $\{(x_1, y_1), \dots, (x_{t-1}, y_{t-1})\}$ và mọi ứng cử viên bí mật $s' \in \mathbb{F}_p$, tồn tại **đúng một** đa thức $f'$ bậc tối đa $t - 1$ đi qua cả $t$ điểm $\{(0, s'), (x_1, y_1), \dots, (x_{t-1}, y_{t-1})\}$. Vì mọi bộ hệ số $(a_1, \dots, a_{t-1})$ được chọn đều, phân phối hậu nghiệm của $s$ không hề thay đổi sau khi quan sát $t - 1$ phần chia.

## Ví dụ minh hoạ và Tính toán

Trên $\mathbb{F}_{97}$, xét lược đồ $(t=3, n=5)$ với bí mật $s = 42$ và hệ số ngẫu nhiên $a_1 = 19, a_2 = 73$:

$$f(x) = 42 + 19x + 73x^2 \pmod{97}.$$

Các phần chia lần lượt là $(1, 37), (2, 82), (3, 79), (4, 28), (5, 27)$. Giả sử $3$ người $1, 3, 4$ hợp tác:

- $L_1(0) = \frac{(-3)(-4)}{(1-3)(1-4)} = \frac{12}{6} = 2$.
- $L_3(0) = \frac{(-1)(-4)}{(3-1)(3-4)} = \frac{4}{-2} = -2 \equiv 95 \pmod{97}$.
- $L_4(0) = \frac{(-1)(-3)}{(4-1)(4-3)} = \frac{3}{3} = 1$.

Tổng: $s = (37 \cdot 2 + 79 \cdot 95 + 28 \cdot 1) \bmod 97 = (74 + 7505 + 28) \bmod 97 = 7607 \bmod 97 = 42$.

## Ứng dụng

Ngoài sao lưu khoá lạnh (ví dụ SLIP-39 cho ví phần cứng), chia sẻ bí mật Shamir là nền tảng của **chữ ký ngưỡng (TSS)** như FROST (Schnorr) và GG20 (ECDSA): các bên **không bao giờ** ráp khoá bí mật lại trên một máy, mà chỉ tính chữ ký thành phần từ $s_i$ rồi cộng qua hệ số Lagrange $L_i(0)$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với $p = 97$ và $3$ phần chia $(1, 37), (2, 82), (5, 27)$, tính $L_1(0), L_2(0), L_5(0)$ và kiểm chứng $f(0) = 42$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
$L_1(0) = \frac{10}{(-1)(-4)} = \frac{10}{4} = 5 \cdot 2^{-1} \equiv 5 \cdot 49 = 245 \equiv 51 \pmod{97}$. Tương tự $L_2(0) = \frac{5}{(1)(-3)} \equiv 63$, $L_5(0) = \frac{2}{(4)(3)} = 6^{-1} \equiv 81$. Tổng $37\cdot 51 + 82\cdot 63 + 27\cdot 81 = 9240 \equiv 42 \pmod{97}$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Chứng minh tính **cộng đồng cấu** của chia sẻ Shamir: nếu $\{s_i\}$ là phần chia của $s$ và $\{t_i\}$ là phần chia của $t$ (cùng ngưỡng), thì $\{s_i + t_i\}$ là phần chia hợp lệ của $s + t$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Đặt $h(x) = f(x) + g(x) \pmod p$. Vì $\deg h \le t - 1$, $h(0) = f(0) + g(0) = s + t$, và $h(i) = f(i) + g(i) = s_i + t_i$, nên $\{s_i + t_i\}$ chính là bộ phần chia hợp lệ của $s + t$.
</details>

### Bậc 3: Phân tích

Nếu một người giữ phần chia **gian lận** (gửi giá trị $y_i'$ sai lúc khôi phục), Shamir gốc không phát hiện được. **Chia sẻ bí mật kiểm chứng được (VSS)** của Feldman khắc phục điều đó như thế nào?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Người chia công bố cam kết $C_k = g^{a_k} \bmod p$ cho từng hệ số $a_k$ ($0 \le k \le t-1$). Người nhận $i$ tự kiểm tra $g^{y_i} \stackrel{?}{=} \prod_{k=0}^{t-1} C_k^{i^k} \pmod p$ để phát hiện ngay phần chia bị sửa hoặc người chia gian lận.
</details>

### Bậc 4: Lập trình / Thực hành

Chạy mô phỏng Tab 1 trong `interactives/chapter14/advanced_crypto_lab.html` và kiểm thử `split_secret` / `reconstruct_secret` trong `labs/chapter14/lab14_shamir_pedersen.py` với cả $3$ phần chia và $2$ phần chia.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi chọn đủ $t = 3$ phần chia bất kỳ, kết quả nội suy luôn là $42$. Khi chỉ chọn $2$ phần chia, đường thẳng nội suy qua $2$ điểm đó cắt trục tung tại giá trị khác $42$.
</details>

### Bậc 5: Khám phá mở rộng

Phân tích cơ chế **chia sẻ lại chủ động (proactive secret sharing)**: làm thế nào làm mới toàn bộ phần chia định kỳ (bằng cách cộng thêm đa thức ngẫu nhiên có $h(0) = 0$) để chống kẻ tấn công chiếm dần từng máy theo thời gian?

**Luyện tập thêm.**

1. Vì sao trong lược đồ Shamir, bắt buộc $p > n$ và các toạ độ $x_i$ phải khác $0$ và đôi một phân biệt?
2. Nêu điểm khác nhau giữa **chữ ký đa (multisig)** và **chữ ký ngưỡng (threshold signature)** xét về kích thước chữ ký và quyền riêng tư.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Shamir $(t, n)$** giấu bí mật tại hệ số tự do $f(0) = s$ của đa thức ngẫu nhiên bậc $t - 1$ trên $\mathbb{F}_p$.
- Mọi tập $t$ phần chia đều khôi phục được $s$ qua nội suy Lagrange; mọi tập $\le t - 1$ phần chia hoàn toàn không lộ chút thông tin nào.
- Tính cộng tuyến tính của Shamir là chìa khoá cho mật mã ngưỡng (TSS) và tính toán đa bên an toàn.

</div>

## Tài liệu tham khảo

- Shamir, A. (1979). *How to Share a Secret*. Communications of the ACM, 22(11).
- Feldman, P. (1987). *A Practical Scheme for Non-interactive Verifiable Secret Sharing*. FOCS.
- Komlo, C., & Goldberg, I. (2020). *FROST: Flexible Round-Optimized Schnorr Threshold Signatures*. SAC.

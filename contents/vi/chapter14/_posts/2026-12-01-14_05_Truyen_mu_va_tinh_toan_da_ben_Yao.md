---
layout: post
title: "Truyền mù (OT) và tính toán đa bên Yao"
chapter: '14'
order: 5
lang: vi
categories:
- chapter14
excerpt: "Nguyên thuỷ truyền mù 1-trong-2 (Oblivious Transfer), mạch bị xáo trộn (Garbled Circuits) của Yao và bài toán hai triệu phú."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa nguyên thuỷ **truyền mù 1-trong-2 ($1$-out-of-$2$ OT)** và triển khai bản giản lược kiểu Diffie–Hellman;
- mô tả cách **xáo trộn (garble)** một cổng logic bằng khoá đối xứng trong giao thức **Yao**;
- giải thích hai bảo đảm quyền riêng tư cho cả người tạo mạch và người đánh giá mạch.

</div>

## Bài toán mở đầu

Hai triệu phú Alice và Bob muốn biết ai giàu hơn mà **không ai phải tiết lộ tài sản của mình**. Tổng quát hơn, Alice giữ dữ liệu $x$, Bob giữ dữ liệu $y$, cả hai muốn tính hàm $f(x, y)$ sao cho ngoài kết quả $f(x, y)$ không ai học thêm bất kỳ thông tin gì về đầu vào của đối phương.

## Trực giác và Khám phá

Để giải quyết, Andrew Yao (1982, 1986) đưa ra hai ý tưởng xuất sắc:

1. Biểu diễn hàm $f$ thành một mạch logic gồm các cổng `AND`, `XOR`. Thay vì gửi mạch trần trụi, Alice **mã hoá từng dây dẫn**: với mỗi dây $w$, cô tạo hai khoá ngẫu nhiên $(K_w^0, K_w^1)$ đại diện cho bit $0$ và bit $1$, rồi mã hoá bảng chân trị của cổng thành $4$ bản mã xáo trộn.
2. Để Bob nhận được khoá tương ứng với bit đầu vào bí mật $y_j$ của anh ta mà Alice không biết $y_j$ là $0$ hay $1$, và Bob không biết khoá còn lại, hai người dùng giao thức **truyền mù 1-trong-2 (OT)**.

## Định nghĩa và Kết quả chính

**Truyền mù 1-trong-2 (1-out-of-2 OT):** người gửi $S$ có $(m_0, m_1)$, người nhận $R$ có bit chọn $b \in \{0, 1\}$. Sau giao thức:

- $R$ thu được **duy nhất** $m_b$ và không biết $m_{1-b}$;
- $S$ hoàn toàn không biết $b$.

Một cài đặt kiểu **Chou–Orlandi** trên nhóm $\langle g \rangle$ cấp lớn:

1. $S$ chọn bí mật $a$, gửi $A = g^a \bmod p$.
2. $R$ chọn bí mật $b$, gửi $B = g^b$ nếu bit chọn $c = 0$, hoặc $B = A \cdot g^b$ nếu $c = 1$.
3. $S$ tính hai khoá $k_0 = B^a$ và $k_1 = (B \cdot A^{-1})^a$, rồi gửi $(e_0, e_1) = (\mathrm{Enc}_{k_0}(m_0), \mathrm{Enc}_{k_1}(m_1))$.
4. $R$ tự tính $k_R = A^b$ (bằng $k_0$ nếu $c = 0$, bằng $k_1$ nếu $c = 1$) để giải mã đúng $m_c$.

**Mạch bị xáo trộn (Garbled Circuit) cho một cổng $g(u, v) = w$:** với mỗi cặp giá trị $(i, j) \in \{0, 1\}^2$, Alice tính:

$$c_{i, j} = \mathrm{Enc}_{K_u^i, K_v^j}\!\left(K_w^{g(i, j)}\right),$$

rồi xáo trộn ngẫu nhiên $4$ bản mã gửi cho Bob. Khi Bob có đúng một khoá $K_u^{u^*}$ và một khoá $K_v^{v^*}$, anh ta chỉ giải mã thành công **duy nhất một hàng** để lấy ra khoá đầu ra $K_w^{g(u^*, v^*)}$, không biết giá trị thực của bit là $0$ hay $1$ cho tới khi ánh xạ ở dây đầu ra cuối cùng.

## Ví dụ minh hoạ và Tính toán

Xét OT trong $\mathbb{F}_{467}^*$ với $g = 4$, Alice giữ $(m_0, m_1) = (111, 333)$ và $a = 17$; Bob giữ $b = 29$ và chọn $c = 1$:

- Alice gửi $A = 4^{17} \bmod 467$.
- Vì $c = 1$, Bob gửi $B = A \cdot 4^{29} \bmod 467$.
- Alice tính $k_0 = B^{17} = A^{17} \cdot 4^{17\cdot 29}$ và $k_1 = (B A^{-1})^{17} = 4^{17\cdot 29}$.
- Bob tính $k_R = A^{29} = 4^{17\cdot 29} = k_1$, nên mở đúng $m_1 = 333$ trong khi $k_0$ là một điểm ngẫu nhiên đối với Bob.

## Ứng dụng

Truyền mù và mạch xáo trộn được dùng trong **đấu giá kín**, **so khớp tập giao riêng tư (PSI)** (ví dụ kiểm tra mật khẩu rò rỉ), **phân tích y tế liên bệnh viện**, và các giao thức ví MPC hai bên (2PC ECDSA). Các tối ưu hiện đại như **Free-XOR** (tính cổng `XOR` không tốn dữ liệu truyền) và **Half-Gates** giúp giảm mạnh băng thông cho mỗi cổng `AND`.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong bảng xáo trộn của một cổng `AND` có $4$ hàng, cần bao nhiêu khoá ngẫu nhiên cho hai dây vào và một dây ra?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Mỗi dây dẫn cần $2$ khoá (cho bit $0$ và bit $1$). Có $3$ dây dẫn (2 dây vào, 1 dây ra) nên tổng cộng cần $6$ khoá ngẫu nhiên.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Chứng minh rằng trong giao thức OT kiểu Chou–Orlandi ở trên, nếu người nhận chọn $c = 0$ thì $k_R = k_0$, và nếu chọn $c = 1$ thì $k_R = k_1$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi $c = 0$, $B = g^b$ nên $k_0 = B^a = g^{ab} = A^b = k_R$. Khi $c = 1$, $B = A g^b$ nên $B A^{-1} = g^b$, suy ra $k_1 = (B A^{-1})^a = g^{ab} = A^b = k_R$.
</details>

### Bậc 3: Phân tích

Vì sao giao thức Yao nguyên bản chỉ an toàn trước **đối thủ bán trung thực (semi-honest)**? Kẻ tạo mạch (Alice) có thể gian lận gì nếu cô ta được phép hành xử ác ý (malicious)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Alice có thể gửi một mạch sai (ví dụ trả thẳng giá trị đầu vào của Bob ra ngoài) thay vì mạch thực của hàm $f$. Để chống lại kẻ ác ý, cần thêm kỹ thuật **cut-and-choose** hoặc mạch xác thực (authenticated garbling).
</details>

### Bậc 4: Lập trình / Thực hành

Chạy hàm `simple_dh_ot_demo` trong `labs/chapter14/lab14_paillier_ot.py` với `choice_bit = 0` và `choice_bit = 1` để kiểm chứng đầu ra.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi `choice_bit = 0`, hàm trả về `111`; khi `choice_bit = 1`, hàm trả về `333`.
</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu kỹ thuật **mở rộng OT (OT Extension)** của IKNP: làm thế nào chỉ dùng $128$ lần OT khoá công khai ban đầu để thực hiện hàng triệu lần OT chỉ bằng phép băm đối xứng siêu nhanh?

**Luyện tập thêm.**

1. Vì sao trong mạch xáo trộn, nếu không xáo trộn thứ tự $4$ hàng bản mã thì Bob sẽ suy ra ngay giá trị bit đầu vào của Alice?
2. Kể tên một hàm thực tế trong doanh nghiệp phù hợp với bài toán hai triệu phú (so sánh $x < y$).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **1-out-of-2 OT** cho phép người nhận lấy đúng $m_b$ mà không lộ $b$ và không biết $m_{1-b}$.
- **Mạch xáo trộn Yao** biến mỗi dây dẫn thành cặp khoá bí mật và mã hoá từng cổng thành bảng $4$ bản mã xáo trộn.
- Kết hợp OT + Garbled Circuits cho phép tính bất kỳ hàm $f(x, y)$ nào mà hai bên không cần tiết lộ dữ liệu gốc.

</div>

## Tài liệu tham khảo

- Yao, A. C. (1986). *How to Generate and Exchange Secrets*. FOCS.
- Chou, T., & Orlandi, C. (2015). *The Simplest Protocol for Oblivious Transfer*. LATINCRYPT.
- Evans, D., Kolesnikov, V., & Rosulek, M. (2018). *A Pragmatic Introduction to Secure Multi-Party Computation*.

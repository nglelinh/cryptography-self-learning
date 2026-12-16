---
layout: post
title: "Bài toán ECDLP, ECDH và Sức mạnh Khoá 256-bit"
chapter: '11'
order: 3
lang: vi
categories:
- chapter11
excerpt: "Định nghĩa bài toán logarit rời rạc trên đường cong elliptic (ECDLP), giao thức trao đổi khoá ECDH, lý do Index Calculus thất bại trên ECC và bảng so sánh kích thước khoá 256-bit vs RSA-3072."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu chính xác bài toán **ECDLP**, **ECCDH** và **ECDDH** trên nhóm con cấp nguyên tố $n$ của $E(\mathbb{F}_p)$;
- triển khai giao thức trao đổi khoá **ECDH (Elliptic Curve Diffie–Hellman)** kèm bước xác thực điểm công khai (validation);
- giải thích vì sao **Index Calculus** không áp dụng được trên đường cong elliptic tổng quát, giúp khoá $256$-bit đạt an toàn tương đương RSA-$3072$.

</div>

## Bài toán mở đầu

Ở Chương 09, để chống lại thuật toán Index Calculus trên $\mathbb{F}_p^\times$, Diffie–Hellman truyền thống (FFDHE) buộc phải nâng $p$ lên $2048$–$3072$ bit. Mỗi gói tin bắt tay TLS vì thế trở nên cồng kềnh và tốn pin trên thiết bị di động. Đường cong elliptic giải quyết triệt để nút thắt này: khoá công khai chỉ còn $32$–$64$ byte mà vẫn đạt bảo mật $128$-bit.

**Câu hỏi:** Điều gì khiến bài toán logarit rời rạc trên $E(\mathbb{F}_p)$ khó hơn hẳn trên $\mathbb{F}_p^\times$, và cần kiểm tra gì khi nhận điểm công khai ECDH từ đối phương?

## Trực giác và Khám phá

1. **Vì sao Index Calculus thất bại trên $E(\mathbb{F}_p)$?** Trên $\mathbb{F}_p^\times$, mọi số nguyên đều phân tích duy nhất ra các số nguyên tố nhỏ ("cơ sở nhân tố" — factor base), cho phép thu thập quan hệ tuyến tính. Trên $E(\mathbb{F}_p)$, không tồn tại một "tập điểm nguyên tố nhỏ" tự nhiên nào để phân tích một điểm $Q = (x, y)$ thành tổng các điểm nhỏ. Do đó, thuật toán tốt nhất giải ECDLP trên đường cong tổng quát vẫn là **Pollard's Rho** (chạy trong $O(\sqrt{n})$ bước — hàm mũ theo $\log_2 n$).
2. **Sức mạnh của khoá $256$-bit:** Khi $n \approx 2^{256}$, $\sqrt{n} \approx 2^{128}$ phép cộng điểm — ngang bằng với độ khó tìm kiếm cạn kiệt AES-$128$ và tương đương RSA-$3072$ (vốn bị GNFS kéo xuống mức $2^{128}$).
3. **Bẫy điểm không hợp lệ (Invalid Curve Attack):** Trong ECDH, khi Alice nhận $Q_B = (x_B, y_B)$ từ Bob, nếu Alice không kiểm tra $Q_B \in E(\mathbb{F}_p)$, $Q_B \neq \mathcal{O}$ và $[n]Q_B = \mathcal{O}$, kẻ tấn công có thể gửi một điểm nằm trên **đường cong yếu khác** $E': y^2 = x^3 + ax + b'$ (vì công thức cộng Weierstrass không dùng hệ số $b$!), rồi dùng Pohlig–Hellman ép Alice tiết lộ khoá bí mật $d_A \bmod q_i$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Bài toán ECDLP).** Cho đường cong $E(\mathbb{F}_p)$, điểm sinh $G$ có cấp nguyên tố $n$ và điểm $Q \in \langle G \rangle$. **Bài toán Logarit rời rạc trên đường cong elliptic (ECDLP)** yêu cầu tìm số nguyên $d \in [0, n-1]$ sao cho

$$
Q = [d]G.
$$

</div>

<div class="textbook-statement" markdown="1">

**Giao thức ECDH (Elliptic Curve Diffie–Hellman):**

1. Tham số chung: $(p, a, b, G, n, h)$.
2. Alice chọn $d_A \xleftarrow{\$} [1, n-1]$, gửi $Q_A = [d_A]G$. Bob chọn $d_B \xleftarrow{\$} [1, n-1]$, gửi $Q_B = [d_B]G$.
3. **Kiểm tra hợp lệ (bắt buộc với Weierstrass):** Kiểm tra $Q_B \neq \mathcal{O}$, $x_B, y_B \in [0, p-1]$, $y_B^2 \equiv x_B^3 + ax_B + b \pmod p$, và $[h]Q_B \neq \mathcal{O}$ (hoặc $[n]Q_B = \mathcal{O}$).
4. Khoá chung: $S = [d_A]Q_B = [d_A d_B]G = [d_B]Q_A$. Trích xuất khoá phiên đối xứng bằng $K = \mathsf{KDF}(x_S)$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (So sánh kích thước khoá tương đương theo NIST SP 800-57).**

| Mức bảo mật (bit) | Đối xứng (AES) | RSA / FFDHE (bit) | ECC (bit) | Tỷ lệ kích thước RSA / ECC |
| :--- | :--- | :--- | :--- | :--- |
| $112$ | 3DES | $2048$ | $224$ | $\approx 9.1\times$ |
| $128$ | AES-128 | $3072$ | $256$ | $12\times$ |
| $192$ | AES-192 | $7680$ | $384$ | $20\times$ |
| $256$ | AES-256 | $15360$ | $521$ | $\approx 29.5\times$ |

</div>

## Ứng dụng

Hầu hết các kết nối HTTPS (TLS 1.3), ứng dụng nhắn tin đầu cuối (Signal, WhatsApp), VPN (WireGuard) và ví tiền mã hoá đều chạy trên ECDH (như **ECDHE-P256** hoặc **X25519**). Dùng khoá tạm thời (Ephemeral ECDHE — sinh $(d_A, Q_A)$ mới cho mỗi phiên và xoá ngay sau khi dẫn xuất $K$) đảm bảo tính chất **Forward Secrecy** trọn vẹn với chi phí băng thông tối thiểu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trên đường cong $y^2 \equiv x^3 + 2x + 2 \pmod{17}$, $G = (5, 1)$, $n = 19$. Biết Alice chọn $d_A = 3$ ($Q_A = (10, 6)$) và Bob chọn $d_B = 2$ ($Q_B = (6, 3)$). Tính điểm bí mật chung $S = [6]G$.

<details markdown="1">
<summary>Đáp án</summary>

Ta tính $[6]G = [2]([3]G) = [2](10, 6)$: $\lambda = (3 \cdot 100 + 2)(12)^{-1} \equiv 302 \cdot 12^{-1} \equiv 13 \cdot 10 = 130 \equiv 11 \pmod{17}$. $x_3 = 121 - 20 = 101 \equiv 16 \pmod{17}$, $y_3 = 11(10 - 16) - 6 = -72 \equiv 13 \pmod{17}$. Vậy $S = (16, 13)$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong ECDH người ta luôn đưa toạ độ $x_S$ của điểm chung $S = (x_S, y_S)$ qua hàm dẫn xuất khoá $\mathsf{KDF}(x_S)$ thay vì dùng trực tiếp $x_S$ làm khoá AES?

<details markdown="1">
<summary>Đáp án</summary>

Vì toạ độ $x_S$ không phân phối đều như một chuỗi bit ngẫu nhiên đồng nhất trên $\{0,1\}^{256}$ (ví dụ chỉ khoảng một nửa giá trị $x \in \mathbb{F}_p$ là hoành độ hợp lệ trên $E$). $\mathsf{KDF}$ (như HKDF-SHA256) trích xuất entropy và tạo ra khoá phiên phân phối đều giả ngẫu nhiên.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao một đường cong có số điểm **bằng đúng $p$** ($\#E(\mathbb{F}_p) = p$, gọi là đường cong *anomalous*) lại hoàn toàn không an toàn, phá được ECDLP trong thời gian đa thức $O(\log p)$!

<details markdown="1">
<summary>Đáp án</summary>

Theo thuật toán **Smart / Semaev / Satoh–Araki (1997)**, khi $\#E(\mathbb{F}_p) = p$, có thể nâng đường cong lên vành $p$-adic $\mathbb{Z}/p^2\mathbb{Z}$ và ánh xạ đẳng cấu nhóm $E(\mathbb{F}_p) \xrightarrow{\sim} (\mathbb{F}_p, +)$ chỉ trong $O(\log p)$ phép toán. Trên $(\mathbb{F}_p, +)$, tìm $d$ từ $d \cdot g \equiv q \pmod p$ chỉ cần một phép chia $d = q \cdot g^{-1} \bmod p$!

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu dùng công thức cộng Weierstrass không kiểm tra điểm đầu vào $Q_B \in E(\mathbb{F}_p)$, kẻ tấn công khai thác chi tiết đại số nào của công thức $\lambda = \frac{y_2 - y_1}{x_2 - x_1}$?

<details markdown="1">
<summary>Đáp án</summary>

Công thức cộng điểm không hề sử dụng hằng số $b$ của phương trình $y^2 = x^3 + ax + b$! Do đó nếu máy chủ không kiểm tra $y_B^2 \equiv x_B^3 + ax_B + b \pmod p$, mọi phép tính $[d_A]Q_B$ sẽ tự động chạy trên đường cong giả $y^2 = x^3 + ax + b'$ đi qua $Q_B$ (với $b' = y_B^2 - x_B^3 - ax_B$), giúp kẻ tấn công chọn $b'$ có cấp chia hết cho số nguyên tố nhỏ và khôi phục $d_A$ bằng Pohlig–Hellman (Invalid Curve Attack).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu các đường cong yếu nổi tiếng bị loại khỏi mật mã học: đường cong **anomalous** ($\#E = p$) và đường cong **supersingular** ($\#E = p + 1$, bị tấn công MOV quy giản ECDLP về $\mathbb{F}_{p^2}^\times$).

**Luyện tập thêm.** Chạy `test_weierstrass_and_ecdh()` trong `labs/chapter11/test_lab11.py` và kiểm chứng với cặp khoá lớn hơn.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- ECDLP trên đường cong tổng quát không có Index Calculus, nên thuật toán tốt nhất là Pollard's Rho ($O(\sqrt{n})$), giúp khoá ECC $256$-bit ngang bằng RSA-$3072$.
- ECDH cho khoá chung $S = [d_A d_B]G$ và dẫn xuất khoá phiên qua $\mathsf{KDF}(x_S)$.
- Với đường cong Weierstrass, bắt buộc kiểm tra điểm công khai $Q \in E(\mathbb{F}_p)$ để chặn Invalid Curve Attack, và tránh đường cong anomalous / supersingular.

</div>

## Tài liệu tham khảo

- N. Smart, *The Discrete Logarithm Problem on Elliptic Curves of Trace One*, J. Cryptology, 1999.
- A. Biehl, B. Meyer, V. Müller, *Differential Fault Attacks on Elliptic Curve Cryptosystems* (Invalid Curve Attacks), CRYPTO 2000.

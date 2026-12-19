---
layout: post
title: "Chuẩn ML-DSA (FIPS 204 / Dilithium)"
chapter: '15'
order: 5
lang: vi
categories:
- chapter15
excerpt: "Chữ ký số hậu lượng tử ML-DSA (FIPS 204) dựa trên Module-LWE/SIS và kỹ thuật Fiat–Shamir with Aborts, so sánh tham số và kích thước chữ ký."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích ý tưởng **Fiat–Shamir with Aborts** (lấy mẫu từ chối) trong chữ ký lưới;
- nhận diện hai giả thiết nền **Module-LWE** và **Module-SIS** của **ML-DSA (FIPS 204)**;
- so sánh kích thước khoá và chữ ký của **ML-DSA-44, 65, 87** với ECDSA P-256 / Ed25519.

</div>

## Bài toán mở đầu

Trong chữ ký Schnorr, ta trả lời $\mathbf{z} = \mathbf{y} + c \mathbf{s}$. Nếu đem thẳng ý tưởng đó sang lưới — nơi bí mật $\mathbf{s}$ là vectơ **nhỏ** — thì chữ ký $\mathbf{z} = \mathbf{y} + c \mathbf{s}$ sẽ **bị lệch** về phía $c \mathbf{s}$! Chỉ cần thu vài trăm chữ ký, kẻ xấu lấy trung bình là lộ sạch khoá bí mật $\mathbf{s}$. Làm sao giữ chữ ký độc lập hoàn toàn với $\mathbf{s}$?

## Trực giác và Khám phá

Vadim Lyubashevsky (2009) tìm ra giải pháp thanh lịch gọi là **Fiat–Shamir with Aborts (lấy mẫu từ chối)**:

- Người ký chọn mặt nạ $\mathbf{y}$ trong một hộp lớn $[-\gamma_1, \gamma_1]$.
- Tính $\mathbf{z} = \mathbf{y} + c \mathbf{s}$.
- Nếu $\mathbf{z}$ rơi gần rìa hộp (tức $\|\mathbf{z}\|_\infty \ge \gamma_1 - \beta$), **vứt bỏ ngay và thử lại với $\mathbf{y}$ mới**!

Vì chỉ giữ lại những $\mathbf{z}$ nằm gọn trong vùng an toàn $[-\gamma_1 + \beta, \gamma_1 - \beta]$ bên trong hộp, phân phối của $\mathbf{z}$ **hoàn toàn đều** và độc lập với bí mật $\mathbf{s}$ — không rò rỉ bất kỳ thông tin nào!

## Định nghĩa và Kết quả chính

**ML-DSA (FIPS 204 / CRYSTALS-Dilithium)** làm việc trên vành $R_q = \mathbb{Z}_q[X]/(X^{256} + 1)$ với $q = 8\,380\,417 = 2^{23} - 2^{13} + 1$:

- **Sinh khoá:** $\mathbf{t} = A \mathbf{s}_1 + \mathbf{s}_2 \pmod q$ với $\mathbf{s}_1, \mathbf{s}_2$ rất nhỏ (**Module-LWE** giấu khoá bí mật).
- **Ký:** vòng lặp `while True`: sinh $\mathbf{y}$, tính $\mathbf{w} = A\mathbf{y}$, băm $c = H(\mathbf{w}_1, \mu)$, tính $\mathbf{z} = \mathbf{y} + c \mathbf{s}_1$. Nếu $\|\mathbf{z}\|_\infty$ đủ nhỏ (và kiểm tra độ lớn phần thấp để bảo đảm đúng đắn) thì trả về chữ ký $(\tilde{c}, \mathbf{z}, \mathbf{h})$.
- **Xác minh:** kiểm tra $\mathbf{z}$ nhỏ và $c$ khớp lại qua $A\mathbf{z} - c\mathbf{t}$ (**Module-SIS** đảm bảo không thể giả mạo chữ ký).

**Ba bộ tham số chuẩn FIPS 204:**

| Bộ tham số | Cấp NIST | Ma trận $(k \times \ell)$ | Khoá công khai `pk` | Chữ ký `sig` |
| :--- | :--- | :--- | :--- | :--- |
| **ML-DSA-44** | Level 2 | $4 \times 4$ | $1312$ B | $2420$ B |
| **ML-DSA-65** | Level 3 | $6 \times 5$ | $1952$ B | $3309$ B |
| **ML-DSA-87** | Level 5 | $8 \times 7$ | $2592$ B | $4627$ B |

*(Trong khi ECDSA P-256 chỉ có khoá công khai $33$–$65$ B và chữ ký $64$ B!)*

## Ví dụ minh hoạ và Tính toán

Xét $1$ chiều minh hoạ: bí mật $s \in \{-1, 0, 1\}$, thử thách $c \in \{-1, 1\}$ (nên $|cs| \le \beta = 1$), mặt nạ $y$ chọn đều trên $[-10, 10]$ ($\gamma_1 = 10$).

- Nếu ta **chỉ giữ** $z = y + cs$ thoả $|z| \le \gamma_1 - \beta = 9$:
  với mọi giá trị $z \in [-9, 9]$ và bất kể $cs$ là $-1, 0$ hay $+1$, đều có đúng $1$ giá trị $y = z - cs \in [-10, 10]$ tạo ra nó!
- Xác suất thành công mỗi lần thử là $19 / 21 \approx 90{,}5\%$ (trung bình chỉ cần lặp $\sim 1{,}1$ lần).

## Ứng dụng

**ML-DSA-65** là chuẩn chữ ký hậu lượng tử đa dụng hàng đầu của NIST cho **chứng thư X.509, TLS 1.3, ký mã nguồn (code signing), cập nhật firmware** và hạ tầng PKI doanh nghiệp. Dù chữ ký nặng gấp $\sim 50$ lần ECDSA, tốc độ ký và xác minh của ML-DSA vẫn cực nhanh (hàng nghìn chữ ký/giây trên CPU thường).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong ví dụ $1$ chiều ở trên, nếu tăng biên $\beta = 2$ (vẫn giữ $\gamma_1 = 10$), miền an toàn của $z$ là đoạn nào và xác suất chấp nhận mỗi vòng là bao nhiêu?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Miền an toàn là $[-8, 8]$ ($17$ giá trị). Số giá trị của $y \in [-10, 10]$ là $21$, nên xác suất chấp nhận mỗi vòng là $17/21 \approx 81{,}0\%$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích ngắn gọn vì sao **ML-DSA** cần **hai** giả thiết khó: **Module-LWE** (cho khâu sinh khoá) và **Module-SIS** (cho tính không thể giả mạo chữ ký).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Module-LWE đảm bảo từ khoá công khai $(A, \mathbf{t} = A\mathbf{s}_1 + \mathbf{s}_2)$ không thể khôi phục khoá bí mật $(\mathbf{s}_1, \mathbf{s}_2)$. Module-SIS đảm bảo không thể tìm vectơ ngắn mới tạo ra chữ ký giả mạo hợp lệ.
</details>

### Bậc 3: Phân tích

Vì sao một số ứng dụng như **DNSSEC** hoặc **chứng thư chuỗi dài (X.509 chain)** lại gặp áp lực băng thông khi thay ECDSA ($64$ B) bằng ML-DSA-65 ($3309$ B)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Một chuỗi $3$ chứng thư X.509 đi kèm $3$ khoá công khai và $3$ chữ ký ML-DSA-65 có thể nặng tới $3 \times (1952 + 3309) \approx 15{,}8$ KB (chưa kể chữ ký lai), làm tăng đáng kể kích thước phản hồi TLS `Certificate` và gói UDP DNSSEC.
</details>

### Bậc 4: Lập trình / Thực hành

Viết script Python mô phỏng $100\,000$ lần ký đồ chơi $1$ chiều ($s = 1, \gamma_1 = 10, \beta = 1$) so sánh biểu đồ tần suất của $z = y + cs$ **có** và **không có** bước từ chối (abort).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi không từ chối, $z = \pm 11$ lập tức tiết lộ dấu của $cs$ (và trung bình $z$ lệch theo $cs$). Khi có từ chối ($|z| \le 9$), phân phối phẳng đều tuyệt đối trên $[-9, 9]$.
</details>

### Bậc 5: Khám phá mở rộng

So sánh **ML-DSA (FIPS 204)** với **FN-DSA (Falcon, FIPS 206 tương lai)**: vì sao Falcon có chữ ký nhỏ hơn ($666$ B) nhưng khó cài đặt an toàn hơn nhiều (phải dùng số thực dấu phẩy động 64-bit)?

**Luyện tập thêm.**

1. Vì sao trong ML-DSA, $q = 8\,380\,417$ được chọn để $q - 1$ chia hết cho $512$?
2. Kể tên 1 trường hợp nên chọn **ML-DSA** thay vì **SLH-DSA**.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **ML-DSA (FIPS 204)** dùng kỹ thuật **Fiat–Shamir with Aborts** để giấu hoàn toàn bí mật $\mathbf{s}$ khỏi phân phối chữ ký.
- Dựa trên **Module-LWE** (bảo vệ khoá) và **Module-SIS** (chống giả mạo) với $q = 8\,380\,417$.
- Chữ ký **ML-DSA-65** nặng $3309$ B — lớn hơn ECDSA nhưng rất nhanh và là chuẩn đa dụng hàng đầu của NIST.

</div>

## Tài liệu tham khảo

- NIST FIPS 204 (2024). *Module-Lattice-Based Digital Signature Standard (ML-DSA)*.
- Ducas, L. et al. (2018). *CRYSTALS-Dilithium: A Lattice-Based Digital Signature Scheme*. TCHES.

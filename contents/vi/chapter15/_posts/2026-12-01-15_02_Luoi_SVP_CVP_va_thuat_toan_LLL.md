---
layout: post
title: "Lưới, SVP, CVP và thuật toán rút gọn LLL"
chapter: '15'
order: 2
lang: vi
categories:
- chapter15
excerpt: "Hình học của lưới trong không gian R^n, định thức lưới, hai bài toán khó SVP/CVP và thuật toán rút gọn cơ sở LLL (Gauss–Lagrange trong 2D)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa **lưới (lattice)** $\mathcal{L}(B)$, **cơ sở tốt/xấu** và **định thức lưới** $\det(\mathcal{L})$;
- phát biểu bài toán vectơ ngắn nhất (**SVP**) và vectơ gần nhất (**CVP**);
- chạy bằng tay thuật toán **rút gọn cơ sở 2D (Gauss–Lagrange / LLL)** và hiểu vì sao chiều cao $n$ khiến LLL bất lực.

</div>

## Bài toán mở đầu

Mật mã hậu lượng tử cần một bài toán toán học mới đủ khó ngay cả với máy tính lượng tử. Trong không gian $2$ chiều, cho một lưới điểm đều và một điểm bất kỳ, mắt thường chỉ mất một giây để chỉ ra điểm lưới gần nhất. Nhưng trong không gian $n = 500$ chiều, với một **cơ sở cực kỳ nghiêng (bad basis)** gồm các vectơ dài và gần song song nhau, ngay cả siêu máy tính lượng tử cũng bó tay.

## Trực giác và Khám phá

Cùng một tập điểm lưới $\mathcal{L}$ có vô số cơ sở khác nhau. Một **cơ sở tốt** gồm các vectơ ngắn và gần vuông góc (như $(1, 0), (0, 1)$). Một **cơ sở xấu** gồm các vectơ rất dài và hợp góc cực nhọn (như $(201, 37), (1648, 297)$). Mọi cơ sở hợp lệ đều tạo ra cùng một thể tích ô cơ sở (**định thức lưới** $\det(\mathcal{L})$).

## Định nghĩa và Kết quả chính

Với ma trận cơ sở $B = [\mathbf{b}_1, \dots, \mathbf{b}_n] \in \mathbb{R}^{m \times n}$ có các cột độc lập tuyến tính:

$$\mathcal{L}(B) = \left\{ \sum_{i=1}^n z_i \mathbf{b}_i \;\middle|\; z_i \in \mathbb{Z} \right\}.$$

Hai cơ sở $B, B'$ sinh cùng một lưới khi và chỉ khi $B' = B U$ với $U$ là ma trận **unimodular** ($U \in \mathbb{Z}^{n \times n}$, $\det(U) = \pm 1$). Do đó $\det(\mathcal{L}) = |\det(B)|$ bất biến theo cách chọn cơ sở.

- **SVP (Shortest Vector Problem):** tìm vectơ khác $\mathbf{0}$ trong $\mathcal{L}$ có chuẩn Euclid nhỏ nhất $\lambda_1(\mathcal{L})$.
- **CVP (Closest Vector Problem):** cho điểm mục tiêu $\mathbf{t} \in \mathbb{R}^m$, tìm $\mathbf{v} \in \mathcal{L}$ sao cho $\|\mathbf{t} - \mathbf{v}\|$ nhỏ nhất.

**Chặn trên Minkowski:** mọi lưới đủ hạng $n$ đều chứa vectơ khác không thoả $\lambda_1(\mathcal{L}) \le \sqrt{n} \cdot \det(\mathcal{L})^{1/n}$.

**Thuật toán rút gọn 2D (Gauss–Lagrange):**

1. Hoán đổi nếu $\|\mathbf{b}_2\| < \|\mathbf{b}_1\|$.
2. Tính hệ số chiếu làm tròn $\mu = \left\lfloor \frac{\langle \mathbf{b}_1, \mathbf{b}_2 \rangle}{\|\mathbf{b}_1\|^2} \right\rceil$.
3. Nếu $\mu = 0$ thì dừng; ngược lại cập nhật $\mathbf{b}_2 \leftarrow \mathbf{b}_2 - \mu \mathbf{b}_1$ và quay lại bước $1$.

Tổng quát cho $n$ chiều, thuật toán **LLL (Lenstra–Lenstra–Lovász, 1982)** chạy trong thời gian đa thức nhưng chỉ bảo đảm xấp xỉ lỏng $\le 2^{(n-1)/2} \lambda_1(\mathcal{L})$. Với $n \ge 500$, hệ số $2^{250}$ là quá lớn để phá các hệ mật mã lưới hiện đại.

## Ví dụ minh hoạ và Tính toán

Xét cơ sở xấu $b_1 = (201, 37)$ và $b_2 = (1648, 297)$ với định thức $|201 \cdot 297 - 37 \cdot 1648| = |59\,697 - 60\,976| = 1279$:

- Bước 1: $\mu = \mathrm{round}\!\left(\frac{201\cdot 1648 + 37\cdot 297}{201^2 + 37^2}\right) = \mathrm{round}\!\left(\frac{342\,237}{41\,770}\right) = 8$.
  Cập nhật $b_2 \leftarrow (1648, 297) - 8(201, 37) = (40, 1)$.
- Hoán đổi để $b_1 = (40, 1), b_2 = (201, 37)$.
- Bước 2: $\mu = \mathrm{round}\!\left(\frac{8077}{1601}\right) = 5$.
  Cập nhật $b_2 \leftarrow (201, 37) - 5(40, 1) = (1, 32)$.
- Hoán đổi $b_1 = (1, 32), b_2 = (40, 1)$, kiểm tra $\mu = \mathrm{round}(72/1025) = 0 \implies$ **dừng!**

Kiểm tra định thức: $|1 \cdot 1 - 32 \cdot 40| = 1279$ (bảo toàn $100\%$), nhưng độ dài vectơ ngắn giảm từ $\sqrt{41\,770} \approx 204{,}4$ xuống chỉ còn $\sqrt{1025} \approx 32{,}0$!

## Ứng dụng

Khả năng chống lượng tử của SVP/CVP xấp xỉ ở chiều cao là nền tảng cho **ML-KEM (FIPS 203)**, **ML-DSA (FIPS 204)**, **FHE (BFV/CKKS/TFHE)** và nhiều lược đồ hậu lượng tử khác. Ngoài ra, LLL còn là công cụ **phá mã** nổi tiếng (ví dụ tấn công Coppersmith lên RSA và tấn công ECDSA khi nonce bị rò rỉ vài bit).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Áp dụng thuật toán Gauss–Lagrange cho cơ sở $b_1 = (1, 0), b_2 = (100, 1)$. Tính định thức trước và sau rút gọn.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
$\mu = \mathrm{round}(100/1) = 100 \implies b_2 \leftarrow (0, 1)$. Kết quả là cơ sở chuẩn tắc $(1, 0), (0, 1)$, định thức luôn bằng $1$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Chứng minh rằng phép cập nhật $\mathbf{b}_2 \leftarrow \mathbf{b}_2 - \mu \mathbf{b}_1$ ($\mu \in \mathbb{Z}$) **không làm thay đổi** lưới $\mathcal{L}$ và định thức $\det(\mathcal{L})$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Biến đổi này tương ứng nhân ma trận $B$ bên phải với ma trận $U = \begin{pmatrix} 1 & -\mu \\ 0 & 1 \end{pmatrix} \in \mathbb{Z}^{2\times 2}$ có $\det(U) = 1$. Do đó $U$ khả nghịch trên $\mathbb{Z}$, giữ nguyên cả tập lưới lẫn định thức.
</details>

### Bậc 3: Phân tích

Vì sao thuật toán **Babai's Nearest Plane** giải CVP rất chính xác trên cơ sở tốt nhưng lại cho đáp án rất tệ trên cơ sở xấu?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Các miền cơ bản (hình bình hành/hình hộp) của cơ sở xấu rất dẹt và kéo dài, nên việc làm tròn từng toạ độ đẩy điểm mục tiêu trượt rất xa khỏi điểm lưới thực sự gần nhất.
</details>

### Bậc 4: Lập trình / Thực hành

Chạy hàm `lll_2d` trong `labs/chapter15/lab15_lwe_lll.py` và thử trực tiếp trên Tab 2 của `interactives/chapter15/pqc_lab.html`.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Kết quả với $(201, 37), (1648, 297)$ cho $(1, 32), (40, 1)$ với định thức $1279$ không đổi.
</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu sự đánh đổi giữa **LLL** (chạy đa thức, xấp xỉ $2^{(n-1)/2}$) và **BKZ-$\beta$** (khối cỡ $\beta$, tốn thời gian hàm mũ theo $\beta$) trong việc ước lượng độ an toàn thực tế của ML-KEM và ML-DSA.

**Luyện tập thêm.**

1. Nêu lý do tại sao **tích vô hướng** được làm tròn số nguyên gần nhất $\lfloor \cdot \rceil$ thay vì làm tròn xuống $\lfloor \cdot \rfloor$.
2. Cho lưới có $\det(\mathcal{L}) = 100$ trong $\mathbb{R}^4$, tính cận trên Minkowski cho $\lambda_1(\mathcal{L})$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Lưới $\mathcal{L}(B)$ có vô số cơ sở liên hệ qua ma trận unimodular, nhưng định thức $\det(\mathcal{L})$ luôn bất biến.
- **SVP** và **CVP** (xấp xỉ) ở chiều cao $n$ khó đối với cả máy tính cổ điển lẫn lượng tử.
- **LLL** rút gọn cơ sở trong thời gian đa thức nhưng chỉ đạt xấp xỉ $2^{(n-1)/2}$ — vô hại với tham số PQC chiều lớn.

</div>

## Tài liệu tham khảo

- Lenstra, A. K., Lenstra, H. W., & Lovász, L. (1982). *Factoring Polynomials with Rational Coefficients*. Mathematische Annalen.
- Hoffstein, J., Pipher, J., & Silverman, J. H. *An Introduction to Mathematical Cryptography*, Chương 7.

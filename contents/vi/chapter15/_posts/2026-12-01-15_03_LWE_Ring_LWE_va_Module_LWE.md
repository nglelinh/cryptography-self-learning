---
layout: post
title: "Bài toán LWE, Ring-LWE và Module-LWE"
chapter: '15'
order: 3
lang: vi
categories:
- chapter15
excerpt: "Bài toán Learning With Errors (Regev 2005), mã hoá 1 bit kiểu Regev, và cách Ring-LWE / Module-LWE nén kích thước khoá cho chuẩn NIST."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu bài toán **Search-LWE** và **Decision-LWE**;
- thực hiện mã hoá và giải mã **1 bit kiểu Regev** có kiểm soát ngưỡng nhiễu $|e| < q/4$;
- so sánh hiệu năng và kích thước khoá của **LWE**, **Ring-LWE** và **Module-LWE**.

</div>

## Bài toán mở đầu

Giải hệ phương trình tuyến tính $A \mathbf{s} = \mathbf{b} \pmod q$ cực kỳ dễ bằng phép khử Gauss trong thời gian $O(n^3)$. Nhưng chuyện gì xảy ra nếu ta chỉ **cộng thêm một lượng nhiễu cực nhỏ $\mathbf{e}$** vào vế phải để thu được $\mathbf{b} = A \mathbf{s} + \mathbf{e} \pmod q$? Phép khử Gauss sụp đổ ngay lập tức vì nhiễu bị nhân khuếch đại qua từng phép thế — và bài toán tưởng đơn giản đó (**LWE**) lại trở thành trái tim của mật mã hậu lượng tử hiện đại.

## Trực giác và Khám phá

Xét dạng hình học: mỗi cột của $A$ tạo thành một lưới trong $\mathbb{Z}_q^m$. Tìm $\mathbf{s}$ từ $\mathbf{b} = A\mathbf{s} + \mathbf{e}$ chính là giải **CVP** với điểm mục tiêu $\mathbf{b}$ cách lưới một khoảng ngắn $\mathbf{e}$. Điều kỳ diệu do Oded Regev chứng minh (2005) là tính khó **trung bình** (cho dữ liệu ngẫu nhiên) của LWE quy giảm trực tiếp từ tính khó **trường hợp xấu nhất** của các bài toán lưới chiều cao!

## Định nghĩa và Kết quả chính

Với số nguyên tố/modulus $q$, chiều bí mật $n$, số mẫu $m$, phân phối nhiễu nhỏ $\chi$ (ví dụ Gaussian rời rạc hoặc nhị thức có tâm):

- **Search-LWE:** cho $(A, \mathbf{b} = A\mathbf{s} + \mathbf{e} \bmod q)$, tìm $\mathbf{s} \in \mathbb{Z}_q^n$.
- **Decision-LWE:** phân biệt $(A, A\mathbf{s} + \mathbf{e} \bmod q)$ với $(A, \mathbf{u})$ ngẫu nhiên đều trên $\mathbb{Z}_q^{m \times n} \times \mathbb{Z}_q^m$.

**Mã hoá 1 bit kiểu Regev:**

- **Khoá công khai:** $(A, \mathbf{b} = A\mathbf{s} + \mathbf{e} \bmod q)$.
- **Mã hoá bit $m \in \{0, 1\}$:** chọn tập con ngẫu nhiên $S \subseteq \{1, \dots, m\}$, tính:

$$\mathbf{u} = \sum_{i \in S} \mathbf{a}_i \bmod q, \qquad v = \sum_{i \in S} b_i + m \cdot \lfloor q/2 \rfloor \bmod q.$$

- **Giải mã:** tính $d = v - \langle \mathbf{u}, \mathbf{s} \rangle \bmod q$ (đưa về đoạn $(-q/2, q/2]$). Vì $v - \langle \mathbf{u}, \mathbf{s} \rangle \equiv \sum_{i\in S} e_i + m \lfloor q/2 \rfloor \pmod q$, nếu tổng nhiễu thoả $\left|\sum_{i\in S} e_i\right| < q/4$, ta trả về $0$ nếu $|d| < q/4$ và $1$ nếu ngược lại.

**Tiến hoá cấu trúc để nén khoá:**

| Biến thể | Cấu trúc đại số | Kích thước khoá công khai | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Plain LWE** | Ma trận $A \in \mathbb{Z}_q^{n \times n}$ | Lớn ($O(n^2)$) | Chậm nhưng giả thiết bảo mật sạch nhất |
| **Ring-LWE** | Vành $R_q = \mathbb{Z}_q[X]/(X^N+1)$ | Nhỏ ($O(N)$) | Rất nhanh nhờ FFT/NTT |
| **Module-LWE** | Ma trận $k \times k$ phần tử thuộc $R_q$ | Cân bằng ($O(kN)$) | **Dùng trong ML-KEM & ML-DSA** |

## Ví dụ minh hoạ và Tính toán

Xét $q = 97$, $\mathbf{s} = [3, 1, 2]$ và $A = \begin{pmatrix}12&34&56\\78&90&11\\23&45&67\\89&10&22\end{pmatrix}$, nhiễu $\mathbf{e} = [1, -1, 2, 0]$.

- Chọn tập $S = \{0, 2\}$ nên tổng nhiễu là $e_0 + e_2 = 3 \ll q/4 \approx 24$.
- Nếu $m = 0$: khi giải mã, $d = 3$ (rất gần $0$) $\implies$ giải mã ra $0$.
- Nếu $m = 1$: khi giải mã, $d = 3 + 48 = 51 \equiv -46 \pmod{97}$, $|d| = 46 > 24$ $\implies$ giải mã ra $1$.

## Ứng dụng

**Module-LWE** là điểm ngọt hoàn hảo giữa bảo mật và hiệu năng: chỉ cần giữ cố định bậc đa thức $N = 256$ (tái sử dụng cùng bộ nhân nhanh **NTT**), muốn tăng cấp độ bảo mật chỉ cần đổi kích thước ma trận từ $k = 2$ (ML-KEM-512) lên $k = 3$ (ML-KEM-768) hoặc $k = 4$ (ML-KEM-1024).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với $q = 97$ trong ví dụ trên, nếu $e_0 = 15$ và $e_2 = 14$ (tổng nhiễu $29$) thì khi mã hoá $m = 0$, kết quả giải mã $d$ bằng bao nhiêu và đúng hay sai?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
$d = 15 + 14 = 29 > 24 = \lfloor 97/4 \rfloor$, nên bộ giải mã nhầm sang **$m = 1$** — lỗi giải mã do nhiễu vượt ngưỡng!
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích vì sao phép nhân trong $R_q = \mathbb{Z}_q[X]/(X^N + 1)$ là **negacyclic** (chồng vòng đổi dấu: $X^N \equiv -1$).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Vì $X^N + 1 \equiv 0$, mọi luỹ thừa $X^{N+r}$ đều được thay thế bằng $-X^r$. Ví dụ $(1+X)(1+X^3) = 1 + X + X^3 + X^4 \equiv X + X^3 \pmod{X^4+1}$.
</details>

### Bậc 3: Phân tích

Vì sao một số chuyên gia thích **Module-LWE** hơn **Ring-LWE** thuần tuý xét về độ tin cậy dài hạn?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Ring-LWE đặt toàn bộ an toàn lên một đa thức có cấu trúc đại số rất chặt. Module-LWE nội suy giữa LWE không cấu trúc và Ring-LWE bằng ma trận $k\times k$, giảm rủi ro trước các tấn công khai thác cấu trúc vành (ideal lattice attacks) trong tương lai.
</details>

### Bậc 4: Lập trình / Thực hành

Thử nghiệm ngưỡng lỗi nhiễu tại Tab 1 của `interactives/chapter15/pqc_lab.html` và kiểm thử `test_lwe_roundtrip_and_noise_bound` trong `labs/chapter15/test_lab15.py`.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi $|e_0 + e_2| \le 24$ giải mã luôn đúng; khi vượt quá $24$ giải mã lập tức bị lật bit.
</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu vai trò của **phép biến đổi Number Theoretic Transform (NTT)** với $q = 3329$ trong ML-KEM: làm sao nó giảm độ phức tạp nhân hai đa thức bậc $255$ từ $O(N^2)$ xuống $O(N \log N)$?

**Luyện tập thêm.**

1. Vì sao trong thực tế, ma trận $A$ của ML-KEM không cần gửi nguyên cả ma trận mà chỉ cần gửi một **seed $32$ byte**?
2. Nêu điểm khác nhau giữa **Search-LWE** và **Decision-LWE**.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **LWE** ($\mathbf{b} = A\mathbf{s} + \mathbf{e} \bmod q$) phá vỡ phép khử Gauss nhờ cộng nhiễu nhỏ và quy giảm từ bài toán lưới khó nhất.
- Mã hoá Regev đúng miễn là tổng nhiễu nhỏ hơn $q/4$.
- **Module-LWE** trên $R_q = \mathbb{Z}_q[X]/(X^{256}+1)$ cân bằng tối ưu giữa tốc độ NTT, kích thước khoá và độ an toàn.

</div>

## Tài liệu tham khảo

- Regev, O. (2005). *On Lattices, Learning with Errors, Random Linear Codes, and Cryptography*. STOC.
- Langlois, A., & Stehlé, D. (2015). *Worst-case to Average-case Reductions for Module Lattices*. Designs, Codes and Cryptography.

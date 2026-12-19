---
layout: post
title: "Mã hoá đồng cấu toàn phần: BFV, CKKS và FHE"
chapter: '14'
order: 7
lang: vi
categories:
- chapter14
excerpt: "Từ bài toán Learning With Errors (RLWE) đến mã hoá đồng cấu toàn phần (FHE), kỹ thuật bootstrapping của Gentry và so sánh BFV với CKKS."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao **mã hoá đồng cấu toàn phần (FHE)** cần quản lý **nhiễu (noise)** sau mỗi phép cộng và phép nhân;
- mô tả ý tưởng **bootstrapping** của Craig Gentry (2009);
- chọn đúng lược đồ giữa **BFV/BGV** (số nguyên chính xác) và **CKKS** (số thực xấp xỉ).

</div>

## Bài toán mở đầu

Paillier chỉ cộng được bản mã; ElGamal chỉ nhân được bản mã. Nhưng để chạy một mô hình học máy hay một truy vấn SQL tuỳ ý trên đám mây không tin cậy, ta cần **vừa cộng vừa nhân không giới hạn số lần** trực tiếp trên dữ liệu đã mã hoá. Trong suốt $30$ năm sau khi được đặt ra (1978), bài toán **mã hoá đồng cấu toàn phần (FHE)** là một trong những câu hỏi mở nổi tiếng nhất của mật mã học cho tới khi Craig Gentry giải quyết nó vào năm 2009.

## Trực giác và Khám phá

Mọi hệ FHE hiện đại (BFV, BGV, CKKS, TFHE) đều dựa trên bài toán **Ring-LWE**: để che bản rõ $m$, ta cộng thêm một lượng **nhiễu nhỏ $e$** bên cạnh tích $a \cdot s$. Nhờ nhiễu $e$ nhỏ, người giữ khoá bí mật $s$ vẫn làm tròn khử được $e$ để lấy lại $m$.

- Khi **cộng hai bản mã**: nhiễu cộng lại ($e_1 + e_2$), tăng rất chậm.
- Khi **nhân hai bản mã**: nhiễu **nhân với nhau** ($e_1 \cdot e_2$), tăng gấp đôi số bit (bùng nổ nhanh).

Nếu nhiễu vượt quá ngưỡng (ngân sách nhiễu — *noise budget*), phép giải mã bị hỏng hoàn toàn. **Bootstrapping** của Gentry là mẹo thần kỳ: *tự chạy chính mạch giải mã bên trong lớp mã hoá* (dùng bản mã hoá của khoá bí mật $s$) để **đặt lại (refresh)** mức nhiễu về nhỏ ban đầu!

## Định nghĩa và Kết quả chính

Trong lược đồ **Ring-LWE**, không gian làm việc là vành đa thức $R_q = \mathbb{Z}_q[X]/(X^N + 1)$ với $N$ là luỹ thừa của $2$ (thường $2^{12}$ đến $2^{15}$). Hai nhánh lược đồ phổ biến nhất:

| Lược đồ | Kiểu dữ liệu | Phép toán mạnh | Ứng dụng tiêu biểu |
| :--- | :--- | :--- | :--- |
| **BFV / BGV** | Số nguyên chính xác modulo $t$ | Cộng/nhân SIMD (đóng gói hàng nghìn số vào $1$ bản mã) | Cơ sở dữ liệu mã hoá, kiểm toán tài chính |
| **CKKS** | Số thực / số phức **xấp xỉ** | Mạng nơ-ron, thống kê, hồi quy (nhiễu coi như sai số dấu phẩy động) | Suy luận AI bảo mật (privacy-preserving ML) |
| **TFHE** | Bit / số nguyên nhỏ | Bootstrapping siêu nhanh từng cổng ($< 10$ ms) | So sánh, mạch logic tổng quát, `ReLU` |

**Kỹ thuật cốt lõi đi kèm nhân bản mã:**

1. **Relinearization:** nhân hai bản mã bậc $1$ sinh ra bản mã bậc $2$ (3 đa thức). Cần khoá chuyển đổi để rút gọn lại về $2$ đa thức.
2. **Modulus switching / Rescaling:** chia bỏ các bit nhiễu ở phần thập phân sau mỗi phép nhân (đặc biệt quan trọng trong CKKS) để giữ mức nhiễu ổn định.

## Ví dụ minh hoạ và Tính toán

Giả sử ngân sách nhiễu ban đầu của một bản mã BFV là $100$ bit. Mỗi phép cộng tiêu tốn xấp xỉ $1$ bit (không đáng kể), trong khi mỗi phép nhân tiêu tốn $25$ bit.

- Một mạch **leveled FHE** (không cần bootstrapping) có độ sâu nhân $d = 3$ tốn khoảng $3 \times 25 = 75 < 100$ bit $\implies$ giải mã chính xác hoàn toàn.
- Nếu cần độ sâu nhân $d = 4$ ($100$ bit), ta phải tăng tham số $q, N$ hoặc chèn một bước **bootstrapping** giữa tầng $3$ và tầng $4$.

## Ứng dụng

FHE cho phép **Private Information Retrieval (PIR)** (truy vấn cơ sở dữ liệu mà máy chủ không biết bạn tìm gì), suy luận y tế trên dữ liệu ảnh X-quang mã hoá, và bỏ phiếu kín hoàn chỉnh. Với **CKKS**, ta có thể đóng gói tới $N/2 = 16\,384$ số thực vào một bản mã duy nhất (batching) và tính tích vô hướng cho cả vectơ trong một lần nhân.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Một bản mã BFV có $N = 8192$ khe (slots) có thể đóng gói tối đa bao nhiêu số nguyên trong $1$ bản mã duy nhất (và CKKS đóng gói bao nhiêu số thực)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
BFV đóng gói $N = 8192$ số nguyên; CKKS (sử dụng đẳng cấu phức $\mathbb{C}^{N/2}$) đóng gói tối đa $N/2 = 4096$ số thực/phức.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Vì sao phép nhân trong **BFV/CKKS** làm kích thước bản mã tăng từ $2$ đa thức lên $3$ đa thức nếu không có bước **relinearization**?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Giải mã bản mã $(c_0, c_1)$ tính $c_0 + c_1 s$. Khi nhân hai biểu thức bậc nhất $(c_0 + c_1 s)(c'_0 + c'_1 s) = c_0 c'_0 + (c_0 c'_1 + c_1 c'_0)s + c_1 c'_1 s^2$, xuất hiện hạng tử bậc hai $s^2$ tương ứng với đa thức thứ ba.
</details>

### Bậc 3: Phân tích

Vì sao **CKKS** không thể dùng cho kiểm toán số dư ngân hàng chính xác từng đồng mà phải dùng **BFV/BGV**? Ngược lại, vì sao CKKS nhanh hơn rất nhiều cho mạng nơ-ron?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
CKKS gộp nhiễu LWE vào phần làm tròn của số thực nên kết quả giải mã luôn có sai số nhỏ (chấp nhận được cho AI nhưng sai cho kế toán chính xác). Chính việc bỏ qua tách nhiễu chính xác giúp CKKS hỗ trợ số thực và rescaling tự nhiên, rất nhanh cho nhân ma trận và xấp xỉ đa thức.
</details>

### Bậc 4: Lập trình / Thực hành

Viết đoạn mã Python minh hoạ cơ chế **tăng nhiễu** trong một bản LWE đồ chơi ($q = 2^{20}, t = 16, \Delta = q/t$): mã hoá $m_1 = 3, m_2 = 5$ với nhiễu $|e| \le 10$, cộng hai bản mã rồi kiểm tra sai số giải mã.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Bản mã tổng có nhiễu $e_1 + e_2$ với $|e_1 + e_2| \le 20 \ll \Delta/2 = 32768$, nên làm tròn $\lfloor \frac{t}{q} (c_0 + c_1 s) \rceil$ vẫn trả về chính xác $3 + 5 = 8$.
</details>

### Bậc 5: Khám phá mở rộng

So sánh **leveled FHE** và **TFHE (gate bootstrapping)**: trong trường hợp nào ta nên chọn TFHE thay vì CKKS?

**Luyện tập thêm.**

1. Nêu một lý do khiến FHE được xem là an toàn trước máy tính lượng tử.
2. Tại sao hàm kích hoạt `ReLU(x) = max(0, x)` khó tính trực tiếp trong CKKS (thường phải xấp xỉ bằng đa thức Chebyshev)?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mọi hệ FHE hiện đại đều dựa trên **Ring-LWE**: nhiễu tăng chậm khi cộng, tăng nhanh khi nhân.
- **Bootstrapping** (Gentry 2009) chạy giải mã dưới dạng đồng cấu để đặt lại nhiễu.
- Chọn **BFV/BGV** cho số nguyên chính xác, **CKKS** cho số thực xấp xỉ/ML, và **TFHE** cho cổng logic và phép so sánh.

</div>

## Tài liệu tham khảo

- Gentry, C. (2009). *Fully Homomorphic Encryption Using Ideal Lattices*. STOC.
- Cheon, J. H., Kim, A., Kim, M., & Song, Y. (2017). *Homomorphic Encryption for Arithmetic of Approximate Numbers (CKKS)*. ASIACRYPT.
- Brakerski, Z., Gentry, C., & Vaikuntanathan, V. (2012). *Leveled Fully Homomorphic Encryption without Bootstrapping (BGV)*. ITCS.

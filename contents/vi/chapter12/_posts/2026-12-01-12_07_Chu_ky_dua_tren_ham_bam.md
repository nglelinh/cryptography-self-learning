---
layout: post
title: "Chữ ký dựa trên hàm băm: Lamport, WOTS+ và SPHINCS+"
chapter: '12'
order: 7
lang: vi
categories:
- chapter12
excerpt: "Xây dựng chữ ký số hậu lượng tử chỉ dựa vào giả thiết hàm một chiều: chữ ký một lần Lamport OTS, chữ ký Winternitz (WOTS+), cây Merkle XMSS có trạng thái và chữ ký phi trạng thái SPHINCS+ (FIPS 205 SLH-DSA)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích nguyên lý hoạt động của **chữ ký một lần Lamport (OTS)** chỉ dùng hàm băm một chiều $H$;
- mô tả cách **Winternitz OTS (WOTS / WOTS+)** nén kích thước chữ ký bằng chuỗi băm cơ số $w$ và **checksum chống giả mạo**;
- phân biệt chữ ký có trạng thái (**XMSS / LMS**) với chữ ký phi trạng thái hậu lượng tử chuẩn **NIST FIPS 205 (SLH-DSA / SPHINCS+)**.

</div>

## Bài toán mở đầu

Mọi hệ chữ ký ta học từ Chương 10 đến Chương 12 (RSA-PSS, ECDSA, Ed25519, Schnorr, BLS) đều sẽ bị phá vỡ hoàn toàn khi có máy tính lượng tử chạy thuật toán Shor. Trong khi các hệ chữ ký hậu lượng tử dựa trên lưới (như ML-DSA / Dilithium) vẫn dựa trên giả thiết toán học tương đối mới, liệu ta có thể xây dựng một chữ ký số **chỉ dựa duy nhất vào độ an toàn của hàm băm SHA-256 / SHAKE256** (giả thiết bảo thủ nhất trong mật mã học) không?

**Câu hỏi:** Làm thế nào chỉ dùng hàm băm một chiều $H$ lại ký được thông điệp, và tại sao phải có checksum trong Winternitz OTS?

## Trực giác và Khám phá

1. **Chữ ký một lần Lamport (1979):** Để ký một chuỗi băm $256$-bit, khoá bí mật gồm $256$ cặp số ngẫu nhiên $(x_{i,0}, x_{i,1})$; khoá công khai là cặp ảnh băm tương ứng $(H(x_{i,0}), H(x_{i,1}))$. Để ký bit $b_i \in \{0, 1\}$, người ký **tiết lộ $x_{i,b_i}$**. Ai cũng kiểm tra được $H(x_{i,b_i})$ khớp khoá công khai, nhưng không ai đảo ngược được hàm $H$ để lấy $x_{i,1-b_i}$!
   - *Hạn chế:* Khoá công khai dài $16$ KB, chữ ký dài $8$ KB, và **chỉ được ký đúng $1$ lần** (ký $2$ thông điệp lộ cả $x_{i,0}$ và $x_{i,1}$ ở những vị trí khác bit!).
2. **Winternitz OTS (WOTS / WOTS+):** Thay vì $1$ bit/chuỗi, ta nhóm $4$ bit thành $1$ chữ số hệ $16$ ($d_i \in [0, 15]$) và băm lặp lại $d_i$ lần: $\sigma_i = H^{d_i}(sk_i)$, còn khoá công khai là đỉnh chuỗi $pk_i = H^{15}(sk_i)$. Người kiểm tra băm nốt $15 - d_i$ lần: $H^{15 - d_i}(\sigma_i) \stackrel{?}{=} pk_i$.
   - *Tại sao cần Checksum?* Nếu không có checksum, kẻ tấn công lấy $\sigma_i = H^{d_i}(sk_i)$ và băm thêm $1$ lần thành $H^{d_i+1}(sk_i)$ — giả mạo chữ ký cho thông điệp có chữ số $d_i' > d_i$! Thêm các chữ số **checksum** $C = \sum (15 - d_i)$ ép rằng **hễ tăng bất kỳ $d_i$ nào thì $C$ bắt buộc phải giảm**, buộc kẻ tấn công phải đảo ngược ít nhất $1$ chuỗi băm!
3. **Từ OTS lên Nhiều lần (XMSS $\to$ SPHINCS+):** Gom $2^h$ khoá OTS vào lá của một **cây Merkle** (XMSS / LMS — rất gọn nhưng *có trạng thái*, phải nhớ chỉ số lá đã dùng!). **SPHINCS+ (chuẩn NIST FIPS 205 SLH-DSA)** xây dựng một "siêu cây" gồm nhiều tầng cây Merkle (hypertree) kết hợp cơ chế **FORS (Few-Time Signature)** ở tầng lá, loại bỏ hoàn toàn trạng thái!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Winternitz OTS với tham số $w = 16$).** Chia băm $256$-bit thành $64$ chữ số $d_0, \dots, d_{63} \in \{0, \dots, 15\}$. Tính tổng kiểm tra $C = \sum_{i=0}^{63} (15 - d_i) \in [0, 960]$, biểu diễn $C$ thành $3$ chữ số hệ $16$ ($d_{64}, d_{65}, d_{66}$), tổng cộng $\ell = 67$ chuỗi.

- **KeyGen:** Chọn $67$ hạt giống ngẫu nhiên $sk_i \in \{0,1\}^{256}$, đặt $pk_i = H^{15}(sk_i)$.
- **Sign:** $\sigma_i = H^{d_i}(sk_i)$ với $i = 0, \dots, 66$.
- **Verify:** Kiểm tra $H^{15 - d_i}(\sigma_i) == pk_i$ với mọi $i$.

</div>

<div class="textbook-statement" markdown="1">

**So sánh họ chữ ký hàm băm hậu lượng tử:**

| Lược đồ | Trạng thái (Stateful?) | Kích thước chữ ký | Chuẩn hoá |
| :--- | :--- | :--- | :--- |
| **Lamport OTS** | Có (chỉ $1$ lần) | $8$ KB | Nền tảng lý thuyết |
| **WOTS+** | Có (chỉ $1$ lần) | $\sim 2.1$ KB | Khối xây dựng của XMSS / SPHINCS+ |
| **XMSS / LMS** | **Có** (rất nguy hiểm nếu sao lưu VM) | $\sim 2.5$ KB | RFC 8391 / NIST SP 800-208 |
| **SPHINCS+ (SLH-DSA)** | **Không (Stateless)** | $7.8$ – $49$ KB | **NIST FIPS 205** (2024) |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Vai trò chặn giả mạo của Checksum trong WOTS).** Giả sử phần thông điệp chỉ có $2$ chữ số $(d_0, d_1) = (3, 10)$ trên cơ số $w = 16$, nên $C = (15 - 3) + (15 - 10) = 17$. Kẻ tấn công nhận được $\sigma_0 = H^3(sk_0)$, $\sigma_1 = H^{10}(sk_1)$ và $\sigma_C = H^{17}(sk_C)$.

- Nếu kẻ tấn công muốn sửa thông điệp thành $(d_0', d_1') = (4, 10)$ (tăng $d_0$ lên $4$, dễ tính $H(\sigma_0) = H^4(sk_0)$), thì checksum mới $C' = (15-4) + (15-10) = 16 < 17$ bị **giảm xuống**! Muốn tạo $\sigma_{C'} = H^{16}(sk_C)$ từ $H^{17}(sk_C)$, kẻ tấn công buộc phải **tính ngược hàm băm $H$** — điều bất khả thi!

</div>

## Ứng dụng

- **XMSS / LMS (Stateful):** Dùng trong ký firmware phần cứng, bootrom hoặc HSM chuyên dụng (nơi có bộ đếm phần cứng đơn điệu đảm bảo không bao giờ dùng lại một lá Merkle hai lần).
- **SLH-DSA / SPHINCS+ (FIPS 205):** Chuẩn chữ ký hậu lượng tử dự phòng bảo thủ nhất của NIST, dùng trong phần mềm không thể lưu trạng thái an toàn (ký gói phần mềm, chứng chỉ gốc Root CA dài hạn).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong Lamport OTS cho chuỗi băm $256$-bit (mỗi khoá bí mật con dài $32$ byte), tính chính xác kích thước (theo KB) của **khoá công khai** và **chữ ký** Lamport.

<details markdown="1">
<summary>Đáp án</summary>

Khoá công khai gồm $256 \times 2 = 512$ giá trị băm $32$-byte $= 16384$ byte $= 16$ KB. Chữ ký gồm $256$ giá trị $32$-byte $= 8192$ byte $= 8$ KB.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao dùng **XMSS / LMS (stateful)** trên máy ảo (VM) có snapshot hoặc sao lưu (backup) lại cực kỳ nguy hiểm?

<details markdown="1">
<summary>Đáp án</summary>

Nếu máy ảo được khôi phục lại snapshot cũ, bộ đếm chỉ số lá Merkle bị quay ngược lại giá trị đã dùng trước đó. Ký hai thông điệp khác nhau bằng cùng một lá WOTS+ sẽ làm lộ các mảnh bí mật của khoá WOTS+ đó, cho phép kẻ tấn công giả mạo chữ ký! Do đó FIPS 205 chuẩn hoá SPHINCS+ (stateless) cho môi trường phần mềm thông thường.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh tính chất cốt lõi của checksum WOTS: nếu hai dãy chữ số $(d_0, \dots, d_{m-1})$ và $(d_0', \dots, d_{m-1}')$ khác nhau và $d_i' \ge d_i$ với mọi $i = 0, \dots, m-1$, thì giá trị checksum mới $C'$ **bắt buộc nhỏ hơn hẳn** $C$ ($C' < C$).

<details markdown="1">
<summary>Đáp án</summary>

Vì hai dãy khác nhau và $d_i' \ge d_i$ với mọi $i$, tồn tại ít nhất một chỉ số $j$ sao cho $d_j' > d_j$. Khi đó $C - C' = \sum_{i=0}^{m-1} (d_i' - d_i) \ge d_j' - d_j \ge 1 > 0$, suy ra $C' < C$. Do đó kẻ tấn công muốn tăng bất kỳ $d_i$ nào mà không giảm $d_k$ khác đều phải giảm checksum $C$, tức phải tính ngược hàm băm ở chuỗi checksum!

</details>

### Bậc 4: So sánh và Tư duy phản biện

Trong WOTS+, nếu tăng tham số Winternitz từ $w = 16$ lên $w = 256$ ($8$ bit mỗi chữ số), kích thước chữ ký và thời gian ký/xác minh thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Với $w = 256$, số chuỗi giảm một nửa từ $67$ xuống còn $\approx 34$ chuỗi $\implies$ **kích thước chữ ký giảm khoảng $2\times$** ($\sim 1.1$ KB). Tuy nhiên mỗi chuỗi giờ dài tối đa $255$ bước băm (thay vì $15$), nên **thời gian ký và xác minh tăng khoảng $\frac{255}{15} \approx 17$ lần**! Đây là đánh đổi kinh điển giữa kích thước và tốc độ của WOTS+.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu cơ chế **FORS (Forest of Random Subsets)** trong SPHINCS+ (FIPS 205): vì sao dùng FORS (chữ ký dùng vài lần — few-time signature) ở tầng lá lại giúp SPHINCS+ không cần lưu trạng thái khi chọn lá ngẫu nhiên từ thông điệp?

**Luyện tập thêm.** Chạy `test_hash_based_signatures()` trong `labs/chapter12/test_lab12.py` và thử Tab 2 của Minh hoạ tương tác ở Bài 8.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Lamport OTS** và **WOTS+** xây dựng chữ ký hậu lượng tử chỉ dựa vào tính một chiều của hàm băm, dùng **checksum** để ngăn giả mạo theo chiều thuận.
- **XMSS / LMS** gọn nhẹ nhờ cây Merkle nhưng phải quản lý trạng thái nghiêm ngặt.
- **SPHINCS+ (NIST FIPS 205 SLH-DSA)** đạt chuẩn phi trạng thái hoàn toàn, an toàn bảo thủ trước máy tính lượng tử.

</div>

## Tài liệu tham khảo

- L. Lamport, *Constructing Digital Signatures from a One-Way Function*, SRI-CSL-98, 1979.
- NIST FIPS 205, *Stateless Hash-Based Digital Signature Standard (SLH-DSA)*, 2024.

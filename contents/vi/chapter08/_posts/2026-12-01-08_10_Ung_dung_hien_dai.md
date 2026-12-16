---
layout: post
title: "Ứng dụng hiện đại: RSA-CRT, Curve25519 trên F_p và PQC NTT"
chapter: '08'
order: 10
lang: vi
categories:
- chapter08
excerpt: "Tổng hợp toàn bộ công cụ số học và đại số của Chương 08 trong thực chiến: quy trình sinh khoá RSA-CRT, phép toán hằng thời gian trên F_{2^{255}-19} và nhân đa thức NTT trong ML-KEM."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kết nối đầy đủ Euclid mở rộng, Miller–Rabin và CRT thành quy trình sinh khoá & giải mã **RSA-CRT** hoàn chỉnh;
- giải thích cách **Curve25519 / Ed25519** khai thác số nguyên tố đặc biệt $p = 2^{255} - 19$ để đạt tốc độ cao và miễn nhiễm tấn công thời gian;
- mô tả vai trò của số học mô-đun và **NTT (Number Theoretic Transform)** trong chuẩn mật mã hậu lượng tử **ML-KEM (Kyber)**.

</div>

## Bài toán mở đầu

Từ đầu Chương 08, ta đã xây dựng đủ năm công cụ toán học: Euclid mở rộng, nhóm cyclic, Fermat–Euler, CRT, Miller–Rabin và trường hữu hạn. Nhưng trong một phiên kết nối HTTPS/TLS 1.3 hay một giao dịch tiền mã hoá thực tế, những công cụ đó không đứng riêng lẻ mà kết hợp nhịp nhàng với nhau!

**Câu hỏi:** Các hệ thống mật mã đang chạy ngoài thực tế (RSA-2048, Ed25519 và chuẩn hậu lượng tử ML-KEM) lắp ghép các định lý của Chương 08 thành những cỗ máy tốc độ cao như thế nào?

## Trực giác và Khám phá

Mỗi thế hệ mật mã khoá công khai đều chọn cho mình một "địa hình số học" tối ưu nhất:
1. **Thế hệ RSA:** Kết hợp **Miller–Rabin** (tìm $p, q$), **Euclid mở rộng** (tìm $d = e^{-1} \bmod \varphi(n)$ và $q_{\text{inv}} = q^{-1} \bmod p$), và **CRT** (tăng tốc giải mã $4\times$).
2. **Thế hệ ECC hiện đại (Curve25519):** Làm việc trên trường nguyên tố $\mathbb{F}_p$ với $p = 2^{255} - 19$. Vì $2^{255} \equiv 19 \pmod p$, mọi phép rút gọn modulo $p$ biến thành dịch bit và nhân với $19$, bỏ hoàn toàn phép chia chậm chạp!
3. **Thế hệ Hậu lượng tử (ML-KEM / Kyber):** Làm việc trên vành đa thức $\mathbb{Z}_{3329}[X]/(X^{256}+1)$ và dùng **NTT** (phiên bản FFT trên trường hữu hạn $\mathbb{F}_{3329}$) để nhân đa thức trong $O(n \log n)$.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**1. Quy trình chuẩn Sinh khoá RSA-CRT:**
1. Sinh hai số nguyên tố $p \ne q$ kích thước $k/2$ bit qua sàng chia nhỏ + $64$ vòng **Miller–Rabin** (sao cho $\gcd(e, p-1) = \gcd(e, q-1) = 1$).
2. Tính $n = p q$, $\varphi(n) = (p-1)(q-1)$, và $d = e^{-1} \bmod \varphi(n)$ bằng **Euclid mở rộng**.
3. Tính trước các tham số CRT: $d_p = d \bmod (p-1)$, $d_q = d \bmod (q-1)$, $q_{\text{inv}} = q^{-1} \bmod p$.
</div>

<div class="textbook-statement" markdown="1">
**2. Phép rút gọn nhanh trên $\mathbb{F}_{2^{255}-19}$:**
Với mọi số $510$-bit $T = T_{\text{low}} + 2^{255} T_{\text{high}}$ (kết quả nhân hai số $255$-bit), do $2^{255} \equiv 19 \pmod p$:
$$T \equiv T_{\text{low}} + 19 \cdot T_{\text{high}} \pmod{2^{255} - 19}.$$
Chỉ cần tối đa hai lượt rút gọn như vậy mà **không cần bất kỳ phép chia phần dư nào**! Và khi cần nghịch đảo $a^{-1} \bmod p$, dùng **Định lý Fermat nhỏ** $a^{p-2} \bmod p$ để chạy hằng thời gian $100\%$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm chứng $2^{255} \equiv 19 \pmod p$ & Thước đo NTT của ML-KEM).**
- Trong $\mathbb{F}_{2^{255}-19}$, nếu cần tính $(2^{255} + 100) \bmod (2^{255}-19)$: chỉ cần thay $2^{255}$ bằng $19 \implies 19 + 100 = \mathbf{119}$ tức thì!
- Trong **ML-KEM (NIST FIPS 203)** với $q = 3329$ và $n = 256$: vì $q - 1 = 3328 = 256 \times 13$, trường $\mathbb{F}_{3329}$ có căn nguyên thủy bậc $256$ của đơn vị ($\zeta = 17$ thoả $17^{256} \equiv 1 \pmod{3329}$ và $17^{128} \equiv -1$). Nhờ đó đa thức $X^{256} + 1$ tách thành $128$ đa thức bậc hai $X^2 - \zeta^{2i+1}$ theo **CRT cho đa thức**, biến phép nhân đa thức bậc 256 từ $65{,}536$ phép nhân xuống chỉ còn vài nghìn phép nhân!
</div>

## Ứng dụng

- **TLS 1.3 & SSH:** Kết hợp X25519 (Curve25519 trên $\mathbb{F}_{2^{255}-19}$), Ed25519 (chữ ký số) và X25519MLKEM768 (lai ghép hậu lượng tử chạy đồng thời trong Chrome/Cloudflare).
- **Chứng minh Không tiết lộ tri thức (ZK-SNARKs / STARKs):** Dùng số học trên trường hữu hạn lớn (như BabyBear $p = 2^{31} - 2^{27} + 1$ hoặc Goldilocks $p = 2^{64} - 2^{32} + 1$) hỗ trợ NTT siêu nhanh trên hàng triệu phần tử.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Dùng quy tắc rút gọn nhanh của $\mathbb{F}_{2^{255}-19}$ ($2^{255} \equiv 19 \pmod p$), rút gọn biểu thức $(3 \cdot 2^{255} + 50) \bmod (2^{255} - 19)$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $2^{255} \equiv 19$: $3 \times 19 + 50 = 57 + 50 = 107$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong ML-KEM ($q = 3329$), tại sao việc kiểm chứng $17^{128} \equiv -1 \pmod{3329}$ lại cho phép phân tích $X^{256} + 1$ thành $\prod_{i=0}^{127} (X^2 - 17^{2i+1})$ trên $\mathbb{F}_{3329}$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $(17^{2i+1})^{128} = (17^{128})^{2i+1} \equiv (-1)^{2i+1} = -1 \pmod{3329}$, mọi $17^{2i+1}$ đều là nghiệm của $Y^{128} + 1 = 0$ (với $Y = X^2$). Vì có đủ $128$ giá trị phân biệt đôi một, đa thức $Y^{128} + 1 = X^{256} + 1$ tách hoàn toàn thành $\prod_{i=0}^{127} (X^2 - 17^{2i+1})$!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng trong phép rút gọn $\mathbb{F}_p$ với $p = 2^k - c$ ($c$ nhỏ, ví dụ $k=255, c=19$), với mọi $T = T_{\text{low}} + 2^k T_{\text{high}}$ ta luôn có $T \equiv T_{\text{low}} + c \cdot T_{\text{high}} \pmod p$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $p = 2^k - c \implies 2^k \equiv c \pmod p$. Do đó $T = T_{\text{low}} + 2^k T_{\text{high}} \equiv T_{\text{low}} + c \cdot T_{\text{high}} \pmod p$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh góc nhìn **số học mô-đun** giữa ba thế hệ mật mã khoá công khai: **RSA** (Chương 09), **ECC Curve25519** (Chương 10) và **ML-KEM** (Chương 11/hậu lượng tử) về kích thước mô-đun và độ phức tạp tính toán cơ bản.

<details markdown="1">
<summary>Đáp án</summary>

RSA cần mô-đun hợp số cực lớn $2048$–$4096$ bit (phép toán $O(k^2)$ nặng) để chống sàng trường số (NFS). ECC Curve25519 chỉ cần trường nguyên tố $255$ bit ($p = 2^{255}-19$) nhờ độ khó $\sqrt{p}$ của bài toán logarit rời rạc tổng quát. ML-KEM dùng mô-đun rất nhỏ ($q = 3329$, chỉ $12$ bit!) trên đa thức bậc $256$, thực hiện nhân đa thức bằng NTT trong $O(n \log n)$ nên chạy nhanh hơn cả ECC lẫn RSA!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cơ chế **Biểu diễn Montgomery (Montgomery Multiplication)** cho phép thực hiện phép nhân mô-đun với bất kỳ mô-đun lẻ $N$ bất kỳ (như $n$ trong RSA) bằng phép dịch bit thay cho phép chia phần dư.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm chứng trong $\mathbb{F}_{3329}$ của ML-KEM rằng `pow(17, 128, 3329) == 3328` (tức $\equiv -1 \pmod{3329}$) và `pow(17, 256, 3329) == 1`.

<details markdown="1">
<summary>Đáp án</summary>

`pow(17, 128, 3329)` bằng `3328` ($\equiv -1$) và `pow(17, 256, 3329)` bằng `1`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Toàn bộ công cụ Chương 08 (Euclid, Fermat–Euler, CRT, Miller–Rabin, Trường hữu hạn, Thặng dư bậc hai) hội tụ trực tiếp trong RSA-CRT, Curve25519 và ML-KEM.
- Chọn cấu trúc mô-đun thông minh ($p = 2^{255}-19$, $q = 3329$) biến các phép toán lý thuyết thành mã nguồn hằng thời gian siêu nhanh.

</div>

## Tài liệu tham khảo

- D. J. Bernstein. "Curve25519: New Diffie-Hellman Speed Records", *PKC 2006*.
- NIST FIPS 203. *Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)*, 2024.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020.

---
layout: post
title: "Chuẩn ML-KEM (FIPS 203 / Kyber)"
chapter: '15'
order: 4
lang: vi
categories:
- chapter15
excerpt: "Cơ chế đóng gói khoá hậu lượng tử ML-KEM (FIPS 203), biến đổi Fujisaki–Okamoto (FO) đạt IND-CCA2, tham số thực tế và kỹ thuật nén Compress/Decompress."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả $3$ thuật toán của một **KEM**: `KeyGen`, `Encaps`, `Decaps`;
- giải thích cách **biến đổi Fujisaki–Okamoto (FO)** nâng K-PKE (IND-CPA) thành **ML-KEM (IND-CCA2)**;
- đọc và so sánh bảng thông số của **ML-KEM-512, ML-KEM-768, ML-KEM-1024**.

</div>

## Bài toán mở đầu

Sau $8$ năm đánh giá toàn cầu, tháng $8/2024$ NIST chính thức ban hành chuẩn **FIPS 203 (ML-KEM)**, kế thừa trực tiếp từ thuật toán **CRYSTALS-Kyber**, nhằm thay thế Diffie–Hellman / ECDH trong TLS, SSH, VPN và ứng dụng nhắn tin. Một điểm đáng ngạc nhiên là ML-KEM **không** hoạt động kiểu "gửi $g^a$, nhận $g^b$" mà là cơ chế **đóng gói khoá (Key Encapsulation Mechanism — KEM)**.

## Trực giác và Khám phá

Trong một **KEM**:
- Alice tạo cặp khoá `(ek, dk)` và gửi khoá công khai đóng gói `ek` cho Bob.
- Bob tự sinh một khoá bí mật ngẫu nhiên `K` dài $32$ byte, đóng gói nó thành bản mã `c`, và gửi `c` lại cho Alice.
- Alice mở gói `c` bằng `dk` để thu lại cùng khoá `K`.

Để chống tấn công chọn bản mã thích nghi (IND-CCA2), lúc mở gói Alice **giải mã ra bản rõ $m'$ rồi mã hoá lại** thành $c' = \mathrm{Enc}_{\mathrm{ek}}(m'; r')$. Nếu $c' \ne c$, bản mã đã bị kẻ tấn công chỉnh sửa — Alice **không báo lỗi mà âm thầm trả về một khoá giả ngẫu nhiên** (*implicit rejection*)!

## Định nghĩa và Kết quả chính

Mọi cấp độ ML-KEM đều dùng chung vành đa thức $R_q = \mathbb{Z}_{3329}[X]/(X^{256} + 1)$ và hàm nén mất mát có kiểm soát:

$$\mathrm{Compress}_q(x, d) = \left\lceil \frac{2^d}{q} x \right\rfloor \bmod 2^d, \qquad \mathrm{Decompress}_q(y, d) = \left\lceil \frac{q}{2^d} y \right\rfloor.$$

Mất mát nén giống như cộng thêm một ít nhiễu làm tròn nhỏ — hoàn toàn vô hại nhờ biên an toàn $q/4$ của Module-LWE, đồng thời giảm mạnh kích thước bản mã truyền qua mạng.

**Ba bộ tham số chuẩn FIPS 203:**

| Bộ tham số | Cấp NIST | $k$ | Khoá công khai `ek` | Bản mã `c` | Khoá bí mật `K` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ML-KEM-512** | Level 1 ($\approx$ AES-128) | $2$ | $800$ B | $768$ B | $32$ B |
| **ML-KEM-768** | Level 3 ($\approx$ AES-192) | $3$ | $1184$ B | $1088$ B | $32$ B |
| **ML-KEM-1024** | Level 5 ($\approx$ AES-256) | $4$ | $1568$ B | $1568$ B | $32$ B |

*(ML-KEM-768 là lựa chọn mặc định được khuyến nghị cho hầu hết hệ thống Internet, bao gồm TLS 1.3).*

## Ví dụ minh hoạ và Tính toán

Xét $q = 3329, d = 10$ ($2^{10} = 1024$). Nén hệ số $x = 1000$:

- $\mathrm{Compress}_{3329}(1000, 10) = \mathrm{round}(1000 \cdot 1024 / 3329) = \mathrm{round}(307{,}60) = 308$.
- $\mathrm{Decompress}_{3329}(308, 10) = \mathrm{round}(308 \cdot 3329 / 1024) = \mathrm{round}(1001{,}30) = 1001$.
- Sai số tuyệt đối chỉ là $|1000 - 1001| = 1 \le \lceil 3329 / 2048 \rceil = 2$, quá nhỏ so với biên giải mã $3329 / 4 \approx 832$.

## Ứng dụng

Với kích thước khoá + bản mã chỉ hơn **$2{,}2$ KB** (nhỏ hơn một gói tin TCP thứ hai) và tốc độ chỉ vài chục micro-giây trên CPU hiện đại, **ML-KEM-768** đã được triển khai thực tế trong **Chrome, Cloudflare, AWS KMS, Signal (PQXDH)** và **Apple iMessage (PQ3)**.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với **ML-KEM-768**, tổng dữ liệu gửi đi và nhận về trong một lượt bắt tay (chỉ tính `ek` + `c`) là bao nhiêu byte? Con số này lớn gấp khoảng bao nhiêu lần so với X25519 ($32 + 32 = 64$ byte)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Tổng là $1184 + 1088 = 2272$ byte, lớn gấp $2272 / 64 = 35{,}5$ lần so với X25519 (nhưng vẫn đủ nhỏ để truyền gọn trong $2$ gói tin MTU $1500$ byte).
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích vai trò của **từ chối ngầm (implicit rejection)** trong `ML-KEM.Decaps`: vì sao Alice trả về khoá giả $K_{\mathrm{rej}} = J(z \| c)$ thay vì ném ngoại lệ `"Invalid ciphertext"`?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Nó loại bỏ khả năng rò rỉ thông tin từ oracle lỗi (và đồng thời ngăn các tấn công kênh kề dựa trên hành vi dừng sớm), bảo đảm tính IND-CCA2 trong biến đổi Fujisaki–Okamoto.
</details>

### Bậc 3: Phân tích

Vì sao NIST quy định **không** nên kiểm tra `c` bằng phép so sánh dừng sớm (`memcmp`) trong `Decaps` mà bắt buộc dùng so sánh **hằng thời gian (constant-time)**?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
So sánh từng byte dừng sớm tạo kênh kề thời gian (timing side-channel), cho phép kẻ tấn công dò dần khoá bí mật qua hàng nghìn lần gửi bản mã biến dạng (như vụ tấn công KyberSlash).
</details>

### Bậc 4: Lập trình / Thực hành

Chạy `test_compress_decompress_bound` và `test_poly_mul_negacyclic` trong `labs/chapter15/test_lab15.py` để kiểm chứng sai số nén và phép nhân vành negacyclic.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Tất cả giá trị thử nghiệm đều cho sai số nằm chặt trong cận $\lfloor q/2^{d+1} \rfloor + 1$.
</details>

### Bậc 5: Khám phá mở rộng

So sánh **ML-KEM** với ứng cử viên hậu lượng tử dựa trên mã sửa sai **Classic McEliece**: vì sao Classic McEliece có bản mã cực nhỏ ($\sim 96$ B) nhưng vẫn khó thay thế ML-KEM trong TLS?

**Luyện tập thêm.**

1. Vì sao số nguyên tố $q = 3329$ thoả $3329 - 1 = 2^8 \cdot 13$ (chia hết cho $256$) lại quan trọng với NTT?
2. Kể tên 2 điểm khác biệt giữa **K-PKE** (IND-CPA) và **ML-KEM** (IND-CCA2).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **ML-KEM (FIPS 203)** là chuẩn đóng gói khoá hậu lượng tử dựa trên **Module-LWE** với $q = 3329, N = 256$.
- Biến đổi **Fujisaki–Okamoto** (mã hoá lại + implicit rejection) nâng độ an toàn lên **IND-CCA2**.
- **ML-KEM-768** (`ek = 1184` B, `c = 1088` B) là chuẩn mặc định thực tế cho kết nối Internet bảo mật.

</div>

## Tài liệu tham khảo

- NIST FIPS 203 (2024). *Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)*.
- Bos, J. et al. (2018). *CRYSTALS – Kyber: A CCA-Secure Module-Lattice-Based KEM*. IEEE EuroS&P.

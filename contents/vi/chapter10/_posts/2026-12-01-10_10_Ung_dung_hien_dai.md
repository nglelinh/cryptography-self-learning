---
layout: post
title: "Ứng dụng hiện đại: X.509/CA, SSH, JWT và RSA-KEM"
chapter: '10'
order: 10
lang: vi
categories:
- chapter10
excerpt: "Vai trò thực tế của RSA trong hạ tầng khoá công khai (X.509/CA), xác thực SSH, token JWT (RS256/PS256) và đóng gói khoá hiện đại RSA-KEM."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cách RSA vận hành trong hệ thống chứng chỉ số **X.509 / Certificate Authority (CA)**;
- phân biệt việc sử dụng RSA trong **SSH**, **JWT (`RS256` vs `PS256`)** và **mã hoá lai**;
- hiểu thiết kế của **RSA-KEM (ISO 18033-2 / RFC 5990)** — cách đóng gói khoá loại bỏ hoàn toàn padding phức tạp của OAEP và PKCS#1 v1.5.

</div>

## Bài toán mở đầu

Dù ECC (Ed25519, ECDSA P-256) ngày càng phổ biến nhờ kích thước khoá nhỏ và tốc độ ký nhanh, RSA vẫn đang bảo vệ hàng tỷ kết nối HTTPS, chứng chỉ gốc (Root CA), xác thực máy chủ SSH và phiên đăng nhập OAuth/OIDC mỗi ngày. Tuy nhiên, cách dùng RSA đúng chuẩn năm 2026 khác xa cách dùng ở thập niên 1990.

**Câu hỏi:** RSA đang nằm ở đâu trong kiến trúc bảo mật hiện đại, và **RSA-KEM** giải quyết dứt điểm bài toán mã hoá RSA như thế nào?

## Trực giác và Khám phá

1. **X.509 & Hạ tầng CA:** Phần lớn Root CA trên trình duyệt và hệ điều hành vẫn dùng RSA-$4096$ (hoặc RSA-$2048$ ở Intermediate CA) để ký chứng chỉ con. Lý do là **tốc độ xác minh chữ ký của RSA rất nhanh** (chỉ $17$ phép nhân với $e = 65537$), phù hợp cho hàng tỷ thiết bị khách kiểm tra chuỗi chứng chỉ.
2. **JWT & OIDC (`RS256` / `PS256`):** Khi nhà cung cấp danh tính (Google, Auth0, Keycloak) phát hành `id_token` dạng JWT, họ ký bằng khoá bí mật RSA và công bố khoá công khai qua endpoint `JWKS` để mọi microservice kiểm tra độc lập mà không cần chia sẻ khoá bí mật đối xứng.
3. **SSH (`rsa-sha2-256` / `rsa-sha2-512`):** Giao thức OpenSSH đã vô hiệu hoá thuật toán `ssh-rsa` cũ (dùng SHA-1) và chuyển sang RSA với SHA-256/SHA-512 (bên cạnh `ssh-ed25519`).
4. **RSA-KEM (Simple & Provably Secure):** Thay vì nhét thông điệp vào cấu trúc padding dễ sai sót, người gửi chọn ngẫu nhiên $r \in \{1, \dots, n-1\}$, gửi $c = r^e \bmod n$, rồi cả hai bên dùng $K = \mathsf{KDF}(r)$ làm khoá cho AES-GCM. Vì không giải mã ra "cấu trúc padding" nào cả, oracle giải mã không còn bất kỳ điều kiện hợp lệ nào để rò rỉ!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Cơ chế đóng gói khoá RSA-KEM — RFC 5990).** Cho khoá công khai $(n, e)$ và hàm dẫn xuất khoá $\mathsf{KDF}$:

- **$\mathsf{Encaps}(n, e)$:** Chọn ngẫu nhiên $r \xleftarrow{\$} \{0, 1, \dots, n-1\}$, tính bản đóng gói $c = r^e \bmod n$ và khoá đối xứng $K = \mathsf{KDF}(r)$. Trả về $(c, K)$.
- **$\mathsf{Decaps}(sk, c)$:** Tính $r = c^d \bmod n$ (bằng CRT-RSA) và trả về $K = \mathsf{KDF}(r)$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (An toàn IND-CCA2 của RSA-KEM).** Trong Mô hình Oracle Ngẫu nhiên, nếu Bài toán RSA là khó, thì RSA-KEM kết hợp với một hệ mã hoá đối xứng AEAD đạt an toàn **IND-CCA2** với chứng minh chặt, không cần bất kỳ giả thiết phụ hay padding phức tạp nào.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Quy trình lai RSA-KEM + AES-256-GCM).** Alice muốn gửi tệp lớn $M$ tới Bob có khoá RSA-$2048$ $(n, e)$:

1. Alice chọn ngẫu nhiên $r \in [0, n-1]$, tính $c_{\text{kem}} = r^e \bmod n$.
2. Alice dẫn xuất khoá $256$-bit: $K = \mathsf{HKDF\text{-}SHA256}(\text{salt}=\varnothing, \text{ikm}=r, \text{info}=\text{"rsa-kem"})$.
3. Alice mã hoá dữ liệu: $(c_{\text{data}}, \text{tag}) = \mathsf{AES\text{-}256\text{-}GCM}(K, \text{nonce}, M)$.
4. Bob nhận $(c_{\text{kem}}, \text{nonce}, c_{\text{data}}, \text{tag})$, tính $r = c_{\text{kem}}^d \bmod n$, dẫn xuất lại đúng $K$, rồi giải mã và xác thực `tag` của AES-GCM.

</div>

## Ứng dụng

| Hệ thống thực tế | Vai trò của RSA | Chuẩn / Tham số khuyến nghị |
| :--- | :--- | :--- |
| **X.509 / Web PKI** | Ký chứng chỉ Root CA & Intermediate CA | RSA-$2048$/$4096$, SHA-256/384, ưu tiên PSS |
| **OAuth 2.0 / OIDC (JWT)** | Ký xác thực token `RS256` / `PS256` | `PS256` (RSA-PSS + SHA-256), xoay khoá qua JWKS |
| **OpenSSH** | Xác thực người dùng & máy chủ | `rsa-sha2-256` / `rsa-sha2-512` (cấm `ssh-rsa` SHA-1) |
| **Mã hoá lai (Hybrid)** | Đóng gói khoá đối xứng | RSA-KEM hoặc RSA-OAEP-256 + AES-GCM |

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với khoá RSA-$2048$ ($e = 65537$) và một khoá ECDSA P-256: khi máy khách (trình duyệt) chỉ cần **xác minh** chữ ký của chứng chỉ CA, phép toán RSA cần bao nhiêu phép nhân modulo $2048$-bit?

<details markdown="1">
<summary>Đáp án</summary>

Vì $65537 = 2^{16} + 1$ ở dạng nhị phân chỉ có $2$ bit $1$ và độ dài $17$ bit, thuật toán bình phương và nhân chỉ cần $16$ phép bình phương + $1$ phép nhân = **$17$ phép nhân modulo $2048$-bit**.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong RSA-KEM không thể xảy ra tấn công padding oracle như Bleichenbacher hay Manger?

<details markdown="1">
<summary>Đáp án</summary>

Vì RSA-KEM không có cấu trúc padding để kiểm tra tính hợp lệ; mọi $c \in \mathbb{Z}/n\mathbb{Z}$ đều giải mã ra một $r$ và đi qua $\mathsf{KDF}(r)$ tạo thành khoá $K$, sau đó lớp AEAD (AES-GCM) sẽ kiểm tra thẻ xác thực `tag` trên toàn bộ thông điệp và từ chối mọi bản mã bị sửa đổi.

</details>

### Bậc 3: Phân tích và Chứng minh

Nếu một lập trình viên dùng RSA-KEM nhưng quên dùng $\mathsf{KDF}(r)$ mà lấy thẳng $256$ bit thấp của $r$ làm khoá AES, điều gì có thể sai?

<details markdown="1">
<summary>Đáp án</summary>

Kẻ tấn công có thể nhân $c$ với $2^e \bmod n$ làm biến đổi $r \to 2r \bmod n$ (dịch trái $1$ bit khi $2r < n$), tạo ra quan hệ bit giữa các khoá phiên (related-key). $\mathsf{KDF}$ (hàm băm) phá vỡ hoàn toàn cấu trúc đại số giữa $r$ và $2r$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi triển khai mới hoàn toàn một hệ thống xác thực API năm 2026 (không bị ràng buộc hệ thống cũ), nên chọn RSA-$2048$ (`PS256`) hay Ed25519 (`EdDSA`)? Phân tích đánh đổi về kích thước chữ ký, tốc độ ký và tốc độ xác minh.

<details markdown="1">
<summary>Đáp án</summary>

Nên chọn **Ed25519**: khoá công khai chỉ $32$ byte và chữ ký chỉ $64$ byte (so với $256$ byte của RSA-$2048$), tốc độ ký nhanh hơn RSA-$2048$ hàng chục lần và an toàn hơn trước lỗi chọn tham số. RSA chỉ nhỉnh hơn ở tốc độ **xác minh** khi $e=65537$ và ở tính tương thích rộng với thiết bị/HSM cũ.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chuẩn **Hybrid PQC** (kết hợp X25519 + ML-KEM trong TLS 1.3 và chữ ký kép trong X.509) để bảo vệ chứng chỉ RSA trước trường hợp "Harvest Now, Decrypt Later".

**Luyện tập thêm.** Viết hàm `rsa_kem_encaps(n, e)` và `rsa_kem_decaps(n, d, c)` ngắn gọn bằng Python kết hợp `hashlib.sha256` để sinh khoá $32$-byte.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- RSA vẫn giữ vai trò quan trọng trong chữ ký X.509/CA, JWT (`RS256`/`PS256`) và OpenSSH (`rsa-sha2-256/512`) nhờ tốc độ xác minh cực nhanh.
- RSA-KEM đơn giản hoá mã hoá lai bằng cách băm trực tiếp một số ngẫu nhiên $r$ qua $\mathsf{KDF}(r)$, đạt IND-CCA2 chặt mà không cần padding phức tạp.
- Hệ thống mới hiện đại ưu tiên Ed25519/ECDSA cho chữ ký và chuẩn bị lộ trình chuyển dịch sang mật mã hậu lượng tử.

</div>

## Tài liệu tham khảo

- RFC 5990, *Use of the RSA-KEM Key Transport Algorithm in the Cryptographic Message Syntax (CMS)*.
- RFC 7518, *JSON Web Algorithms (JWA)*.
- D. Boneh, V. Shoup, *A Graduate Course in Applied Cryptography*, Chapter 10 & 11.

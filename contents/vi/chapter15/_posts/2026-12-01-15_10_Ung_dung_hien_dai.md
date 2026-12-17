---
layout: post
title: "Ứng dụng hiện đại"
chapter: '15'
order: 10
lang: vi
categories:
- chapter15
excerpt: "Lộ trình di trú hậu lượng tử thực tế trên TLS 1.3, Signal PQXDH, Apple iMessage PQ3, SSH, CNSA 2.0 và danh mục kiểm tra cho kỹ sư."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- nhận diện các triển khai PQC thực tế đã chạy trên hàng tỷ thiết bị (**TLS 1.3, Signal PQXDH, iMessage PQ3, SSH**);
- lập **lộ trình di trú hậu lượng tử** theo mức độ ưu tiên HNDL và chuẩn **CNSA 2.0**;
- thực hành nguyên tắc **kiểm kê mật mã (cryptographic inventory)** cho tổ chức.

</div>

## Bài toán mở đầu

Mật mã hậu lượng tử không còn là câu chuyện của tương lai. Ngay lúc bạn đang đọc trang này, trình duyệt Chrome, dịch vụ CDN Cloudflare, ứng dụng nhắn tin Signal và iMessage đã tự động đàm phán khoá hậu lượng tử cho hàng tỷ phiên kết nối mỗi ngày. Vậy một kỹ sư hệ thống nên bắt đầu nâng cấp hạ tầng của mình từ đâu?

## Trực giác và Khám phá

Nguyên tắc vàng của di trú PQC là **ưu tiên theo tuổi thọ dữ liệu mật**: những dữ liệu cần giữ bí mật trong $10$–$20$ năm (hồ sơ y tế, bí mật thương mại, lưu lượng VPN) phải được bảo vệ bằng **hybrid KEM** ngay lập tức; sau đó mới nâng cấp dần chữ ký, chứng thư và hạ tầng PKI nội bộ.

## Định nghĩa và Kết quả chính

Các triển khai tiêu biểu đang vận hành:

| Hệ thống | Giao thức PQC | Cơ chế bảo vệ | Ý nghĩa thực tế |
| :--- | :--- | :--- | :--- |
| **TLS 1.3 (Chrome, Cloudflare)** | `X25519MLKEM768` | Hybrid KEM | Chống HNDL cho duyệt web & API |
| **Signal** | **PQXDH** | X25519 + ML-KEM-1024 | Nâng cấp X3DH cho tin nhắn E2EE |
| **Apple iMessage** | **PQ3** | P-256 + ML-KEM-1024 + rekeying | Bảo vệ cả quá khứ lẫn tương lai (post-compromise) |
| **OpenSSH** | `mlkem768x25519-sha256` | Hybrid KEX | Mặc định từ OpenSSH 9.9 / 10.0 |
| **CNSA 2.0 (Chính phủ Mỹ)** | ML-KEM-1024, ML-DSA-87, AES-256 | Thuần PQC cấp cao | Mốc chuyển đổi trọng yếu 2025–2035 |

**4 bước di trú PQC cho doanh nghiệp:**

1. **Kiểm kê mật mã (CBOM):** liệt kê mọi nơi đang dùng RSA, DH, ECC, AES-128, SHA-1.
2. **Bật hybrid KEM trước:** nâng cấp TLS 1.3, VPN, SSH lên `X25519MLKEM768` để chặn HNDL.
3. **Nâng cấp đối xứng:** chuẩn hoá sang `AES-256-GCM` / `ChaCha20-Poly1305` và `SHA-256/384`.
4. **Di trú chữ ký & PKI:** chuyển dần firmware, code signing và chứng thư nội bộ sang `ML-DSA` / `SLH-DSA`.

## Ví dụ minh hoạ và Tính toán

Một phiên kết nối SSH với `mlkem768x25519-sha256` chỉ thêm khoảng **$2{,}3$ KB** dữ liệu trao đổi khoá một lần duy nhất khi mở phiên, trong khi toàn bộ dữ liệu sau đó mã hoá bằng `AES-256-GCM` hoặc `ChaCha20-Poly1305` với chi phí **bằng không** so với trước.

## Ứng dụng

Việc kết thúc Chương 15 cũng khép lại hành trình của toàn khoá học: từ mã hoá cổ điển (Caesar, Vigenère), hệ mật đối xứng (AES, ChaCha20), hàm băm/AEAD, số học modulo, RSA, ECC, chữ ký số, giao thức TLS 1.3 / Signal, mật mã nâng cao (ZKP, MPC, FHE) cho tới **phòng tuyến hậu lượng tử** đang bảo vệ thế giới số hôm nay.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong lộ trình 4 bước di trú PQC, nếu một công ty chỉ có ngân sách nâng cấp 1 hệ thống trước tiên: (a) trang web tĩnh công khai hay (b) đường hầm VPN truyền hồ sơ khách hàng dài hạn — nên ưu tiên bên nào?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Nên ưu tiên **(b) đường hầm VPN truyền hồ sơ khách hàng dài hạn**, vì dữ liệu đó chịu rủi ro **HNDL** cao nhất.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích vì sao **Apple iMessage PQ3** không chỉ thêm ML-KEM ở bước khởi tạo phiên như PQXDH mà còn lặp lại thao tác đóng gói lại (periodic PQ rekeying).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Đóng gói lại định kỳ bằng khoá ML-KEM mới giúp đạt tính **tự phục hồi sau xâm nhập (post-compromise security)** ngay cả trước đối thủ lượng tử — tương đương cơ chế DH Ratchet của Signal.
</details>

### Bậc 3: Phân tích

Vì sao một số **thiết bị nhúng (IoT)** dùng chip vi điều khiển $8$-bit/$32$-bit giá rẻ gặp khó khăn khi chuyển thẳng sang ML-DSA-65 hay SLH-DSA-128s?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Do RAM/Flash hạn chế (chữ ký SLH-DSA nặng $7{,}8$ KB, ML-DSA cần vài chục KB bộ nhớ đệm để xử lý đa thức và từ chối lặp) và thời gian sống thiết bị kéo dài hàng chục năm không có OTA update.
</details>

### Bậc 4: Lập trình / Thực hành

Viết một bảng kiểm kê mật mã (CBOM) giả định cho một dịch vụ web nhỏ (TLS, JWT, DB encryption, Password hash, Code signing) và đề xuất thuật toán thay thế hậu lượng tử tương ứng cho từng mục.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
TLS KEX $\to$ `X25519MLKEM768`; JWT/Code signing $\to$ `ML-DSA-65` (hoặc hybrid); DB encryption $\to$ `AES-256-GCM`; Password hash $\to$ `Argon2id` (giữ nguyên, kháng Grover tốt).
</details>

### Bậc 5: Khám phá mở rộng

So sánh lộ trình **chuyển đổi thuần PQC** (CNSA 2.0) với **chuyển đổi lai (hybrid)** (IETF/ENISA) về độ phức tạp kỹ thuật, rủi ro lỗi triển khai và tính tương thích ngược.

**Luyện tập thêm.**

1. Vì sao `Argon2id` / `scrypt` hầu như không cần thay đổi gì khi đối mặt máy tính lượng tử?
2. Kể tên 3 chủ đề mật mã học nâng cao mà bạn muốn tiếp tục nghiên cứu sâu hơn sau khi hoàn thành khoá học này.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **X25519MLKEM768**, **PQXDH**, **PQ3** và **OpenSSH hybrid** đã đưa mật mã hậu lượng tử vào vận hành đại chúng.
- Thứ tự ưu tiên di trú: **kiểm kê CBOM $\to$ bật hybrid KEM chặn HNDL $\to$ AES-256/SHA-384 $\to$ di trú chữ ký/PKI**.
- Chúc mừng bạn đã hoàn tất **Chương 15** và toàn bộ chương trình tự học mật mã học!

</div>

## Tài liệu tham khảo

- Kret, E., & Schmidt, R. (2023). *The PQXDH Key Agreement Protocol*. Signal Specifications.
- Apple Security Engineering and Architecture (2024). *Blog: iMessage with PQ3*.
- NSA (2022). *Announcing the Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)*.

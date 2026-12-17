---
layout: post
title: "Bí mật tiến (Forward Secrecy) và Rủi ro 0-RTT"
chapter: '13'
order: 2
lang: vi
categories:
- chapter13
excerpt: "Bảo mật chuyển tiếp (Forward Secrecy) qua ECDHE tạm thời, cơ chế nối lại phiên PSK và dữ liệu sớm 0-RTT của TLS 1.3 cùng rủi ro tấn công phát lại (replay attack)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa và chứng minh vì sao **ECDHE tạm thời** đem lại **Bí mật tiến (Forward Secrecy — PFS)** còn RSA key transport thì không;
- mô tả cơ chế **0-RTT Early Data** dựa trên Pre-Shared Key (PSK) trong TLS 1.3;
- giải thích vì sao dữ liệu 0-RTT **không chống được tấn công phát lại (replay attack)** và quy tắc idempotent khi triển khai web.

</div>

## Bài toán mở đầu

Giả sử một cơ quan tình báo hoặc tin tặc kiên nhẫn **ghi lại toàn bộ lưu lượng HTTPS** ra vào máy chủ công ty bạn suốt $5$ năm (*Harvest Now, Decrypt Later*), chờ đến một ngày chiếm được ổ cứng chứa khoá bí mật dài hạn của chứng chỉ TLS. Với hệ thống có **Bí mật tiến (Forward Secrecy)**, $5$ năm dữ liệu đã thu thập đó vẫn mãi mãi là rác vô nghĩa. Ngược lại, với tính năng tăng tốc **0-RTT** trong TLS 1.3, người dùng có thể gửi HTTP request *ngay ở gói tin đầu tiên* mà không chờ bắt tay — nhưng cái giá là gì?

**Câu hỏi:** Cơ chế nào bảo vệ dữ liệu quá khứ khi khoá dài hạn bị lộ, và vì sao dữ liệu 0-RTT có thể bị kẻ tấn công phát lại?

## Trực giác và Khám phá

1. **Bí mật tiến (Forward Secrecy — PFS):** Trong TLS 1.3, khoá bí mật chứng chỉ (RSA/ECDSA) **chỉ dùng để ký** xác thực (`CertificateVerify`), tuyệt đối **không** dùng để mã hoá khoá phiên. Khoá phiên được sinh từ một cặp khoá tạm thời **ECDHE** $(x, g^x), (y, g^y)$ sống đúng bằng thời gian của phiên kết nối rồi bị xoá sạch khỏi RAM. Kể cả sau này kẻ tấn công có lấy được khoá chứng chỉ dài hạn, họ cũng không tính lại được $g^{xy}$!
2. **Dữ liệu sớm 0-RTT (Zero Round-Trip Time):** Khi trình duyệt quay lại một máy chủ đã từng kết nối, hai bên đã lưu sẵn một **PSK (Pre-Shared Key / Session Ticket)**. Ở lần kết nối lại, trình duyệt gửi ngay `ClientHello` **kèm luôn dữ liệu HTTP ứng dụng** được mã hoá bằng `early_secret = HKDF-Extract(0, PSK)` — đạt **0 vòng chờ**!
3. **Điểm yếu chí tử của 0-RTT (Replay Attack):** Vì thông điệp 0-RTT xuất phát *trước* khi server có cơ hội đóng góp bất kỳ số ngẫu nhiên mới (`ServerHello.random` / `key_share`) nào, kẻ tấn công đứng giữa chỉ cần **chụp nguyên gói tin `ClientHello + Early Data` và gửi lặp lại $10$ lần tới server**! Nếu gói đó là `POST /chuyen-tien?amount=100`, tài khoản nạn nhân sẽ bị trừ tiền $10$ lần dù kẻ tấn công không hề giải mã được nội dung!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Forward Secrecy — PFS).** Một giao thức trao đổi khoá có tính chất **Forward Secrecy** nếu việc kẻ tấn công chiếm đoạt toàn bộ khoá bí mật *dài hạn* của một hoặc cả hai bên sau khi phiên đã kết thúc vẫn không giúp khôi phục khoá phiên của bất kỳ phiên nào trong quá khứ.

</div>

<div class="textbook-statement" markdown="1">

**So sánh bảo mật 1-RTT vs 0-RTT trong TLS 1.3:**

| Tính chất | Bắt tay 1-RTT | Dữ liệu sớm 0-RTT (PSK) |
| :--- | :--- | :--- |
| Độ trễ gửi request đầu | $1$ RTT | $0$ RTT |
| Bí mật tiến (PFS) | **Có đầy đủ** (nhờ ECDHE) | Chỉ có nếu xoay vòng/xoá PSK kịp thời |
| Kháng phát lại (Anti-Replay) | **Có đầy đủ** (fresh server random) | **KHÔNG** (phải tự phòng vệ ở tầng ứng dụng) |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Quy tắc an toàn cho 0-RTT trên REST API).**
- **Được phép gửi qua 0-RTT:** Các truy vấn **idempotent** (thực hiện lặp lại nhiều lần không thay đổi trạng thái hệ thống), ví dụ `GET /trang-chu`, `GET /style.css`, `GET /api/tin-tuc`.
- **Tuyệt đối CẤM gửi qua 0-RTT:** Các yêu cầu thay đổi trạng thái (`POST /thanh-toan`, `DELETE /tai-khoan`, `POST /mua-hang`). Nếu server nhận được request không idempotent qua 0-RTT, HTTP/2 & HTTP/3 định nghĩa mã lỗi **`425 Too Early`** để buộc trình duyệt chờ hoàn tất bắt tay 1-RTT rồi mới gửi lại!

</div>

## Ứng dụng

Các mạng CDN lớn (Cloudflare, Fastly) bật 0-RTT mặc định cho tài nguyên tĩnh `GET` và kết hợp ba lớp giảm thiểu phát lại (**RFC 8446 Section 8**): (1) chỉ cho dùng ticket $1$ lần (**Single-use tickets**), (2) kiểm tra độ lệch thời gian **obfuscated ticket age** trong cửa sổ vài giây, và (3) lưu bộ lọc **Strike Register / Bloom Filter** phát hiện `ClientHello` trùng lặp trên từng PoP.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Nếu một server TLS có $10$ triệu phiên mỗi ngày và mỗi khoá phiên ECDHE bị xoá sau khi kết thúc, kẻ tấn công đánh cắp được khoá bí mật chứng chỉ RSA-$2048$ của server vào cuối năm sẽ giải mã được bao nhiêu phiên trong $10$ triệu phiên đó?

<details markdown="1">
<summary>Đáp án</summary>

**$0$ phiên.** Vì khoá chứng chỉ chỉ dùng để ký xác thực (`CertificateVerify`), còn khoá phiên được tạo từ các cặp khoá tạm ECDHE đã bị huỷ khỏi RAM.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao **0-RTT** trong TLS 1.3 không thể đạt tính chất chống phát lại (anti-replay) chỉ bằng thuật toán mật mã phía máy khách?

<details markdown="1">
<summary>Đáp án</summary>

Vì phía server chưa gửi bất kỳ thông tin tươi mới (fresh nonce / server random / DH share) nào trước khi client gửi gói tin 0-RTT đầu tiên. Server chỉ có thể chống phát lại bằng cách lưu trạng thái (single-use ticket / strike register) để phát hiện gói trùng.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao một hệ thống chạy **nhiều máy chủ cân bằng tải (multi-PoP / anycast)** rất khó dùng bộ lọc Strike Register toàn cầu để chặn tuyệt đối tấn công phát lại 0-RTT.

<details markdown="1">
<summary>Đáp án</summary>

Kẻ tấn công có thể phát lại gói `ClientHello + Early Data` tới **hai trung tâm dữ liệu (PoP) khác nhau** ở hai quốc gia cùng một lúc. Đồng bộ hoá danh sách ticket đã dùng theo thời gian thực trên toàn cầu nhanh hơn tốc độ ánh sáng là bất khả thi — nên tầng ứng dụng vẫn phải dựa vào tính **idempotent** và mã `425 Too Early`.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Phân biệt **Session Ticket PSK không kèm DHE** (`psk_ke`) và **PSK kèm DHE** (`psk_dhe_ke`) trong TLS 1.3: vì sao chuẩn khuyến nghị luôn dùng `psk_dhe_ke`?

<details markdown="1">
<summary>Đáp án</summary>

`psk_ke` dẫn xuất lại khoá phiên chỉ từ khoá vé `PSK` cũ nên nếu `STEKey` (Session Ticket Encryption Key) của server bị lộ, mọi phiên nối lại đều mất Forward Secrecy. `psk_dhe_ke` trộn thêm một cặp ECDHE tươi mới vào lịch khoá, đảm bảo Forward Secrecy đầy đủ cho dữ liệu 1-RTT kể cả khi `STEKey` bị lộ.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chuẩn **RFC 8470 (Using Early Data in HTTP)** mô tả header `Early-Data: 1` và mã trạng thái HTTP `425 Too Early`.

**Luyện tập thêm.** Kiểm tra thời gian xoay vòng **Session Ticket Encryption Key (STEKey)** được khuyến nghị trong cấu hình Nginx / HAProxy / Caddy để duy trì Forward Secrecy cho phiên nối lại.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Forward Secrecy (PFS)** được bảo đảm nhờ ECDHE tạm thời; khoá dài hạn chỉ dùng để ký xác thực.
- **0-RTT** giúp gửi dữ liệu ngay ở gói đầu tiên bằng PSK nhưng **không kháng tấn công phát lại**.
- Chỉ gửi request **idempotent** (`GET` an toàn) qua 0-RTT và trả **`425 Too Early`** cho request nhạy cảm.

</div>

## Tài liệu tham khảo

- RFC 8446 (TLS 1.3, Section 2.3 & Section 8) và RFC 8470 (`425 Too Early`).

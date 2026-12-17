---
layout: post
title: "TLS 1.3: Bắt tay 1-RTT và Lịch khoá HKDF"
chapter: '13'
order: 1
lang: vi
categories:
- chapter13
excerpt: "Cấu trúc bắt tay 1-RTT tối giản của TLS 1.3 (RFC 8446), lý do loại bỏ RSA key transport / CBC / SHA-1, và lịch khoá phân tầng dựa trên HKDF (Early, Handshake, Master Secret)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- vẽ và giải thích luồng bắt tay **1-RTT** của **TLS 1.3 (RFC 8446)** từ `ClientHello` đến dữ liệu ứng dụng;
- mô tả ba tầng của **lịch khoá HKDF** (`Early Secret`, `Handshake Secret`, `Master Secret`) và vai trò của **transcript hash**;
- giải thích vì sao TLS 1.3 mã hoá cả chứng chỉ server (`Certificate`) và loại bỏ hoàn toàn các thuật toán cũ không an toàn.

</div>

## Bài toán mở đầu

Mỗi lần mở một trang web HTTPS, trình duyệt phải thiết lập một kênh mật mã hai chiều an toàn trên mạng Internet đầy rẫy kẻ nghe lén và tấn công đứng giữa (MITM). Trong TLS 1.2, quá trình bắt tay cần $2$ vòng mạng (**2-RTT**), gửi chứng chỉ ở dạng rõ (lộ danh tính người dùng đang truy cập), và còn giữ hàng chục bộ mã yếu từ thập niên 1990. **TLS 1.3 (RFC 8446, 2018)** được thiết kế lại gần như từ đầu để vừa **nhanh hơn** (**1-RTT**) vừa **an toàn hơn theo chuẩn chứng minh mật mã**.

**Câu hỏi:** TLS 1.3 cắt giảm một vòng mạng mà không hy sinh tính bảo mật bằng cách nào, và lịch khoá HKDF ràng buộc toàn bộ cuộc bắt tay vào khoá phiên ra sao?

## Trực giác và Khám phá

1. **Bắt tay 1-RTT ("đoán trước" `key_share`):** Thay vì chờ server trả lời rồi mới trao đổi tham số Diffie–Hellman như TLS 1.2, trình duyệt **gửi luôn khoá công khai ECDHE tạm thời** (thường là `X25519` hoặc lai `X25519MLKEM768`) ngay trong thông điệp `ClientHello` đầu tiên! Nhờ đó ngay khi server nhận `ClientHello`, server có thể tính ngay bí mật chung `DHE` và mã hoá toàn bộ các thông điệp còn lại (`EncryptedExtensions`, `Certificate`, `CertificateVerify`, `Finished`).
2. **Lịch khoá HKDF ba tầng:** TLS 1.3 dùng cặp hàm `HKDF-Extract(salt, ikm)` và `HKDF-Expand-Label(secret, label, hash(transcript), len)` đi qua ba mốc rõ ràng:
   - `Early Secret`: dùng cho PSK / 0-RTT (nếu không có PSK thì `ikm = 0`).
   - `Handshake Secret`: trộn thêm `DHE` $\to$ sinh khoá mã hoá riêng cho phần bắt tay (`c hs traffic`, `s hs traffic`).
   - `Master Secret`: sinh khoá mã hoá dữ liệu ứng dụng (`c ap traffic`, `s ap traffic`).
3. **Ràng buộc toàn vẹn Transcript:** Mọi khoá dẫn xuất đều phụ thuộc vào `Hash(ClientHello || ServerHello || ...)` $\implies$ nếu kẻ tấn công sửa dù chỉ $1$ bit ở bất kỳ thông điệp bắt tay nào, hai bên sẽ tính ra hai khoá hoàn toàn khác nhau và thông điệp `Finished` (HMAC) sẽ thất bại ngay lập tức!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Luồng bắt tay 1-RTT của TLS 1.3).**

1. **Client $\to$ Server:** `ClientHello` (danh sách cipher AEAD, `supported_versions = TLS 1.3`, `key_share = g^x`).
2. **Server $\to$ Client:** `ServerHello` (chọn cipher, `key_share = g^y`), tiếp theo đã **mã hoá bằng khoá Handshake**: `{EncryptedExtensions}`, `{Certificate}`, `{CertificateVerify}` (chữ ký server lên `transcript`), `{Finished}`.
3. **Client $\to$ Server:** `{Finished}` (được mã hoá bằng khoá Handshake), rồi ngay lập tức gửi `[Application Data]` mã hoá bằng khoá Master!

</div>

<div class="textbook-statement" markdown="1">

**Cấu trúc lịch khoá HKDF trong TLS 1.3:**

$$
\text{Early} = \mathsf{Extract}(0, \text{PSK}), \quad
\text{HS} = \mathsf{Extract}(\mathsf{Derive}(\text{Early}, \text{"derived"}), \text{DHE}), \quad
\text{Master} = \mathsf{Extract}(\mathsf{Derive}(\text{HS}, \text{"derived"}), 0).
$$

Từ mỗi bí mật traffic (`c_ap_traffic`, `s_ap_traffic`), TLS 1.3 tách khoá AEAD và IV riêng bằng `HKDF-Expand-Label` với nhãn `"key"` và `"iv"`.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Phát hiện tấn công sửa đổi Cipher Suite).** Giả sử kẻ tấn công MITM sửa trường `cipher_suites` trong `ClientHello` từ `TLS_AES_256_GCM_SHA384` xuống bộ yếu hơn. Dù `ServerHello` có chấp nhận, phía server và client tính `transcript_hash = SHA256(ClientHello || ServerHello || ...)` ra **hai giá trị khác nhau**. Do đó cả khoá `c_hs_traffic` lẫn thẻ MAC trong thông điệp `Finished` đều không khớp $\implies$ phiên kết nối bị ngắt ngay lập tức!

</div>

## Ứng dụng

**TLS 1.3** là giao thức nền của gần như toàn bộ Internet hiện đại: HTTPS (HTTP/2 & HTTP/3), API ngân hàng, DNS-over-HTTPS (DoH), SMTP/IMAP bảo mật và các đường hầm bảo mật microservice. TLS 1.3 chỉ giữ lại $5$ bộ mã AEAD (AES-128-GCM, AES-256-GCM, ChaCha20-Poly1305, v.v.), loại bỏ hoàn toàn CBC, RC4, MD5, SHA-1, nén TLS và trao đổi khoá RSA tĩnh.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong TLS 1.3 với `TLS_AES_128_GCM_SHA256`, khoá AEAD (`key`) dài bao nhiêu byte và vector khởi tạo (`iv`) dài bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

`key` dài $16$ byte ($128$ bit) và `iv` dài $12$ byte ($96$ bit, chuẩn GCM nonce). Mỗi record thứ `seq` dùng nonce là `iv XOR seq`.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao TLS 1.3 chỉ gửi `Certificate` sau khi đã hoàn tất tính toán `Handshake Secret`, trong khi TLS 1.2 gửi `Certificate` ở dạng rõ?

<details markdown="1">
<summary>Đáp án</summary>

Vì gửi `key_share` ngay trong `ClientHello`/`ServerHello` cho phép hai bên thiết lập khoá mã hoá Handshake sớm. Mã hoá `Certificate` giúp ẩn danh tính chứng chỉ (và client certificate trong mTLS) khỏi kẻ nghe lén thụ động trên mạng.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vai trò riêng biệt của `CertificateVerify` và `Finished` trong TLS 1.3: vì sao chỉ có một trong hai thông điệp này là không đủ?

<details markdown="1">
<summary>Đáp án</summary>

`CertificateVerify` là chữ ký số bất đối xứng chứng minh server thực sự giữ **khoá bí mật của chứng chỉ X.509** (xác thực danh tính). `Finished` là mã HMAC đối xứng bằng khoá Handshake chứng minh hai bên có **cùng bí mật ECDHE** và **cùng transcript**. Nếu thiếu `CertificateVerify`, kẻ tấn công MITM có thể tự tạo `DHE` của riêng mình và gửi `Certificate` ăn cắp kèm `Finished` hợp lệ.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu trình duyệt "đoán" gửi `key_share = X25519` trong `ClientHello` nhưng một máy chủ doanh nghiệp chỉ hỗ trợ `P-256`, TLS 1.3 xử lý ra sao? Khi đó độ trễ bắt tay là mấy RTT?

<details markdown="1">
<summary>Đáp án</summary>

Server trả về thông điệp `HelloRetryRequest` (chỉ rõ yêu cầu `P-256`), trình duyệt gửi lại `ClientHello` mới có `key_share = P-256`. Tổng độ trễ tăng lên **2-RTT** (tương đương TLS 1.2) nhưng chỉ xảy ra trong trường hợp hiếm gặp này.

</details>

### Bậc 5: Khám phá mở rộng

Chạy `test_tls13_key_schedule()` trong `labs/chapter13/test_lab13.py` và kiểm chứng với Tab 1 của Minh hoạ tương tác ở Bài 8: thay đổi đúng $1$ ký tự trong `full_transcript` và quan sát sự thay đổi của `c_ap_traffic` trong khi `c_hs_traffic` giữ nguyên.

**Luyện tập thêm.** Kiểm tra một phiên TLS 1.3 thực tế bằng lệnh `openssl s_client -connect cloudflare.com:443 -tls1_3`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- TLS 1.3 đạt bắt tay **1-RTT** bằng cách gửi `key_share` ngay trong `ClientHello`, mã hoá chứng chỉ và loại bỏ toàn bộ thuật toán cũ yếu.
- Lịch khoá HKDF ba tầng (`Early` $\to$ `Handshake` $\to$ `Master`) luôn băm kèm `transcript_hash` để chặn sửa đổi bắt tay.
- `CertificateVerify` xác thực danh tính khoá công khai; `Finished` xác thực khoá phiên và toàn vẹn lịch sử bắt tay.

</div>

## Tài liệu tham khảo

- E. Rescorla, *The Transport Layer Security (TLS) Protocol Version 1.3*, RFC 8446, 2018.
- K. Bhargavan et al., *Formal Verification of TLS 1.3*, IEEE S&P 2017.

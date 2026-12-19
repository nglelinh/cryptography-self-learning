---
layout: post
title: "Giao thức SSH: Kiến trúc KEX, Host Key và Xác thực"
chapter: '13'
order: 5
lang: vi
categories:
- chapter13
excerpt: "Ba tầng kiến trúc của SSHv2 (Transport, User Auth, Connection), mô hình tin cậy TOFU với known_hosts, các loại khoá xác thực và phòng chống tấn công Terrapin (2023)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả $3$ tầng của giao thức **SSHv2 (RFC 4251–4254)**: Transport, User Authentication và Connection;
- phân biệt mô hình **TOFU (Trust On First Use)** qua `known_hosts` của SSH với mô hình **Web PKI (CA)** của TLS;
- giải thích cơ chế xác thực khoá công khai (`~/.ssh/authorized_keys`) và lỗ hổng cắt gói tin **Terrapin (2023)**.

</div>

## Bài toán mở đầu

Mỗi ngày kỹ sư hệ thống gõ `ssh user@server` để quản trị máy chủ từ xa. Lần đầu kết nối, màn hình hỏi *"The authenticity of host can't be established. Are you sure you want to continue connecting (yes/no)?"*. Sau khi gõ `yes`, các lần sau không bao giờ hỏi lại — nhưng nếu một ngày máy chủ đổi khoá, SSH lập tức hiện cảnh báo đỏ rực **`WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!`**.

**Câu hỏi:** Tại sao SSH không dùng chứng chỉ X.509/CA giống HTTPS, và ba tầng bên trong một kết nối SSH phối hợp như thế nào?

## Trực giác và Khám phá

1. **Ba tầng của SSHv2:**
   - **Transport Layer (RFC 4253):** Thương lượng thuật toán, trao đổi khoá ECDHE (mặc định `sntrup761x25519` hoặc `mlkem768x25519` / `curve25519-sha256`), xác thực máy chủ qua **Host Key** và mã hoá đường hầm (thường `chacha20-poly1305@openssh.com` hoặc `aes256-gcm@openssh.com`).
   - **User Authentication Layer (RFC 4252):** Xác thực danh tính *người dùng* qua đường hầm đã mã hoá (ưu tiên `publickey` bằng `Ed25519` ký lên `session_id`, tránh dùng mật khẩu).
   - **Connection Layer (RFC 4254):** Ghép kênh (multiplex) nhiều terminal, truyền file (`sftp`/`scp`), chuyển tiếp cổng (**SSH Port Forwarding** `-L`/`-R`) bên trong cùng $1$ kết nối TCP.
2. **Mô hình tin cậy TOFU (Trust On First Use):** Khác với hàng triệu website công cộng cần CA, máy chủ SSH nội bộ/cloud không có tên miền công khai. SSH lưu vân tay (`SHA256:...`) của Host Key vào `~/.ssh/known_hosts` ở lần đầu và kiểm tra khớp ở mọi lần sau. (Doanh nghiệp lớn có thể dùng **OpenSSH CA Certificates** nhẹ hơn rất nhiều so với X.509!).

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**So sánh SSH TOFU vs TLS Web PKI:**

| Tiêu chí | SSH (TOFU + `known_hosts`) | TLS (Web PKI / X.509) |
| :--- | :--- | :--- |
| Bên tin cậy ban đầu | Chính người dùng ở lần kết nối đầu | Hàng trăm Root CA trong Trust Store |
| Quản lý danh tính quy mô lớn | **OpenSSH CA** (`@cert-authority`) | Chứng chỉ X.509 + ACME |
| Xác thực client | **Mặc định** (`publickey` Ed25519) | Tuỳ chọn (mTLS) |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Tấn công Terrapin — CVE-2023-48795).** Tháng 12/2023, các nhà nghiên cứu công bố **Terrapin**: khi SSH chuyển từ gói rõ sang gói mã hoá ở cuối quá trình bắt tay (`NEWKEYS`), bộ đếm số thứ tự gói tin (`seq_nr`) vẫn tiếp tục chạy. Kẻ tấn công MITM chèn một gói tin `SSH_MSG_IGNORE` giả ngay trước `NEWKEYS`, làm lệch `seq_nr` đi $1$ — khiến client bỏ qua gói `EXT_INFO` đầu tiên của server (gói đàm phán bảo vệ chống dò thời gian gõ phím!) mà vẫn qua được kiểm tra toàn vẹn. Giải pháp là bật chế độ **Strict KEX** (reset `seq_nr = 0` khi gặp `NEWKEYS`).

</div>

## Ứng dụng

OpenSSH bảo vệ quản trị máy chủ Linux/Cloud, Git over SSH, CI/CD runner và đường hầm truy cập nội bộ. Thực hành tốt nhất hiện nay là: dùng khoá `ssh-keygen -t ed25519`, tắt đăng nhập mật khẩu (`PasswordAuthentication no`), bật **Strict KEX** (OpenSSH $\ge 9.6$), và ưu tiên **SSH Certificate Authority** (cấp chứng chỉ SSH ngắn hạn $8$ giờ) trong tổ chức lớn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Tại sao trong bước `User Authentication` của SSH, khi client dùng khoá `Ed25519`, client lại ký lên `session_id` (lấy từ `exchange hash H` của tầng Transport) chứ không chỉ ký lên một chuỗi cố định `"hello"`?

<details markdown="1">
<summary>Đáp án</summary>

Ký lên `session_id` ràng buộc chữ ký xác thực người dùng vào **đúng phiên mật mã hiện tại**, chặn hoàn toàn tấn công phát lại (replay attack) và chuyển tiếp xác thực sang phiên khác.

</details>

### Bậc 2: Hiểu khái niệm

So sánh rủi ro của mô hình **TOFU (`known_hosts`)** so với **Web PKI** khi có kẻ tấn công MITM ngay ở *lần kết nối đầu tiên*.

<details markdown="1">
<summary>Đáp án</summary>

TOFU dễ bị tấn công ở đúng lần kết nối đầu tiên (nếu người dùng nhấn `yes` mù quáng không kiểm tra vân tay SHA-256 trên console nhà cung cấp đám mây). Tuy nhiên sau lần đầu, nếu kẻ tấn công không đánh cắp được `known_hosts`, TOFU lại an toàn hơn Web PKI trước trường hợp một CA lạ bị hack.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao cơ chế **Strict KEX** (reset `seq_nr = 0` tại `NEWKEYS` và cấm gói thừa như `SSH_MSG_IGNORE` trong lúc KEX) triệt tiêu hoàn toàn tấn công **Terrapin (2023)**.

<details markdown="1">
<summary>Đáp án</summary>

Terrapin dựa vào khả năng chèn/xoá gói trong giai đoạn KEX chưa mã hoá để làm lệch `seq_nr` của gói `EXT_INFO` ngay sau `NEWKEYS`. Strict KEX cấm mọi gói không mong đợi trong KEX và đặt lại `seq_nr = 0` ngay tại `NEWKEYS`, nên mọi sự lệch pha đều làm ngắt kết nối tức thì.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Phân tích vì sao **OpenSSH Certificates** (cấp hạn $8$ giờ) an toàn và dễ vận hành hơn nhiều so với sao chép thủ công `~/.ssh/authorized_keys` lên $500$ máy chủ.

<details markdown="1">
<summary>Đáp án</summary>

Với `authorized_keys`, mỗi khi nhân viên nghỉ việc hoặc thêm máy mới phải cập nhật cả $500$ máy chủ. Với **OpenSSH CA**, máy chủ chỉ tin duy nhất $1$ khoá công khai của CA (`TrustedUserCAKeys`); nhân viên nhận chứng chỉ ngắn hạn $8$ giờ qua SSO — hết giờ chứng chỉ tự hết hiệu lực mà không cần đụng vào bất kỳ máy chủ nào!

</details>

### Bậc 5: Khám phá mở rộng

Kiểm tra các thuật toán trao đổi khoá và mã hoá mà phiên SSH hiện đại trên máy bạn hỗ trợ bằng lệnh `ssh -Q kex` và `ssh -Q cipher`.

**Luyện tập thêm.** Đọc mô tả ngắn gọn về **SSH Agent Forwarding** và lý do tuỳ chọn `-A` bị cảnh báo nguy hiểm khi nối vào máy chủ không tin cậy.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- SSHv2 gồm $3$ tầng: **Transport** (KEX + Host Key), **User Auth** (publickey) và **Connection** (multiplexing).
- **TOFU** (`known_hosts`) đơn giản cho cá nhân; **OpenSSH CA** với chứng chỉ ngắn hạn tối ưu cho doanh nghiệp.
- OpenSSH hiện đại mặc định trao đổi khoá lai hậu lượng tử và **Strict KEX** (chống Terrapin 2023).

</div>

## Tài liệu tham khảo

- RFC 4251–4254 (SSHv2 Architecture).
- F. Bäumer, M. Brinkmann, J. Schwenk, *Terrapin Attack: Breaking SSH Channel Integrity by Sequence Number Manipulation*, USENIX Security 2024.

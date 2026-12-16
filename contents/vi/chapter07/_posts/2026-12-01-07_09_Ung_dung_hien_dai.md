---
layout: post
title: "Ứng dụng hiện đại: Git, Certificate Transparency, Password Storage và Signal HKDF"
chapter: '07'
order: 9
lang: vi
categories:
- chapter07
excerpt: "Cách hàm băm, cây Merkle, Argon2id và HKDF vận hành cùng lúc trong Git, nhật ký Certificate Transparency, xác thực mật khẩu và giao thức Double Ratchet của Signal."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích mô hình lưu trữ định địa chỉ theo nội dung (content-addressed storage) trong Git và lý do Git chuyển dịch sang SHA-256;
- mô tả cách Certificate Transparency (CT) kết hợp cây Merkle và SCT chống CA cấp nhầm/cấp lén chứng chỉ;
- giải thích chuỗi băm KDF (`KDF Chain` dùng HKDF) tạo **bí mật chuyển tiếp** và **tự phục hồi sau lộ khoá** trong Signal Double Ratchet.

</div>

## Bài toán mở đầu

Mỗi công cụ bạn dùng hằng ngày từ lập trình đến nhắn tin đều đứng trên bốn trụ cột của Chương 07: **Git** dùng hàm băm làm định danh mọi dòng mã nguồn; **trình duyệt web** dùng cây Merkle kiểm tra xem có ai cấp lén chứng chỉ giả mạo tên miền của bạn không; **hệ thống đăng nhập** dùng Argon2id bảo vệ mật khẩu; và **Signal** dùng HKDF xoay khoá sau từng tin nhắn.

**Câu hỏi:** Bốn nguyên thuỷ của Chương 07 (hàm băm, cây Merkle, Argon2id, HKDF) được lắp ghép cụ thể vào bốn hệ thống thực tế này như thế nào?

## Trực giác và Khám phá

### Git và lưu trữ định địa chỉ theo nội dung

Trong Git, mọi tệp (`blob`), thư mục (`tree`) và `commit` đều được định danh bằng mã băm của chính nội dung nó (kèm tiền tố loại + kích thước như `"commit 215\x00..."`), tạo thành một đồ thị không chu trình có hướng (Merkle DAG). Chỉ cần biết mã băm `commit` mới nhất, toàn bộ lịch sử mã nguồn đều được bảo vệ toàn vẹn! Sau SHAttered (2017), Git bổ sung lớp phát hiện đụng độ và hỗ trợ kho lưu trữ **SHA-256** (`git init --object-format=sha256`).

### Certificate Transparency (CT) và cây Merkle chỉ-thêm

Trước đây, một tổ chức cấp chứng chỉ (CA) bị xâm nhập có thể cấp lén một chứng chỉ hợp lệ cho `google.com` mà chủ sở hữu tên miền không hề hay biết. **Certificate Transparency** buộc mọi chứng chỉ HTTPS công khai phải được ghi vào các nhật ký cây Merkle chỉ-thêm (append-only): trình duyệt đòi hỏi **SCT (Signed Certificate Timestamp)** kèm chứng minh thành viên Merkle để tin cậy chứng chỉ, giúp chủ tên miền phát hiện tức thì mọi chứng chỉ giả.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Chuỗi KDF (HKDF Ratchet) trong Signal Double Ratchet.**
Mỗi khi gửi hoặc nhận một tin nhắn, Signal chạy một bước HKDF trên **Chain Key** $CK_i$:

$$
(CK_{i+1},\, MK_i) = \mathrm{HKDF}(CK_i,\, \text{hằng số})
$$

trong đó $MK_i$ dùng để mã hoá đúng một tin nhắn rồi **xoá ngay**, còn $CK_i$ bị ghi đè bởi $CK_{i+1}$. Vì HKDF là hàm một chiều, kẻ tấn công đánh cắp được $CK_{10}$ cũng không thể tính ngược lại $MK_0, \dots, MK_9$ (bí mật chuyển tiếp), và ngay ở lần trao đổi Diffie–Hellman tiếp theo (Root Ratchet), $CK$ được trộn thêm entropy mới giúp **tự phục hồi (post-compromise security)**!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cách Git tính mã băm một tệp).** Với tệp chứa đúng chữ `"hello\n"` (6 byte), Git không băm thẳng `b"hello\n"` mà gắn tiêu đề phân tách miền `b"blob 6\x00hello\n"`:

$$
\mathrm{SHA1}(\text{"blob 6\textbackslash x00hello\textbackslash n"}) = \text{ce013625030ba8dba906f756967f9e9ca394464a} .
$$

Tương tự ở định dạng mới `--object-format=sha256`, Git thay SHA-1 bằng SHA-256 trên cùng chuỗi tiêu đề đó.
</div>

## Ứng dụng

- **Xác thực người dùng chuẩn mực:** Kết hợp `Argon2id` (lưu password hash) + `HMAC-SHA256` / `AES-GCM` (phiên/cookie) + `HKDF` (dẫn xuất khoá API/mã hoá đầu cuối).
- **Chuỗi cung ứng phần mềm (Sigstore / Rekor):** Sử dụng chính mô hình cây Merkle của Certificate Transparency để ghi nhật ký bất biến mọi chữ ký số cho gói phần mềm npm, PyPI và container Docker.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một kho lưu trữ dùng `git init --object-format=sha256`, mã băm nhận diện mỗi `commit` dài bao nhiêu ký tự hệ thập lục phân (hex), so với 40 ký tự hex của Git SHA-1 truyền thống?

<details markdown="1">
<summary>Đáp án</summary>

SHA-256 dài $256$ bit $= 32$ byte $= 64$ ký tự hex (gấp $1{,}6$ lần 40 ký tự hex của SHA-1).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong Git, việc gắn tiền tố `"blob <kích thước>\x00"` hoặc `"commit <kích thước>\x00"` vào trước nội dung khi băm lại đóng vai trò tương tự byte `0x00`/`0x01` trong cây Merkle chuẩn?

<details markdown="1">
<summary>Đáp án</summary>

Đó chính là **phân tách miền (domain separation)**: bảo đảm một tệp `blob` chứa nội dung trông giống hệt một đối tượng `commit` không bao giờ có cùng mã băm với đối tượng `commit` thật.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong chuỗi KDF của Signal ($CK_{i+1}, MK_i = \mathrm{HKDF}(CK_i, \text{const})$), giả sử điện thoại của An bị nhiễm mã độc đọc trộm được $CK_{50}$ tại thời điểm $t = 50$. Tại sao kẻ tấn công không thể giải mã tin nhắn thứ $49$ (dùng $MK_{49}$), nhưng *có thể* giải mã tin nhắn thứ $51$ cho tới khi có bước xoay Diffie–Hellman mới?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\mathrm{HKDF}$ (dựa trên HMAC-SHA256) là hàm một chiều, từ $CK_{50}$ không thể đảo ngược để tìm $CK_{49}$ hay $MK_{49}$ (bảo vệ quá khứ — forward secrecy). Tuy nhiên từ $CK_{50}$, kẻ tấn công có thể chạy xuôi $\mathrm{HKDF}(CK_{50}, \text{const})$ để tính $MK_{50}, CK_{51}, MK_{51}, \dots$ cho đến khi An và Bình thực hiện trao đổi Diffie–Hellman mới làm mới hoàn toàn `Root Key` và `Chain Key`.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai mục đích sử dụng cây Merkle trong **Git** (cây Merkle DAG tĩnh theo từng phiên bản `commit`) và **Certificate Transparency** (cây Merkle chỉ-thêm tăng trưởng liên tục theo thời gian). Tại sao CT cần thêm **Consistency Proof** còn Git thì kiểm tra trực tiếp lịch sử `parent`?

<details markdown="1">
<summary>Đáp án</summary>

Trong Git, người dùng thường tải cả lịch sử commit cục bộ nên kiểm tra trực tiếp được con trỏ `parent`. Trong CT, nhật ký chứa hàng tỷ chứng chỉ không thể tải về máy khách; trình duyệt và kiểm toán viên chỉ giữ một gốc cũ `root_1` kích thước $N_1$ và yêu cầu máy chủ cung cấp Consistency Proof $O(\log N_2)$ chứng minh gốc mới `root_2` chỉ *thêm mới* chứng chỉ chứ không sửa hoặc xoá chứng chỉ cũ.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu dự án mã nguồn mở **Sigstore / Rekor** (đang được npm, PyPI, Kubernetes sử dụng) — xem cách nó kết hợp chữ ký tạm thời (Fulcio), OIDC và nhật ký bất biến cây Merkle (Rekor) để bảo vệ chuỗi cung ứng phần mềm.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm tra trực tiếp công thức băm đối tượng của Git bằng `hashlib.sha256(b"blob 6\x00hello\n").hexdigest()`.

<details markdown="1">
<summary>Đáp án</summary>

Chuỗi hex thu được là giá trị định danh đối tượng SHA-256 chuẩn của tệp chứa `"hello\n"` trong Git.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Git** là một Merkle DAG định địa chỉ theo nội dung kèm phân tách miền loại đối tượng, đang chuyển dịch từ SHA-1 sang SHA-256.
- **Certificate Transparency** dùng cây Merkle chỉ-thêm và chứng minh thành viên/nhất quán để công khai hoá mọi chứng chỉ HTTPS.
- **Signal Double Ratchet** dùng chuỗi **HKDF** một chiều để xoay khoá từng tin nhắn, mang lại cả bí mật chuyển tiếp lẫn khả năng tự phục hồi sau lộ khoá.

</div>

## Tài liệu tham khảo

- M. Marlinspike, T. Perrin. *The Double Ratchet Algorithm*, Signal Specifications, 2016.
- B. Laurie, A. Langley, E. Kasper. RFC 6962 / RFC 9162, *Certificate Transparency*.
- Git Documentation: *Git Internals — Git Objects & Object Format Transition (SHA-256)*.

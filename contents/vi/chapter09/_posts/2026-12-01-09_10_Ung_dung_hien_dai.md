---
layout: post
title: "Ứng dụng hiện đại: TLS 1.3 ECDHE, Signal X3DH và Bảo mật Chuyển tiếp"
chapter: '09'
order: 10
lang: vi
categories:
- chapter09
excerpt: "Cách TLS 1.3 loại bỏ trao đổi khoá tĩnh để đạt Bảo mật Chuyển tiếp (Forward Secrecy), giao thức X3DH của Signal gộp 4 phép Diffie–Hellman, và cơ chế Double Ratchet."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa **Bảo mật Chuyển tiếp (Perfect Forward Secrecy — PFS)** và giải thích vì sao **TLS 1.3** bắt buộc dùng Ephemeral DH (`ECDHE` / `FFDHE`);
- phân tích giao thức **Signal X3DH (Extended Triple Diffie–Hellman)** kết hợp 4 phép DH để đạt cả xác thực lẫn bất đồng bộ (offline);
- mô tả cơ chế **Double Ratchet** xoay khoá Diffie–Hellman liên tục sau từng tin nhắn.

</div>

## Bài toán mở đầu

Suốt nhiều năm, các máy chủ HTTPS dùng **RSA tĩnh**: trình duyệt mã hoá một `premaster secret` bằng khoá công khai RSA dài hạn của máy chủ và gửi đi. Nếu 5 năm sau, khoá bí mật RSA của máy chủ bị rò rỉ hoặc bị thu giữ, kẻ nghe lén từng ghi lại toàn bộ lưu lượng mạng suốt 5 năm qua sẽ **giải mã sạch sẽ toàn bộ lịch sử**!

**Câu hỏi:** Tại sao **Diffie–Hellman tạm thời (Ephemeral DH)** lại miễn nhiễm hoàn toàn với việc lộ khoá dài hạn trong tương lai (**Bảo mật Chuyển tiếp**), và ứng dụng nhắn tin như Signal đã mở rộng Diffie–Hellman như thế nào cho người dùng ngoại tuyến?

## Trực giác và Khám phá

- **Bảo mật Chuyển tiếp (PFS):** Mỗi phiên kết nối tạo một cặp khoá Diffie–Hellman tạm thời $(a, g^a)$ và $(b, g^b)$ **chỉ sống trong RAM vài giây**, dùng xong xoá sạch ngay! Khoá dài hạn của máy chủ chỉ dùng để **ký xác thực** bản ghi (như bài 09.03), không hề tham gia mã hoá dữ liệu. Nếu 5 năm sau khoá ký bị lộ, kẻ tấn công vẫn không thể giải mã bất kỳ phiên cũ nào vì $a, b$ đã bị xoá vĩnh viễn!
- **Signal X3DH (Gửi tin cho người đang tắt máy):** Alice muốn nhắn cho Bob đang ngoại tuyến nhưng vẫn muốn PFS và xác thực! Giải pháp: Bob tải sẵn lên máy chủ Signal bộ khoá công khai gồm: Khoá định danh $IK_B$, Khoá tiền khoá đã ký $SPK_B$ và một rổ **Khoá dùng một lần (One-Time Prekeys)** $OPK_B$. Alice lấy về và thực hiện **3–4 phép Diffie–Hellman cùng lúc**!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bảo mật Chuyển tiếp — Forward Secrecy).** Một giao thức trao đổi khoá đạt **Bảo mật Chuyển tiếp** nếu việc làm lộ toàn bộ khoá bí mật dài hạn của các bên tại thời điểm $T$ **không** làm mất tính bí mật của bất kỳ khoá phiên nào đã thiết lập trước thời điểm $T$.
</div>

<div class="textbook-statement" markdown="1">
**Giao thức Signal X3DH (4 phép Diffie–Hellman).** Alice (có định danh $IK_A$, khoá tạm $EK_A$) gửi tin đầu tiên cho Bob (có $IK_B, SPK_B, OPK_B$):
1. $\mathrm{DH}_1 = \mathrm{DH}(IK_A, SPK_B)$ — xác thực Alice với Bob.
2. $\mathrm{DH}_2 = \mathrm{DH}(EK_A, IK_B)$ — xác thực Bob với Alice.
3. $\mathrm{DH}_3 = \mathrm{DH}(EK_A, SPK_B)$ — bảo đảm PFS ngay cả khi $OPK_B$ hết.
4. $\mathrm{DH}_4 = \mathrm{DH}(EK_A, OPK_B)$ — tăng cường PFS (máy chủ xoá $OPK_B$ ngay sau khi phát!).
Khoá chủ $SK = \mathsf{HKDF}(\mathrm{DH}_1 \parallel \mathrm{DH}_2 \parallel \mathrm{DH}_3 \parallel \mathrm{DH}_4)$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (1-RTT Handshake trong TLS 1.3 với X25519).**
Khác với TLS 1.2 mất 2 vòng khứ hồi (2-RTT), TLS 1.3 gộp luôn phần nửa DH của client vào ngay tin nhắn đầu tiên:
1. **Client $\to$ Server (`ClientHello`):** gửi danh sách nhóm hỗ trợ + **chia sẻ khoá `key_share`** $A = g^a$ (thường là X25519 hoặc lai hậu lượng tử `X25519MLKEM768`).
2. **Server $\to$ Client (`ServerHello` + Encrypted Extensions + CertificateVerify):** máy chủ chọn $b$, tính ngay $K = \mathsf{HKDF}(A^b)$, gửi $B = g^b$ và **mã hoá ngay chứng chỉ + chữ ký `CertificateVerify`** bằng khoá bắt tay vừa sinh! Chỉ mất **1 vòng khứ hồi (1-RTT)** là bắt đầu truyền dữ liệu ứng dụng!
</div>

## Ứng dụng

- **TLS 1.3 (RFC 8446):** Bắt buộc 100% Forward Secrecy (loại bỏ hoàn toàn `TLS_RSA_*` không có PFS).
- **Signal, WhatsApp, Google Messages (RCS E2EE):** Kết hợp **X3DH** (khởi tạo phiên bất đồng bộ) và **Double Ratchet** (mỗi khi Alice và Bob nhắn qua lại, họ lại gửi kèm một khoá công khai DH mới để xoay khoá liên tục — đạt cả Forward Secrecy lẫn **Post-Compromise Security**, tự phục hồi an toàn nếu thiết bị từng bị lộ khoá tạm!).
- **WireGuard VPN:** Dùng giao thức **Noise_IK** thực hiện 3 phép DH (`es`, `ss`, `ee`) trên Curve25519 chỉ trong 1 gói tin đi và 1 gói tin về.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong Signal X3DH, nếu mỗi lần trao đổi dùng Curve25519 (khoá công khai dài 32 byte), tổng dung lượng 3 khoá công khai của Bob ($IK_B, SPK_B, OPK_B$) mà Alice cần tải về (chưa tính chữ ký trên $SPK_B$) là bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

$3 \times 32 = 96$ byte (cộng thêm 64 byte chữ ký Ed25519 trên $SPK_B$ là chỉ $160$ byte!).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong TLS 1.3, tại sao việc **kẻ tấn công trộm được khoá bí mật RSA/ECDSA của chứng chỉ máy chủ sau 1 năm** vẫn không thể giải mã được các gói tin HTTPS mà hắn đã ghi âm từ năm ngoái?

<details markdown="1">
<summary>Đáp án</summary>

Vì khoá bí mật của chứng chỉ chỉ dùng để **ký** `CertificateVerify` chứng minh danh tính tại thời điểm bắt tay; khoá mã hoá dữ liệu phiên lại sinh từ các bí mật DH tạm thời $(a, b)$ đã bị huỷ ngay sau khi phiên kết thúc! Không có $a$ hay $b$, ngay cả máy chủ thật cũng không thể tính lại $g^{ab}$ từ dữ liệu mạng ghi âm.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong Signal X3DH, giải thích vai trò riêng biệt của từng cặp trong 4 phép tính $\mathrm{DH}_1, \mathrm{DH}_2, \mathrm{DH}_3, \mathrm{DH}_4$: điều gì sẽ bị mất nếu bỏ đi $\mathrm{DH}_1$, hoặc bỏ đi $\mathrm{DH}_4$?

<details markdown="1">
<summary>Đáp án</summary>

- Nếu bỏ $\mathrm{DH}_1 = \mathrm{DH}(IK_A, SPK_B)$ (và giả sử không có chữ ký ngoài), Bob không có bằng chứng mật mã nào chứng tỏ tin nhắn đến từ chủ nhân $IK_A$ (mất xác thực người gửi).
- Nếu bỏ $\mathrm{DH}_4 = \mathrm{DH}(EK_A, OPK_B)$ (ví dụ khi máy chủ hết khoá $OPK_B$), phiên vẫn giữ được PFS nhờ $\mathrm{DH}_3 = \mathrm{DH}(EK_A, SPK_B)$ cho tới khi $SPK_B$ được xoay, nhưng nếu chỉ dùng 3 phép đầu thì sau khi $SPK_B$ bị lộ trước khi xoay, phiên đầu tiên thiếu lớp bảo vệ bổ sung của khoá dùng đúng 1 lần $OPK_B$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai tính chất bảo mật trong **Double Ratchet** của Signal: **Forward Secrecy (Bảo mật Chuyển tiếp — quá khứ)** và **Post-Compromise Security (Tự phục hồi — tương lai)**. Phép xoay khoá đối xứng (Symmetric Ratchet qua KDF) chỉ cho tính chất nào, và vì sao phải xen kẽ **DH Ratchet**?

<details markdown="1">
<summary>Đáp án</summary>

Symmetric Ratchet (băm khoá $K_{i+1} = \mathsf{KDF}(K_i)$) chỉ cho **Forward Secrecy** (lộ $K_i$ không suy ngược lại được $K_{i-1}$), nhưng kẻ tấn công biết $K_i$ sẽ tính được toàn bộ các khoá tương lai $K_{i+1}, K_{i+2}, \dots$! Chỉ khi xen kẽ **DH Ratchet** (bơm thêm entropy mới từ $g^{a_{\text{new}} b_{\text{new}}}$ ở mỗi lượt trả lời), hệ thống mới cắt đứt được kẻ tấn công và đạt **Post-Compromise Security**!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu chuẩn **PQXDH (Post-Quantum Extended Diffie–Hellman)** mà Signal triển khai từ cuối năm 2023: kết hợp song song Curve25519 X3DH với cơ chế đóng gói khoá hậu lượng tử **ML-KEM-1024** để chống lại cả mối đe doạ *"Harvest Now, Decrypt Later"* (thu thập dữ liệu ngay bây giờ, chờ máy tính lượng tử giải mã sau).

**Luyện tập thêm.**

**Bài tập 6.** Tổng hợp kiến thức Chương 09: liệt kê 3 thành phần toán học của một kết nối TLS 1.3 chuẩn hiện đại (`X25519` + `Ed25519`/`ECDSA` + `HKDF` + `AES-GCM`/`ChaCha20-Poly1305`) và chỉ rõ từng thành phần xuất phát từ bài học nào trong khoá học.

<details markdown="1">
<summary>Đáp án</summary>

`X25519` (ECDHE, Chương 09–10), `HKDF` (Chương 07), `AES-GCM` / `ChaCha20-Poly1305` (Chương 04–06), và chữ ký `Ed25519`/`ECDSA` trên transcript hash (Chương 09.03 & Chương 10).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Bảo mật Chuyển tiếp (PFS)** bảo vệ lưu lượng quá khứ ngay cả khi khoá dài hạn bị lộ về sau, nhờ xoá ngay bí mật DH tạm thời $(a, b)$.
- **TLS 1.3** đạt PFS 100% trong 1-RTT bằng ECDHE + HKDF + `CertificateVerify`.
- **Signal X3DH & Double Ratchet** kết hợp nhiều phép DH bất đồng bộ và xoay khoá DH liên tục để đạt cả PFS lẫn Post-Compromise Security.

</div>

## Tài liệu tham khảo

- M. Marlinspike, T. Perrin. *The X3DH Key Agreement Protocol* & *The Double Ratchet Algorithm*, Signal Specifications, 2016.
- RFC 8446. *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.

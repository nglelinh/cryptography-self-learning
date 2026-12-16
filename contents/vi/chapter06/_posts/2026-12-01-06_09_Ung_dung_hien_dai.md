---
layout: post
title: "Ứng dụng hiện đại: TLS 1.3, Mã hoá đĩa XTS và AES-GCM-SIV"
chapter: '06'
order: 9
lang: vi
categories:
- chapter06
excerpt: "Cách TLS 1.3 sinh nonce an toàn, vì sao mã hoá toàn bộ ổ đĩa không thể lưu thẻ AEAD mà dùng chế độ XTS-AES, và AES-GCM-SIV chống thảm hoạ trùng nonce."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cách TLS 1.3 xây dựng nonce từng bản ghi (`iv ^ seq`) để không bao giờ truyền hay trùng nonce;
- giải thích ràng buộc đặc thù của mã hoá toàn bộ ổ đĩa (BitLocker, FileVault, LUKS) và cơ chế tinh chỉnh (tweak) của chế độ **XTS-AES**;
- mô tả cơ chế hai lượt của **AES-GCM-SIV (RFC 8452)** giúp giảm thiểu thiệt hại khi vô tình trùng nonce.

</div>

## Bài toán mở đầu

Chế độ AEAD chuẩn (AES-GCM) cần hai thứ: một khoá bí mật, một nonce không bao giờ lặp lại, và thêm 16 byte lưu thẻ xác thực $T$ cho mỗi thông điệp. Nhưng có hai môi trường thực tế phá vỡ giả thiết này:
1. **Ổ đĩa cứng (Full-Disk Encryption):** mỗi sector 512 byte hoặc 4096 byte phải giữ nguyên dung lượng y hệt sau khi mã hoá — không có chỗ lưu thêm 16 byte IV hay 16 byte thẻ xác thực!
2. **Hệ thống phân tán / máy chủ không lưu trạng thái:** lỡ hai máy chủ chọn trùng nonce AES-GCM thì sao?

**Câu hỏi:** TLS 1.3, hệ thống mã hoá đĩa cứng (XTS-AES) và chuẩn **AES-GCM-SIV** giải quyết những ràng buộc khắt khe này như thế nào?

## Trực giác và Khám phá

- **Trong TLS 1.3:** hai bên không gửi nonce 12 byte theo từng gói tin (tiết kiệm băng thông) mà dẫn xuất sẵn một `iv` bí mật 12 byte từ quá trình bắt tay, rồi với gói tin thứ $\text{seq}$ ($0, 1, 2, \dots$), tính nonce $N = \text{iv} \oplus \langle \text{seq} \rangle_{96}$. Bộ đếm tuần tự bảo đảm $N$ **tuyệt đối không bao giờ lặp lại** trong một phiên!
- **Trong mã hoá đĩa cứng (XTS-AES):** không có chỗ lưu thẻ MAC hay IV ngẫu nhiên, ta lấy chính **số thứ tự sector $i$** làm tham số tinh chỉnh (tweak) để mã hoá hai sector giống nhau thành bản mã khác nhau, bảo toàn đúng kích thước 512/4096 byte.
- **Trong AES-GCM-SIV:** thay vì lấy một nonce cố định đưa thẳng vào CTR, thuật toán dùng một lượt băm **POLYVAL** để tính ra một **nonce tổng hợp $S$ phụ thuộc cả $(N, M, A)$**. Nếu trùng $(N, M, A)$, bản mã trùng nhau nhưng *chỉ lộ đúng sự trùng lặp của thông điệp*, không hề lộ $M_1 \oplus M_2$ hay khoá $H$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chế độ XTS-AES cho mã hoá đĩa — IEEE 1619).** Dùng cặp khoá độc lập $(K_1, K_2)$:
1. Tính mặt nạ khởi tạo từ chỉ số sector $i$: $T_0 = E_{K_2}(i)$.
2. Với khối thứ $j$ trong sector ($j = 0, 1, \dots$), tính $T_j = T_0 \cdot \alpha^j$ trên $\mathrm{GF}(2^{128})$ (với phần tử sinh $\alpha = x$, tức phép dịch trái có điều kiện trong $\mathrm{GF}(2^{128})$).
3. Mã hoá khối thứ $j$:

$$
C_j = E_{K_1}(P_j \oplus T_j) \oplus T_j .
$$
</div>

<div class="textbook-statement" markdown="1">
**Giới hạn của XTS-AES.** XTS-AES không có thẻ xác thực toàn vẹn (vì không tăng dung lượng sector) và là mã hoá tất định trên mỗi sector: nếu kẻ tấn công chụp ảnh ổ đĩa ở hai thời điểm $t_1, t_2$, hắn biết được sector nào đã thay đổi giữa $t_1$ và $t_2$. XTS chỉ phù hợp cho **lưu trữ khối cố định (data-at-rest)** khi không thể mở rộng kích thước, tuyệt đối không dùng thay AEAD trên mạng!
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (AES-GCM-SIV — RFC 8452).** Lược đồ AEAD **kháng lỗi dùng nhầm nonce** (nonce misuse-resistant):
- Lượt 1: Dẫn xuất khoá phiên $(K_{\mathrm{auth}}, K_{\mathrm{enc}})$ theo $(K, N)$, rồi tính thẻ/nonce tổng hợp $S = E_{K_{\mathrm{enc}}}(\mathrm{POLYVAL}_{K_{\mathrm{auth}}}(A, M) \oplus N)$.
- Lượt 2: Mã hoá $M$ bằng AES-CTR với bộ đếm khởi tạo từ $S$ (đặt bit MSB = 1).
Kết quả $(C, S)$ đạt an toàn AEAD chuẩn khi $N$ duy nhất, và **chỉ lộ sự bằng nhau của $(M, A)$** (không lộ $M_1 \oplus M_2$, không lộ khoá xác thực) ngay cả khi $N$ bị lặp lại!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính nonce ngầm của TLS 1.3).** Giả sử trong phiên TLS 1.3, `client_write_iv` dẫn xuất từ HKDF là `0x00112233445566778899aabb`. Ở gói tin thứ $\text{seq} = 5$, máy khách không cần gửi IV mà cả hai bên tự tính:

$$
N_5 = \text{0x00112233445566778899aabb} \oplus \text{0x000000000000000000000005} = \text{0x00112233445566778899aabe} .
$$

Nhờ XOR với bộ đếm 64 bit tăng dần (và giới hạn tối đa trước $2^{24.5}$ bản ghi với AES-GCM để tránh giới hạn đa-người dùng), nonce không bao giờ trùng và tiết kiệm 12 byte cho mỗi gói tin.
</div>

## Ứng dụng

- **BitLocker (Windows), FileVault 2 (macOS), dm-crypt/LUKS (Linux):** Tất cả đều sử dụng **XTS-AES-128** hoặc **XTS-AES-256** làm mặc định cho mã hoá toàn bộ ổ SSD/HDD.
- **Lưu trữ đám mây và mật mã không lưu trạng thái:** **AES-GCM-SIV** được Google (Tink), Cloudflare và các hệ thống phân tán sử dụng để bảo vệ dữ liệu dài hạn, nơi hàng nghìn máy chủ cùng mã hoá dưới một khoá chung mà khó đồng bộ bộ đếm nonce.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một ổ đĩa dùng `XTS-AES-256` (gồm hai khoá độc lập $K_1, K_2$), tổng độ dài khoá thực sự lưu trong bộ nhớ là bao nhiêu bit? (Giải thích vì sao đôi khi người ta gọi cấu hình này là `AES-512-XTS`.)

<details markdown="1">
<summary>Đáp án</summary>

Mỗi khoá AES-256 dài $256$ bit, nên cặp $(K_1, K_2)$ có tổng độ dài $256 + 256 = 512$ bit (nhưng độ mạnh an toàn chống vét cạn vẫn là ~256 bit, không phải 512 bit!).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao **AES-GCM-SIV** lại phải đọc dữ liệu bản rõ $M$ **hai lần** (two-pass), trong khi **AES-GCM** chỉ cần đọc một lần (one-pass)?

<details markdown="1">
<summary>Đáp án</summary>

Để đạt tính kháng trùng nonce, AES-GCM-SIV phải băm toàn bộ $(A, M)$ ở lượt thứ nhất nhằm tính ra thẻ tổng hợp $S$ (vốn đóng vai trò IV cho AES-CTR ở lượt thứ hai). Do đó không thể vừa đọc dòng dữ liệu đến đâu vừa xuất bản mã ngay như AES-GCM một lượt; đánh đổi lại là an toàn tối đa khi trùng nonce.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong XTS-AES, một kẻ tấn công có quyền ghi đè tuỳ ý lên sector thứ $i$ của ổ đĩa đã tắt nguồn (ví dụ đổi 16 byte bản mã tại khối $j$ của sector $i$ thành giá trị từ thời điểm cũ trước khi người dùng đổi mật khẩu). Giải thích vì sao XTS-AES không phát hiện được cuộc tấn công phát lại (rollback) ở mức từng khối/sector này.

<details markdown="1">
<summary>Đáp án</summary>

Vì XTS-AES không lưu bất kỳ thẻ xác thực MAC nào theo sector, mọi khối 16 byte đều giải mã thành một khối 16 byte nào đó mà không có cơ chế từ chối $\bot$. Kẻ tấn công hoàn toàn có thể thay thế một sector bằng bản sao cũ của chính sector đó (rollback attack) hoặc sửa 1 khối gây hỏng ngẫu nhiên khối đó mà hệ thống tệp không phát hiện ở tầng mã hoá.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh ba chế độ hiện đại: `AES-GCM` (TLS 1.3), `XTS-AES` (mã hoá đĩa) và `AES-GCM-SIV` (kho lưu trữ phân tán) về: (a) mở rộng kích thước bản mã; (b) khả năng xác thực toàn vẹn; (c) hậu quả khi trùng nonce/sector.

<details markdown="1">
<summary>Đáp án</summary>

(a) `XTS-AES`: $0$ byte mở rộng; `AES-GCM` và `AES-GCM-SIV`: $+16$ byte thẻ (chưa tính nonce nếu phải gửi kèm). (b) `AES-GCM` và `AES-GCM-SIV` xác thực toàn vẹn (INT-CTXT); `XTS-AES` không xác thực. (c) Trùng nonce ở `AES-GCM` làm lộ $M_1 \oplus M_2$ và khoá $H$; ở `AES-GCM-SIV` chỉ lộ xem hai bản rõ có giống hệt nhau không; ở `XTS-AES` trên cùng sector là mặc định (lộ thay đổi giữa hai ảnh chụp ổ đĩa).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu khái niệm **Key Rotation (xoay vòng khoá)** trong TLS 1.3 (`KeyUpdate` message) và giới hạn số bản ghi $2^{24{,}5}$ cho `TLS_AES_128_GCM_SHA256` theo phân tích an toàn đa người dùng của Luykx–Paterson.

**Luyện tập thêm.**

**Bài tập 6.** Giải thích vì sao một hệ thống truyền phát video trực tiếp dung lượng lớn ưu tiên `AES-GCM` (một lượt, streaming được), còn hệ thống bọc khoá ngắn hoặc bí mật trong cơ sở dữ liệu lại ưu tiên `AES-GCM-SIV`.

<details markdown="1">
<summary>Đáp án</summary>

Video trực tiếp cần mã hoá từng gói ngay khi dữ liệu tới (streaming một lượt) và dễ dùng bộ đếm tuần tự làm nonce duy nhất, nên `AES-GCM` rất phù hợp. Các bản ghi ngắn trong cơ sở dữ liệu phân tán có kích thước nhỏ (nằm gọn trong RAM để chạy 2 lượt) nhưng khó đồng bộ nonce toàn cục, nên `AES-GCM-SIV` loại bỏ hoàn toàn rủi ro thảm hoạ khi trùng nonce.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- TLS 1.3 dùng bộ đếm ngầm `iv ^ seq` để bảo đảm nonce AES-GCM/ChaCha20-Poly1305 không bao giờ trùng và không tốn băng thông gửi kèm.
- Mã hoá toàn bộ ổ đĩa dùng **XTS-AES** (tinh chỉnh theo số sector) để không làm tăng kích thước sector, chấp nhận đánh đổi tính năng xác thực.
- **AES-GCM-SIV** thực hiện hai lượt (POLYVAL + CTR) để chống lại thảm hoạ trùng nonce trong các hệ thống phân tán.

</div>

## Tài liệu tham khảo

- IEEE Std 1619-2018 / NIST SP 800-38E. *The XTS-AES Mode for Confidentiality on Storage Devices*, 2010.
- S. Gueron, A. Langley, Y. Lindell. RFC 8452, *AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption*, 2019.
- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.

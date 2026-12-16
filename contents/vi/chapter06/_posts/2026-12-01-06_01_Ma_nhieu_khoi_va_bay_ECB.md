---
layout: post
title: "Mã hoá nhiều khối và cái bẫy ECB"
chapter: '06'
order: 1
lang: vi
categories:
- chapter06
excerpt: "Vì sao một PRP chỉ mã hoá được một khối 128 bit, quy tắc đệm PKCS#7, và tại sao chế độ ECB làm lộ nguyên cấu trúc ảnh lẫn cho phép cắt-dán bản mã."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao một mã khối (PRP 128 bit) tự nó không phải là hệ mã an toàn cho thông điệp độ dài tuỳ ý;
- cài đặt đúng quy tắc đệm PKCS#7 và chỉ ra trường hợp độ dài chia hết cho kích thước khối;
- chứng minh chế độ ECB không đạt an toàn IND-CPA chỉ với một truy vấn lặp khối;
- mô tả tấn công cắt-dán (cut-and-paste) bản mã trong chế độ ECB.

</div>

## Bài toán mở đầu

Ở Chương 05, AES-128 biến đổi một khối đúng 16 byte thành một khối 16 byte khác giống hệt hoán vị ngẫu nhiên. Thế nhưng dữ liệu thực tế — ảnh PNG, bản ghi cơ sở dữ liệu, tệp JSON — có độ dài tuỳ ý từ vài byte đến hàng gigabyte. Cách ngây thơ nhất là cắt dữ liệu thành từng mảnh 16 byte rồi chạy AES độc lập trên từng mảnh (**chế độ ECB — Electronic Codebook**).

**Câu hỏi:** Nếu AES là hoán vị giả ngẫu nhiên cực mạnh trên từng khối 16 byte, tại sao ảnh chim cánh cụt mã hoá bằng AES-ECB vẫn hiện rõ nguyên hình dáng sau lớp mã hoá, và kẻ tấn công cắt ghép bản mã như thế nào?

## Trực giác và Khám phá

Mọi mã khối là một hàm **tất định** trên từng khối cố định $n$ bit. Khi dùng ECB, hai khối bản rõ giống nhau $m_i = m_j$ luôn cho ra hai khối bản mã giống hệt nhau $c_i = c_j$. Trong ảnh bitmap, các vùng nền trắng hoặc đồng màu chứa hàng nghìn khối 16 byte lặp lại giống nhau, nên bản mã ECB giữ nguyên toàn bộ đường biên của hình ảnh gốc! Hơn nữa, vì mỗi khối đứng độc lập hoàn toàn, kẻ tấn công không cần biết khoá vẫn có thể hoán đổi vị trí, xoá bớt hoặc chèn thêm các khối từ bản mã hợp lệ khác (tấn công cắt-dán).

<div class="textbook-statement" markdown="1">
**Nguyên tắc vàng.** Không bao giờ dùng chế độ ECB để mã hoá dữ liệu nhiều khối hoặc thông điệp cần giấu mẫu lặp. Một mã khối an toàn phải đi kèm một **chế độ hoạt động (mode of operation)** ngẫu nhiên hoá từng khối (như CBC, CTR) và xác thực toàn vẹn (AEAD).
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đệm PKCS#7).** Với kích thước khối $B$ byte ($1 \le B \le 255$, với AES là $B = 16$) và bản rõ $m$ có độ dài $L$ byte, đặt $p = B - (L \bmod B) \in \{1, \dots, B\}$. Chuỗi đệm nối thêm đúng $p$ byte, mỗi byte có giá trị nguyên bằng $p$:

$$
\mathsf{Pad}(m) = m \parallel \underbrace{p \parallel p \parallel \dots \parallel p}_{p \text{ lần}} .
$$

Lưu ý: khi $L$ đã chia hết cho $B$, ta vẫn phải nối thêm một khối đệm đầy $B$ byte có giá trị $B$ để khi giải mã bỏ đệm không bị nhập nhằng với dữ liệu kết thúc bằng byte `0x01`.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chế độ ECB).** Cho $E_k : \{0,1\}^n \to \{0,1\}^n$ là mã khối. Sau khi đệm thành các khối $m_1, m_2, \dots, m_\ell \in \{0,1\}^n$, chế độ ECB mã hoá và giải mã độc lập từng khối:

$$
c_i = E_k(m_i), \qquad m_i = D_k(c_i) \quad (i = 1, \dots, \ell).
$$
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (ECB không đạt IND-EAV nhiều khối và không đạt IND-CPA).** Ngay cả khi $E_k$ là một PRP lý tưởng, chế độ ECB vẫn bị phá với lợi thế $1 - 2^{-n}$ ngay trong trò chơi nghe lén một lần (IND-EAV) trên hai khối.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Trong trò chơi IND-EAV cho thông điệp 2 khối, kẻ tấn công chọn $m_0 = (0^n, 0^n)$ (hai khối giống nhau) và $m_1 = (0^n, 1^n)$ (hai khối khác nhau). Nhận được bản mã thử thách $(c_1, c_2)$:
- Nếu $b = 0$, chắc chắn $c_1 = E_k(0^n) = c_2$.
- Nếu $b = 1$, vì $E_k$ là hoán vị (song ánh) và $0^n \ne 1^n$, chắc chắn $c_1 \ne c_2$.

Kẻ tấn công chỉ việc xuất $b' = 0$ nếu $c_1 = c_2$ và $b' = 1$ nếu $c_1 \ne c_2$: thắng với xác suất $1$ (lợi thế $1/2$).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đệm PKCS#7 và tấn công cắt-dán ECB trên token).**
1. Với thông điệp 16 byte `"ADMIN=0;USER=bob"`, PKCS#7 nối thêm **16 byte `0x10`** (16 thập lục phân) thành 32 byte để bảo toàn tính duy nhất khi tháo đệm.
2. Giả sử máy chủ cấp cookie phiên mã hoá bằng AES-ECB trên từng khối 16 byte:
   - Khối 1: `"email=bob@ex.com"`
   - Khối 2: `"&uid=1042&role="`
   - Khối 3: `"user\x0c\x0c...\x0c"` (12 byte đệm `0x0c`).
   Kẻ tấn công tạo một tài khoản giả có email khéo léo căn lề sao cho `"admin\x0b...\x0b"` (5 ký tự + 11 byte `0x0b`) rơi trọn vào một khối 16 byte riêng biệt, lấy khối bản mã đó rồi **dán đè** lên Khối 3 của cookie cũ. Khi máy chủ giải mã AES-ECB, tài khoản `bob` lập tức biến thành quyền `admin` mà kẻ tấn công không cần biết khoá!
</div>

Kiểm tra nhanh bằng Python (dùng `labs/chapter06/lab06_modes_ecb_cbc_ctr.py`):

~~~python
from lab06_modes_ecb_cbc_ctr import pkcs7_pad, aes128_ecb_encrypt

key = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
assert len(pkcs7_pad(b"A" * 16, 16)) == 32  # 16 byte gốc + 16 byte 0x10
ct = aes128_ecb_encrypt(key, b"A" * 32)
assert ct[:16] == ct[16:32]                 # Hai khối giống nhau cho bản mã y hệt!
~~~

## Ứng dụng

- **Chống lại ECB trong kiểm định bảo mật:** Hầu hết tiêu chuẩn kiểm định phần mềm (OWASP ASVS, PCI-DSS) đánh dấu việc sử dụng `AES/ECB` trên dữ liệu nhiều khối (cookie, tệp cấu hình, ảnh y tế) là lỗ hổng nghiêm trọng cần sửa sang chế độ AEAD.
- **Trường hợp ngoại lệ duy nhất:** Chỉ khi bạn *cố ý* mã hoá đúng một khối ngẫu nhiên duy nhất (như bọc một khoá AES 128 bit bằng thuật toán chuyên dụng, hoặc chạy bên trong tầng lõi của chế độ CTR/GCM/CMAC), phép gọi AES đơn khối mới an toàn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính chuỗi đệm PKCS#7 (ghi giá trị byte cuối cùng theo hex và tổng độ dài sau đệm) cho bản rõ dài: (a) 11 byte; (b) 16 byte; (c) 20 byte với kích thước khối $B = 16$.

<details markdown="1">
<summary>Đáp án</summary>

(a) Thiếu $16 - 11 = 5$ byte: nối 5 byte `0x05`, tổng 16 byte. (b) Chia hết cho 16: nối cả khối 16 byte `0x10`, tổng 32 byte. (c) $20 \bmod 16 = 4$, thiếu $12$ byte: nối 12 byte `0x0c`, tổng 32 byte.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong PKCS#7 ta bắt buộc phải thêm một khối đệm 16 byte `0x10` khi độ dài bản rõ chia hết cho 16, thay vì giữ nguyên không thêm gì?

<details markdown="1">
<summary>Đáp án</summary>

Nếu không thêm khối đệm khi $16 \mid L$, khi giải mã gặp một bản rõ gốc có byte cuối tình cờ là `0x01` (hoặc hai byte cuối `0x02 0x02`), thuật toán tháo đệm sẽ tưởng nhầm đó là byte đệm và cắt mất dữ liệu thật. Thêm khối `0x10` đảm bảo mọi thông điệp hợp lệ đều kết thúc bằng khối đệm tường minh.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Cho một hệ mã sử dụng AES-ECB để mã hoá các bản ghi 3 khối: `(tên_tài_khoản | số_tài_khoản | vai_trò)`. Giả sử kẻ tấn công có thể đăng ký hai tài khoản với tên tuỳ ý (khối 1) và thu được bản mã cookie của từng tài khoản. Mô tả chi tiết cách dựng một cookie mới có `vai_trò` của tài khoản A nhưng gắn vào `tên_tài_khoản` của tài khoản B.

<details markdown="1">
<summary>Đáp án</summary>

Vì ECB mã hoá từng khối độc lập: bản mã của A là $(C_{A,1}, C_{A,2}, C_{A,3})$ và của B là $(C_{B,1}, C_{B,2}, C_{B,3})$. Kẻ tấn công chỉ việc ghép $(C_{B,1}, C_{B,2}, C_{A,3})$: máy chủ giải mã đúng `tên_tài_khoản` và `số_tài_khoản` của B, nhưng lấy `vai_trò` của A.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Một lập trình viên nói: *"Tôi chỉ mã hoá từng khoá API ngẫu nhiên 16 byte bằng AES-ECB, mỗi khoá chỉ dài đúng 1 khối 16 byte, nên dùng ECB hoàn toàn ổn."* Nhận xét về lập luận này trong hai tình huống: (a) mỗi khoá API là duy nhất; (b) cùng một khoá API được mã hoá lại nhiều lần rồi gửi qua mạng.

<details markdown="1">
<summary>Đáp án</summary>

(a) Nếu không bật đệm (đúng 1 khối 16 byte) và các giá trị không bao giờ trùng nhau, AES-ECB đơn khối hoạt động như một PRP thuần tuý nên không lộ mẫu lặp giữa các bản ghi khác nhau. (b) Nếu cùng một khoá API được mã hoá lại nhiều lần dưới cùng khoá chủ, ECB luôn xuất cùng bản mã nên kẻ nghe lén phát hiện ngay hai gói tin chứa cùng khoá API (vi phạm IND-CPA) — giải pháp chuẩn vẫn là dùng **AES Key Wrap (RFC 3394)** hoặc **AEAD** có nonce.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao ngay cả trong chuẩn mã hoá đĩa cứng (không muốn mở rộng dung lượng bằng IV riêng cho mỗi sector 512 byte), người ta vẫn không được phép dùng ECB mà phải thiết kế chế độ **XTS-AES** (tinh chỉnh khoá phụ thuộc số sector) — liên hệ với Bài 06.09.

**Luyện tập thêm.**

**Bài tập 6.** Chạy hàm `aes128_ecb_encrypt` trong `labs/chapter06/lab06_modes_ecb_cbc_ctr.py` trên một chuỗi văn bản lặp cấu trúc JSON và kiểm tra các khối bản mã trùng nhau ở đầu ra hex.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi lần một đoạn 16 byte giống hệt nhau rơi đúng vào ranh giới 16 byte của khối, đoạn 32 ký tự hex tương ứng trong bản mã sẽ lặp lại y hệt.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một mã khối (PRP) chỉ xử lý khối cố định; cần quy tắc đệm (như PKCS#7) và **chế độ hoạt động** để xử lý thông điệp dài tuỳ ý.
- Chế độ ECB mã hoá tất định từng khối độc lập nên luôn làm lộ các khối bản rõ trùng nhau (vi phạm IND-CPA) và dễ bị cắt-dán khối.
- Không bao giờ sử dụng ECB cho dữ liệu nhiều khối hoặc thông điệp cần bảo mật ngữ nghĩa.

</div>

## Tài liệu tham khảo

- NIST SP 800-38A. *Recommendation for Block Cipher Modes of Operation: Methods and Techniques*, 2001.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản thảo v0.6, Chương 5.

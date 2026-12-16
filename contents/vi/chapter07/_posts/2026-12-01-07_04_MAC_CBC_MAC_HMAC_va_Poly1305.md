---
layout: post
title: "Mã xác thực thông điệp: CBC-MAC, HMAC và Poly1305"
chapter: '07'
order: 4
lang: vi
categories:
- chapter07
excerpt: "Định nghĩa an toàn EUF-CMA, lỗi độ dài biến thiên của CBC-MAC và bản vá CMAC, cấu trúc hai lớp HMAC cùng chứng minh PRF của Bellare, và MAC một lần Poly1305."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu trò chơi không thể giả mạo dưới thông điệp chọn trước (**EUF-CMA** và **SUF-CMA**) cho MAC;
- giải thích vì sao CBC-MAC chỉ an toàn trên độ dài cố định và chứng minh tấn công nối khối trên CBC-MAC độ dài biến thiên;
- phân tích cấu trúc **HMAC** (RFC 2104) và cơ chế **Poly1305** (Carter–Wegman MAC một lần).

</div>

## Bài toán mở đầu

Ở Bài 07.02 ta thấy `SHA256(key || msg)` sụp đổ hoàn toàn trước tấn công kéo dài độ dài. Thế còn dùng mã khối như AES để tính thẻ xác thực (**CBC-MAC** — chạy AES-CBC với $\mathrm{IV}=0$ và lấy khối cuối làm thẻ), hoặc bọc hàm băm thành **HMAC** thì sao? Liệu CBC-MAC có còn cái bẫy ẩn nào khi thông điệp có độ dài thay đổi không?

**Câu hỏi:** Ba họ MAC trụ cột — **CBC-MAC/CMAC**, **HMAC** và **Poly1305** — giải quyết bài toán chống giả mạo EUF-CMA theo những cơ chế toán học khác nhau nào?

## Trực giác và Khám phá

- **CBC-MAC và cái bẫy nối khối:** Nếu thẻ của thông điệp 1 khối $m_1$ là $t_1 = E_k(m_1)$, thì khi kẻ tấn công gửi thông điệp 2 khối $(m_1 \parallel (m_1 \oplus t_1))$, khối thứ hai đưa vào $E_k$ là $(m_1 \oplus t_1) \oplus t_1 = m_1$, nên thẻ trả về vẫn là đúng $t_1$! Phải dùng thêm bước mã hoá khoá phụ ở cuối (**Encrypted CBC-MAC / CMAC**) mới an toàn cho độ dài tuỳ ý.
- **HMAC (Bellare–Canetti–Krawczyk 1996):** Bọc hai lượt $H((k \oplus \mathrm{opad}) \parallel H((k \oplus \mathrm{ipad}) \parallel m))$. Lượt ngoài đóng kín trạng thái nội bộ của lượt trong, chặn đứng hoàn toàn tấn công kéo dài độ dài!
- **Poly1305 (Carter–Wegman):** Dùng khoá bí mật $(r, s)$ một lần để tính đa thức trên trường số nguyên tố $p = 2^{130} - 5$ rồi cộng với $s$ (modulo $2^{128}$), vừa cực nhanh vừa đạt an toàn lý thuyết thông tin cho phép một lần dùng.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (An toàn EUF-CMA cho MAC).** Một lược đồ MAC $(\mathsf{Gen}, \mathsf{Mac}, \mathsf{Vrfy})$ đạt **không thể giả mạo dưới thông điệp chọn trước (EUF-CMA)** nếu với mọi kẻ tấn công PPT $\mathcal{A}$ được hỏi hàm tiên tri $\mathsf{Mac}_k(\cdot)$ trên tập thông điệp $\mathcal{Q}$, xác suất $\mathcal{A}$ xuất ra $(m^*, t^*)$ thoả $m^* \notin \mathcal{Q}$ và $\mathsf{Vrfy}_k(m^*, t^*) = 1$ là không đáng kể. (Nếu $\mathcal{A}$ còn bị cấm tạo $(m^*, t^*) \notin \{(m_i, t_i)\}$ ngay cả trên $m^* \in \mathcal{Q}$, ta gọi là **SUF-CMA**.)
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (An toàn của HMAC — Bellare 2006).** Nếu hàm nén $h$ của hàm băm Merkle–Damgård là một PRF khi đánh khoá ở trạng thái IV, thì $\mathrm{HMAC}_k(m) = H((k \oplus \mathrm{opad}) \parallel H((k \oplus \mathrm{ipad}) \parallel m))$ (với `ipad = 0x36...36`, `opad = 0x5c...5c`) là một **PRF an toàn**, từ đó suy ra HMAC đạt cả **EUF-CMA** lẫn **SUF-CMA** mà không cần $H$ phải kháng đụng độ!
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc so sánh thẻ MAC.** Khi kiểm tra $\mathsf{Vrfy}_k(m, t)$, **luôn dùng phép so sánh hằng thời gian** (`hmac.compare_digest` trong Python). Dùng `==` thông thường cho phép kẻ tấn công đoán từng byte của thẻ qua chênh lệch thời gian phản hồi!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giả mạo CBC-MAC độ dài biến thiên chỉ từ 2 truy vấn).**
Kẻ tấn công xin thẻ cho hai thông điệp 1 khối $m_1, m_2$, nhận được $t_1 = E_k(m_1)$ và $t_2 = E_k(m_2)$.
Bây giờ hắn ghép thông điệp 2 khối mới $m^* = m_1 \parallel (m_2 \oplus t_1)$ và giữ nguyên thẻ $t^* = t_2$:
- Khối 1: $y_1 = E_k(m_1) = t_1$.
- Khối 2: $y_2 = E_k\big((m_2 \oplus t_1) \oplus y_1\big) = E_k\big(m_2 \oplus t_1 \oplus t_1\big) = E_k(m_2) = t_2 = t^*$!
Vậy $(m^*, t_2)$ là một giả mạo hợp lệ $100\%$ dù chưa từng hỏi thẻ cho bất kỳ thông điệp 2 khối nào!
</div>

Kiểm chứng HMAC-SHA256 khớp chuẩn RFC 4231 trong `labs/chapter07/lab07_hmac_hkdf.py`:

~~~python
from lab07_hmac_hkdf import hmac_sha256

tag = hmac_sha256(bytes.fromhex("0b" * 20), b"Hi There")
assert tag.hex() == "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"
~~~

## Ứng dụng

- **HMAC-SHA256:** Là MAC mặc định trong JWT (`HS256`), OTP theo thời gian (TOTP/HOTP trong Google Authenticator), IPsec, SSH và hàm dẫn xuất HKDF của TLS 1.3.
- **CMAC (AES-CMAC):** Dùng khi thiết bị nhúng chỉ có sẵn phần cứng AES mà không có SHA-256 (như thẻ NFC, Bluetooth LE, lớp bảo mật lưới điện).
- **Poly1305:** Chạy bên trong bộ AEAD ChaCha20-Poly1305 của TLS 1.3, QUIC và WireGuard.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu khoá truyền vào `HMAC-SHA256` dài $100$ byte (lớn hơn kích thước khối $64$ byte của SHA-256), bước chuẩn hoá đầu tiên của RFC 2104 biến đổi khoá đó thành chuỗi bao nhiêu byte trước khi đệm `0x00` lên $64$ byte?

<details markdown="1">
<summary>Đáp án</summary>

Theo RFC 2104, khi $\lvert k \rvert > 64$, khoá được băm xuống còn `SHA-256(k)` dài **32 byte**, rồi mới nối thêm 32 byte `0x00` cho tròn 64 byte.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao bản thân chứng minh HMAC (Bellare 2006) vẫn giữ nguyên giá trị ngay cả với **HMAC-MD5** dù MD5 đã bị phá đụng độ nặng nề?

<details markdown="1">
<summary>Đáp án</summary>

Vì chứng minh của HMAC chỉ cần hàm nén ở IV là một PRF khi khoá nằm ở vị trí bí mật, chứ không cần hàm băm không khoá phải kháng đụng độ! (Dù vậy, thực hành hiện đại vẫn khuyên dùng HMAC-SHA256 để tránh mọi rủi ro tiềm ẩn.)

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Cho một thông điệp 1 khối $m$ có thẻ CBC-MAC thô là $t = E_k(m)$. Dùng đúng kỹ thuật ở Ví dụ 1, dựng một thông điệp $m^*$ dài 2 khối khác $m$ có **cùng thẻ** $t$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $m^* = m \parallel (m \oplus t)$. Khi tính CBC-MAC trên $m^*$: khối 1 cho $y_1 = E_k(m) = t$; khối 2 cho $y_2 = E_k((m \oplus t) \oplus t) = E_k(m) = t$. Vậy $m^*$ hợp lệ với thẻ $t$!

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh **HMAC-SHA256** (dùng được lặp lại với cùng 1 khoá cố định) với **Poly1305** (Carter–Wegman MAC một lần). Chuyện gì xảy ra nếu lập trình viên lỡ dùng lại cùng một khoá Poly1305 $(r, s)$ cho hai thông điệp khác nhau?

<details markdown="1">
<summary>Đáp án</summary>

HMAC-SHA256 an toàn khi ký hàng tỷ thông điệp dưới cùng 1 khoá cố định. Ngược lại, Poly1305 chỉ là MAC **một lần**: nếu dùng lại cùng cặp $(r, s)$ cho hai thông điệp $m_1, m_2$, kẻ tấn công trừ hai thẻ cho nhau ($t_1 - t_2$) để khử mất $s$ và giải phương trình đa thức trên $\mathbb{F}_{2^{130}-5}$ tìm ra ngay khoá bí mật $r$ (tương tự Forbidden Attack của GCM!). Vì thế Poly1305 bắt buộc phải sinh $(r, s)$ mới từ ChaCha20/AES cho mỗi nonce.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu chuẩn **AES-CMAC (NIST SP 800-38B)** dùng hai khoá con $(K_1, K_2)$ XOR vào khối cuối cùng thay vì giữ nguyên CBC-MAC thô, và giải thích cách nó xử lý đồng thời thông điệp chia hết cho 16 byte lẫn thông điệp không chia hết mà không cần thêm khối đệm 16 byte mới.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_hmac_and_hkdf_vectors()` trong `labs/chapter07/test_lab07.py` để kiểm chứng `hmac_sha256` viết tay khớp 100% với mô-đun `hmac` chuẩn của Python và vector RFC 4231.

<details markdown="1">
<summary>Đáp án</summary>

`hmac_sha256` khớp chính xác `b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một MAC an toàn phải đạt **EUF-CMA** (hoặc **SUF-CMA** cho AEAD) và luôn kiểm tra thẻ bằng hàm **hằng thời gian**.
- CBC-MAC thuần chỉ an toàn với độ dài cố định; độ dài biến thiên đòi hỏi biến thể **CMAC / Encrypted CBC-MAC**.
- **HMAC** bọc hai lớp giúp miễn nhiễm tấn công kéo dài độ dài, còn **Poly1305** là MAC đa thức một lần cực nhanh cần khoá mới cho từng nonce.

</div>

## Tài liệu tham khảo

- M. Bellare, R. Canetti, H. Krawczyk. "Keying Hash Functions for Message Authentication", *CRYPTO 1996*.
- M. Bellare. "New Proofs for NMAC and HMAC: Security without Collision-Resistance", *CRYPTO 2006*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 4.

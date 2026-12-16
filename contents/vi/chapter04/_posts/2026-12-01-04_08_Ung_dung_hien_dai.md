---
layout: post
title: "Ứng dụng hiện đại: ChaCha20 trong TLS và WireGuard"
chapter: '04'
order: 8
lang: vi
categories:
- chapter04
excerpt: "Cách ChaCha20-Poly1305 vận hành trong thực tế ở TLS 1.3 và WireGuard: kiến trúc AEAD, cách xây nonce không bao giờ trùng, giới hạn xoay khoá và lựa chọn thư viện chuẩn cho lập trình viên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả cách ChaCha20 ghép với Poly1305 thành bộ mã hoá có xác thực AEAD **ChaCha20-Poly1305** (RFC 8439);
- giải thích cơ chế dựng nonce 96 bit trong **TLS 1.3** (`static_iv XOR seq_num`) và bộ đếm 64 bit trong **WireGuard** để loại trừ hoàn toàn nguy cơ trùng nonce;
- nêu quy tắc giới hạn số gói và thời gian xoay khoá (rekeying) của WireGuard và TLS 1.3;
- chọn đúng giao diện lập trình (API) AEAD an toàn trong các thư viện mật mã phổ biến thay vì tự gọi mã dòng trần.

</div>

## Bài toán mở đầu

Sau bốn bài học về mã dòng, ta đã thấy hai bài học lớn: (1) bản thân mã dòng đồng bộ rất dễ uốn nên không bảo vệ toàn vẹn, và (2) trùng nonce sẽ phá huỷ cả bảo mật lẫn xác thực. Khi hàng tỷ điện thoại và máy chủ dùng ChaCha20 mỗi giây trên Internet, các kỹ sư giao thức đã đóng gói nó như thế nào để loại bỏ hai mối nguy này ngay từ thiết kế?

**Câu hỏi:** TLS 1.3 và VPN WireGuard dùng ChaCha20-Poly1305 ra sao để mỗi gói tin vừa được bảo mật, vừa được xác thực toàn vẹn, vừa không bao giờ vô tình dùng lại nonce?

## Trực giác và Khám phá

Trong thực tế sản xuất, ChaCha20 hầu như **không bao giờ đứng một mình** mà luôn đi cùng bộ xác thực **Poly1305** tạo thành chuẩn AEAD `AEAD_CHACHA20_POLY1305` (RFC 8439 mục 2.8):

1. Khối ChaCha20 đầu tiên với `counter = 0` không dùng để mã hoá dữ liệu; 32 byte đầu của nó được trích làm **khoá một lần** (one-time key) cho Poly1305.
2. Từ `counter = 1` trở đi, ChaCha20 mã hoá bản rõ $P$ thành bản mã $C$.
3. Poly1305 tính **thẻ xác thực 128 bit** (authentication tag) phủ lên cả **dữ liệu kèm theo không mã hoá** (AAD — như tiêu đề gói tin, số phiên bản giao thức) lẫn bản mã $C$ (mô hình Encrypt-then-MAC, Chương 06).

Khi nhận gói tin, máy nhận kiểm tra thẻ Poly1305 **trước** (theo thời gian hằng); nếu sai dù chỉ 1 bit ở bản mã hay AAD, toàn bộ gói bị huỷ ngay lập tức.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cách dựng Nonce trong TLS 1.3 — RFC 8446 mục 5.3).** Từ bí mật phiên, HKDF dẫn xuất riêng cho mỗi chiều truyền một cặp $(\text{key}, \text{iv})$ với $\text{iv}$ dài 96 bit. Với bản ghi thứ $\text{seq}$ (bộ đếm 64 bit tăng dần từ $0$), nonce 96 bit của bản ghi đó là:

$$N_{\text{seq}} = \text{iv} \oplus \mathrm{pad}_{96}(\text{seq}),$$

trong đó $\mathrm{pad}_{96}(\text{seq})$ đệm 32 bit $0$ vào bên trái của số nguyên 64 bit $\text{seq}$ (big-endian).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Cách dựng Nonce và Xoay khoá trong WireGuard).** WireGuard dùng một bộ nguyên thuỷ cố định (không thương lượng thuật toán): Noise_IKpsk2 + Curve25519 + BLAKE2s + **ChaCha20-Poly1305**. Mỗi gói dữ liệu mang bộ đếm 64 bit đơn điệu tăng $n$ (nhúng vào 8 byte cuối của nonce 96 bit, 4 byte đầu bằng 0). Để chống phát lại (replay), bên nhận giữ một cửa sổ trượt (sliding window) đánh dấu các giá trị $n$ đã thấy.
</div>

<div class="textbook-statement" markdown="1">
**Ngưỡng xoay khoá an toàn.**

- **WireGuard:** chủ động khởi tạo bắt tay xoay khoá sau $120$ giây hoặc $2^{60}$ gói tin, và **từ chối tuyệt đối** mã hoá/giải mã khi bộ đếm chạm $2^{64} - 2^{16} - 1$ hoặc phiên quá $180$ giây.
- **TLS 1.3:** hai chiều gửi/nhận dùng khoá và `iv` độc lập; khi bộ đếm 64 bit sắp tràn (hoặc theo chính sách giới hạn dữ liệu của thư viện), kết nối buộc phải cập nhật khoá bằng `KeyUpdate`.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân bổ khối ChaCha20 trong một bản ghi ChaCha20-Poly1305).** Giả sử một gói tin TLS 1.3 mang bản rõ dài $150$ byte:

| Bộ đếm `counter` | Kích thước khối | Mục đích sử dụng trong RFC 8439 |
|---|---|---|
| `0` | 64 byte | Lấy 32 byte đầu làm khoá một lần cho Poly1305 (bỏ 32 byte sau) |
| `1` | 64 byte | Mã hoá byte `0..63` của bản rõ |
| `2` | 64 byte | Mã hoá byte `64..127` của bản rõ |
| `3` | 64 byte | Dùng 22 byte đầu mã hoá byte `128..149` của bản rõ |

Cuối cùng, Poly1305 sinh thẻ xác thực 16 byte (128 bit) ghép vào đuôi gói tin, nâng tổng phần dữ liệu mã hoá lên $150 + 16 = 166$ byte.
</div>

## Ứng dụng

Khi triển khai mã hoá đối xứng trong phần mềm thực tế (tham khảo *Practical Cryptography for Developers* của Svetlin Nakov):

- **Luôn gọi API AEAD cấp cao:** trong Python dùng `cryptography.hazmat.primitives.ciphers.aead.ChaCha20Poly1305` (hoặc `AESGCM`), trong Rust dùng crate `chacha20poly1305`, trong Go dùng `golang.org/x/crypto/chacha20poly1305`, trong hệ sinh thái `libsodium` dùng `crypto_aead_xchacha20poly1305_ietf_encrypt` (với nonce 192 bit an toàn khi sinh ngẫu nhiên).
- **Không tự cài ChaCha20 hay tự ghép MAC bằng tay:** các thư viện chuẩn đã tối ưu SIMD (AVX2 / NEON), đảm bảo thời gian hằng và kiểm tra thẻ xác thực bằng phép so sánh thời gian hằng.
- **Giữ nguyên tắc tối thiểu hoá lựa chọn (như WireGuard):** tránh cho phép hạ cấp thuật toán (downgrade attack) về các mã lỗi thời như RC4 hay DES.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Một gói tin ChaCha20-Poly1305 mang $1000$ byte bản rõ. Cần gọi hàm khối `chacha20_block` bao nhiêu lần (tính cả khối `counter = 0` cho khoá Poly1305)?

<details markdown="1">
<summary>Đáp án</summary>

$\lceil 1000 / 64 \rceil = 16$ khối để mã hoá bản rõ (`counter = 1..16`), cộng thêm $1$ khối (`counter = 0`) cho khoá một lần của Poly1305: tổng cộng $17$ lần gọi `chacha20_block`.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong TLS 1.3, việc tính $N_{\text{seq}} = \text{iv} \oplus \mathrm{pad}_{96}(\text{seq})$ lại đảm bảo mọi bản ghi có nonce khác nhau mà không cần gửi nonce 96 bit kèm theo từng gói trên mạng?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\text{iv}$ cố định cho cả phiên và $\text{seq}$ tăng đơn điệu $0, 1, 2, \dots$ ở cả hai đầu kết nối TCP đáng tin cậy, phép XOR với hằng số $\text{iv}$ là song ánh nên $\text{seq}_1 \neq \text{seq}_2 \implies N_{\text{seq}_1} \neq N_{\text{seq}_2}$. Cả hai bên tự tính $N_{\text{seq}}$ nên tiết kiệm 12 byte tiêu đề mỗi bản ghi.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong TLS 1.3, vì sao người ta phải XOR `seq` với một `iv` ngẫu nhiên bí mật thay vì dùng thẳng `pad_96(seq)` làm nonce? (Gợi ý: nghĩ về tấn công đánh đổi đa mục tiêu — multi-target attack — trên hàng triệu kết nối dùng cùng nonce `0, 1, 2...`.)

<details markdown="1">
<summary>Đáp án</summary>

Nếu hàng triệu kết nối đều mã hoá bản ghi đầu tiên với cùng nonce `0`, kẻ tấn công có thể tìm khoá cho *một trong hàng triệu* kết nối nhanh hơn nhờ tấn công đa mục tiêu (multi-target precomputation). Việc XOR với `iv` ngẫu nhiên riêng từng phiên ngẫu nhiên hoá không gian nonce giữa các kết nối, chặn tấn công đa mục tiêu.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh cách quản lý nonce của **TLS 1.3** (chạy trên TCP có thứ tự) với **WireGuard** (chạy trên UDP có thể mất hoặc đảo thứ tự gói tin). Vì sao WireGuard bắt buộc phải gửi kèm bộ đếm 64 bit trong tiêu đề mỗi gói?

<details markdown="1">
<summary>Đáp án</summary>

TCP đảm bảo gói đến đúng thứ tự và không mất gói nên hai đầu TLS 1.3 tự đồng bộ ngầm bộ đếm `seq`. UDP có thể làm mất hoặc đảo thứ tự gói tin, nên WireGuard phải gửi rõ bộ đếm 64 bit trên từng gói để bên nhận dựng lại đúng nonce và dùng cửa sổ trượt chống phát lại.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cơ chế **Poly1305** (tính đa thức modulo số nguyên tố $2^{130} - 5$) và đọc trước mục AEAD ở Chương 06 để trả lời: tại sao trong RFC 8439, khối `counter = 0` chỉ được dùng làm khoá Poly1305 **một lần duy nhất** cho mỗi nonce?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- ChaCha20 trong sản xuất luôn đi kèm Poly1305 (AEAD): `counter = 0` sinh khoá MAC một lần, `counter >= 1` sinh dòng khoá mã hoá.
- TLS 1.3 dựng nonce bằng $\text{iv} \oplus \mathrm{pad}_{96}(\text{seq})$ với khoá riêng từng chiều; WireGuard gửi bộ đếm 64 bit kèm cửa sổ trượt chống phát lại và xoay khoá định kỳ.
- Luôn dùng thư viện AEAD chuẩn (ChaCha20-Poly1305 hoặc XChaCha20-Poly1305), không tự cài mật mã trần.

</div>

## Tài liệu tham khảo

- Y. Nir, A. Langley. RFC 8439, *ChaCha20 and Poly1305 for IETF Protocols*, 2018.
- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
- J. A. Donenfeld. "WireGuard: Next Generation Kernel Network Tunnel". *NDSS 2017*.
- S. Nakov. *Practical Cryptography for Developers*, SoftUni, 2018 (mục Symmetric Key Ciphers và ChaCha20-Poly1305).

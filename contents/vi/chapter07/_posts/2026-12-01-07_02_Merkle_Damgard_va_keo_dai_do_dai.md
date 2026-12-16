---
layout: post
title: "Cấu trúc Merkle–Damgård, SHA-256 và tấn công kéo dài"
chapter: '07'
order: 2
lang: vi
categories:
- chapter07
excerpt: "Cách biến hàm nén cố định thành hàm băm độ dài tuỳ ý qua biến đổi Merkle–Damgård, định lý bảo toàn kháng đụng độ, và tấn công kéo dài phá vỡ H(k || m)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả cấu trúc lặp Merkle–Damgård và quy tắc đệm độ dài (MD strengthening) của SHA-256;
- phát biểu định lý Merkle–Damgård: nếu hàm nén $h$ kháng đụng độ thì hàm băm $H$ cũng kháng đụng độ;
- thực hiện **tấn công kéo dài độ dài (Length Extension Attack)** giả mạo MAC ngây thơ $\mathsf{SHA256}(k \parallel m)$ mà không cần biết $k$.

</div>

## Bài toán mở đầu

Mỗi hàm nén bên trong SHA-256 chỉ nhận đúng hai đầu vào cố định: trạng thái 256 bit hiện tại và một khối thông điệp 512 bit. Để băm tệp dài hàng gigabyte, SHA-256 dùng kiến trúc **Merkle–Damgård**: xử lý tuần tự từng khối 512 bit và xuất luôn trạng thái 256 bit cuối cùng làm mã băm! Nhưng chính thiết kế xuất trực tiếp trạng thái nội bộ này lại tạo ra một lỗ hổng kinh điển khi kỹ sư tự chế MAC bằng `SHA256(key || message)`.

**Câu hỏi:** Tại sao kiến trúc Merkle–Damgård bảo toàn tính kháng đụng độ từ hàm nén lên thông điệp dài tuỳ ý, nhưng lại khiến `SHA256(key || message)` bị giả mạo tức thì bằng **tấn công kéo dài độ dài**?

## Trực giác và Khám phá

Vì mã băm $t = \mathsf{SHA256}(k \parallel m)$ chính là **toàn bộ trạng thái nội bộ** của SHA-256 ngay sau khi băm xong $(k \parallel m \parallel \mathrm{pad})$, kẻ tấn công chỉ việc nạp $t$ làm `IV` mới cho hàm nén SHA-256, rồi băm tiếp phần nối thêm $m'$ (chỉ cần đoán đúng độ dài `len(k)` để tính đúng khối đệm `pad` ở giữa)! Khi đó đầu ra mới trùng khớp hoàn toàn với $\mathsf{SHA256}(k \parallel m \parallel \mathrm{pad} \parallel m')$ mà không cần biết một bit nào của khoá $k$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biến đổi Merkle–Damgård).** Cho hàm nén $h : \{0,1\}^n \times \{0,1\}^b \to \{0,1\}^n$ (với SHA-256: $n = 256$, $b = 512$) và vector khởi tạo cố định $\mathrm{IV} \in \{0,1\}^n$. Với thông điệp $m$:
1. Đệm $m$ bằng bit `1`, các bit `0`, rồi nối độ dài 64 bit $\langle \lvert m \rvert_{\text{bit}} \rangle_{64}$ ở cuối để được các khối $m_1, \dots, m_\ell \in \{0,1\}^b$ (gọi là **MD strengthening**).
2. Đặt $z_0 = \mathrm{IV}$ và tính $z_i = h(z_{i-1}, m_i)$ cho $i = 1, \dots, \ell$.
3. Xuất $H(m) = z_\ell$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Merkle–Damgård 1989).** Nếu hàm nén $h$ là kháng đụng độ, thì hàm băm $H$ xây dựng qua biến đổi Merkle–Damgård (kèm khối đệm độ dài ở cuối) cũng **kháng đụng độ** trên mọi đầu vào độ dài tuỳ ý.
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Giả sử có $m \ne m'$ thoả $H(m) = H(m')$, tức $z_\ell = z'_{\ell'}$. Nếu $\lvert m \rvert \ne \lvert m' \rvert$, khối đệm độ dài ở cuối của $m_\ell$ và $m'_{\ell'}$ khác nhau, nên $(z_{\ell-1}, m_\ell) \ne (z'_{\ell'-1}, m'_{\ell'})$ nhưng lại cho cùng đầu ra $h$ — đụng độ ngay trên $h$! Nếu $\lvert m \rvert = \lvert m' \rvert$ ($\ell = \ell'$), đi lùi từ $\ell$ về $1$: tại vị trí đầu tiên có $(z_{i-1}, m_i) \ne (z'_{i-1}, m'_i)$ mà $z_i = z'_i$, ta thu được đụng độ trên hàm nén $h$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giả mạo `SHA256(key || "user=alice&role=user")` thành quyền `admin`).**
Trong `labs/chapter07/lab07_sha256_length_ext.py`, biết khoá bí mật dài 19 byte (dễ dàng vét cạn độ dài trong vài chục lần thử) và thẻ `orig_tag = SHA256(key || "user=alice&role=user")`:
1. Tính phần đệm Merkle–Damgård cho độ dài $19 + 20 = 39$ byte: 1 byte `0x80`, $56 - 40 = 16$ byte `0x00`, và 8 byte độ dài bit $312 = \text{0x138}$, tạo thành `glue` 25 byte (làm tròn lên 64 byte).
2. Nạp `orig_tag` làm `init_state` cho `sha256_compress`, đặt `prior_len = 64`, rồi băm tiếp `b"&role=admin"`.
3. Đầu ra `forged_tag` khớp 100% với `SHA256(key || forged_msg)` trong đó `forged_msg = b"user=alice&role=user" + glue + b"&role=admin"`!
</div>

## Ứng dụng

- **Lỗ hổng API thực tế (Flickr 2009, Vimeo):** Flickr từng xác thực tham số API bằng `MD5(secret || sorted_params)`, cho phép kẻ tấn công nối thêm quyền quản trị vào cuối yêu cầu bất kỳ mà vẫn qua mặt xác thực.
- **Cách phòng tránh triệt để:** Không bao giờ dùng `H(key || msg)` với hàm băm Merkle–Damgård (MD5, SHA-1, SHA-256, SHA-512). Hãy dùng **HMAC** (Bài 07.04) hoặc chuyển sang hàm băm kháng kéo dài bẩm sinh như **SHA-3 / BLAKE2 / BLAKE3** (Bài 07.03).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính chính xác độ dài (theo byte) của phần đệm `sha256_pad` cho thông điệp có tổng độ dài $k \parallel m$ bằng: (a) 55 byte; (b) 56 byte; (c) 64 byte.

<details markdown="1">
<summary>Đáp án</summary>

Vì SHA-256 đệm tới đồng dư $56 \pmod{64}$ rồi gắn 8 byte độ dài: (a) $55 \to 56$: đệm $1 + 8 = 9$ byte (tổng 64 byte); (b) $56$ phải nhảy sang khối sau ($120$): đệm $1 + 63 + 8 = 72$ byte (tổng 128 byte); (c) $64 \to 120$: đệm $1 + 55 + 8 = 64$ byte (tổng 128 byte).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Nếu ta đổi cách ghép MAC ngây thơ thành **đặt khoá ở cuối**: `SHA256(msg || key)` thay vì `SHA256(key || msg)`, tấn công kéo dài độ dài có còn chạy được nữa không? Nếu không, cấu trúc `H(msg || key)` có thực sự an toàn hoàn toàn không?

<details markdown="1">
<summary>Đáp án</summary>

`H(msg || key)` chặn được tấn công kéo dài độ dài (vì `key` nằm sau `msg` nên kẻ tấn công không biết trạng thái sau `key`). Tuy nhiên `H(msg || key)` **vẫn không an toàn tuyệt đối**: nếu kẻ tấn công tìm được một cặp đụng độ $H(m_1) = H(m_2)$ (thậm chí trên độ dài bằng nhau), thì $H(m_1 \parallel k) = H(m_2 \parallel k)$ ngay lập tức — đây là lý do chuẩn dùng **HMAC** chứ không dùng `H(m || k)`.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giải thích vì sao trong Định lý Merkle–Damgård, bước nối khối độ dài $\langle \lvert m \rvert \rangle_{64}$ ở cuối (**MD strengthening**) là *bắt buộc*: nêu một ví dụ phản chứng đơn giản chỉ ra rằng nếu bỏ khối độ dài, hàm nén $h$ kháng đụng độ vẫn có thể sinh ra $H$ bị đụng độ ngay lập tức.

<details markdown="1">
<summary>Đáp án</summary>

Nếu chỉ đệm `100...0` mà không ghi độ dài ở cuối, hai thông điệp khác độ dài như $m_1 = \text{"A"}$ và $m_2 = \text{"A"} \parallel \text{0x80} \parallel \text{0x00}$... (hoặc khi $m_1$ kết thúc trước đệm còn $m_2$ chứa sẵn đúng các byte `0x00` của phần đệm) có thể cho ra chuỗi sau đệm **y hệt nhau**, dẫn tới $H(m_1) = H(m_2)$ mà không hề tạo đụng độ trên hàm nén $h$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai biến thể của họ SHA-2 là **SHA-256** và **SHA-512/256** (cắt 256 bit đầu của SHA-512): tại sao **SHA-512/256** lại vừa chạy nhanh hơn SHA-256 trên CPU 64 bit vừa **kháng được tấn công kéo dài độ dài**?

<details markdown="1">
<summary>Đáp án</summary>

SHA-512 dùng phép toán 64 bit nên nhanh hơn ~1,5 lần trên CPU 64 bit hiện đại. Quan trọng hơn, SHA-512/256 chỉ xuất **một nửa** trạng thái nội bộ 512 bit (256 bit bị giấu kín), nên kẻ tấn công không đọc được đủ trạng thái 512 bit để chạy tấn công kéo dài độ dài!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cấu trúc hàm nén **Davies–Meyer** ($h(H_{i-1}, m_i) = E_{m_i}(H_{i-1}) \oplus H_{i-1}$) được SHA-256 sử dụng bên trong (với mã khối chuyên biệt SHACAL-2) và lý do phép cộng feed-forward $\oplus H_{i-1}$ ngăn chặn việc đảo ngược hàm nén.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_sha256_and_length_extension()` trong `labs/chapter07/test_lab07.py` và sửa độ dài `secret_key` sang một độ dài khác để thấy kẻ tấn công vẫn giả mạo thành công chỉ bằng cách thử tối đa vài chục giá trị `key_len`.

<details markdown="1">
<summary>Đáp án</summary>

Vì `key_len` thường nằm trong khoảng 8–64 byte, chỉ cần vòng lặp thử từng `key_len` cho đến khi máy chủ chấp nhận `forged_tag`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Biến đổi Merkle–Damgård (kèm MD strengthening) bảo toàn tính kháng đụng độ từ hàm nén cố định lên thông điệp dài tuỳ ý.
- Vì xuất toàn bộ trạng thái nội bộ cuối cùng, các hàm Merkle–Damgård thuần (MD5, SHA-1, SHA-256, SHA-512) dễ bị **tấn công kéo dài độ dài**.
- Tuyệt đối không dùng `SHA256(key || msg)` làm MAC; hãy dùng **HMAC** hoặc **SHA-3 / BLAKE2 / BLAKE3**.

</div>

## Tài liệu tham khảo

- R. Merkle. "One Way Hash Functions and DES", *CRYPTO 1989*; I. Damgård. "A Design Principle for Hash Functions", *CRYPTO 1989*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 6.
- NIST FIPS 180-4. *Secure Hash Standard (SHS)*, 2015.

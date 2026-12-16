---
layout: post
title: "Dẫn xuất khoá và Băm mật khẩu: HKDF và Argon2"
chapter: '07'
order: 5
lang: vi
categories:
- chapter07
excerpt: "Mô hình Extract-then-Expand của HKDF (RFC 5869) để sinh nhiều khoá độc lập, và hàm băm mật khẩu tốn bộ nhớ Argon2id chống GPU/ASIC."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích sự khác biệt giữa **KDF cho bí mật entropy cao** (HKDF) và **KDF / băm mật khẩu entropy thấp** (Argon2id, scrypt, PBKDF2);
- mô tả hai pha **Extract** và **Expand** của HKDF (RFC 5869) cùng vai trò của `salt` và `info`;
- giải thích vì sao cần cả **salt ngẫu nhiên** lẫn **tính cứng về bộ nhớ (memory-hardness)** của Argon2id để chống lại tấn công bằng GPU và ASIC.

</div>

## Bài toán mở đầu

Sau khi hai bên hoàn tất trao đổi khoá Diffie–Hellman (Chương 09), bí mật chung $g^{xy}$ là một phần tử nhóm toán học có phân phối **không hoàn toàn đều** trên chuỗi bit — chưa dùng làm khoá AES ngay được, và giao thức còn cần tách riêng 4 khoá độc lập (khoá mã hoá chiều đi, chiều về, khoá MAC, IV). Ở một bài toán khác, máy chủ cần lưu mật khẩu người dùng vốn chỉ dài 8–12 ký tự dễ đoán.

**Câu hỏi:** Tại sao hai bài toán dẫn xuất khoá này đòi hỏi hai công cụ hoàn toàn trái ngược nhau — **HKDF** siêu nhanh và **Argon2id** cố tình chậm, ngốn hàng chục megabyte RAM?

## Trực giác và Khám phá

- **HKDF (cho bí mật mạnh như khoá DH, TRNG):** Dữ liệu đầu vào (IKM) đã có sẵn $\ge 128$ bit entropy nhưng phân phối chưa đều; chỉ cần pha **Extract** nén hết min-entropy về một khoá giả ngẫu nhiên chuẩn (`PRK`), rồi pha **Expand** giãn `PRK` kèm nhãn ngữ cảnh `info` thành bao nhiêu khoá con độc lập tuỳ ý.
- **Băm mật khẩu (cho mật khẩu yếu của con người):** Mật khẩu thường chỉ có 30–50 bit entropy, nên kẻ đánh cắp cơ sở dữ liệu chắc chắn sẽ thử vét cạn từ điển. Để làm kẻ tấn công phá sản về chi phí phần cứng:
  1. Dùng **salt ngẫu nhiên 16 byte riêng cho mỗi tài khoản** (xoá bỏ bảng cầu vồng precompute và làm hai người trùng mật khẩu có mã băm khác nhau).
  2. Dùng hàm **tốn bộ nhớ (memory-hard)** như **Argon2id**: bắt buộc mỗi lần kiểm tra một mật khẩu phải cấp phát và truy cập ngẫu nhiên hàng chục MB RAM, đánh thẳng vào điểm yếu thiếu bộ nhớ trên mỗi nhân của GPU và ASIC!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (HKDF-SHA256 — RFC 5869).** Cho muối công khai $\mathrm{salt}$, vật liệu khoá đầu vào $\mathrm{IKM}$ và chuỗi ngữ cảnh $\mathrm{info}$:
1. **Extract:** $\mathrm{PRK} = \mathrm{HMAC}(\mathrm{salt}, \mathrm{IKM})$ (nếu không có $\mathrm{salt}$, dùng $32$ byte `0x00`).
2. **Expand:** với $T_0 = \varepsilon$ và $i = 1, 2, \dots, N = \lceil L / 32 \rceil$:

$$
T_i = \mathrm{HMAC}(\mathrm{PRK}, T_{i-1} \parallel \mathrm{info} \parallel \langle i \rangle_8), \qquad \mathrm{OKM} = (T_1 \parallel \dots \parallel T_N)[0 : L] .
$$
</div>

<div class="textbook-statement" markdown="1">
**Ba tham số của Argon2id (RFC 9106).** Argon2id là phiên bản lai kết hợp **Argon2i** (truy cập bộ nhớ độc lập mật khẩu, chống tấn công kênh kề cache) ở lượt đầu và **Argon2d** (truy cập phụ thuộc dữ liệu, chống hoán đổi thời gian–bộ nhớ trên ASIC) ở các lượt sau, cấu hình bởi: (1) chi phí bộ nhớ $m$ (ví dụ 19–64 MiB); (2) số vòng lặp $t$; (3) độ song song $p$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm chứng HKDF-SHA256 chuẩn RFC 5869 và tách miền bằng `info`).**
Trong `labs/chapter07/lab07_hmac_hkdf.py`, chạy `hkdf_sha256` trên Test Case 1 của RFC 5869 (`ikm = 22 byte 0x0b`, `salt = 0001..0c`, `info = f0f1..f9`, $L = 42$ byte) cho ra chính xác chuỗi 42 byte `3cb25f25...85865`. Trong ứng dụng thực tế, chỉ cần đổi `info = b"aes-enc"` và `info = b"hmac-auth"` trên cùng `prk` để thu được hai khoá hoàn toàn độc lập nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tại sao PBKDF2 vẫn thua GPU còn Argon2id thì chặn được).** Một card đồ hoạ RTX hiện đại có hơn 10.000 nhân tính toán song song rất mạnh cho `PBKDF2-HMAC-SHA256` (vì PBKDF2 chỉ cần vài trăm byte bộ nhớ đệm mỗi nhân). Trái lại, nếu cấu hình Argon2id đòi $64\,\mathrm{MiB}$ RAM mỗi lần thử, một GPU có 24 GB VRAM chỉ chạy song song tối đa khoảng $375$ luồng cùng lúc, làm tốc độ vét cạn giảm hàng trăm lần!
</div>

## Ứng dụng

- **TLS 1.3 Key Schedule:** Toàn bộ quá trình dẫn xuất khoá trong TLS 1.3 là một cây gọi `HKDF-Extract` và `HKDF-Expand-Label` nối tiếp nhau (tách riêng khoá handshake, khoá ứng dụng chiều gửi/nhận, `iv`, và khoá nối phiên).
- **Lưu trữ mật khẩu chuẩn OWASP:** OWASP khuyến nghị **Argon2id** (tối thiểu 19 MiB RAM, 2 vòng lặp, hoặc 46 MiB / 1 vòng) cho mọi hệ thống xác thực mới thay cho bcrypt và PBKDF2.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu dùng `HKDF-SHA256` để dẫn xuất một chuỗi khoá dài $L = 80$ byte từ `PRK`, pha `HKDF-Expand` phải thực hiện bao nhiêu lần gọi `HMAC-SHA256`?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi lần gọi HMAC-SHA256 sinh 32 byte, nên $N = \lceil 80 / 32 \rceil = 3$ lần gọi ($T_1, T_2, T_3$, tổng 96 byte rồi cắt lấy 80 byte đầu).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Một lập trình viên dùng một **hằng số `salt` cố định chung cho toàn hệ thống** (`salt = b"my_app_salt"`) khi băm mật khẩu người dùng bằng Argon2id. Cách làm này giải quyết được gì và *không* giải quyết được gì?

<details markdown="1">
<summary>Đáp án</summary>

Salt chung toàn hệ thống chỉ chặn được các bảng tra cứu dựng sẵn *chung cho mọi website* trên Internet, nhưng **vẫn để lộ ngay lập tức hai người dùng trong cùng hệ thống có mật khẩu giống nhau** (trùng hash) và vẫn cho phép kẻ tấn công dựng bảng cầu vồng riêng cho website đó hoặc thử 1 mật khẩu phổ biến cho hàng triệu tài khoản cùng lúc. Salt bắt buộc phải **ngẫu nhiên duy nhất cho từng người dùng**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giải thích vì sao trong công thức `HKDF-Expand`, bước lặp $T_i = \mathrm{HMAC}(\mathrm{PRK}, T_{i-1} \parallel \mathrm{info} \parallel \langle i \rangle_8)$ phải nối thêm chỉ số bộ đếm 1 byte $\langle i \rangle_8$ (và tại sao đầu ra tối đa của HKDF-SHA256 giới hạn ở $255 \times 32 = 8{,}160$ byte).

<details markdown="1">
<summary>Đáp án</summary>

Nhờ chỉ số $\langle i \rangle_8$ luôn tăng ($1, 2, \dots, 255$), đầu vào của các lần gọi $\mathrm{HMAC}(\mathrm{PRK}, \cdot)$ không bao giờ trùng nhau ngay cả khi $T_{i-1}$ rơi vào chu kỳ ngắn hoặc khi `info` rỗng. Vì $\langle i \rangle_8$ chỉ rộng 1 byte ($1 \dots 255$), số khối tối đa là $255$ khối, tức $255 \times 32 = 8{,}160$ byte.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Khi chuyển đổi một hệ thống cũ đang dùng `MD5(password)` sang `Argon2id` mà không thể buộc hàng triệu người dùng đổi mật khẩu ngay lập tức, nêu giải pháp **nâng cấp băm mật khẩu (re-hashing / peppering)** an toàn ngay cả trước khi người dùng đăng nhập lại.

<details markdown="1">
<summary>Đáp án</summary>

(1) **Ngắn hạn cho tài khoản chưa đăng nhập lại:** tính ngay `Argon2id(MD5(password), new_salt)` trên toàn bộ cơ sở dữ liệu cũ để bảo vệ các hash MD5 tĩnh; (2) **Khi người dùng đăng nhập:** xác minh mật khẩu khớp rồi tính lại `Argon2id(password, fresh_salt)` trực tiếp trên mật khẩu gốc để thay thế hoàn toàn lớp MD5 cũ.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu sự khác biệt giữa **Salt** (lưu công khai cạnh password hash trong DB) và **Pepper** (bí mật toàn cục lưu trong HSM hoặc biến môi trường tách rời DB) — tại sao Pepper bảo vệ thêm được khi kẻ tấn công chỉ lấy trộm được bản sao lưu cơ sở dữ liệu (SQL dump)?

**Luyện tập thêm.**

**Bài tập 6.** Chạy `hkdf_sha256` trong `labs/chapter07/lab07_hmac_hkdf.py` với cùng `ikm`, `salt` nhưng hai chuỗi `info` khác nhau (`b"enc"` và `b"mac"`) và xác nhận hai khoá đầu ra hoàn toàn độc lập.

<details markdown="1">
<summary>Đáp án</summary>

Chỉ một thay đổi nhỏ ở `info` làm thay đổi hoàn toàn mọi byte của khoá đầu ra nhờ tính chất PRF của HMAC-SHA256.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **HKDF** dùng mô hình **Extract-then-Expand** (RFC 5869) để biến bí mật entropy cao (như Diffie–Hellman) thành nhiều khoá con độc lập gắn nhãn `info`.
- Lưu mật khẩu đòi hỏi **salt ngẫu nhiên riêng từng tài khoản** kết hợp hàm tốn bộ nhớ **Argon2id** (RFC 9106) để chặn tấn công song song trên GPU và ASIC.

</div>

## Tài liệu tham khảo

- H. Krawczyk. "Cryptographic Extraction and Key Derivation: The HKDF Scheme", *CRYPTO 2010* (RFC 5869).
- A. Biryukov, D. Dinu, D. Khovratovich. "Argon2: New Generation of Memory-Hard Functions for Password Hashing", *EuroS&P 2016* (RFC 9106).
- OWASP Password Storage Cheat Sheet.

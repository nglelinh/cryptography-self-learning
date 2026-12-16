---
layout: post
title: "Cấu trúc Bọt biển (Sponge), SHA-3 và BLAKE2/BLAKE3"
chapter: '07'
order: 3
lang: vi
categories:
- chapter07
excerpt: "Mô hình bọt biển hai pha Hấp thụ – Vắt kiệt của Keccak/SHA-3, vai trò của rate r và capacity c, miễn nhiễm kéo dài độ dài, XOF SHAKE và BLAKE3 song song."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả hai pha **Hấp thụ (Absorb)** và **Vắt kiệt (Squeeze)** của cấu trúc Bọt biển (Sponge);
- phân biệt tốc độ $r$ (rate) và dung lượng bí mật $c$ (capacity), và nêu biên an toàn $2^{c/2}$ của Bertoni et al.;
- giải thích vì sao SHA-3 miễn nhiễm hoàn toàn với tấn công kéo dài độ dài, cách hoạt động của XOF (`SHAKE128/256`) và ưu thế song song của cây Merkle trong `BLAKE3`.

</div>

## Bài toán mở đầu

Cấu trúc Merkle–Damgård có hai nhược điểm cố hữu: xuất hết trạng thái nội bộ (gây lỗi kéo dài độ dài) và không thể mở rộng đầu ra dài hơn kích thước trạng thái (256 bit) một cách tự nhiên. Khi NIST mở cuộc thi **SHA-3 (2007–2012)** sau các vết nứt trên MD5 và SHA-1, thiết kế chiến thắng **Keccak** đã mang đến một kiến trúc hoàn toàn khác biệt: **Bọt biển (Sponge)**.

**Câu hỏi:** Cấu trúc Bọt biển tách biệt "tốc độ" ($r$) và "độ an toàn" ($c$) như thế nào để vừa miễn nhiễm tấn công kéo dài độ dài vừa xuất được độ dài tuỳ ý (XOF)?

## Trực giác và Khám phá

Hãy hình dung trạng thái nội bộ $b = r + c$ bit của Keccak ($b = 1600$ bit) như một miếng bọt biển:
- Phần trên dài **$r$ bit (rate)** giao tiếp trực tiếp với bên ngoài: ở pha **Hấp thụ**, từng khối thông điệp $r$ bit được XOR vào phần trên rồi chạy qua hoán vị công khai $f$ (Keccak-$p[1600]$); ở pha **Vắt kiệt**, mỗi lần xuất ra $r$ bit từ phần trên rồi lại chạy $f$ để vắt tiếp bao nhiêu bit tuỳ thích!
- Phần dưới dài **$c$ bit (capacity)** **không bao giờ lộ ra ngoài hay bị XOR trực tiếp bởi đầu vào**. Vì kẻ tấn công không bao giờ thấy được toàn bộ $1600$ bit trạng thái (chỉ thấy phần $r$ bit), tấn công kéo dài độ dài trở nên bất khả thi!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cấu trúc Bọt biển — Bertoni, Daemen, Peeters, Van Assche).** Cho hoán vị $f : \{0,1\}^b \to \{0,1\}^b$ với $b = r + c$. Đệm thông điệp $m$ thành các khối $r$ bit $m_1, \dots, m_\ell$:
1. **Hấp thụ (Absorb):** khởi tạo $S = 0^b$. Với mỗi $i = 1, \dots, \ell$: XOR $m_i$ vào $r$ bit đầu của $S$, rồi cập nhật $S \leftarrow f(S)$.
2. **Vắt kiệt (Squeeze):** lấy $r$ bit đầu của $S$ nối vào đầu ra; nếu chưa đủ độ dài $d$ yêu cầu thì tiếp tục cập nhật $S \leftarrow f(S)$ và lấy thêm $r$ bit đầu cho tới khi đủ $d$ bit.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Không phân biệt được của Sponge — 2008).** Nếu $f$ là hoán vị ngẫu nhiên lý tưởng trên $b = r + c$ bit, thì cấu trúc Bọt biển không thể phân biệt được với một hàm tiên tri ngẫu nhiên (Random Oracle) trước mọi kẻ tấn công tốn ít hơn $O(2^{c/2})$ lần gọi $f$ — bất kể $r$ lớn hay nhỏ!
</div>

<div class="textbook-statement" markdown="1">
**Tham số chuẩn NIST FIPS 202 (2015).** Tất cả dùng $b = 1600$ bit:
- **SHA3-256:** $c = 512$, $r = 1088$ bit $\implies$ an toàn $2^{512/2} = 2^{256}$ chống tiền ảnh và $2^{128}$ chống đụng độ.
- **SHA3-512:** $c = 1024$, $r = 576$ bit $\implies$ an toàn $2^{256}$ chống đụng độ.
- **SHAKE128 / SHAKE256 (XOF):** hàm mở rộng đầu ra độ dài tuỳ ý, dùng rộng rãi trong mật mã hậu lượng tử (ML-KEM, ML-DSA).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đánh đổi tốc độ và an toàn qua $(r, c)$).** Với $b = 1600$ bit cố định:
- Chọn `SHA3-256` ($c = 512, r = 1088$): mỗi lần gọi hoán vị $f$ hấp thụ được $1088 / 8 = 136$ byte.
- Chọn `SHA3-512` ($c = 1024, r = 576$): mỗi lần gọi $f$ chỉ hấp thụ $576 / 8 = 72$ byte (chậm hơn gần một nửa), đổi lại dung lượng ẩn $c = 1024$ cho mức an toàn $2^{512}$ tổng quát / $2^{256}$ chống đụng độ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (BLAKE2 và BLAKE3).** Trong thực hành phần mềm trên CPU, **SHA-3** chậm hơn SHA-256 (nếu CPU có tập lệnh tăng tốc SHA-NI). **BLAKE2b/BLAKE2s** (RFC 7693, dùng trong WireGuard, nhân Linux, Argon2) kế thừa lõi ChaCha chạy nhanh hơn cả SHA-256 bằng phần mềm thuần, còn **BLAKE3 (2020)** tổ chức các khối 1 KiB thành **cây Merkle nhị phân**, cho phép dùng SIMD (AVX-512) và đa luồng xử lý tốc độ trên 10 GB/s!
</div>

## Ứng dụng

- **XOF trong Mật mã Hậu lượng tử:** `SHAKE128` và `SHAKE256` là thành phần không thể thiếu của **ML-KEM (Kyber)** và **ML-DSA (Dilithium)** để giãn hạt giống ngắn thành toàn bộ ma trận đa thức trên vòng $\mathbb{Z}_q[X]/(X^{256}+1)$.
- **KMAC & TupleHash (NIST SP 800-185):** Nhờ tính chất bọt biển miễn nhiễm kéo dài độ dài, `SHA-3(key || msg)` (chính thức chuẩn hoá thành `KMAC`) có thể làm MAC trực tiếp chỉ trong một lượt băm mà không cần bọc hai lớp như HMAC!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu dùng `SHAKE128` (có $b = 1600, c = 256, r = 1344$ bit) để sinh một dòng khoá dài $1{,}000$ byte, cần gọi hoán vị Keccak-$p[1600]$ tối thiểu bao nhiêu lần ở pha Vắt kiệt?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi lần vắt kiệt thu được $r = 1344\text{ bit} = 168$ byte. Lần lấy đầu tiên sau pha hấp thụ cho 168 byte, nên để đủ $1{,}000$ byte cần thêm $\lceil (1000 - 168)/168 \rceil = \lceil 832 / 168 \rceil = 5$ lần gọi hoán vị $f$ ở pha vắt kiệt (tổng cộng 6 khối $r$-bit được trích xuất).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong cấu trúc Bọt biển, nếu ta đặt $c = 0$ (tức $r = b = 1600$), toàn bộ tính an toàn của hàm băm sụp đổ hoàn toàn dù hoán vị $f$ vẫn rất phức tạp?

<details markdown="1">
<summary>Đáp án</summary>

Khi $c = 0$, $r = b$, nghĩa là đầu ra $H(m)$ chính là **toàn bộ trạng thái nội bộ** $S$! Vì $f$ là hoán vị công khai khả nghịch ($f^{-1}$ tính được dễ dàng theo nguyên lý Kerckhoffs), kẻ tấn công chỉ cần lấy $f^{-1}$ ngược lại để tìm tiền ảnh hoặc ghép khối giả mạo đụng độ trong $O(1)$! Dung lượng ẩn $c > 0$ là phần bí mật chặn việc đảo ngược $f$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giải thích tại sao đối với `SHA3-256`, kẻ tấn công không thể thực hiện tấn công kéo dài độ dài trên `SHA3-256(key || msg)` ngay cả khi biết chính xác `len(key)` và toàn bộ mã băm 256 bit.

<details markdown="1">
<summary>Đáp án</summary>

Để nối tiếp quá trình hấp thụ, kẻ tấn công cần biết toàn bộ trạng thái 1600 bit của miếng bọt biển trước khi chạy $f$. Nhưng đầu ra `SHA3-256` chỉ lộ đúng **256 bit** trong tổng số 1600 bit (1344 bit còn lại — bao gồm cả phần capacity $c = 512$ bit — hoàn toàn bị giấu kín). Không thể khôi phục 1344 bit bị ẩn từ 256 bit đầu ra, nên tấn công kéo dài độ dài bị chặn đứng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh **SHA-256**, **SHA3-256** và **BLAKE3** khi cần chọn hàm băm cho: (a) tính checksum nhanh trên ổ NVMe cho tệp 10 GB trên máy chủ đa nhân; (b) mở rộng hạt giống trong chuẩn hậu lượng tử ML-KEM.

<details markdown="1">
<summary>Đáp án</summary>

(a) **BLAKE3** vượt trội nhờ cấu trúc cây Merkle nhị phân cho phép song song hoá hoàn toàn qua SIMD và đa nhân (nhanh hơn nhiều lần SHA-256 và SHA3-256 tuần tự). (b) **SHAKE128/256** (họ SHA-3) là XOF chuẩn NIST xuất chuỗi dài tuỳ ý tự nhiên mà không cần bọc vòng lặp như HKDF.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cơ chế **Domain Separation** (phân tách miền bằng hậu tố bit `01` cho SHA-3, `1111` cho SHAKE) trong chuẩn NIST FIPS 202 để đảm bảo cùng một hàm Keccak-$p[1600]$ nhưng `SHA3-256(m)` và `SHAKE256(m, 256)` luôn cho hai kết quả hoàn toàn độc lập nhau.

**Luyện tập thêm.**

**Bài tập 6.** Dùng mô-đun `hashlib` chuẩn của Python 3 để gọi `hashlib.sha3_256(b"abc").hexdigest()` và `hashlib.shake_128(b"abc").hexdigest(32)` rồi kiểm tra hai giá trị này hoàn toàn khác nhau.

<details markdown="1">
<summary>Đáp án</summary>

`sha3_256(b"abc")` là `3a985da7...`, còn `shake_128(b"abc").hexdigest(32)` là `5881092d...`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Cấu trúc Bọt biển (Keccak / SHA-3) dùng hoán vị công khai $f$ trên trạng thái $b = r + c$ bit với hai pha **Hấp thụ** và **Vắt kiệt**.
- Phần dung lượng ẩn $c$ (capacity) bảo đảm an toàn $2^{c/2}$ và giấu trạng thái nội bộ, loại bỏ triệt để tấn công kéo dài độ dài.
- Họ XOF (`SHAKE128/256`) xuất độ dài tuỳ ý, còn `BLAKE3` dùng cây Merkle để đạt tốc độ song song vượt trội.

</div>

## Tài liệu tham khảo

- G. Bertoni, J. Daemen, M. Peeters, G. Van Assche. "On the Indifferentiability of the Sponge Construction", *EUROCRYPT 2008*.
- NIST FIPS 202. *SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*, 2015.
- J.-P. Aumasson et al. *BLAKE3: One Function, Fast Everywhere*, 2020.

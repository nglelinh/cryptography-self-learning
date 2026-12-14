---
layout: post
title: "Ứng dụng hiện đại: Mật mã trong đời sống: HTTPS, ví điện tử, tin nhắn"
chapter: '00'
order: 8
lang: vi
categories:
- chapter00
excerpt: "Ba hệ thống dùng hằng ngày và các nguyên thuỷ mật mã bên trong: TLS 1.3 sau ổ khoá HTTPS, thẻ chip và mã OTP trong thanh toán, giao thức Signal trong ứng dụng nhắn tin."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kể các bước chính của một kết nối HTTPS (TLS 1.3) và mục tiêu an toàn mà mỗi bước đáp ứng;
- giải thích vì sao thẻ chip khó sao chép hơn thẻ từ, và cách mã OTP theo thời gian (TOTP) được tính;
- mô tả mã hoá đầu cuối và các tính chất bảo mật chuyển tiếp của giao thức Signal;
- chỉ ra chương nào của khoá học giải thích từng thành phần.

</div>

Bài này không đi vào chi tiết thuật toán; mục đích là cho thấy các khái niệm ở Bài 00.01–00.04 xuất hiện ở đâu trong những hệ thống bạn dùng mỗi ngày.

## HTTPS: TLS 1.3

Khi trình duyệt hiện ổ khoá cạnh địa chỉ `https://`, kết nối đã đi qua giao thức TLS. Phiên bản hiện hành là TLS 1.3 (RFC 8446). Phần bắt tay gồm các bước chính:

1. **Trao đổi khoá.** Trình duyệt và máy chủ mỗi bên gửi một khoá công khai tạm thời (thường là X25519, Chương 11; từ năm 2024 các trình duyệt lớn còn dùng dạng lai X25519MLKEM768, Chương 15). Từ đó hai bên tính được một bí mật chung mà người nghe lén không tính được (Diffie–Hellman, Chương 09).
2. **Xác thực máy chủ.** Máy chủ gửi chứng chỉ (do một tổ chức cấp chứng chỉ ký) và ký lên toàn bộ nội dung bắt tay bằng khoá bí mật của mình (chữ ký số, Chương 12). Trình duyệt kiểm tra chữ ký và chuỗi chứng chỉ.
3. **Dẫn xuất khoá.** Từ bí mật chung, hàm HKDF (Chương 07) sinh ra các khoá riêng cho mỗi chiều.
4. **Mã hoá bản ghi.** Mọi dữ liệu sau đó được bảo vệ bằng AEAD: AES-GCM hoặc ChaCha20-Poly1305 (Chương 06), với nonce khác nhau cho mỗi bản ghi.

| Bước | Nguyên thuỷ | Mục tiêu |
|---|---|---|
| Trao đổi khoá tạm thời | ECDH (X25519), ML-KEM | thoả thuận khoá, bảo mật chuyển tiếp |
| Chứng chỉ và chữ ký bắt tay | ECDSA, RSA-PSS, Ed25519 | xác thực máy chủ |
| Dẫn xuất khoá | HKDF với SHA-256 | tách khoá cho từng mục đích |
| Bản ghi | AES-GCM, ChaCha20-Poly1305 | bảo mật, toàn vẹn |

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bảo mật chuyển tiếp).** Một giao thức có **bảo mật chuyển tiếp** (forward secrecy) nếu việc lộ khoá dài hạn của một bên trong tương lai không giúp giải mã các phiên đã kết thúc trước đó.
</div>

TLS 1.3 đạt bảo mật chuyển tiếp vì khoá phiên đến từ khoá Diffie–Hellman *tạm thời*, bị xoá sau phiên; khoá dài hạn của máy chủ chỉ dùng để ký. Trong TLS 1.2 với trao đổi khoá RSA (đã bị bỏ trong TLS 1.3), kẻ ghi lại lưu lượng hôm nay và lấy được khoá RSA của máy chủ năm sau sẽ giải mã được mọi phiên cũ.

## Thanh toán: thẻ chip, token và OTP

**Thẻ từ** lưu dữ liệu cố định; đọc trộm một lần là sao chép được thẻ. **Thẻ chip EMV** chứa một khoá bí mật không bao giờ rời khỏi chip. Với mỗi giao dịch, chip tính một **mã xác thực giao dịch** (cryptogram) bằng một hàm kiểu MAC trên số tiền, ngày, một số ngẫu nhiên của máy POS và bộ đếm giao dịch. Ngân hàng phát hành, vốn giữ cùng khoá, kiểm tra mã này. Sao chép dữ liệu đọc được từ chip không giúp tạo cryptogram cho giao dịch mới: đây là xác thực bằng MAC (Bài 00.01) cộng với số ngẫu nhiên chống phát lại.

**Ví điện tử trên điện thoại** (Apple Pay, Google Pay, Samsung Pay) không gửi số thẻ thật cho cửa hàng mà gửi một **token** riêng cho thiết bị, kèm cryptogram cho từng giao dịch, theo cùng nguyên tắc.

**Mã OTP** trong ứng dụng ngân hàng hay ứng dụng xác thực thường theo chuẩn TOTP (RFC 6238), xây trên HOTP (RFC 4226): mã là vài chữ số trích từ HMAC (Chương 07) của khoá bí mật và bộ đếm thời gian.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (HOTP và TOTP).** Với khoá bí mật $K$ và bộ đếm 8 byte $C$, đặt $h = \mathrm{HMAC}(K, C)$. Lấy $o$ là 4 bit thấp của byte cuối của $h$, đọc 4 byte $h[o..o+3]$ thành số nguyên không dấu, bỏ bit cao nhất, rồi lấy dư cho $10^d$: đó là $\mathrm{HOTP}(K, C)$ gồm $d$ chữ số. **TOTP** là HOTP với $C = \lfloor (t - T_0) / X \rfloor$, trong đó $t$ là thời gian Unix, thường $T_0 = 0$ và $X = 30$ giây.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Vector thử của RFC 6238).** Khoá là 20 byte ASCII "12345678901234567890", HMAC-SHA1, $d = 8$. Tại $t = 59$ giây, $C = \lfloor 59/30 \rfloor = 1$ và TOTP là 94287082. Tại $t = 1111111109$, $C = 37037036$ và TOTP là 07081804. Với $d = 6$ và $C = 0$, HOTP là 755224 (RFC 4226).
</div>

~~~python
import hmac, hashlib, struct

def hotp(key: bytes, counter: int, digits: int = 6) -> str:
    h = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    o = h[-1] & 0x0F
    code = (int.from_bytes(h[o:o + 4], "big") & 0x7FFFFFFF) % 10**digits
    return str(code).zfill(digits)

def totp(key: bytes, t: int, step: int = 30, digits: int = 8) -> str:
    return hotp(key, t // step, digits)

K = b"12345678901234567890"
assert hotp(K, 0) == "755224"
assert totp(K, 59) == "94287082"
assert totp(K, 1111111109) == "07081804"
~~~

<div class="textbook-statement" markdown="1">
**Giới hạn của OTP.** OTP chứng minh bạn đang giữ khoá $K$ (trong điện thoại) tại thời điểm hiện tại. Nó không chống được trang lừa đảo chuyển tiếp mã của bạn ngay lập tức cho kẻ gian. Chuẩn WebAuthn/passkey (Chương 13) gắn chữ ký vào tên miền của trang nên chống được kiểu lừa đảo này.
</div>

## Nhắn tin: mã hoá đầu cuối với Signal

Trong mã hoá **đầu cuối** (end-to-end), chỉ thiết bị của người gửi và người nhận có khoá; máy chủ chỉ chuyển các bản mã. Giao thức Signal (dùng trong Signal và WhatsApp, và trong chế độ mã hoá đầu cuối của một số ứng dụng khác) gồm hai phần:

- **Thoả thuận khoá ban đầu** X3DH, và từ năm 2023 là PQXDH có thêm thành phần hậu lượng tử: nhiều phép Diffie–Hellman giữa khoá danh tính và khoá tạm thời của hai bên, cho phép bắt đầu trò chuyện cả khi người nhận đang ngoại tuyến.
- **Double Ratchet**: mỗi tin nhắn dùng một khoá mới. Khoá được "vặn" (ratchet) tiến lên bằng hàm dẫn xuất khoá sau mỗi tin, và được trộn thêm một phép Diffie–Hellman mới mỗi khi hai bên trao đổi lượt.

Kết quả là hai tính chất: **bảo mật chuyển tiếp** (lộ khoá hôm nay không giải mã được tin cũ, vì các khoá cũ đã bị xoá và hàm dẫn xuất không đảo ngược được) và **an toàn sau khi bị xâm nhập** (post-compromise security: sau khi kẻ tấn công mất quyền truy cập, phép Diffie–Hellman mới tiếp theo sẽ đưa cuộc trò chuyện trở lại an toàn).

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Mã hoá đầu cuối bảo vệ *nội dung*, không bảo vệ *siêu dữ liệu* như ai nhắn cho ai và lúc nào, và không bảo vệ khi chính thiết bị bị chiếm quyền. Người dùng cũng cần so "mã an toàn" (safety number) để chắc chắn khoá công khai nhận được đúng là của người kia, không phải của kẻ đứng giữa.
</div>

## Bài tập

**Bài tập 1.** Kẻ tấn công ghi lại toàn bộ lưu lượng TLS 1.3 của một ngân hàng trong năm 2026, rồi năm 2028 đánh cắp được khoá ký dài hạn của máy chủ. Kẻ đó đọc được các phiên năm 2026 không? Nếu kẻ đó có máy tính lượng tử đủ lớn năm 2035 thì sao?

<details>
<summary>Đáp án</summary>

Năm 2028: không, nhờ bảo mật chuyển tiếp; khoá ký chỉ cho phép giả mạo máy chủ trong tương lai. Năm 2035: nếu phiên dùng X25519 thuần thì máy tính lượng tử giải được bài toán logarit rời rạc từ khoá tạm thời đã ghi lại, nên đọc được. Đây là lý do triển khai trao đổi khoá lai X25519MLKEM768 ngay từ bây giờ ("ghi lại hôm nay, giải mã sau").

</details>

**Bài tập 2.** Tính $C$ của TOTP (bước 30 giây) tại $t = 1\,234\,567\,890$.

<details>
<summary>Đáp án</summary>

$C = \lfloor 1\,234\,567\,890 / 30 \rfloor = 41\,152\,263$. (RFC 6238 cho TOTP 8 chữ số với SHA-1 tại thời điểm này là 89005924.)

</details>

**Bài tập 3.** Vì sao cryptogram của thẻ chip phải chứa số ngẫu nhiên do máy POS sinh ra, không chỉ số tiền và ngày?

<details>
<summary>Đáp án</summary>

Để chống phát lại: nếu không, kẻ gian ghi lại cryptogram của một giao dịch có thể gửi lại nó cho một giao dịch khác cùng số tiền, cùng ngày. Số ngẫu nhiên mới cho mỗi giao dịch làm cryptogram cũ vô dụng.

</details>

**Bài tập 4.** Ghép mỗi tính chất với mục tiêu ở Bài 00.01: (a) máy chủ ký lên nội dung bắt tay; (b) AEAD trên bản ghi TLS; (c) so mã an toàn trong Signal.

<details>
<summary>Đáp án</summary>

(a) xác thực máy chủ; (b) bảo mật và toàn vẹn; (c) xác thực khoá công khai của người đối thoại (chống kẻ đứng giữa).

</details>

## Tóm tắt

- HTTPS = trao đổi khoá tạm thời + chữ ký xác thực máy chủ + HKDF + AEAD; nhờ khoá tạm thời mà có bảo mật chuyển tiếp.
- Thẻ chip và ví điện tử dùng khoá bí mật trong thiết bị để tạo cryptogram cho từng giao dịch; OTP là HMAC của khoá và thời gian.
- Signal dùng X3DH/PQXDH và Double Ratchet để mã hoá đầu cuối với bảo mật chuyển tiếp và an toàn sau khi bị xâm nhập.

## Tài liệu tham khảo

- E. Rescorla. RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.
- D. M'Raihi và cộng sự. RFC 4226, *HOTP: An HMAC-Based One-Time Password Algorithm*, 2005; RFC 6238, *TOTP: Time-Based One-Time Password Algorithm*, 2011.
- T. Perrin, M. Marlinspike. *The Double Ratchet Algorithm* và *The X3DH Key Agreement Protocol*, đặc tả của Signal, 2016; E. Kret, R. Schmidt. *The PQXDH Key Agreement Protocol*, 2023.
- EMVCo. *EMV Integrated Circuit Card Specifications for Payment Systems*, Book 2: Security and Key Management.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chương 13.

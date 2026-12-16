---
layout: post
title: "Tấn công Padding Oracle trên CBC"
chapter: '06'
order: 4
lang: vi
categories:
- chapter06
excerpt: "Cách chỉ 1 bit phản hồi lỗi đệm PKCS#7 biến máy chủ thành hàm tiên tri CCA, cho phép giải mã toàn bộ bản mã AES-CBC từng byte một mà không cần biết khoá."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cơ chế giải mã CBC $P_i = D_k(C_i) \oplus C_{i-1}$ cho phép kẻ tấn công điều khiển trực tiếp từng byte của $P_i$ thông qua sửa $C_{i-1}$;
- trình bày thuật toán Vaudenay giải mã toàn bộ khối 16 byte trong tối đa $16 \times 256 = 4{,}096$ truy vấn tới Padding Oracle;
- giải thích vì sao các lỗi cài đặt kiểu "MAC-then-Encrypt" hay thông báo lỗi khác biệt dẫn tới tấn công thực tế như Lucky 13 và POODLE.

</div>

## Bài toán mở đầu

Giả sử một ứng dụng web mã hoá cookie phiên bằng **AES-CBC chuẩn** với khoá bí mật 128 bit trên máy chủ, dùng IV ngẫu nhiên hoàn toàn mới cho mỗi người dùng — tức đạt an toàn IND-CPA chặt chẽ! Khi trình duyệt gửi cookie lên, máy chủ giải mã AES-CBC: nếu đệm PKCS#7 bị lỗi, máy chủ trả về mã lỗi HTTP `500 Invalid Padding`; nếu đệm đúng nhưng nội dung cookie sai, máy chủ trả về `403 Forbidden`.

**Câu hỏi:** Chỉ từ **đúng 1 bit thông tin** (*đệm hợp lệ hay không hợp lệ*), làm thế nào kẻ tấn công giải mã được toàn bộ cookie bí mật trong chưa đầy 1 giây mà không cần biết một bit nào của khoá AES?

## Trực giác và Khám phá

Hãy nhớ lại công thức giải mã khối thứ $i$ trong CBC:

$$
P_i = I_i \oplus C_{i-1}, \qquad \text{với } I_i = D_k(C_i) .
$$

$I_i$ là giá trị trung gian sau khi qua hàm $D_k$ — kẻ tấn công không biết nó, nhưng $C_{i-1}$ thì nằm trọn trong tay kẻ tấn công! Nếu kẻ tấn công sửa byte cuối $C'_{i-1}[15] = g \in \{0, \dots, 255\}$ rồi gửi cặp $(C'_{i-1}, C_i)$ lên máy chủ, máy chủ sẽ tính byte cuối của bản rõ giải mã là $P'_i[15] = I_i[15] \oplus g$. Trong tất cả 256 giá trị thử $g$, sẽ có đúng một giá trị làm $P'_i[15] = \text{0x01}$ — khiến máy chủ trả về "đệm hợp lệ"! Ngay khoảnh khắc đó, kẻ tấn công đọc được $I_i[15] = g \oplus \text{0x01}$, rồi suy ra ngay byte bí mật thật:

$$
P_i[15] = I_i[15] \oplus C_{i-1}[15] .
$$

Sau khi biết $I_i[15]$, kẻ tấn công ép byte cuối thành $\text{0x02}$ bằng cách đặt $C'_{i-1}[15] = I_i[15] \oplus \text{0x02}$, rồi lặp lại trò chơi cho byte kế cuối $P_i[14]$ để tìm đệm hợp lệ $\text{0x02 0x02}$ — cứ thế lùi dần cho tới hết cả 16 byte của khối!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Padding Oracle).** Một *Padding Oracle* là một hộp đen $\mathcal{O}(\mathrm{IV}, C) \in \{\mathsf{True}, \mathsf{False}\}$ nhận bản mã CBC bất kỳ và trả về $\mathsf{True}$ khi và chỉ khi bản rõ giải mã $\mathsf{Dec}_k(\mathrm{IV}, C)$ có phần đệm PKCS#7 hợp lệ.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tấn công Vaudenay 2002).** Với một cặp khối $(C_{i-1}, C_i)$ bất kỳ của AES-CBC-PKCS#7, tồn tại thuật toán khôi phục trọn vẹn cả 16 byte của khối bản rõ $P_i$ bằng tối đa $16 \times 256 = 4{,}096$ truy vấn (trung bình $\approx 2{,}048$ truy vấn) tới Padding Oracle $\mathcal{O}$.
</div>

<div class="textbook-statement" markdown="1">
**Lưu ý biên ngoại lệ ở byte cuối.** Khi thử $g$ cho đệm mục tiêu `0x01` ở vị trí $15$, có xác suất nhỏ $1/256$ bản rõ tình cờ kết thúc bằng byte `0x02` (hoặc `0x03`, ...) ở vị trí $14$ khiến chuỗi `0x02 0x02` cũng hợp lệ. Để loại nhiễu, chỉ cần đảo thêm 1 bit ở byte $14$ của $C'_{i-1}$: nếu oracle vẫn trả về $\mathsf{True}$, chắc chắn $P'_i[15] = \text{0x01}$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tay khôi phục byte cuối).** Giả sử byte cuối của khối bản mã trước đó là $C_0[15] = \text{0x0f}$. Kẻ tấn công thử lần lượt $g = 0, 1, \dots, 255$ cho byte $C'_0[15]$ khi gửi $(C'_0, C_1)$ tới Padding Oracle. Tại $g = \text{0x08}$, oracle trả về $\mathsf{True}$ (và giữ nguyên $\mathsf{True}$ khi đảo bit tại vị trí 14). Khi đó:

$$
I_1[15] = \text{0x08} \oplus \text{0x01} = \text{0x09}, \qquad P_1[15] = I_1[15] \oplus C_0[15] = \text{0x09} \oplus \text{0x0f} = \text{0x06} .
$$

Kẻ tấn công biết chắc khối $P_1$ có byte cuối là `0x06` (nghĩa là khối này có đúng 6 byte đệm PKCS#7!) mà chưa từng đụng tới khoá AES.
</div>

Chạy mô phỏng đầy đủ trong `labs/chapter06/lab06_padding_oracle.py`:

~~~python
from lab06_padding_oracle import make_padding_oracle, attack_cbc_ciphertext

oracle = make_padding_oracle(key)
recovered = attack_cbc_ciphertext(oracle, iv, ct)  # Khôi phục toàn bộ bản rõ!
~~~

## Ứng dụng

- **Các sự cố lịch sử quy mô lớn:** Lỗ hổng **ASP.NET Padding Oracle (2010)** cho phép giải mã và giả mạo ViewState/cookie xác thực trên hàng loạt trang web lớn; **POODLE (2014)** phá SSL 3.0 CBC; và **Lucky 13 (2013)** biến sai lệch thời gian tính HMAC vài micro-giây trong TLS CBC (dùng *MAC-then-Encrypt*) thành một Padding Oracle qua kênh thời gian!
- **Bài học phòng thủ:** Không bao giờ trả về lỗi đệm khác với lỗi xác thực, và quan trọng hơn cả: **luôn xác thực bản mã trước khi giải mã** (Encrypt-then-MAC hoặc AEAD như AES-GCM / ChaCha20-Poly1305) — như trình bày ở Bài 06.05.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong một cuộc tấn công Padding Oracle, biết $C_{i-1}[15] = \text{0x3a}$ và khi thử $C'_{i-1}[15] = \text{0x4f}$ (và đã kiểm tra không phải đệm độ dài $\ge 2$), oracle báo đệm `0x01` hợp lệ. Tính $I_i[15]$ và byte bản rõ thật $P_i[15]$.

<details markdown="1">
<summary>Đáp án</summary>

$I_i[15] = \text{0x4f} \oplus \text{0x01} = \text{0x4e}$. Suy ra $P_i[15] = \text{0x4e} \oplus \text{0x3a} = \text{0x74}$ (ký tự ASCII `'t'`).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Một lập trình viên gộp hai mã lỗi `500 Invalid Padding` và `403 Invalid Cookie` thành cùng một trang lỗi `400 Bad Request` chung, nhưng hàm kiểm tra đệm vẫn trả về ngay sau 1 micro-giây còn hàm kiểm tra chữ ký JSON mất 2 mili-giây. Padding Oracle đã biến mất chưa?

<details markdown="1">
<summary>Đáp án</summary>

**Chưa!** Kẻ tấn công vẫn dùng thời gian phản hồi (1 micro-giây so với 2 mili-giây) làm **kênh kề thời gian** phân biệt hai trường hợp, tái tạo chính xác Padding Oracle dù nội dung HTTP trả về giống hệt nhau.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử đã khôi phục xong hai byte cuối $I_i[15] = \text{0x91}$ và $I_i[14] = \text{0x2b}$. Để tìm byte tiếp theo $P_i[13]$, ta cần ép 3 byte cuối của $P'_i$ thành chuỗi đệm `0x03 0x03 0x03`. Hãy tính chính xác giá trị phải đặt vào $C'_{i-1}[14]$ và $C'_{i-1}[15]$.

<details markdown="1">
<summary>Đáp án</summary>

Để $P'_i[14] = \text{0x03}$ và $P'_i[15] = \text{0x03}$, ta đặt:
$C'_{i-1}[14] = I_i[14] \oplus \text{0x03} = \text{0x2b} \oplus \text{0x03} = \text{0x28}$, và
$C'_{i-1}[15] = I_i[15] \oplus \text{0x03} = \text{0x91} \oplus \text{0x03} = \text{0x92}$.
Sau đó chỉ cần duyệt 256 giá trị cho $C'_{i-1}[13]$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao mô hình **IND-CPA** không phát hiện được lỗ hổng Padding Oracle của CBC, còn mô hình **IND-CCA** lại bắt lỗi nó ngay lập tức?

<details markdown="1">
<summary>Đáp án</summary>

Trong trò chơi IND-CPA, kẻ tấn công chỉ được hỏi hàm tiên tri *mã hoá*, không bao giờ được gửi bản mã chỉnh sửa lên máy chủ để giải mã. Trong thực tế, máy chủ web đóng vai trò hàm tiên tri giải mã một phần (IND-CCA): dù chỉ rò rỉ 1 bit thành công/thất bại, kẻ tấn công CCA vẫn giải mã được toàn bộ bản mã thử thách.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao ngay cả khi cố gắng viết code kiểm tra đệm PKCS#7 *hằng thời gian* (constant-time) cho cấu trúc MAC-then-Encrypt cũ của TLS 1.2 (như bản vá cho Lucky 13), cộng đồng mật mã vẫn quyết định loại bỏ hoàn toàn CBC khỏi TLS 1.3.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_padding_oracle()` trong `labs/chapter06/test_lab06.py` và đếm tổng số lần gọi `oracle(...)` cần thiết để giải mã một cookie 3 khối (48 byte).

<details markdown="1">
<summary>Đáp án</summary>

Trung bình mỗi byte cần khoảng $128$ lần thử, nên 48 byte cần khoảng $6{,}100$ truy vấn (tối đa $48 \times 256 = 12{,}288$ truy vấn), chạy trong chưa tới 0,1 giây trên máy tính cá nhân.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tấn công Padding Oracle lợi dụng công thức $P_i = D_k(C_i) \oplus C_{i-1}$ để thay đổi trực tiếp byte đệm của $P_i$ bằng cách sửa $C_{i-1}$.
- Chỉ cần 1 bit phản hồi hợp lệ/lỗi đệm (kể cả qua thời gian chạy), kẻ tấn công giải mã toàn bộ khối 16 byte trong tối đa $4{,}096$ truy vấn.
- Biện pháp duy nhất triệt để là **xác thực bản mã trước khi giải mã** (AEAD / Encrypt-then-MAC).

</div>

## Tài liệu tham khảo

- S. Vaudenay. "Security Flaws Induced by CBC Padding — Applications to SSL, IPSEC, WTLS...", *EUROCRYPT 2002*.
- N. AlFardan, K. Paterson. "Lucky Thirteen: Breaking the TLS and DTLS Record Protocols", *IEEE S&P 2013*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 3.

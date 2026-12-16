---
layout: post
title: "RC4 và các điểm lệch thống kê"
chapter: '04'
order: 3
lang: vi
categories:
- chapter04
excerpt: "RC4 từng thống trị phần mềm mã dòng nhờ thiết kế cực gọn dựa trên hoán vị 256 byte, nhưng các điểm lệch đầu ra như xác suất byte thứ hai bằng 0 gấp đôi ngẫu nhiên đã dẫn tới việc cấm RC4 trong TLS (RFC 7465)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả đầy đủ hai giai đoạn của RC4: thuật toán lập lịch khoá (KSA) và bộ sinh dòng khoá (PRGA);
- chứng minh cơ chế tạo ra điểm lệch byte thứ hai của Mantin–Shamir ($\Pr[Z_2 = 0] \approx 2/256$);
- thực hiện phép đo thực nghiệm điểm lệch RC4 trong Python và giải thích cách tấn công đa phiên khôi phục cookie bí mật;
- giải thích vì sao RC4 bị cấm trong TLS (RFC 7465) và bài học cho thiết kế bộ sinh hoán vị.

</div>

## Bài toán mở đầu

Năm 1987, Ron Rivest thiết kế **RC4** chỉ với khoảng 10 dòng mã C thao tác trên một mảng hoán vị $S$ gồm 256 byte. Nhờ tốc độ rất cao và cài đặt đơn giản, RC4 được đưa vào SSL/TLS, Wi-Fi WEP và hàng loạt ứng dụng thương mại suốt hai thập kỷ.

**Câu hỏi:** Một thuật toán có không gian trạng thái khổng lồ $256! \times 256^2 \approx 2^{1700}$ trạng thái lại bị đánh bại mà không cần vét cạn khoá — lỗ hổng thống kê nào ẩn giấu ngay trong 256 bước xáo trộn ban đầu của RC4?

## Trực giác và Khám phá

RC4 duy trì một hoán vị $S[0..255]$ của tập $\{0, 1, \dots, 255\}$ cùng hai chỉ số $i, j$:

1. **KSA (Key-Scheduling Algorithm):** khởi tạo $S[i] = i$, rồi chạy $i$ từ $0$ đến $255$, mỗi bước cập nhật $j \leftarrow (j + S[i] + K[i \bmod \ell]) \bmod 256$ và hoán đổi $S[i] \leftrightarrow S[j]$.
2. **PRGA (Pseudo-Random Generation Algorithm):** mỗi bước tăng $i \leftarrow (i + 1) \bmod 256$, cập nhật $j \leftarrow (j + S[i]) \bmod 256$, hoán đổi $S[i] \leftrightarrow S[j]$, và xuất byte dòng khoá $Z = S[(S[i] + S[j]) \bmod 256]$.

Thoạt nhìn, 256 lần hoán đổi có vẻ đã xáo trộn mảng $S$ hoàn toàn. Nhưng một phép phân tích tinh tế của Itsik Mantin và Adi Shamir (2001) phát hiện ra một đường đi xác suất rất đáng chú ý: nếu sau KSA ta tình cờ có $S[2] = 0$ và $S[1] \neq 2$ (xảy ra với xác suất $\approx 1/256$), thì trong bước thứ hai của PRGA, **chắc chắn** $Z_2 = 0$! Cộng thêm trường hợp thông thường khi $S[2] \neq 0$ (cũng cho $Z_2 = 0$ với xác suất $\approx 1/256$), tổng xác suất $\Pr[Z_2 = 0]$ nhảy lên gần **$2/256$** — gấp đôi phân bố đều!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thuật toán RC4).** Với khoá $K = (K[0], \dots, K[\ell - 1])$ gồm $\ell$ byte ($1 \le \ell \le 256$), RC4 sinh dòng khoá $Z_1, Z_2, \dots \in \{0, \dots, 255\}$ theo hai bước:

- **KSA:** đặt $S[i] = i$ ($0 \le i \le 255$) và $j = 0$. Với $i = 0, \dots, 255$: $j = (j + S[i] + K[i \bmod \ell]) \bmod 256$; hoán đổi $S[i]$ và $S[j]$.
- **PRGA:** đặt $i = 0, j = 0$. Lặp cho mỗi byte cần sinh: $i = (i + 1) \bmod 256$; $j = (j + S[i]) \bmod 256$; hoán đổi $S[i]$ và $S[j]$; xuất $Z = S[(S[i] + S[j]) \bmod 256]$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Điểm lệch byte thứ hai — Mantin–Shamir 2001).** Giả sử hoán vị $S$ sau KSA xấp xỉ phân bố đều trên $S_{256}$. Khi đó byte dòng khoá thứ hai $Z_2$ thoả mãn

$$\Pr[Z_2 = 0] \approx \frac{2}{256} - \frac{1}{256^2} \approx 0{,}00780,$$

gấp gần hai lần giá trị đều $1/256 \approx 0{,}00391$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét sự kiện $E = \{S[2] = 0 \text{ và } S[1] \neq 2\}$ ngay sau KSA, có xác suất $\Pr[E] = \frac{1}{256} \cdot \frac{254}{255} \approx \frac{1}{256}$. Khi $E$ xảy ra, theo dõi 2 bước đầu của PRGA (gọi $X = S[1] \neq 2$):

- **Bước 1:** $i = 1$, $j = S[1] = X$. Hoán đổi $S[1] \leftrightarrow S[X]$. Vì $X \neq 2$, ô $S[2] = 0$ không bị chạm tới, còn $S[X]$ trở thành $X$.
- **Bước 2:** $i = 2$, $j = (X + S[2]) \bmod 256 = X$. Hoán đổi $S[2] \leftrightarrow S[X]$ làm cho $S[2] = X$ và $S[X] = 0$. Chỉ số đầu ra là $(S[2] + S[X]) \bmod 256 = (X + 0) \bmod 256 = X$, nên $Z_2 = S[X] = 0$ với xác suất $1$!

Khi $E$ không xảy ra (xác suất $\approx 1 - \frac{1}{256}$), $Z_2$ gần như đều nên $\Pr[Z_2 = 0 \mid \neg E] \approx \frac{1}{256}$. Theo công thức xác suất toàn phần:

$$\Pr[Z_2 = 0] = \Pr[E]\cdot 1 + (1 - \Pr[E])\cdot \frac{1}{256} \approx \frac{2}{256} - \frac{1}{256^2}.$$
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc thực hành.** **Không sử dụng RC4** trong bất kỳ hệ thống mới nào (RFC 7465 cấm hoàn toàn RC4 trong mọi phiên bản TLS từ năm 2015). Ngay cả việc bỏ 256 hoặc 3072 byte đầu (RC4-drop) vẫn không xoá hết các điểm lệch bậc cao trên các byte về sau (AlFardan và cộng sự, 2013).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm chứng vector RFC 6229 và đo điểm lệch $Z_2 = 0$ trong lab).** Với khoá 128 bit `0102030405060708090a0b0c0d0e0f10` (RFC 6229 mục 2), 16 byte dòng khoá đầu tiên của RC4 là `9ac7cc9a609d1ef7b2932899cde41b97`.

Chạy `measure_second_byte_bias(trials=20_000, seed=2026)` trong `labs/chapter04/lab04_rc4_bias.py` với 20 000 khoá ngẫu nhiên 16 byte:

| Thống kê trên 20 000 khoá | Giá trị |
|---|---|
| Kỳ vọng nếu dòng khoá đều ($$1/256$$) | 78,1 lần (0,00391) |
| Kỳ vọng Mantin–Shamir ($$2/256$$) | 156,3 lần (0,00781) |
| Kết quả đo thực tế (`seed=2026`) | 164 lần (0,00820) |

Số lần $Z_2 = 0$ cao hơn gấp đôi phân bố đều, tạo ra một bộ phân biệt PRG với lợi thế rõ rệt chỉ sau vài nghìn phiên.
</div>

~~~python
from lab04_rc4_bias import rc4_keystream, measure_second_byte_bias

key = bytes.fromhex("0102030405060708090a0b0c0d0e0f10")
assert rc4_keystream(key, 16).hex() == "9ac7cc9a609d1ef7b2932899cde41b97"

zeros, rate = measure_second_byte_bias(trials=20_000, seed=2026)
print(f"Z_2 == 0: {zeros}/20000 ({rate:.5f})")  # 164/20000 (0.00820)
~~~

## Ứng dụng

Điểm lệch thống kê của RC4 không chỉ là bài tập lý thuyết — nó đã trực tiếp phá vỡ bảo mật trong môi trường sản xuất:

- **Tấn công đa phiên trên TLS (AlFardan, Bernstein, Paterson, Poettering, Schuldt 2013):** nếu cùng một bí mật cố định (như session cookie HTTP) được mã hoá lặp lại qua hàng triệu kết nối TLS dùng RC4 với các khoá phiên khác nhau, kẻ nghe lén chỉ cần thống kê byte bản mã $C_2 = M_2 \oplus Z_2$. Giá trị xuất hiện nhiều nhất của $C_2$ chính là $M_2 \oplus 0 = M_2$!
- **Bài học thiết kế mật mã:** bất kỳ bộ sinh dòng khoá nào cũng phải chịu phân tích thống kê đa phiên; các thuật toán hiện đại (ChaCha20, AES-CTR) trộn khoá và nonce qua nhiều vòng phi tuyến để loại bỏ hoàn toàn các điểm lệch đầu ra.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu dùng 10 000 phiên RC4 độc lập để mã hoá cùng một byte bản rõ bí mật $M_2 = \texttt{0x41}$ (`'A'`), giá trị bản mã $C_2$ nào sẽ xuất hiện nhiều nhất và với số lần kỳ vọng khoảng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Vì $\Pr[Z_2 = 0] \approx 2/256$, giá trị $C_2 = \texttt{0x41} \oplus \texttt{0x00} = \texttt{0x41}$ sẽ xuất hiện nhiều nhất, với số lần kỳ vọng khoảng $10\,000 \times 2/256 \approx 78$ lần (trong khi các byte khác chỉ khoảng $39$ lần).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong chứng minh Định lý 1, ta cần thêm điều kiện $S[1] \neq 2$ bên cạnh $S[2] = 0$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $S[1] = 2$, thì ở Bước 1 ($i = 1, j = S[1] = 2$), phép hoán đổi $S[1] \leftrightarrow S[2]$ sẽ ghi đè ô $S[2]$ thành $2$ và đẩy $0$ sang $S[1]$, phá vỡ điều kiện $S[2] = 0$ trước khi sang Bước 2.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử bạn thu được $N$ mẫu độc lập của $C_2 = M_2 \oplus Z_2$ từ $N$ phiên RC4 độc lập. Dùng bất đẳng thức Chernoff (hoặc xấp xỉ chuẩn), ước lượng cỡ $N$ cần thiết để độ lệch chuẩn của số đếm $\sqrt{N p (1-p)}$ nhỏ hơn hẳn khoảng cách kỳ vọng $N(2/256 - 1/256) = N/256$.

<details markdown="1">
<summary>Đáp án</summary>

Ta cần $N/256 \gg \sqrt{N \cdot (2/256)} \iff \sqrt{N} \gg \sqrt{512} \approx 22{,}6$, tức $N \gg 512$. Để phân biệt tin cậy giữa $256$ ứng viên byte (với ngưỡng $4\text{--}5$ độ lệch chuẩn), chỉ cần cỡ $N \approx 2^{14}\text{--}2^{16}$ (vài chục nghìn) phiên.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao bản thân RC4 lại không có tham số nonce trong thiết kế gốc, và việc WEP tự ghép `IV || Key` làm khoá đầu vào cho KSA đã gây ra thảm hoạ gì?

<details markdown="1">
<summary>Đáp án</summary>

RC4 gốc chỉ nhận một mảng khoá duy nhất. Khi WEP nối trực tiếp IV 24 bit vào trước khoá bí mật, hàng loạt IV yếu làm lộ trực tiếp mối liên hệ giữa những byte đầu của KSA và khoá bí mật (tấn công Fluhrer–Mantin–Shamir 2001 và Tews–Weinmann–Pyshkin 2007), cho phép khôi phục khoá Wi-Fi chỉ sau vài chục nghìn gói tin.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Trong `labs/chapter04/lab04_rc4_bias.py`, hãy viết thêm một đoạn mã thử nghiệm đo tần suất $Z_2 = 0$ sau khi bỏ 256 byte đầu (RC4-drop256) và kiểm tra xem điểm lệch byte thứ hai còn tồn tại hay không; sau đó tìm hiểu điểm lệch cặp byte liên tiếp (digraph bias) mà Fluhrer–McGrew phát hiện ngay cả khi bỏ hàng nghìn byte đầu.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- RC4 dùng một hoán vị 256 byte với hai giai đoạn KSA và PRGA, cực gọn nhưng không xáo trộn hoàn hảo.
- Điểm lệch Mantin–Shamir khiến $\Pr[Z_2 = 0] \approx 2/256$, cho phép khôi phục bản rõ lặp lại qua nhiều phiên.
- RC4 đã bị loại bỏ hoàn toàn khỏi TLS (RFC 7465) và không được dùng cho hệ thống mới.

</div>

## Tài liệu tham khảo

- I. Mantin, A. Shamir. "A Practical Attack on Broadcast RC4". *FSE 2001*, LNCS 2355, Springer, 2002.
- N. AlFardan, D. J. Bernstein, K. G. Paterson, B. Poettering, J. C. N. Schuldt. "On the Security of RC4 in TLS". *USENIX Security 2013*.
- A. Popov. RFC 7465, *Prohibiting RC4 Cipher Suites*, 2015.
- J. Strömbergson. RFC 6229, *Test Vectors for the Stream Cipher RC4*, 2011.

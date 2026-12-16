---
layout: post
title: "Giấu tin (steganography) và cách phát hiện"
chapter: '01'
order: 6
lang: vi
categories:
- chapter01
excerpt: "Giấu tin che giấu chính sự tồn tại của thông điệp; cách giấu vào bit thấp nhất của ảnh, đánh giá độ méo bằng PSNR, và tấn công khi bình phương trên các cặp giá trị phát hiện ảnh đã bị giấu tin."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân biệt mục tiêu của giấu tin (không bị phát hiện) với mục tiêu của mã hoá (không đọc được);
- mô tả bài toán người tù của Simmons và định nghĩa một hệ giấu tin;
- giấu và lấy tin bằng phương pháp LSB, tính sức chứa và độ méo (PSNR);
- chứng minh rằng giấu tin LSB làm số điểm ảnh có giá trị $2k$ và $2k+1$ tiến về bằng nhau, và dùng điều đó để phát hiện;
- giải thích vì sao nên mã hoá trước khi giấu, và giấu tin trong văn bản bằng ký tự không hiển thị.

</div>

## Bài toán mở đầu

Mã hoá giấu *nội dung* thông điệp, nhưng chính sự tồn tại của một khối dữ liệu ngẫu nhiên đã báo động cho người kiểm duyệt biết hai bên đang trao đổi bí mật. Giấu tin (steganography) đi theo hướng khác: nhúng thông điệp vào bên trong một bức ảnh hay đoạn văn hoàn toàn bình thường sao cho không ai nghi ngờ có tin ẩn.

**Câu hỏi:** Kỹ thuật nhúng vào bit thấp nhất (LSB) giấu dữ liệu trong ảnh số như thế nào, và vì sao kiểm định thống kê khi bình phương ($\chi^2$) trên các cặp giá trị (PoV) lại vạch trần được ảnh đã bị giấu tin?

## Trực giác và Khám phá

Mắt người không phân biệt được hai mức sáng chênh nhau 1 đơn vị (ví dụ $214$ và $215$), nên thay đổi bit thấp nhất của điểm ảnh trông hoàn toàn vô hình. Nhưng về mặt thống kê, nhúng chuỗi bit ngẫu nhiên vào LSB buộc hai giá trị trong mỗi cặp $(2k, 2k+1)$ tiến dần về tần suất bằng nhau — một dấu hiệu cực kỳ bất thường so với ảnh tự nhiên.

### Giấu tin khác mã hoá thế nào

Mã hoá biến thông điệp thành bản mã không đọc được, nhưng ai cũng thấy rằng có một thông điệp bí mật. Trong nhiều tình huống, chính việc gửi bản mã đã gây nghi ngờ. **Giấu tin** (steganography, từ tiếng Hy Lạp "viết được che phủ") giấu thông điệp vào một vật mang trông bình thường, như ảnh, âm thanh hay văn bản, để người ngoài không biết có thông điệp.

Simmons (1983) mô tả tình huống này bằng **bài toán người tù**: An và Bình bị giam ở hai phòng, được trao đổi thư qua cai ngục Huy. Huy đọc mọi thư; thấy thư khả nghi (chẳng hạn chứa bản mã) thì chặn lại và cấm liên lạc. An và Bình cần trao đổi kế hoạch trong những bức thư trông hoàn toàn bình thường.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ giấu tin).** Một hệ giấu tin gồm hai thuật toán dùng chung khoá $k$:

- $\mathsf{Embed}_k(x, m)$: nhận vật mang (cover) $x$ và thông điệp $m$, trả về vật mang tin (stego) $y$;
- $\mathsf{Extract}_k(y)$: trả về $m$.

Hệ giấu tin là **an toàn** nếu kẻ quan sát không phân biệt được (với lợi thế đáng kể) vật mang bình thường $x$ với vật mang tin $y$.
</div>

Định nghĩa an toàn có cùng dạng trò chơi phân biệt như Bài 00.04, nhưng thứ cần phân biệt khác: không phải hai bản rõ, mà "có tin" với "không có tin". Nguyên lý Kerckhoffs vẫn áp dụng: phải giả sử kẻ quan sát biết phương pháp giấu, chỉ không biết khoá.

## Định nghĩa và Kết quả chính

### Giấu vào bit thấp nhất (LSB)

Ảnh xám 8 bit là một dãy điểm ảnh, mỗi điểm có giá trị từ 0 đến 255. Bit thấp nhất (LSB) của mỗi điểm hầu như không ảnh hưởng tới mắt người: đổi 150 thành 151 không ai nhận ra.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giấu LSB thay thế).** Với các bit tin $b_1, b_2, \dots, b_N$ và các điểm ảnh $x_1, x_2, \dots$, đặt $y_i = 2\lfloor x_i / 2 \rfloor + b_i$ (thay LSB của $x_i$ bằng $b_i$) với $i \le N$, giữ nguyên các điểm còn lại. Lấy tin: $b_i = y_i \bmod 2$. Sức chứa là 1 bit mỗi điểm ảnh.
</div>

Trong thực tế, khoá $k$ dùng để chọn **thứ tự** các điểm ảnh (một hoán vị giả ngẫu nhiên) thay vì dùng các điểm đầu tiên; ở đây ta bỏ qua chi tiết đó.

Độ méo thường đo bằng tỷ số tín hiệu trên nhiễu đỉnh:

$$
\mathrm{PSNR} = 10 \log_{10} \frac{255^2}{\mathrm{MSE}}, \qquad \mathrm{MSE} = \frac{1}{n}\sum_{i=1}^{n} (x_i - y_i)^2 .
$$

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giấu kín mọi điểm ảnh bằng các bit ngẫu nhiên. Mỗi LSB bị đổi với xác suất $1/2$, và mỗi lần đổi chỉ lệch 1, nên $\mathrm{MSE} \approx 0{,}5$ và $\mathrm{PSNR} \approx 10\log_{10}(65\,025 / 0{,}5) \approx 51{,}1$ dB. Trên ảnh tổng hợp $64 \times 64$ của lab, tỷ lệ điểm bị đổi là $48{,}9\%$ và PSNR đo được là $51{,}2$ dB. Ảnh nén JPEG chất lượng tốt thường có PSNR khoảng 35–45 dB so với ảnh gốc, nên sai lệch 51 dB là không nhìn thấy được.
</div>

### Phát hiện: tấn công khi bình phương trên cặp giá trị

Mắt không thấy, nhưng thống kê thì thấy. Giấu LSB chỉ di chuyển điểm ảnh **trong** cặp giá trị $\{2k, 2k+1\}$, không bao giờ ra ngoài cặp. Gọi $h_v$ là số điểm ảnh có giá trị $v$.

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử các bit tin độc lập và đều (chẳng hạn tin đã được mã hoá), và mọi điểm ảnh đều bị giấu. Gọi $h_v$ là histogram của ảnh bìa và $h'_v$ của ảnh đã giấu. Với mọi $k$:

$\mathbb{E}[h'_{2k}] = \mathbb{E}[h'_{2k+1}] = \tfrac{1}{2}(h_{2k} + h_{2k+1}).$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Một điểm ảnh có giá trị ban đầu $2k$ hoặc $2k+1$ sau khi giấu có giá trị $2k + b$ với $b$ là bit tin, đều trên $\{0, 1\}$, độc lập với giá trị ban đầu. Vậy mỗi điểm trong số $h_{2k} + h_{2k+1}$ điểm của cặp rơi vào $2k$ với xác suất $1/2$ và vào $2k+1$ với xác suất $1/2$. Điểm ở cặp khác không bao giờ rơi vào cặp này. Lấy kỳ vọng tổng các chỉ báo được đẳng thức.
</div>

Ảnh tự nhiên (nhất là ảnh đã chỉnh độ sáng, tương phản) thường có $h_{2k}$ và $h_{2k+1}$ lệch nhau rõ. Westfeld và Pfitzmann (1999) đề xuất so histogram đo được với "trung bình cặp" bằng thống kê

$$
\chi^2 = \sum_{k} \frac{\big(h'_{2k} - \tfrac{1}{2}(h'_{2k} + h'_{2k+1})\big)^2}{\tfrac{1}{2}(h'_{2k} + h'_{2k+1})},
$$

chỉ lấy các cặp có trung bình đủ lớn (ở đây ít nhất 5). Theo Định lý 1, ảnh đã giấu kín cho $\chi^2$ nhỏ, cỡ số bậc tự do hoặc thấp hơn; ảnh bìa thường cho giá trị lớn hơn nhiều.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab).** Ảnh bìa tổng hợp đã được kéo giãn độ tương phản, nên histogram có dạng răng lược. Kết quả với 65 cặp được tính:

| Tỷ lệ điểm ảnh bị giấu | $$\chi^2$$ | $$\chi^2$$ / bậc tự do | PSNR (dB) |
|---|---|---|---|
| 0% (ảnh bìa) | 742,1 | 11,42 | – |
| 10% | 614,7 | 9,46 | 61,1 |
| 25% | 437,9 | 6,74 | 57,0 |
| 50% | 242,2 | 3,73 | 54,1 |
| 75% | 96,1 | 1,48 | 52,3 |
| 100% | 30,4 | 0,47 | 51,1 |

Thống kê giảm đều khi tỷ lệ giấu tăng; khi giấu kín, nó rơi xuống dưới số bậc tự do. Westfeld và Pfitzmann còn quét thống kê theo từng phần ảnh để ước lượng tin dài bao nhiêu.
</div>

~~~python
from lab01_stego_lsb import (cover_image, bits_of, bytes_of, embed_lsb, extract_lsb,
                             random_bits, pair_chi_square, psnr)

cover = cover_image()
stego = embed_lsb(cover, bits_of(b"Gap nhau o cong sau luc 7 gio."))
print(bytes_of(extract_lsb(stego, 8 * 30)))          # b'Gap nhau o cong sau luc 7 gio.'
full = embed_lsb(cover, random_bits(len(cover), 1))
print(pair_chi_square(cover), pair_chi_square(full))  # (742.1..., 65) (36.6..., 65)
~~~

(Giá trị cuối với một bộ bit ngẫu nhiên khác là 36,6 thay vì 30,4: thống kê dao động theo tin, nhưng luôn nhỏ so với ảnh bìa.)

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** (1) Luôn mã hoá trước khi giấu: tin chưa mã hoá có các bit không đều (văn bản ASCII luôn có bit cao bằng 0), dễ bị phát hiện và đọc ngay khi bị phát hiện. (2) Giấu LSB thay thế bị phát hiện bằng thống kê dù mắt thường không thấy. Các phương pháp tốt hơn, như cộng hoặc trừ 1 ngẫu nhiên (LSB matching) và giấu thích nghi vào vùng nhiều chi tiết, chống được tấn công cặp giá trị nhưng vẫn bị các bộ phân loại học máy phát hiện ở tỷ lệ giấu cao.
</div>

## Ví dụ minh hoạ và Tính toán

### Giấu tin trong văn bản

Văn bản có ít "chỗ dư" hơn ảnh, nhưng vẫn có cách:

- **Ký tự không hiển thị.** Unicode có các ký tự độ rộng 0 như U+200B (zero width space) và U+200C (zero width non-joiner). Chèn chúng giữa các chữ để mã hoá bit 0 và 1: văn bản trông y hệt, nhưng độ dài tính theo ký tự tăng lên.
- **Khoảng trắng cuối dòng**, chọn từ đồng nghĩa, đổi định dạng.

~~~python
ZW = {"0": "\u200b", "1": "\u200c"}

def hide(cover: str, secret: bytes) -> str:
    bits = "".join(f"{b:08b}" for b in secret)
    return cover[0] + "".join(ZW[x] for x in bits) + cover[1:]

def reveal(text: str) -> bytes:
    bits = "".join("0" if ch == "\u200b" else "1" for ch in text if ch in "\u200b\u200c")
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))

t = hide("Hen gap lai.", b"OK")
print(t == "Hen gap lai.", len(t), reveal(t))   # False 28 b'OK'
~~~

Phát hiện rất đơn giản: tìm các ký tự độ rộng 0 trong văn bản. Đây là ví dụ cho thấy một phương pháp giấu chỉ an toàn khi kẻ quan sát không biết nó, tức vi phạm Kerckhoffs.

## Ứng dụng

Trong an toàn thông tin thực tế, giấu tin vừa được dùng để bảo vệ quyền riêng tư dưới sự kiểm duyệt, vừa bị mã độc lợi dụng làm kênh rò rỉ dữ liệu (covert channel) qua ảnh PNG/JPEG. Ngược lại, **phát hiện giấu tin (steganalysis)** dùng kiểm định $\chi^2$, RS-analysis và mạng nơ-ron tích chập (CNN) để rà soát tệp đa phương tiện trên cổng mạng doanh nghiệp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Một ảnh RGB không nén kích thước $512 \times 512$ điểm ảnh (mỗi điểm ảnh có 3 kênh R, G, B, mỗi kênh 8 bit). Nếu nhúng 1 bit vào LSB của mỗi kênh màu, dung lượng tối đa có thể giấu là bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

Tổng số kênh là $512 \times 512 \times 3 = 786{,}432$ bit, tương đương $786{,}432 / 8 = 98{,}304$ byte ($96\,\mathrm{KiB}$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao giấu tin (steganography) đơn thuần không thay thế được mã hoá, và trong thực tế người ta thường kết hợp cả hai theo thứ tự nào?

<details markdown="1">
<summary>Đáp án</summary>

Giấu tin dựa vào việc che giấu sự tồn tại của thông điệp; nếu kẻ phân tích phát hiện ra phương pháp nhúng, toàn bộ bản rõ sẽ lộ ngay. Do đó thực hành chuẩn là **mã hoá trước rồi mới giấu tin**, để ngay cả khi bị phát hiện cũng không lộ nội dung.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Xét một cặp giá trị (Pair of Values) $(2k, 2k+1)$ có tần suất ban đầu trong ảnh gốc là $n_{2k}$ và $n_{2k+1}$. Giả sử ta thay thế LSB của toàn bộ các điểm ảnh trong cặp này bằng các bit ngẫu nhiên đều $0$ và $1$ (xác suất $1/2$). Tính kỳ vọng tần suất mới của $2k$ và $2k+1$, và giải thích ý nghĩa đối với thống kê $\chi^2$.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số điểm ảnh trong cặp $N_k = n_{2k} + n_{2k+1}$ không đổi vì thay đổi LSB chỉ chuyển đổi qua lại giữa $2k$ và $2k+1$. Kỳ vọng tần suất mới của cả $2k$ và $2k+1$ đều bằng $N_k / 2$. Sự cân bằng bất thường giữa $h_{2k}$ và $h_{2k+1}$ trên hàng loạt cặp $k$ làm giá trị thống kê $\chi^2$ nhỏ bất thường ($p$-value tiến gần $1$), tố cáo ảnh đã bị nhúng LSB.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Nếu một ảnh đã nhúng dữ liệu theo kiểu LSB trên ảnh BMP/PNG rồi bị nén lại sang định dạng JPEG (nén mất mát), điều gì sẽ xảy ra với thông điệp ẩn? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Thông điệp ẩn sẽ bị phá huỷ hoàn toàn: nén JPEG biến đổi ảnh sang miền tần số (DCT) và lượng tử hoá làm mất các thành phần tần số cao, kéo theo bit thấp nhất của các điểm ảnh sau khi giải nén không còn giống ban đầu.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu sự khác biệt giữa **LSB replacement** (thay thế bit cuối, tạo ra bất đối xứng PoV bị $\chi^2$ phát hiện) và **LSB matching** (cộng hoặc trừ ngẫu nhiên $1$ khi bit không khớp) — vì sao LSB matching vượt qua được kiểm định $\chi^2$ cổ điển?

**Luyện tập thêm.**

**Bài tập 1.** Ảnh xám $1024 \times 768$ giấu được tối đa bao nhiêu byte bằng LSB? Nếu dùng 2 bit thấp nhất thì sao, và MSE khi giấu kín 2 bit với dữ liệu ngẫu nhiên là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

1 bit mỗi điểm: $1024 \cdot 768 / 8 = 98\,304$ byte. 2 bit: $196\,608$ byte. Với 2 bit, giá trị hai bit thấp mới đều trên $\{0,1,2,3\}$, độc lập với giá trị cũ; sai lệch $d$ nhận các giá trị $-3..3$ và trung bình của $d^2$ là $\frac{1}{16}\sum_{a,b \in \{0..3\}} (a-b)^2 = 2{,}5$. Vậy MSE $= 2{,}5$, PSNR $\approx 44{,}2$ dB.

</details>

**Bài tập 2.** Vì sao Định lý 1 cần giả thiết bit tin đều và độc lập? Điều gì xảy ra nếu tin là văn bản ASCII chưa mã hoá?

<details markdown="1">
<summary>Đáp án</summary>

Nếu bit tin không đều, điểm ảnh của một cặp không chia đôi đều giữa $2k$ và $2k+1$. Với ASCII, cứ 8 bit thì bit đầu luôn là 0, nên 1/8 số điểm bị giấu luôn có LSB bằng 0: một dấu hiệu rất dễ thấy, và kẻ phát hiện đọc được tin luôn.

</details>

**Bài tập 3.** Giấu LSB **matching**: nếu LSB khác bit tin thì cộng hoặc trừ 1 ngẫu nhiên (thay vì đặt lại LSB). Giải thích vì sao phương pháp này không còn chỉ di chuyển điểm ảnh trong cặp $\{2k, 2k+1\}$.

<details markdown="1">
<summary>Đáp án</summary>

Một điểm có giá trị $2k$ cần LSB bằng 1 có thể thành $2k + 1$ hoặc $2k - 1$; giá trị $2k - 1$ thuộc cặp $\{2k-2, 2k-1\}$. Histogram không còn bị kéo về trung bình từng cặp, nên tấn công cặp giá trị mất tác dụng (dù các phương pháp khác vẫn phát hiện được).

</details>

**Bài tập 4.** Trong bài toán người tù, vì sao An và Bình không thể chỉ mã hoá thư?

<details markdown="1">
<summary>Đáp án</summary>

Huy chặn mọi thư trông khả nghi; một bản mã nhìn là biết, nên thư bị chặn dù Huy không đọc được nội dung. Mục tiêu ở đây là che giấu sự tồn tại của liên lạc bí mật, không chỉ nội dung.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Giấu tin che giấu sự tồn tại của thông điệp; an toàn nghĩa là không phân biệt được vật mang tin với vật mang bình thường.
- Giấu LSB: 1 bit mỗi điểm ảnh, PSNR khoảng 51 dB khi giấu kín, không nhìn thấy được.
- LSB thay thế làm các cặp $h_{2k}, h_{2k+1}$ tiến về bằng nhau; tấn công khi bình phương của Westfeld–Pfitzmann phát hiện điều đó. Luôn mã hoá trước khi giấu.

</div>

## Tài liệu tham khảo

- G. J. Simmons. "The Prisoners' Problem and the Subliminal Channel". CRYPTO 1983.
- A. Westfeld, A. Pfitzmann. "Attacks on Steganographic Systems". Information Hiding 1999, LNCS 1768.
- J. Fridrich. *Steganography in Digital Media: Principles, Algorithms, and Applications*, Cambridge University Press, 2009.
- I. Cox, M. Miller, J. Bloom, J. Fridrich, T. Kalker. *Digital Watermarking and Steganography*, 2nd ed., Morgan Kaufmann, 2008.

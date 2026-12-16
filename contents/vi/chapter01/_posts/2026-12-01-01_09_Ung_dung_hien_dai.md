---
layout: post
title: "Ứng dụng hiện đại: Giấu tin và thuỷ vân số"
chapter: '01'
order: 9
lang: vi
categories:
- chapter01
excerpt: "Thuỷ vân số đánh dấu nội dung để chứng minh nguồn gốc hoặc truy vết; thuỷ vân trải phổ và bộ phát hiện tương quan, độ bền trước nhiễu, cùng các ứng dụng như chấm vàng của máy in, thuỷ vân nội dung do AI tạo và C2PA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân biệt giấu tin (giấu sự tồn tại của tin) với thuỷ vân số (gắn dấu khó gỡ vào nội dung);
- phân biệt thuỷ vân bền và thuỷ vân dễ vỡ;
- nhúng và phát hiện thuỷ vân trải phổ, tính thống kê $z$ và ngưỡng phát hiện;
- nhận ra các ứng dụng hiện nay: chấm vàng máy in, thuỷ vân nội dung do AI tạo, chứng nhận nguồn gốc nội dung.

</div>

## Bài toán mở đầu

Giấu tin cổ điển dễ vỡ vụn ngay khi ảnh bị nén JPEG, cắt xén hay chụp lại màn hình. Trong kỷ nguyên nội dung số và AI tạo sinh, ta cần một kỹ thuật ngược lại: nhúng dấu ấn bản quyền hoặc nhãn nhận diện vào ảnh, âm thanh hay video sao cho *khó xoá bỏ* ngay cả khi tệp bị nén, lọc nhiễu hay chỉnh sửa.

**Câu hỏi:** Thuỷ vân số (digital watermarking) khác giấu tin ở mục tiêu nào, và kỹ thuật thuỷ vân trải phổ (spread-spectrum) kết hợp khử ảnh nền giúp phát hiện dấu ấn bền vững như thế nào?

## Trực giác và Khám phá

Thay vì nhúng từng bit vào một điểm ảnh riêng lẻ (rất mong manh), thuỷ vân trải phổ dàn trải năng lượng của một bit trên hàng nghìn hệ số tần số bằng một chuỗi giả ngẫu nhiên $w$: mỗi hệ số chỉ thay đổi rất nhỏ (vô hình với mắt người), nhưng khi tính tích vô hướng tương quan trên toàn bộ ảnh, tín hiệu cộng dồn lên nổi bật rõ rệt trên nền nhiễu.

### Giấu tin và thuỷ vân: cùng kỹ thuật, khác mục tiêu

Cả hai đều nhúng thông tin vào ảnh, âm thanh hay văn bản. Khác nhau ở thứ cần bảo vệ:

| | Giấu tin | Thuỷ vân bền | Thuỷ vân dễ vỡ |
|---|---|---|---|
| Mục tiêu | Không ai biết có tin | Dấu còn lại sau khi nội dung bị sửa | Dấu hỏng khi nội dung bị sửa |
| Kẻ tấn công muốn | Phát hiện có tin | Xoá dấu mà không làm hỏng nội dung | Sửa nội dung mà dấu vẫn đúng |
| Ví dụ | LSB (Bài 01.06) | Trải phổ (bài này) | Dấu kiểm tra toàn vẹn ảnh |

Giấu LSB rất dễ vỡ: chỉ thêm nhiễu với độ lệch chuẩn 1 vào ảnh trong lab là thông điệp "Gap nhau o cong sau luc 7 gio." không còn đọc được. Thuỷ vân bền cần cách khác.

## Định nghĩa và Kết quả chính

### Thuỷ vân trải phổ

Ý tưởng của Cox, Kilian, Leighton và Shamoon (1997): trải một tín hiệu yếu lên **toàn bộ** ảnh, sao cho mỗi điểm ảnh chỉ đổi rất ít, nhưng tổng lại thì phát hiện được bằng tương quan. Đây cũng là ý tưởng của truyền thông trải phổ.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thuỷ vân trải phổ đơn giản).** Từ khoá $k$ sinh dãy giả ngẫu nhiên $w_1, \dots, w_n \in \{-1, +1\}$. Nhúng với cường độ $\alpha > 0$:

$y_i = x_i + \alpha w_i \quad (i = 1, \dots, n).$

Phát hiện: với ảnh $v$, có trung bình $\bar v$ và độ lệch chuẩn $s_v$, tính

$z = \dfrac{\sum_{i}(v_i - \bar v)\, w_i}{s_v \sqrt{n}}$

và kết luận "có thuỷ vân" khi $z > \tau$ với ngưỡng $\tau$ chọn trước.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Coi các $w_i$ độc lập, đều trên $\{-1, +1\}$, và độc lập với ảnh.

1. Nếu $v$ không chứa thuỷ vân với khoá $k$ (ảnh gốc, hoặc thuỷ vân với khoá khác), thì $\mathbb{E}[z] = 0$ và $\mathrm{Var}(z) = 1$; với $n$ lớn, $z$ xấp xỉ phân phối chuẩn tắc.
2. Nếu $v = x + \alpha w$, thì $\mathbb{E}[z] \approx \alpha \sqrt{n} / s_v$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** (1) Đặt $u_i = (v_i - \bar v)/s_v$, khi đó $\sum u_i^2 = n$. Với $u$ cố định, $z = n^{-1/2}\sum_i u_i w_i$ là tổng các biến độc lập có kỳ vọng 0, nên $\mathbb{E}[z] = 0$ và $\mathrm{Var}(z) = n^{-1}\sum_i u_i^2 = 1$; định lý giới hạn trung tâm cho dạng chuẩn. (2) Thay $v_i = x_i + \alpha w_i$: tổng tách thành phần của $x$ (phân phối như ở (1), cỡ $\pm 1$) cộng $\alpha \sum_i w_i^2 / (s_v\sqrt{n}) = \alpha\sqrt{n}/s_v$, bỏ qua sai lệch nhỏ do trừ trung bình.
</div>

Từ (1), ngưỡng $\tau = 4$ cho xác suất báo nhầm khoảng $3 \cdot 10^{-5}$. Từ (2), muốn phát hiện được cần $\alpha\sqrt{n}$ lớn so với $s_v$: ảnh càng nhiều điểm thì $\alpha$ càng nhỏ được. Chính ảnh nền là "nhiễu" lớn nhất đối với bộ phát hiện.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lab).** Ảnh $64 \times 64$ ($n = 4096$), độ lệch chuẩn của ảnh $s \approx 34{,}7$.

| $$\alpha$$ | PSNR (dB) | $$z$$ đo được | $$\alpha\sqrt{n}/s$$ |
|---|---|---|---|
| 1 | 48,1 | 0,6 | 1,8 |
| 2 | 42,1 | 2,5 | 3,7 |
| 3 | 38,6 | 4,3 | 5,5 |
| 5 | 34,2 | 7,9 | 9,2 |

$z$ đo được thấp hơn dự đoán khoảng 1,2 vì riêng ảnh gốc đã cho $z = -1{,}21$ với khoá này: đúng phần dao động $\pm 1$ của Mệnh đề 1. Với 200 khoá sai, $z$ có trung bình $-0{,}12$, độ lệch chuẩn $1{,}03$, lớn nhất $3{,}05$.
</div>

### Khử ảnh nền trước khi phát hiện

Vì ảnh nền làm tăng $s_v$, bộ phát hiện tốt hơn trước hết lọc bỏ phần trơn của ảnh: thay mỗi điểm bằng hiệu giữa nó và trung bình 4 điểm lân cận (bộ lọc thông cao). Thuỷ vân $\pm\alpha$ thay đổi nhanh giữa các điểm nên phần lớn còn lại, còn nền trơn bị trừ đi.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab, $\alpha = 2$, PSNR 42,1 dB).**

| Ảnh kiểm tra | $$z$$ thường | $$z$$ sau lọc thông cao |
|---|---|---|
| Ảnh có thuỷ vân | 2,5 | 32,5 |
| Thêm nhiễu Gauss, độ lệch chuẩn 10 | – | 11,4 |
| Làm tròn giá trị về bội của 8 | – | 26,1 |
| Ảnh gốc (không thuỷ vân) | – | $$-0{,}95$$ |

Bộ phát hiện thường không vượt được ngưỡng 4, nhưng sau khi lọc thì thuỷ vân vẫn rõ dù ảnh bị thêm nhiễu mạnh hoặc làm thô giá trị. Trong khi đó, thông điệp LSB đã mất sau nhiễu độ lệch chuẩn 1.
</div>

~~~python
from lab01_stego_lsb import cover_image
from lab01_watermark import embed, detect, highpass, add_noise

x = cover_image()
y = embed(x, key=2026, alpha=2)
print(detect(y, 2026), detect(highpass(y), 2026))   # 2.5..., 32.5...
print(detect(highpass(add_noise(y, 10)), 2026))     # 11.4...
~~~

Các hệ thuỷ vân thực tế nhúng vào miền tần số (DCT, wavelet) thay vì trực tiếp vào điểm ảnh, chọn hệ số theo mức chịu đựng của mắt, và phải chống cả các phép biến đổi hình học như cắt, xoay, co giãn, vốn làm lệch vị trí $w_i$.

<div class="textbook-statement" markdown="1">
**Giới hạn.** Kẻ biết thuật toán nhưng không biết khoá vẫn có thể làm hỏng thuỷ vân bằng nhiễu đủ mạnh hoặc biến dạng hình học, đổi lại làm giảm chất lượng nội dung. Kẻ có nhiều bản cùng nội dung mang thuỷ vân khác nhau có thể lấy trung bình để làm yếu từng dấu (tấn công thông đồng). Vì vậy thuỷ vân là bằng chứng hỗ trợ, không phải bằng chứng mật mã như chữ ký số (Chương 12).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khuếch đại tương quan trong trải phổ).** Giả sử nhúng bit $b \in \{-1, +1\}$ vào $N = 10{,}000$ hệ số với biên độ nhỏ $\alpha = 0{,}5$ và chuỗi giả ngẫu nhiên $w_i \in \{-1, +1\}$. Mỗi hệ số chỉ lệch $\pm 0{,}5$, nhưng tích vô hướng chuẩn hoá $\frac{1}{N} \sum_{i=1}^N (x_i + \alpha b w_i) w_i = \alpha b + \frac{1}{N} \sum_{i=1}^N x_i w_i$ có thành phần tín hiệu $\alpha b = \pm 0{,}5$ trong khi nhiễu ảnh nền giảm theo tỉ lệ $1/\sqrt{N} = 1/100$.
</div>

## Ứng dụng

### Ứng dụng hiện nay

- **Chấm vàng của máy in.** Nhiều máy in laser màu in một lưới chấm vàng rất nhỏ mã hoá số sê-ri và thời gian in. Năm 2005, EFF công bố cách giải mã lưới chấm của dòng Xerox DocuColor.
- **Thuỷ vân phim và âm thanh.** Bản phim gửi rạp hay bản xem trước được gắn thuỷ vân riêng cho từng nơi nhận, để truy ra nguồn nếu bị phát tán. Âm thanh trên đĩa Blu-ray thương mại có thể mang thuỷ vân Cinavia để trình phát nhận ra bản sao trái phép.
- **Nội dung do AI tạo.** Các hệ như SynthID (Google DeepMind, công bố năm 2023) nhúng thuỷ vân không nhìn thấy vào ảnh, âm thanh và văn bản do mô hình tạo. Với văn bản, thuỷ vân được nhúng bằng cách thay đổi nhẹ xác suất chọn từ theo khoá, rồi phát hiện bằng một kiểm định thống kê, cùng dạng với $z$ ở trên.
- **Chứng nhận nguồn gốc nội dung (C2PA).** Thay vì giấu dấu trong điểm ảnh, tiêu chuẩn C2PA gắn siêu dữ liệu về nguồn gốc và lịch sử chỉnh sửa, ký bằng chữ ký số. Siêu dữ liệu dễ bị xoá nhưng không giả được; thuỷ vân khó xoá hơn nhưng không chứng minh được bằng mật mã. Hai cách thường được dùng bổ trợ nhau.
- **Giấu tin trong mã độc.** Mã độc có thể giấu cấu hình hoặc mã thực thi trong ảnh trông vô hại để qua mặt bộ lọc; phân tích giấu tin là một phần của điều tra số.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong thuỷ vân trải phổ với $N = 4{,}096$ hệ số và nhiễu nền có độ lệch chuẩn $\sigma = 16$, hãy tính độ lệch chuẩn của nhiễu trung bình $\sigma / \sqrt{N}$ sau khi tính tương quan chuẩn hoá.

<details markdown="1">
<summary>Đáp án</summary>

$\sigma / \sqrt{N} = 16 / \sqrt{4096} = 16 / 64 = 0{,}25$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Nêu sự khác biệt cốt lõi về yêu cầu thiết kế giữa **giấu tin (steganography)** và **thuỷ vân bền vững (robust watermarking)**.

<details markdown="1">
<summary>Đáp án</summary>

Giấu tin ưu tiên **tính vô hình thống kê** (không ai phát hiện được có dữ liệu ẩn) và thường không chịu được nén mất mát; thuỷ vân bền vững chấp nhận việc mọi người đều biết có thuỷ vân, nhưng ưu tiên **tính chống phá huỷ** (vẫn đọc được sau nén JPEG, cắt ảnh, thay đổi kích thước hoặc thêm nhiễu).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giải thích vì sao việc áp dụng bộ lọc khử ảnh nền (ví dụ bộ lọc trung vị hoặc thông cao để ước lượng rồi trừ đi thành phần mượt của ảnh) trước khi tính tương quan với $w$ lại làm tăng đáng kể tỉ số tín hiệu trên nhiễu (SNR) của bộ phát hiện thuỷ vân mù (blind detector).

<details markdown="1">
<summary>Đáp án</summary>

Trong phát hiện mù (không có ảnh gốc $x$), chính ảnh nền $x$ đóng vai trò nhiễu lớn gây cản trở tích vô hướng $\langle x, w \rangle$. Vì ảnh tự nhiên biến thiên mượt (tập trung ở tần số thấp) còn thuỷ vân trải phổ $w$ có năng lượng cao ở tần số trung–cao, việc trừ đi phiên bản làm mượt của ảnh loại bỏ phần lớn phương sai của $x$ mà hầu như giữ nguyên tín hiệu $\alpha b w$, làm tăng mạnh SNR.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao thuỷ vân trong nội dung do AI tạo sinh (như SynthID của Google DeepMind) phải dùng khoá bí mật để sinh mẫu nhúng thay vì dùng một mẫu công khai cố định?

<details markdown="1">
<summary>Đáp án</summary>

Nếu mẫu thuỷ vân công khai và cố định, kẻ tấn công có thể dễ dàng đo và trừ đúng mẫu đó khỏi ảnh/âm thanh để xoá thuỷ vân (hoặc gắn giả thuỷ vân vào nội dung thật). Dùng khoá bí mật để tạo mẫu giả ngẫu nhiên ngăn chặn kẻ tấn công xoá hoặc giả mạo mà không làm hỏng chất lượng nội dung.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu kiến trúc **SynthID** (cho ảnh/văn bản AI) hoặc chuẩn **C2PA** (Content Credentials) và so sánh ưu nhược điểm giữa việc *nhúng thuỷ vân trực tiếp vào tín hiệu* với việc *ký số siêu dữ liệu (metadata)* khi nội dung được chia sẻ qua mạng xã hội.

**Luyện tập thêm.**

**Bài tập 1.** Với ảnh $1024 \times 1024$ có $s \approx 50$, cần $\alpha$ bao nhiêu để $\mathbb{E}[z] \approx 8$ với bộ phát hiện thường? PSNR khi đó khoảng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

$\alpha\sqrt{n}/s = 8$ với $\sqrt{n} = 1024$: $\alpha = 8 \cdot 50 / 1024 \approx 0{,}39$. Điểm ảnh nguyên nên thực tế phải nhúng vào miền tần số hoặc chỉ làm tròn một phần; nếu bỏ qua làm tròn, MSE $= \alpha^2 \approx 0{,}15$ và PSNR $\approx 10\log_{10}(65\,025/0{,}15) \approx 56$ dB.

</details>

**Bài tập 2.** Với ngưỡng $\tau = 4$, xác suất báo nhầm (theo xấp xỉ chuẩn) là bao nhiêu? Nếu kiểm tra 1 triệu ảnh không có thuỷ vân, kỳ vọng có bao nhiêu báo nhầm?

<details markdown="1">
<summary>Đáp án</summary>

$\Pr[Z > 4] \approx 3{,}17 \cdot 10^{-5}$, nên khoảng 32 báo nhầm trên 1 triệu ảnh. Muốn ít hơn 1, cần $\tau$ khoảng 5 ($\Pr[Z > 5] \approx 2{,}9 \cdot 10^{-7}$).

</details>

**Bài tập 3.** Hai bản sao của cùng một ảnh mang thuỷ vân với khoá $k_1$ và $k_2$ được lấy trung bình. Thống kê $z$ với khoá $k_1$ thay đổi thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Ảnh trung bình là $x + \frac{\alpha}{2}(w^{(1)} + w^{(2)})$. Với khoá $k_1$, phần $\frac{\alpha}{2} w^{(1)}$ cho $z$ khoảng một nửa trước đó, còn $w^{(2)}$ gần như không tương quan với $w^{(1)}$. Với $m$ bản thông đồng, $z$ giảm khoảng $m$ lần.

</details>

**Bài tập 4.** Vì sao C2PA dùng chữ ký số cho siêu dữ liệu, còn thuỷ vân thì không thể thay chữ ký số?

<details markdown="1">
<summary>Đáp án</summary>

Chữ ký số gắn nội dung với khoá bí mật của người ký: không ai khác tạo được chữ ký hợp lệ, và mọi thay đổi đều bị phát hiện. Thuỷ vân chỉ là tín hiệu thống kê: có thể bị làm yếu, và kết luận phát hiện luôn kèm xác suất sai.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Giấu tin và thuỷ vân dùng chung nhiều kỹ thuật nhúng nhưng khác mục tiêu: giấu tin cần vô hình thống kê, còn thuỷ vân cần bền vững trước nén và chỉnh sửa.
- Thuỷ vân trải phổ dàn trải tín hiệu yếu lên nhiều hệ số tần số để tăng độ bền, và dùng khử ảnh nền để nâng cao độ chính xác khi phát hiện mù.
- Ứng dụng hiện đại trải rộng từ bảo vệ bản quyền phim ảnh, truy vết rò rỉ tài liệu đến đánh dấu nội dung do AI tạo sinh.

</div>

## Tài liệu tham khảo

- I. J. Cox, J. Kilian, F. T. Leighton, T. Shamoon. "Secure Spread Spectrum Watermarking for Multimedia". *IEEE Transactions on Image Processing* 6(12), 1997.
- I. Cox, M. Miller, J. Bloom, J. Fridrich, T. Kalker. *Digital Watermarking and Steganography*, 2nd ed., Morgan Kaufmann, 2008.
- J. Kirchenbauer et al. "A Watermark for Large Language Models". ICML 2023.
- C2PA. *C2PA Technical Specification*. c2pa.org.
- Electronic Frontier Foundation. "DocuColor Tracking Dot Decoding Guide", 2005.

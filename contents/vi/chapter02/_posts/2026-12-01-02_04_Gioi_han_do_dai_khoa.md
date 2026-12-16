---
layout: post
title: "Giới hạn của bí mật hoàn hảo: độ dài khoá"
chapter: '02'
order: 4
lang: vi
categories:
- chapter02
excerpt: "Mọi hệ mã có bí mật hoàn hảo đều cần ít nhất bằng ấy khoá như thông điệp, và entropy khoá không nhỏ hơn entropy thông điệp; khoá ngắn hơn dù một bit cũng cho kẻ tấn công không giới hạn thắng với xác suất ít nhất 3/4."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- chứng minh $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$ cho mọi hệ mã có bí mật hoàn hảo;
- chứng minh dạng entropy $H(K) \ge H(M)$;
- dựng kẻ tấn công (không giới hạn tính toán) thắng với xác suất $1 - \lvert\mathcal{K}\rvert / (2\lvert\mathcal{M}\rvert)$ khi khoá ngắn;
- giải thích vì sao giới hạn này dẫn tới an toàn tính toán ở Chương 03.

</div>

## Bài toán mở đầu

One-Time Pad đòi hỏi khoá dài đúng bằng bản rõ — một gánh nặng khổng lồ cho trao đổi khoá. Câu hỏi tự nhiên là: liệu có một thiết kế thông minh nào đó vẫn đạt **bí mật hoàn hảo** mà chỉ cần khoá ngắn hơn bản rõ dù chỉ 1 bit?

**Câu hỏi:** Định lý Shannon về độ dài khoá chứng minh rào cản $\lvert \mathcal{K} \rvert \ge \lvert \mathcal{M} \rvert$ (và $H(K) \ge H(M)$) như thế nào, và hệ quả thực tế nào buộc mật mã hiện đại phải chuyển sang mô hình an toàn tính toán ở Chương 03?

## Trực giác và Khám phá

Cố định một bản mã $c$. Khi giải mã $c$ bằng tất cả các khoá có thể $k \in \mathcal{K}$, ta chỉ thu được tối đa $\lvert \mathcal{K} \rvert$ bản rõ khác nhau. Nếu $\lvert \mathcal{K} \rvert < \lvert \mathcal{M} \rvert$, chắc chắn còn ít nhất một bản rõ $m^*$ không bao giờ sinh ra $c$ — tức $\Pr[M = m^* \mid C = c] = 0 \ne \Pr[M = m^*]$, phá vỡ bí mật hoàn hảo ngay lập tức.

## Định nghĩa và Kết quả chính

### Định lý về độ dài khoá

One-time pad cần khoá dài bằng thông điệp. Đây không phải điểm yếu riêng của OTP mà là giá phải trả của bí mật hoàn hảo.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Shannon).** Nếu hệ mã $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ với không gian thông điệp $\mathcal{M}$ có bí mật hoàn hảo, thì $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$, trong đó $\mathcal{K}$ là tập các khoá mà $\mathsf{Gen}$ trả về với xác suất dương.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $\lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$. Lấy $M$ đều trên $\mathcal{M}$ và một bản mã $c$ có $\Pr[C = c] > 0$. Đặt

$\mathcal{M}(c) = \{\mathsf{Dec}_k(c) : k \in \mathcal{K}\}.$

Rõ ràng $\lvert\mathcal{M}(c)\rvert \le \lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$, nên có $m' \notin \mathcal{M}(c)$. Vì giải mã luôn đúng, $c$ không thể là bản mã của $m'$, nên $\Pr[M = m' \mid C = c] = 0 \ne 1/\lvert\mathcal{M}\rvert = \Pr[M = m']$. Mâu thuẫn với bí mật hoàn hảo.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (dạng entropy).** Nếu hệ mã có bí mật hoàn hảo thì $H(K) \ge H(M)$ với mọi phân phối của $M$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Dùng các tính chất của Bài 02.01:

$H(M) = H(M \mid C) \le H(M, K \mid C) = H(K \mid C) + H(M \mid K, C) = H(K \mid C) \le H(K).$

Đẳng thức đầu là bí mật hoàn hảo (Hệ quả 1 của Bài 02.02). $H(M \mid K, C) = 0$ vì biết khoá và bản mã thì giải ra thông điệp. Bất đẳng thức cuối: điều kiện không làm tăng entropy.
</div>

Định lý 2 mạnh hơn Định lý 1 khi thông điệp có cấu trúc: muốn mã hoá hoàn hảo 1 GB văn bản nén tốt (entropy gần $8 \cdot 2^{30}$ bit), cần khoá có entropy cùng cỡ đó, tức khoảng 1 GB khoá ngẫu nhiên.

### Khoá ngắn hơn: kẻ tấn công không giới hạn thắng lớn

Định lý 1 chỉ nói "không hoàn hảo". Thực tế còn tệ hơn: kẻ tấn công có năng lực tính toán không giới hạn thắng với xác suất lớn.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Với mọi hệ mã có $\lvert\mathcal{K}\rvert < \lvert\mathcal{M}\rvert$, tồn tại kẻ tấn công $\mathcal{A}$ (không giới hạn tính toán) với

$\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 1] \ge 1 - \dfrac{\lvert\mathcal{K}\rvert}{2\lvert\mathcal{M}\rvert}.$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\mathcal{A}$ chọn $m_0, m_1$ đều và độc lập trên $\mathcal{M}$. Nhận $c$, nó liệt kê mọi khoá để tính $\mathcal{M}(c)$, trả $b' = 0$ nếu $m_0 \in \mathcal{M}(c)$ và $b' = 1$ nếu không.

- Nếu $b = 0$: $c$ là bản mã của $m_0$, nên $m_0 \in \mathcal{M}(c)$ và $\mathcal{A}$ luôn thắng.
- Nếu $b = 1$: $c$ chỉ phụ thuộc $m_1$ và khoá, độc lập với $m_0$. Do đó $\Pr[m_0 \in \mathcal{M}(c)] \le \lvert\mathcal{K}\rvert / \lvert\mathcal{M}\rvert$, và $\mathcal{A}$ thắng với xác suất ít nhất $1 - \lvert\mathcal{K}\rvert/\lvert\mathcal{M}\rvert$.

Lấy trung bình hai trường hợp được bất đẳng thức cần chứng minh.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lab).** Hệ đồ chơi: thông điệp 4 bit, khoá $n$ bit được mở rộng thành mặt nạ 4 bit (dịch trái rồi điền bit chẵn lẻ), $c = m \oplus \text{mặt nạ}$. Lab liệt kê mọi trường hợp và tính chính xác xác suất thắng của $\mathcal{A}$:

| Bit khoá $$n$$ | 4 (one-time pad) | 3 | 2 | 1 |
|---|---|---|---|---|
| Xác suất thắng | $$1/2$$ | $$3/4$$ | $$7/8$$ | $$15/16$$ |
| Cận $$1 - 2^n / 32$$ | $$1/2$$ | $$3/4$$ | $$7/8$$ | $$15/16$$ |

Cận đạt đúng vì ở hệ này mỗi bản mã có đúng $2^n$ cách giải khác nhau. Chỉ thiếu một bit khoá, kẻ tấn công không giới hạn đã thắng 3 trên 4 lần.
</div>

~~~python
from lab02_entropy_otp import short_key_adversary_win
print([short_key_adversary_win(4, n) for n in (4, 3, 2, 1)])
# [Fraction(1, 2), Fraction(3, 4), Fraction(7, 8), Fraction(15, 16)]
~~~

Áp dụng cho mã khối như AES-128 mã hoá một thông điệp 1 KB: $\lvert\mathcal{K}\rvert = 2^{128}$, $\lvert\mathcal{M}\rvert = 2^{8192}$, nên kẻ tấn công không giới hạn thắng với xác suất gần như bằng 1. Nhưng nó phải liệt kê $2^{128}$ khoá. Đó là lối ra mà Chương 03 sẽ đi: chỉ đòi hỏi an toàn trước kẻ tấn công có tài nguyên hợp lý.

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Thiếu 1 bit khoá, mất ngay một nửa không gian bản rõ).** Giả sử bản rõ dài $n = 100$ bit ($\lvert \mathcal{M} \rvert = 2^{100}$) nhưng khoá chỉ dài $99$ bit ($\lvert \mathcal{K} \rvert = 2^{99}$). Với mọi bản mã $c$ quan sát được, kẻ tấn công không giới hạn chỉ cần giải mã $c$ với tất cả $2^{99}$ khoá để loại bỏ ngay ít nhất $2^{100} - 2^{99} = 2^{99}$ bản rõ bất khả thi — tức loại bỏ hẳn $50\%$ ứng viên!
</div>

## Ứng dụng

### Hệ quả thực tế

<div class="textbook-statement" markdown="1">
**Cái giá của bí mật hoàn hảo.**

1. Mỗi bit thông điệp cần một bit khoá ngẫu nhiên mới, và khoá phải được trao trước qua một kênh an toàn. Nếu đã có kênh an toàn đủ rộng để chuyển khoá, thường có thể dùng luôn kênh đó cho thông điệp.
2. Khoá không bao giờ được dùng lại (Bài 02.03).
3. Bí mật hoàn hảo không cho toàn vẹn hay xác thực.
</div>

OTP vẫn được dùng ở nơi có thể gửi khoá trước bằng người đưa tin: đường dây nóng Moskva–Washington lập năm 1963 ban đầu dùng máy điện báo với băng khoá dùng một lần, các băng khoá được trao đổi qua đại sứ quán. Với Internet, nơi hai bên chưa từng gặp nhau, cần mật mã khoá công khai (Phần V) và mã đối xứng an toàn tính toán (Phần II).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một hệ mã cần truyền an toàn thông điệp 1 MB ($8 \times 10^6$ bit) có phân phối đều và muốn đạt bí mật hoàn hảo, độ dài khoá tối thiểu (tính theo bit và byte) là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Theo định lý độ dài khoá, khoá phải dài ít nhất bằng độ dài bản rõ: tối thiểu $8 \times 10^6$ bit, tức $1\,\mathrm{MB}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Một sản phẩm thương mại quảng cáo "mã hoá lượng tử đạt bí mật hoàn hảo theo Shannon cho mọi tệp video dung lượng gigabyte chỉ bằng một khoá 256 bit". Dựa vào bài học này, nhận xét về tuyên bố đó.

<details markdown="1">
<summary>Đáp án</summary>

Tuyên bố đó **sai về mặt toán học**: Định lý Shannon chứng minh bất kỳ hệ mã nào đạt bí mật hoàn hảo đều phải thoả $H(K) \ge H(M)$. Khoá 256 bit không bao giờ đạt bí mật hoàn hảo cho dữ liệu có entropy vượt quá 256 bit; nó chỉ có thể đạt **an toàn tính toán** (Chương 03).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Sử dụng tính chất của entropy Shannon, chứng minh bất đẳng thức $H(K) \ge H(M)$ cho mọi hệ mã đạt bí mật hoàn hảo với $H(M \mid C, K) = 0$ (giải mã duy nhất).

<details markdown="1">
<summary>Đáp án</summary>

Ta có $H(M) = H(M \mid C)$ (do bí mật hoàn hảo). Mặt khác $H(M \mid C) = H(M \mid C) - H(M \mid C, K) = I(M; K \mid C) \le H(K \mid C) \le H(K)$. Suy ra $H(K) \ge H(M)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao ngay cả khi nén dữ liệu bản rõ trước khi mã hoá (giảm $\lvert m \rvert$ xuống gần $H(M)$), ta vẫn không thể dùng một khoá cố định 256 bit để đạt bí mật hoàn hảo cho hàng nghìn thông điệp gửi qua mạng?

<details markdown="1">
<summary>Đáp án</summary>

Vì nén dữ liệu chỉ giảm độ dài chuỗi về mức entropy thật $H(M_1, M_2, \dots)$, chứ không thể làm tổng entropy của hàng nghìn thông điệp nhỏ hơn 256 bit. Ngay khi tổng entropy các thông điệp vượt quá 256 bit, bí mật hoàn hảo bị phá vỡ về mặt lý thuyết thông tin.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu sự khác biệt giữa **phân phối khoá lượng tử (QKD — như giao thức BB84)** kết hợp OTP với **mật mã hậu lượng tử (PQC — như ML-KEM)** kết hợp AES-256: mỗi hướng giải quyết bài toán độ dài khoá và kẻ tấn công lượng tử theo triết lý nào?

**Luyện tập thêm.**

**Bài tập 1.** Một hệ mã hoá hoàn hảo các thông điệp là ngày trong năm (366 giá trị, có thể không đều). Khoá cần ít nhất bao nhiêu bit nếu khoá được chọn đều?

<details markdown="1">
<summary>Đáp án</summary>

Theo Định lý 1, $\lvert\mathcal{K}\rvert \ge 366$, nên cần $\lceil \log_2 366 \rceil = 9$ bit. Định lý 2 chỉ đòi $H(K) \ge H(M)$, nhưng Định lý 1 không phụ thuộc phân phối, nên vẫn cần 9 bit.

</details>

**Bài tập 2.** Trong chứng minh Mệnh đề 1, vì sao kẻ tấn công chọn $m_0$ ngẫu nhiên thay vì một giá trị cố định?

<details markdown="1">
<summary>Đáp án</summary>

Bước $b = 1$ cần $m_0$ độc lập với $c$ và đều, để xác suất $m_0$ rơi vào $\mathcal{M}(c)$ không vượt $\lvert\mathcal{K}\rvert/\lvert\mathcal{M}\rvert$. Với $m_0$ cố định, có thể có hệ mã mà $m_0$ luôn nằm trong $\mathcal{M}(c)$. Lập luận trung bình cho thấy tồn tại một cặp $(m_0, m_1)$ cố định tốt ít nhất bằng vậy.

</details>

**Bài tập 3.** Chứng minh rằng nếu hệ có bí mật hoàn hảo và $M$ đều trên $\mathcal{M}$, thì $H(K \mid C) \ge \log_2 \lvert\mathcal{M}\rvert$.

<details markdown="1">
<summary>Đáp án</summary>

Theo chuỗi bất đẳng thức trong chứng minh Định lý 2, $H(M) \le H(K \mid C)$, và $H(M) = \log_2\lvert\mathcal{M}\rvert$ khi $M$ đều. Ý nghĩa: sau khi thấy bản mã, kẻ tấn công vẫn còn ít nhất $\log_2\lvert\mathcal{M}\rvert$ bit bất định về khoá.

</details>

**Bài tập 4.** Một công ty muốn mã hoá hoàn hảo 10 GB dữ liệu sao lưu mỗi ngày. Ước lượng lượng khoá cần trong một năm và nêu khó khăn chính.

<details markdown="1">
<summary>Đáp án</summary>

Khoảng 3,65 TB khoá ngẫu nhiên mỗi năm, sinh từ nguồn ngẫu nhiên thật, lưu và chuyển an toàn đến nơi giải mã, không bao giờ dùng lại. Khó khăn không phải tính toán mà là sinh, phân phối và bảo vệ khoá; đó là lý do thực tế dùng AES với khoá 256 bit.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Bí mật hoàn hảo đòi hỏi $\lvert\mathcal{K}\rvert \ge \lvert\mathcal{M}\rvert$ và $H(K) \ge H(M)$.
- Khoá ngắn hơn: kẻ tấn công liệt kê khoá thắng với xác suất ít nhất $1 - \lvert\mathcal{K}\rvert/(2\lvert\mathcal{M}\rvert)$.
- Lối ra là giới hạn tài nguyên của kẻ tấn công: an toàn tính toán (Chương 03).

</div>

## Tài liệu tham khảo

- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chương 2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản trực tuyến, chương 2.

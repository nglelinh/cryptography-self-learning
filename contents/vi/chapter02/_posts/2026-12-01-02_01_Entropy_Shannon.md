---
layout: post
title: "Entropy Shannon và độ bất định"
chapter: '02'
order: 1
lang: vi
categories:
- chapter02
excerpt: "Entropy đo độ bất định của một biến ngẫu nhiên tính bằng bit; entropy đồng thời, entropy có điều kiện, thông tin tương hỗ và min-entropy, với ví dụ về chữ cái tiếng Anh và mật khẩu."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính entropy của một phân phối rời rạc và giải thích ý nghĩa "số bit trung bình cần để mô tả";
- chứng minh $0 \le H(X) \le \log_2 \lvert \mathcal{X} \rvert$ và nhận biết khi nào xảy ra dấu bằng;
- tính entropy đồng thời, entropy có điều kiện, thông tin tương hỗ, và dùng quy tắc chuỗi;
- phân biệt entropy Shannon với min-entropy khi đánh giá khoá và mật khẩu.

</div>

## Độ bất định đo bằng bit

Chương 01 cho thấy mọi mã cổ điển đều bị phá vì bản mã giữ lại thông tin về bản rõ. Để nói chính xác "giữ lại bao nhiêu thông tin", Shannon (1948) đưa ra một đại lượng: **entropy**.

Ý tưởng: một sự kiện xác suất $p$ mang "lượng bất ngờ" $\log_2(1/p)$ bit. Tung đồng xu cân đối ra mặt sấp: bất ngờ 1 bit. Đoán trúng một chữ cái ngẫu nhiên trong 26 chữ: $\log_2 26 \approx 4{,}70$ bit. Entropy là lượng bất ngờ trung bình.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Entropy).** Cho biến ngẫu nhiên rời rạc $X$ nhận giá trị trong tập hữu hạn $\mathcal{X}$ với $p(x) = \Pr[X = x]$. Entropy của $X$ là

$H(X) = -\sum_{x \in \mathcal{X}} p(x) \log_2 p(x),$

với quy ước $0 \log_2 0 = 0$. Đơn vị là bit.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.**

- Đồng xu cân đối: $H = 1$ bit. Đồng xu ra ngửa với xác suất $0{,}9$: $H = -0{,}9\log_2 0{,}9 - 0{,}1\log_2 0{,}1 \approx 0{,}469$ bit.
- Xúc xắc cân đối: $H = \log_2 6 \approx 2{,}585$ bit.
- Phân phối $(1/2, 1/4, 1/4)$: $H = \tfrac12 \cdot 1 + \tfrac14 \cdot 2 + \tfrac14 \cdot 2 = 1{,}5$ bit. Có thể mã hoá bằng các từ mã 0, 10, 11: trung bình đúng 1,5 bit mỗi ký hiệu.
- Chữ cái tiếng Anh theo bảng tần suất của Bài 01.02: $H \approx 4{,}18$ bit, ít hơn $\log_2 26 \approx 4{,}70$ vì các chữ không đều nhau. Ước lượng từ đoạn văn mẫu của lab (1170 chữ) cho $4{,}09$ bit.
</div>

Ví dụ thứ ba cho thấy ý nghĩa vận hành: theo định lý mã hoá nguồn của Shannon, $H(X)$ là số bit trung bình tối thiểu để mã hoá không mất mát các giá trị của $X$ (tính trung bình trên nhiều lần lấy mẫu).

## Giới hạn của entropy

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với mọi $X$ nhận giá trị trong $\mathcal{X}$ hữu hạn:

$0 \le H(X) \le \log_2 \lvert \mathcal{X} \rvert.$

$H(X) = 0$ khi và chỉ khi $X$ là hằng số; $H(X) = \log_2 \lvert \mathcal{X} \rvert$ khi và chỉ khi $X$ phân phối đều trên $\mathcal{X}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vế trái: mỗi số hạng $-p \log_2 p \ge 0$ khi $0 \le p \le 1$, và bằng 0 chỉ khi $p \in \{0, 1\}$; tổng bằng 0 khi mọi xác suất là 0 hoặc 1, tức $X$ là hằng số.

Vế phải: hàm $\log_2$ lõm, nên theo bất đẳng thức Jensen, lấy tổng trên các $x$ có $p(x) > 0$,

$H(X) = \sum_x p(x) \log_2 \dfrac{1}{p(x)} \le \log_2 \sum_x p(x) \cdot \dfrac{1}{p(x)} \le \log_2 \lvert \mathcal{X} \rvert.$

Dấu bằng trong Jensen xảy ra khi $1/p(x)$ không đổi trên tập các $x$ có $p(x) > 0$, và bất đẳng thức cuối thành đẳng thức khi tập đó là cả $\mathcal{X}$. Vậy dấu bằng khi và chỉ khi $X$ đều.
</div>

Hệ quả cho mật mã: một khoá $n$ bit có entropy nhiều nhất $n$ bit, và chỉ đạt $n$ bit khi được chọn đều. Khoá 128 bit sinh từ một mật khẩu 8 chữ thường có entropy không quá $8 \log_2 26 \approx 37{,}6$ bit.

## Entropy đồng thời, có điều kiện và thông tin tương hỗ

<div class="textbook-definition" markdown="1">
**Định nghĩa 2.** Cho cặp $(X, Y)$ với phân phối đồng thời $p(x, y)$.

- Entropy đồng thời: $H(X, Y) = -\sum_{x, y} p(x, y) \log_2 p(x, y)$.
- Entropy có điều kiện: $H(X \mid Y) = \sum_y p(y)\, H(X \mid Y = y)$, trong đó $H(X \mid Y = y)$ là entropy của phân phối có điều kiện $p(x \mid y)$.
- Thông tin tương hỗ: $I(X; Y) = H(X) - H(X \mid Y)$.
</div>

$H(X \mid Y)$ là độ bất định còn lại về $X$ sau khi biết $Y$; $I(X; Y)$ là lượng thông tin $Y$ cho biết về $X$.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Quy tắc chuỗi; điều kiện không làm tăng entropy).**

1. $H(X, Y) = H(Y) + H(X \mid Y)$.
2. $I(X; Y) = H(X) + H(Y) - H(X, Y) = I(Y; X) \ge 0$, nên $H(X \mid Y) \le H(X)$.
3. $I(X; Y) = 0$ khi và chỉ khi $X$ và $Y$ độc lập.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Vì $p(x, y) = p(y) p(x \mid y)$, ta có $-\log_2 p(x, y) = -\log_2 p(y) - \log_2 p(x \mid y)$; lấy kỳ vọng theo $p(x, y)$ được $H(X, Y) = H(Y) + H(X \mid Y)$.

(2) Đẳng thức đầu suy từ (1). Để chứng minh $I \ge 0$, viết

$-I(X; Y) = \sum_{x, y} p(x, y) \log_2 \dfrac{p(x) p(y)}{p(x, y)} \le \log_2 \sum_{x, y} p(x) p(y) \le 0,$

theo Jensen (tổng lấy trên các cặp có $p(x, y) > 0$).

(3) Dấu bằng xảy ra khi và chỉ khi $p(x) p(y) / p(x, y)$ không đổi trên các cặp có $p(x,y) > 0$ và các cặp đó phủ hết tích các giá trị; kết hợp với tổng bằng 1, điều đó nghĩa là $p(x, y) = p(x) p(y)$ với mọi cặp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (dự báo thời tiết).** $X$ là "mưa" hoặc "nắng", $Y$ là bản tin dự báo, với phân phối đồng thời:

| | Báo mưa | Báo nắng |
|---|---|---|
| Mưa | 0,20 | 0,05 |
| Nắng | 0,10 | 0,65 |

$H(X) = h(0{,}25) \approx 0{,}811$ bit, $H(X \mid Y) \approx 0{,}535$ bit, nên bản tin cho $I(X; Y) \approx 0{,}276$ bit thông tin về thời tiết. Ở đây $h(q) = -q\log_2 q - (1-q)\log_2(1-q)$ là entropy của một bit lệch.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (bản mã lộ bao nhiêu?).** Thông điệp $M$ nhận "HI", "NO", "OK" với xác suất $1/2, 1/4, 1/4$, nên $H(M) = 1{,}5$ bit. Mã hoá bằng mã dịch chuyển với một khoá đều cho cả hai chữ. Bản mã giữ nguyên hiệu giữa hai chữ: "HI" và "NO" có hiệu $+1$, "OK" có hiệu $-4$.

- Thấy bản mã có hiệu $-4$ (xác suất $1/4$): chắc chắn là "OK".
- Thấy hiệu $+1$ (xác suất $3/4$): "HI" với xác suất $2/3$, "NO" với xác suất $1/3$.

$H(M \mid C) = \tfrac34 \cdot h(1/3) \approx 0{,}689$ bit, nên bản mã lộ $I(M; C) \approx 0{,}811$ bit, hơn một nửa thông tin. Nếu thay bằng one-time pad (mỗi chữ một khoá riêng), lab tính được $H(M \mid C) = 1{,}5$ bit và $I(M; C) = 0$. Bài 02.02 biến điều này thành định nghĩa.
</div>

~~~python
from fractions import Fraction
from lab02_entropy_otp import (joint_message_ciphertext, conditional_entropy,
                               mutual_information, shift_word, vigenere_otp, all_letter_keys)

prior = {"HI": Fraction(1, 2), "NO": Fraction(1, 4), "OK": Fraction(1, 4)}
for keys, enc in [(list(range(26)), shift_word), (all_letter_keys(2), vigenere_otp)]:
    j = {mc: float(p) for mc, p in joint_message_ciphertext(prior, keys, enc).items()}
    print(round(conditional_entropy(j), 3), round(mutual_information(j), 3))
# 0.689 0.811
# 1.5 0.0
~~~

## Min-entropy: đại lượng dành cho kẻ đoán

Entropy Shannon đo độ bất định trung bình. Kẻ tấn công đoán khoá lại quan tâm đến **lần đoán tốt nhất**.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Min-entropy).** $H_\infty(X) = -\log_2 \max_x p(x)$. Kẻ đoán một lần thắng với xác suất đúng bằng $2^{-H_\infty(X)}$.
</div>

Luôn có $H_\infty(X) \le H(X)$, với dấu bằng khi $X$ đều. Khoảng cách có thể rất lớn: giả sử 1% người dùng chọn mật khẩu "123456", còn lại chọn đều trong $2^{60}$ mật khẩu. Khi đó $H(X) \approx 59{,}5$ bit, nhưng $H_\infty(X) = \log_2 100 \approx 6{,}6$ bit: một lần đoán "123456" thắng 1% số tài khoản. Vì vậy các tiêu chuẩn về nguồn entropy (chẳng hạn NIST SP 800-90B) dùng min-entropy.

<div class="textbook-example" markdown="1">
**Ví dụ 4 (mật khẩu).** 8 chữ thường chọn đều: $8 \log_2 26 \approx 37{,}6$ bit. 4 từ chọn đều từ danh sách Diceware 7776 từ: $4 \log_2 7776 \approx 51{,}7$ bit. Hai con số này chỉ đúng khi việc chọn thật sự ngẫu nhiên; mật khẩu do người tự nghĩ có min-entropy thấp hơn nhiều.
</div>

## Bài tập

**Bài tập 1.** Tính entropy của tổng hai xúc xắc cân đối.

<details>
<summary>Đáp án</summary>

Tổng $s = 2..12$ có xác suất $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ phần 36. $H = \sum \frac{n_s}{36} \log_2 \frac{36}{n_s} \approx 3{,}274$ bit, nhỏ hơn entropy của cặp $(d_1, d_2)$ là $2 \log_2 6 \approx 5{,}170$ bit: phép cộng làm mất thông tin.

</details>

**Bài tập 2.** Chứng minh $H(X, Y) \le H(X) + H(Y)$, với dấu bằng khi và chỉ khi $X, Y$ độc lập.

<details>
<summary>Đáp án</summary>

Theo Định lý 2, $H(X) + H(Y) - H(X, Y) = I(X; Y) \ge 0$, và bằng 0 khi và chỉ khi độc lập.

</details>

**Bài tập 3.** $X$ là một bit đều, $K$ là một bit đều độc lập với $X$, $Y = X \oplus K$. Tính $H(Y)$, $H(X \mid Y)$, $I(X; Y)$. Nếu $K$ ra 0 với xác suất $0{,}9$ thì sao?

<details>
<summary>Đáp án</summary>

$Y$ đều nên $H(Y) = 1$. Với mỗi $y$, $X = y \oplus K$ đều, nên $H(X \mid Y) = 1$ và $I = 0$. Nếu $\Pr[K = 0] = 0{,}9$: $Y$ vẫn đều (vì $X$ đều), còn $X$ khi biết $Y = y$ bằng $y$ với xác suất 0,9, nên $H(X \mid Y) = h(0{,}9) \approx 0{,}469$ và $I \approx 0{,}531$ bit: khoá lệch làm lộ thông tin.

</details>

**Bài tập 4.** Một bộ sinh khoá 128 bit có lỗi: với xác suất $1/2$ nó trả về khoá toàn số 0, còn lại trả về khoá đều. Tính $H$ và $H_\infty$ của khoá. Đại lượng nào phản ánh mức nguy hiểm?

<details>
<summary>Đáp án</summary>

$\Pr[\text{khoá } 0] = 1/2 + 2^{-129}$, mỗi khoá khác $2^{-129}$. $H \approx \tfrac12 \cdot 1 + \tfrac12 \cdot 129 = 65$ bit, còn $H_\infty \approx 1$ bit. Kẻ tấn công thử khoá 0 trước và thắng một nửa số lần: min-entropy phản ánh đúng mức nguy hiểm.

</details>

## Tóm tắt

- $H(X) = -\sum p \log_2 p$ đo độ bất định trung bình; $0 \le H(X) \le \log_2 \lvert\mathcal{X}\rvert$, cực đại khi đều.
- $H(X, Y) = H(Y) + H(X \mid Y)$; biết thêm không làm tăng bất định; $I(X;Y) = 0$ khi và chỉ khi độc lập.
- Mã dịch chuyển trên hai chữ lộ hơn một nửa thông tin về thông điệp; one-time pad không lộ gì.
- Khi đánh giá khoá và mật khẩu, dùng min-entropy.

## Tài liệu tham khảo

- C. E. Shannon. "A Mathematical Theory of Communication". *Bell System Technical Journal* 27, 1948.
- T. M. Cover, J. A. Thomas. *Elements of Information Theory*, 2nd ed., Wiley, 2006, chương 2.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018.
- NIST SP 800-90B. *Recommendation for the Entropy Sources Used for Random Bit Generation*, 2018.

---
layout: post
title: "Trò chơi an toàn và định nghĩa không phân biệt được"
chapter: '00'
order: 4
lang: vi
categories:
- chapter00
excerpt: "Phát biểu an toàn bằng trò chơi giữa kẻ tấn công và người thách đấu: thí nghiệm nghe lén, lợi thế, không phân biệt được hoàn hảo, và cách đo lợi thế bằng mô phỏng."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả thí nghiệm nghe lén $\mathsf{PrivK}^{\mathsf{eav}}$ và thí nghiệm CPA $\mathsf{PrivK}^{\mathsf{cpa}}$;
- định nghĩa lợi thế của kẻ tấn công và chứng minh hai cách viết lợi thế là bằng nhau;
- tính chính xác lợi thế của một kẻ tấn công cụ thể trên một hệ mã đồ chơi;
- chứng minh rằng hệ mã để lộ bất kỳ tính chất nào của bản rõ đều không an toàn theo định nghĩa này;
- ước lượng lợi thế bằng mô phỏng và đánh giá sai số của ước lượng.

</div>

## Bài toán mở đầu

Bài 00.02 và 00.03 cho thấy hai cách nói "an toàn" phổ biến đều không đủ. "Không tìm được khoá" là quá yếu: hệ mã $\mathsf{Enc}_k(m) = m$ không để lộ khoá nhưng để lộ toàn bộ bản rõ. "Không khôi phục được bản rõ" cũng quá yếu: một hệ để lộ chữ cái đầu, hay để lộ số tiền trong lệnh chuyển khoản, vẫn có thể không cho khôi phục toàn bộ bản rõ.

Mật mã học hiện đại đòi hỏi điều mạnh hơn: kẻ tấn công **không học được bất kỳ thông tin nào** về bản rõ, ngoài độ dài. Cách viết điều này thành toán gọn nhất là một trò chơi: kẻ tấn công tự chọn hai bản rõ, nhận bản mã của một trong hai, và phải đoán là bản nào. Nếu ngay cả khi được tự chọn hai bản rõ mà kẻ tấn công cũng không đoán tốt hơn tung đồng xu, thì bản mã không để lộ điều gì phân biệt được chúng.

**Câu hỏi:** Làm thế nào định nghĩa tính an toàn của một hệ mã bằng một *trò chơi xác suất* định lượng giữa người thách đố và kẻ tấn công, để mọi rò rỉ thông tin dù nhỏ nhất (như một bit chẵn lẻ) đều bị bắt lỗi ngay?

## Trực giác và Khám phá

Thay vì liệt kê vô hạn kiểu tấn công, mật mã hiện đại đảo ngược câu hỏi: kẻ tấn công tự chọn hai thông điệp $m_0, m_1$ cùng độ dài, người thách đố tung đồng xu bí mật $b \in \{0, 1\}$ rồi gửi bản mã của $m_b$. Nếu kẻ tấn công không đoán $b$ tốt hơn đáng kể so với tung đồng xu ($1/2$), hệ mã không hề lộ bất kỳ tính chất nào của bản rõ.

{% include reel.html src="ch00_tro_choi_an_toan.mp4" caption="Trò chơi an toàn (thí nghiệm nghe lén), cách đo lợi thế so với tung đồng xu 1/2, ví dụ mã dịch chuyển (Adv = 1) vs one-time pad (Adv = 0) và bắt lỗi rò rỉ nhỏ (3 phút 09 giây, có giọng đọc Việt)." %}

## Định nghĩa và Kết quả chính

### Thí nghiệm nghe lén

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thí nghiệm $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi}$).** Cho hệ mã $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ và kẻ tấn công $\mathcal{A}$. Thí nghiệm gồm các bước:

1. $\mathcal{A}$ đưa ra hai bản rõ $m_0, m_1 \in \mathcal{M}$ có cùng độ dài.
2. Người thách đấu chạy $\mathsf{Gen}$ được khoá $k$, chọn bit $b \in \{0, 1\}$ đều, tính $c \leftarrow \mathsf{Enc}_k(m_b)$ và đưa $c$ cho $\mathcal{A}$.
3. $\mathcal{A}$ đưa ra một bit $b'$.

Kết quả thí nghiệm là 1 (kẻ tấn công thắng) nếu $b' = b$, là 0 nếu ngược lại.
</div>

Yêu cầu "cùng độ dài" là cần thiết: hầu hết hệ mã thực tế để lộ độ dài bản rõ, và ta chấp nhận điều đó. Nếu độ dài cũng là bí mật, ứng dụng phải tự đệm thông điệp về các độ dài cố định.

Kẻ tấn công đoán bừa luôn thắng với xác suất $1/2$. Vì vậy cái cần đo là kẻ tấn công thắng **hơn** $1/2$ bao nhiêu.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Lợi thế).** Lợi thế của $\mathcal{A}$ trong thí nghiệm nghe lén là

$\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = \big\lvert \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \big\rvert ,$

trong đó xác suất lấy trên khoá, ngẫu nhiên của $\mathsf{Enc}$ và ngẫu nhiên của $\mathcal{A}$.
</div>

<div class="textbook-theorem" markdown="1">
**Bổ đề 1 (Hai cách viết lợi thế).** Với $b$ đều, $\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = \big\lvert 2 \Pr[b' = b] - 1 \big\rvert$. Nói cách khác, $\Pr[b' = b] = \tfrac{1}{2} \pm \tfrac{1}{2} \mathsf{Adv}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt $p_0 = \Pr[b' = 1 \mid b = 0]$ và $p_1 = \Pr[b' = 1 \mid b = 1]$. Theo công thức xác suất toàn phần với $\Pr[b = 0] = \Pr[b = 1] = 1/2$:

$\Pr[b' = b] = \tfrac{1}{2}\Pr[b' = 0 \mid b = 0] + \tfrac{1}{2}\Pr[b' = 1 \mid b = 1] = \tfrac{1}{2}(1 - p_0) + \tfrac{1}{2} p_1 = \tfrac{1}{2} + \tfrac{1}{2}(p_1 - p_0).$

Suy ra $2\Pr[b' = b] - 1 = p_1 - p_0$, lấy giá trị tuyệt đối hai vế.
</div>

Dạng có giá trị tuyệt đối cho phép kẻ tấn công "luôn đoán ngược" cũng được tính là thắng: nếu $\Pr[b' = b] = 0{,}1$ thì đổi $b'$ thành $1 - b'$ sẽ được $0{,}9$. Cả hai trường hợp đều có lợi thế $0{,}8$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Không phân biệt được hoàn hảo).** Hệ mã $\Pi$ là **không phân biệt được hoàn hảo** nếu với **mọi** kẻ tấn công $\mathcal{A}$, kể cả kẻ có sức tính toán vô hạn, $\mathsf{Adv}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 0$, tức $\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi} = 1] = 1/2$.
</div>

Chương 02 sẽ chứng minh định nghĩa này tương đương với bí mật hoàn hảo của Shannon, và one-time pad đạt được nó. Cái giá phải trả là khoá dài bằng thông điệp. Chương 03 nới lỏng định nghĩa: chỉ xét kẻ tấn công thời gian đa thức, và chỉ đòi lợi thế **không đáng kể** thay vì bằng 0. Đó là **an toàn tính toán**, nền của mọi hệ mã dùng hằng ngày.

### Lộ bất kỳ tính chất nào cũng là không an toàn

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Giả sử có một hàm $f$ của bản rõ và một thuật toán $\mathcal{B}$ sao cho $\mathcal{B}(c) = f(m)$ với mọi $m$ và mọi $c \leftarrow \mathsf{Enc}_k(m)$. Nếu tồn tại hai bản rõ cùng độ dài với $f(m_0) \ne f(m_1)$, thì có kẻ tấn công thắng $\mathsf{PrivK}^{\mathsf{eav}}$ với lợi thế 1.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Kẻ tấn công đưa ra $m_0, m_1$ như giả thiết. Nhận $c$, nó tính $y = \mathcal{B}(c)$ và trả $b' = 0$ nếu $y = f(m_0)$, $b' = 1$ nếu ngược lại. Vì $\mathcal{B}(c) = f(m_b)$ luôn đúng và $f(m_0) \ne f(m_1)$, ta có $b' = b$ với xác suất 1.
</div>

Ví dụ: hệ để lộ chữ cái đầu ($f(m) = m_1$), để lộ trọng số Hamming, để lộ "hai chữ cái liên tiếp có bằng nhau không" (Ví dụ 1) đều thua với lợi thế 1. Đây là lý do định nghĩa bằng trò chơi bao quát được mọi kiểu rò rỉ mà ta có thể nghĩ ra.

Chiều ngược lại cũng đúng theo một nghĩa chính xác: Goldwasser và Micali (1984) chứng minh rằng không phân biệt được (với kẻ tấn công thời gian đa thức) tương đương với **an toàn ngữ nghĩa**, tức bản mã không giúp tính được bất kỳ hàm nào của bản rõ tốt hơn đáng kể so với khi không có bản mã.

<div class="textbook-statement" markdown="1">
**Ghi nhớ (Định nghĩa an toàn theo trò chơi).** Một định nghĩa an toàn gồm hai phần: **mô hình tấn công** (kẻ tấn công được làm gì: chỉ nghe lén, có oracle mã hoá, có oracle giải mã) và **mục tiêu phá** (ở đây: phân biệt bản mã của hai bản rõ tự chọn). Hệ mã an toàn nếu mọi kẻ tấn công trong mô hình chỉ có lợi thế bằng 0 (hoàn hảo) hoặc không đáng kể (tính toán).
</div>

### Thí nghiệm CPA

Khi một khoá mã hoá nhiều thông điệp, ta cho kẻ tấn công thêm oracle mã hoá.

<div class="textbook-definition" markdown="1">
**Định nghĩa 4 (Thí nghiệm $\mathsf{PrivK}^{\mathsf{cpa}}_{\mathcal{A}, \Pi}$).** Như Định nghĩa 1, nhưng khoá $k$ được sinh trước, và trong suốt thí nghiệm (trước và sau khi nhận $c$) $\mathcal{A}$ được hỏi oracle $\mathsf{Enc}_k(\cdot)$ với bản rõ tuỳ ý. Lợi thế định nghĩa như Định nghĩa 2.
</div>

Định lý 1 của Bài 00.03 nói rằng mọi hệ tất định có kẻ tấn công CPA với lợi thế 1. Chương 06 sẽ xây các hệ đạt an toàn CPA (CBC, CTR với IV ngẫu nhiên).

## Ví dụ minh hoạ và Tính toán

### Tính lợi thế trên các ví dụ

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mã dịch chuyển, lợi thế 1).** Kẻ tấn công chọn $m_0 = $ "AA" và $m_1 = $ "AB". Nhận bản mã $c = c_1 c_2$, nếu $c_1 = c_2$ thì đoán $b' = 0$, ngược lại đoán $b' = 1$.

Mã dịch chuyển cộng cùng một $k$ vào mọi chữ, nên hai chữ giống nhau vẫn giống nhau và hai chữ khác nhau vẫn khác nhau. Do đó $\Pr[b' = 1 \mid b = 0] = 0$ và $\Pr[b' = 1 \mid b = 1] = 1$, lợi thế bằng 1.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (One-time pad trên chữ cái, lợi thế 0).** Cùng kẻ tấn công, nhưng mỗi vị trí dùng một khoá dịch riêng $k_1, k_2$ độc lập, đều trong $\mathbb{Z}_{26}$. Khi đó $c_1 = m_1 + k_1$, $c_2 = m_2 + k_2$ là hai số đều và độc lập, bất kể $m$ là gì. Ta có $\Pr[c_1 = c_2] = 1/26$ cho cả $m_0$ lẫn $m_1$, nên

$\Pr[b' = 1 \mid b = 0] = \Pr[b' = 1 \mid b = 1] = 25/26,$

và lợi thế bằng 0. Kẻ tấn công này không học được gì; Chương 02 chứng minh điều đó đúng với **mọi** kẻ tấn công.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Lộ một phần, lợi thế bằng xác suất lộ).** Xét hệ mã: với xác suất $p$, $\mathsf{Enc}$ trả về "LEAK" ghép với $m$ (bản rõ nguyên văn); với xác suất $1 - p$, trả về "OK" ghép với bản mã one-time pad của $m$. Kẻ tấn công: nếu thấy "LEAK" thì đọc thẳng bản rõ và trả lời đúng; nếu thấy "OK" thì tung đồng xu.

$\Pr[b' = b] = p \cdot 1 + (1 - p) \cdot \tfrac{1}{2} = \tfrac{1}{2} + \tfrac{p}{2},$

nên theo Bổ đề 1, lợi thế bằng $p$. Với $p = 2^{-20}$, lợi thế khoảng $10^{-6}$: nhỏ, nhưng khác 0, nên hệ không đạt Định nghĩa 3. Chương 03 sẽ hỏi lợi thế nhỏ đến đâu thì chấp nhận được.
</div>

### Đo lợi thế bằng mô phỏng

Với hệ mã đồ chơi, ta ước lượng $p_0, p_1$ bằng cách chơi nhiều ván. Lab `labs/chapter00/lab00_games.py` làm đúng việc này:

~~~python
from lab00_games import (caesar_scheme, otp_letters_scheme, pattern_adversary,
                         estimate_advantage)

print(estimate_advantage(caesar_scheme(), pattern_adversary(), trials=4000))
# (0.0, 1.0, 1.0)            Ví dụ 1
print(estimate_advantage(otp_letters_scheme(2), pattern_adversary(), trials=4000))
# (0.961..., 0.963..., 0.002...)   Ví dụ 2: lợi thế thật là 0, phần còn lại là nhiễu mẫu
~~~

Con số $0{,}002$ không có nghĩa OTP để lộ thông tin; đó là sai số của ước lượng. Bất đẳng thức Hoeffding cho biết sai số lớn đến đâu.

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Hoeffding, trường hợp biến Bernoulli).** Nếu $X_1, \dots, X_N$ độc lập, nhận giá trị trong $\{0, 1\}$ với kỳ vọng $p$, và $\hat p = \tfrac{1}{N}\sum X_i$, thì với mọi $\varepsilon > 0$:

$\Pr\big[\lvert \hat p - p \rvert \ge \varepsilon\big] \le 2 e^{-2 N \varepsilon^2}.$
</div>

Định lý này được chứng minh trong các giáo trình xác suất; ở đây ta chỉ dùng nó. Với $N = 4000$ và $\varepsilon = 0{,}03$: $2 e^{-2 \cdot 4000 \cdot 0{,}0009} = 2e^{-7{,}2} \approx 0{,}0015$. Vậy mỗi ước lượng $\hat p_0, \hat p_1$ lệch quá $0{,}03$ với xác suất dưới $0{,}15\%$, và lợi thế ước lượng lệch quá $0{,}06$ với xác suất dưới $0{,}3\%$.

<div class="textbook-statement" markdown="1">
**Lưu ý.** Mô phỏng chỉ cho thấy một kẻ tấn công **cụ thể** có lợi thế bao nhiêu. Nó có thể chứng tỏ một hệ mã không an toàn (tìm được kẻ tấn công lợi thế lớn), nhưng không bao giờ chứng minh được hệ mã an toàn, vì định nghĩa đòi hỏi **mọi** kẻ tấn công. Chứng minh an toàn phải làm bằng toán.
</div>

## Ứng dụng

Ngôn ngữ trò chơi an toàn (IND-EAV, IND-CPA, IND-CCA) là nền tảng của mọi bài báo chứng minh an toàn hiện đại và mọi chuẩn hoá của NIST (AES, SHA-3, ML-KEM). Các công cụ kiểm chứng hình thức như **EasyCrypt** và **CryptoVerif** trực tiếp mã hoá các trò chơi xác suất này để kiểm chứng tự động giao thức TLS 1.3 và Signal.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong thí nghiệm $\mathsf{PrivK}^{\mathrm{eav}}$, một kẻ tấn công $\mathcal{A}$ đoán đúng $b$ với xác suất $0{,}72$. Tính lợi thế $\mathsf{Adv}(\mathcal{A})$ của kẻ tấn công này.

<details markdown="1">
<summary>Đáp án</summary>

Theo định nghĩa, $\mathsf{Adv}(\mathcal{A}) = \lvert \Pr[\text{thắng}] - 1/2 \rvert = \lvert 0{,}72 - 0{,}5 \rvert = 0{,}22$ (hoặc $2 \cdot 0{,}22 = 0{,}44$ theo quy ước chuẩn hoá về $[0, 1]$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Giả sử một kẻ tấn công luôn đoán *sai* bit $b$ với xác suất $0{,}95$ (tức $\Pr[b' = b] = 0{,}05$). Hệ mã có an toàn trước kẻ tấn công này không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Không an toàn! Chỉ cần đảo ngược đầu ra của kẻ tấn công ($\tilde{b} = 1 - b'$), ta thu được kẻ tấn công mới đoán đúng với xác suất $0{,}95$, tức lợi thế $\lvert 0{,}95 - 0{,}5 \rvert = 0{,}45$. Đó là lý do định nghĩa lợi thế dùng giá trị tuyệt đối $\lvert \Pr[b' = b] - 1/2 \rvert$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử một hệ mã luôn để lộ bit đầu tiên của bản rõ trong bản mã. Hãy xây dựng kẻ tấn công $\mathcal{A}$ đạt xác suất thắng bằng $1$ trong trò chơi IND-EAV.

<details markdown="1">
<summary>Đáp án</summary>

$\mathcal{A}$ chọn $m_0 = 0^n$ (bit đầu bằng $0$) và $m_1 = 10^{n-1}$ (bit đầu bằng $1$). Khi nhận bản mã thử thách $c^*$, $\mathcal{A}$ đọc bit đầu bị lộ: nếu là $0$ thì xuất $b' = 0$, nếu là $1$ thì xuất $b' = 1$. Xác suất thắng là $1$, lợi thế là $1/2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao trong trò chơi IND-EAV và IND-CPA ta bắt buộc hai thông điệp thử thách phải có cùng độ dài $\lvert m_0 \rvert = \lvert m_1 \rvert$?

<details markdown="1">
<summary>Đáp án</summary>

Vì mọi hệ mã thực tế đều cho phép lộ độ dài bản rõ (độ dài bản mã tăng theo độ dài bản rõ). Nếu cho phép $\lvert m_0 \rvert \ne \lvert m_1 \rvert$, kẻ tấn công chỉ cần so sánh độ dài bản mã để thắng mọi hệ mã thực tế. Muốn giấu cả độ dài phải dùng đệm (padding) ở tầng giao thức.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao ngay cả khi TLS 1.3 đạt an toàn IND-CPA/IND-CCA, các tấn công phân tích lưu lượng (traffic analysis) dựa trên *độ dài gói tin* (như CRIME/BREACH khi kết hợp nén dữ liệu với mã hoá) vẫn có thể trích xuất bí mật.

**Luyện tập thêm.**

**Bài tập 1.** Một kẻ tấn công có $\Pr[b' = 1 \mid b = 0] = 0{,}3$ và $\Pr[b' = 1 \mid b = 1] = 0{,}45$. Tính lợi thế và xác suất thắng.

<details markdown="1">
<summary>Đáp án</summary>

$\mathsf{Adv} = 0{,}15$. $\Pr[b' = b] = \tfrac{1}{2}(0{,}7) + \tfrac{1}{2}(0{,}45) = 0{,}575 = \tfrac{1}{2} + \tfrac{0{,}15}{2}$.

</details>

**Bài tập 2.** Hệ mã: one-time pad trên bit, nhưng luôn ghép thêm bit chẵn lẻ (XOR của mọi bit) của bản rõ vào cuối bản mã. Mô tả kẻ tấn công lợi thế 1.

<details markdown="1">
<summary>Đáp án</summary>

Chọn $m_0 = 00\dots0$ (chẵn lẻ 0) và $m_1 = 10\dots0$ (chẵn lẻ 1). Đọc bit cuối của bản mã: 0 thì đoán $b' = 0$, 1 thì đoán $b' = 1$. Đây là Định lý 1 với $f$ là hàm chẵn lẻ.

</details>

**Bài tập 3.** Trong Ví dụ 3, nếu khi thấy "OK" kẻ tấn công luôn đoán $b' = 0$ thay vì tung đồng xu, lợi thế có đổi không?

<details markdown="1">
<summary>Đáp án</summary>

Không. $\Pr[b' = 1 \mid b = 0] = 0$ (chỉ trả 1 khi thấy LEAK của $m_1$), $\Pr[b' = 1 \mid b = 1] = p$. Lợi thế vẫn là $p$.

</details>

**Bài tập 4.** Cần bao nhiêu ván $N$ để sai số mỗi ước lượng $\hat p$ dưới $0{,}01$ với xác suất ít nhất $99\%$ theo Định lý 2?

<details markdown="1">
<summary>Đáp án</summary>

Cần $2e^{-2N(0{,}01)^2} \le 0{,}01$, tức $N \ge \ln(200) / (2 \cdot 10^{-4}) \approx 26\,492$.

</details>

**Bài tập 5 (lab).** Dùng `estimate_advantage` với `leaky_first_letter_scheme(3)` và `first_letter_adversary()`. Giải thích kết quả bằng Định lý 1.

<details markdown="1">
<summary>Đáp án</summary>

Lợi thế ước lượng là 1. Hệ để lộ chữ cái đầu, $f(m) = m_1$; kẻ tấn công chọn "AZZ" và "BZZ" có chữ đầu khác nhau.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- An toàn được phát biểu bằng trò chơi: kẻ tấn công chọn $m_0, m_1$, nhận bản mã của $m_b$, đoán $b$.
- Lợi thế $\lvert \Pr[b'=1 \mid b=1] - \Pr[b'=1 \mid b=0] \rvert = \lvert 2\Pr[b'=b] - 1 \rvert$.
- Không phân biệt được hoàn hảo: lợi thế bằng 0 với mọi kẻ tấn công. Lộ bất kỳ tính chất nào của bản rõ đều cho lợi thế 1.
- Mô phỏng tìm được tấn công nhưng không chứng minh được an toàn.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 2.2 và 3.2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, Chương 2 (semantic security, attack games).
- S. Goldwasser, S. Micali. "Probabilistic Encryption". *Journal of Computer and System Sciences* 28(2), 1984.
- W. Hoeffding. "Probability Inequalities for Sums of Bounded Random Variables". *Journal of the American Statistical Association* 58, 1963.

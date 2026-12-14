---
layout: post
title: "Khoảng duy nhất và độ dư của ngôn ngữ"
chapter: '02'
order: 5
lang: vi
categories:
- chapter02
excerpt: "Độ dư của tiếng Anh, độ bất định còn lại của khoá sau khi thấy n chữ bản mã, số khoá giả, và khoảng duy nhất n0 = H(K)/D cho các mã của Chương 01."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa tỷ suất và độ dư của một ngôn ngữ;
- chứng minh $H(K \mid C^n) = H(K) + H(P^n) - H(C^n)$ và suy ra cận dưới $H(K) - nD$;
- định nghĩa khoá giả và chứng minh cận số khoá giả trung bình;
- tính khoảng duy nhất cho mã dịch chuyển, thay thế, Vigenère, Hill và so với thực nghiệm.

</div>

## Câu hỏi

Với bí mật hoàn hảo, bản mã dài bao nhiêu cũng không lộ gì. Với khoá ngắn (mọi mã ở Chương 01), Bài 02.04 cho biết kẻ tấn công không giới hạn sẽ thắng. Câu hỏi tiếp theo: **cần bao nhiêu chữ bản mã** để khoá được xác định duy nhất? Shannon trả lời bằng khái niệm khoảng duy nhất.

## Tỷ suất và độ dư

Gọi $P^n$ là khối $n$ chữ bản rõ đầu tiên, $\mathcal{P}$ là bảng chữ cái.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.** **Tỷ suất** của ngôn ngữ $L$ là $r_L = \lim_{n \to \infty} H(P^n)/n$ (bit mỗi chữ). **Tỷ suất tuyệt đối** là $\log_2 \lvert\mathcal{P}\rvert$. **Độ dư** là $D = \log_2\lvert\mathcal{P}\rvert - r_L$.
</div>

Với tiếng Anh, $\log_2 26 \approx 4{,}70$. Entropy một chữ là khoảng $4{,}18$ bit (Bài 02.01), nhưng các chữ không độc lập: sau "Q" gần như luôn là "U", sau "TH" thường là "E". Shannon (1951) cho người đoán chữ tiếp theo và ước lượng tỷ suất tiếng Anh khoảng 0,6 đến 1,3 bit mỗi chữ khi tính ngữ cảnh dài. Ta dùng con số làm tròn $r_L \approx 1{,}5$, nên

$$
D \approx 4{,}70 - 1{,}5 = 3{,}2 \text{ bit mỗi chữ},
$$

tức khoảng 68% văn bản tiếng Anh là "dư". Văn bản nén tốt có độ dư gần 0.

## Độ bất định còn lại của khoá

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Với hệ mã tất định, khoá $K$ độc lập với bản rõ:

$H(K \mid C^n) = H(K) + H(P^n) - H(C^n).$

Do đó $H(K \mid C^n) \ge H(K) - n \log_2\lvert\mathcal{P}\rvert + H(P^n)$, và khi $H(P^n) \approx n r_L$:

$H(K \mid C^n) \gtrsim H(K) - nD.$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Biết $(K, P^n)$ thì tính được $C^n$; biết $(K, C^n)$ thì giải ra $P^n$. Do đó

$H(K, P^n, C^n) = H(K, P^n) = H(K) + H(P^n)$ (vì độc lập), và $H(K, P^n, C^n) = H(K, C^n)$.

Vậy $H(K \mid C^n) = H(K, C^n) - H(C^n) = H(K) + H(P^n) - H(C^n)$. Cận dưới suy từ $H(C^n) \le n \log_2 \lvert\mathcal{P}\rvert$ (Định lý 1 của Bài 02.01, bản mã cùng bảng chữ cái).
</div>

$H(K \mid C^n)$ gọi là **độ mơ hồ của khoá** (key equivocation). Cận dưới giảm khoảng $D$ bit mỗi chữ bản mã: mỗi chữ cung cấp cho kẻ tấn công khoảng $D$ bit thông tin về khoá.

## Khoá giả và khoảng duy nhất

<div class="textbook-definition" markdown="1">
**Định nghĩa 2.** Với bản mã $c$ dài $n$, gọi $\mathcal{K}(c)$ là tập các khoá giải $c$ thành một văn bản "có nghĩa". Các khoá trong $\mathcal{K}(c)$ trừ khoá thật là **khoá giả**. Gọi $\bar s_n = \sum_c \Pr[C^n = c]\,(\lvert\mathcal{K}(c)\rvert - 1)$ là số khoá giả trung bình.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** $\bar s_n \ge 2^{H(K \mid C^n)} - 1$. Nếu khoá đều và $H(P^n) \approx n r_L$, thì

$\bar s_n \gtrsim \dfrac{\lvert\mathcal{K}\rvert}{2^{nD}} - 1.$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Biết $C^n = c$, khoá thật nằm trong $\mathcal{K}(c)$, nên $H(K \mid C^n = c) \le \log_2 \lvert\mathcal{K}(c)\rvert$ (Định lý 1 của Bài 02.01). Lấy trung bình và dùng Jensen cho hàm lõm $\log_2$:

$H(K \mid C^n) \le \sum_c \Pr[c] \log_2\lvert\mathcal{K}(c)\rvert \le \log_2 \sum_c \Pr[c]\,\lvert\mathcal{K}(c)\rvert = \log_2(\bar s_n + 1).$

Kết hợp với Định lý 1 và $H(K) = \log_2\lvert\mathcal{K}\rvert$ được cận thứ hai.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Khoảng duy nhất).** Khoảng duy nhất là độ dài $n_0$ tại đó cận số khoá giả trung bình về 0:

$n_0 = \dfrac{H(K)}{D} \approx \dfrac{\log_2\lvert\mathcal{K}\rvert}{D}.$
</div>

Đây là ước lượng heuristic (cận ở Định lý 2 là cận dưới, và giả thiết "mã hoá như hàm ngẫu nhiên"), nhưng cho bậc độ lớn đúng.

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $D = 3{,}2$:

| Hệ mã | $$\log_2\lvert\mathcal{K}\rvert$$ | $$n_0$$ (chữ) |
|---|---|---|
| Mã dịch chuyển | 4,70 | 1,5 |
| Hill $$2 \times 2$$ (157 248 khoá) | 17,26 | 5,4 |
| Vigenère, khoá 6 chữ | 28,20 | 8,8 |
| Thay thế đơn bảng ($$26!$$ khoá) | 88,38 | 27,6 |
| One-time pad, thông điệp $$n$$ chữ | $$4{,}70\, n$$ | không có |

Với OTP, $H(K) = n\log_2 26$ tăng cùng tốc độ với $n$, nên $H(K) - nD$ không bao giờ về 0: không có khoảng duy nhất, đúng như bí mật hoàn hảo.
</div>

## Lý thuyết và thực nghiệm

Khoảng duy nhất nói về thông tin: sau $n_0$ chữ, **về nguyên tắc** chỉ còn một khoá hợp lý. Thuật toán thực tế thường cần nhiều chữ hơn vì không dùng hết cấu trúc ngôn ngữ.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab).** Phá mã dịch chuyển bằng khi bình phương (Bài 01.01) trên đoạn ngẫu nhiên của văn mẫu, 2000 lần thử mỗi độ dài:

| Số chữ $$n$$ | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| Tỷ lệ đúng khoá | 0,17 | 0,24 | 0,35 | 0,51 | 0,74 | 0,80 | 0,88 | 0,92 | 0,98 |

$n_0 \approx 1{,}5$, nhưng khi bình phương chỉ dùng tần suất từng chữ, nên cần khoảng 20 đến 30 chữ. Tương tự, với thay thế đơn bảng ($n_0 \approx 28$), leo đồi bằng bigram của Bài 01.02 cần khoảng 200 chữ để đọc được gần hết.
</div>

~~~python
from lab02_entropy_otp import shift_break_success, unicity_distance, redundancy
import math

print(round(unicity_distance(math.log2(math.factorial(26)), redundancy(1.5)), 1))  # 27.6
print([shift_break_success(n) for n in (2, 10, 30)])  # [0.2425, 0.8005, 0.9845]
~~~

<div class="textbook-statement" markdown="1">
**Hệ quả thiết kế.** Khoảng duy nhất nhỏ không có nghĩa là hệ mã dễ phá trong thực tế: AES-128 mã hoá văn bản ASCII tiếng Anh (độ dư khoảng $8 - 1{,}5 = 6{,}5$ bit mỗi byte) có $n_0 \approx 128 / 6{,}5 \approx 20$ byte, nghĩa là chỉ 20 byte bản mã đã xác định khoá về nguyên tắc. An toàn của AES không dựa vào việc thiếu thông tin, mà vào việc **tìm** khoá đó cần quá nhiều tính toán. Đây là bước chuyển sang Chương 03. Ngược lại, nén dữ liệu trước khi mã hoá làm giảm $D$ và tăng $n_0$, nhưng không thay được một hệ mã tốt.
</div>

## Bài tập

**Bài tập 1.** Tính khoảng duy nhất của Vigenère với khoá 12 chữ và với mã Hill $3 \times 3$ (biết số ma trận khả nghịch $3 \times 3$ modulo 26 là $1\,634\,038\,189\,056$).

<details>
<summary>Đáp án</summary>

Vigenère 12 chữ: $12 \cdot 4{,}70 / 3{,}2 \approx 17{,}6$ chữ. Hill $3\times3$: $\log_2(1{,}634 \cdot 10^{12}) \approx 40{,}6$ bit, $n_0 \approx 12{,}7$ chữ.

</details>

**Bài tập 2.** Nếu bản rõ là văn bản tiếng Anh đã nén tới tỷ suất 4,5 bit mỗi chữ, khoảng duy nhất của thay thế đơn bảng thay đổi thế nào?

<details>
<summary>Đáp án</summary>

$D = 4{,}70 - 4{,}5 = 0{,}2$, nên $n_0 \approx 88{,}4 / 0{,}2 \approx 442$ chữ, lớn hơn khoảng 16 lần.

</details>

**Bài tập 3.** Giải thích vì sao Định lý 1 cho thấy OTP không có khoảng duy nhất, dùng trực tiếp đẳng thức $H(K \mid C^n) = H(K) + H(P^n) - H(C^n)$.

<details>
<summary>Đáp án</summary>

Với OTP, $C^n$ đều nên $H(C^n) = n\log_2 26 = H(K)$. Vậy $H(K \mid C^n) = H(P^n) \ge 0$: độ mơ hồ của khoá bằng toàn bộ entropy của bản rõ và không giảm về 0 khi bản rõ còn bất định.

</details>

**Bài tập 4.** Dùng shift_break_success trong lab, tìm độ dài nhỏ nhất để tỷ lệ phá đúng vượt 0,9. So sánh với $n_0$.

<details>
<summary>Đáp án</summary>

Khoảng 20 chữ (tỷ lệ 0,92), gấp hơn 13 lần $n_0 \approx 1{,}5$. Khoảng cách này đo mức "lãng phí thông tin" của bộ phá dùng tần suất từng chữ.

</details>

## Tóm tắt

- Độ dư tiếng Anh khoảng 3,2 bit mỗi chữ; mỗi chữ bản mã lộ khoảng $D$ bit về khoá.
- $H(K \mid C^n) = H(K) + H(P^n) - H(C^n) \gtrsim H(K) - nD$.
- Khoảng duy nhất $n_0 = H(K)/D$: 1,5 chữ cho mã dịch chuyển, khoảng 28 chữ cho thay thế đơn bảng, không có cho OTP.
- Thông tin đủ để xác định khoá không có nghĩa là tìm được khoá nhanh: an toàn hiện đại dựa vào độ khó tính toán.

## Tài liệu tham khảo

- C. E. Shannon. "Communication Theory of Secrecy Systems". *Bell System Technical Journal* 28(4), 1949.
- C. E. Shannon. "Prediction and Entropy of Printed English". *Bell System Technical Journal* 30(1), 1951.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, phần về khoá giả và khoảng duy nhất.

---
layout: post
title: "Mã dịch chuyển và mã Caesar"
chapter: '01'
order: 1
lang: vi
categories:
- chapter01
excerpt: "Mã dịch chuyển trên Z_26, vì sao nó an toàn hoàn hảo với một chữ cái nhưng sụp đổ với hai chữ, và cách vét cạn 26 khoá kèm thống kê khi bình phương để máy tự nhận ra bản rõ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mã hoá và giải mã bằng mã dịch chuyển, nhận ra mã Caesar và ROT13 là trường hợp riêng;
- chứng minh mã dịch chuyển không phân biệt được hoàn hảo khi bản rõ chỉ có một chữ cái, và chỉ ra kẻ tấn công thắng khi có hai chữ;
- phá mã dịch chuyển bằng vét cạn và dùng thống kê khi bình phương để chọn bản rõ đúng mà không cần người đọc;
- giải thích vì sao mã hoá hai lần bằng mã dịch chuyển không tăng độ an toàn.

</div>

## Mã dịch chuyển

Đánh số A = 0, B = 1, ..., Z = 25 và làm tính trong $\mathbb{Z}_{26}$. Chỉ xét chữ cái Latinh viết hoa, bỏ dấu cách và dấu câu (người dùng thời xưa cũng làm vậy: khoảng trắng để lộ độ dài từ).

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mã dịch chuyển).** Không gian khoá $\mathcal{K} = \mathbb{Z}_{26}$; $\mathsf{Gen}$ chọn $k$ đều. Với bản rõ $m = m_1 m_2 \dots m_\ell$:

- $\mathsf{Enc}_k(m) = c_1 \dots c_\ell$ với $c_i = (m_i + k) \bmod 26$;
- $\mathsf{Dec}_k(c) = m_1 \dots m_\ell$ với $m_i = (c_i - k) \bmod 26$.

**Mã Caesar** là mã dịch chuyển với $k = 3$ cố định. **ROT13** là $k = 13$; vì $13 + 13 = 26 \equiv 0$, mã hoá ROT13 hai lần trả lại bản rõ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Với $k = 3$: "MEETMEAFTERTHETOGAPARTY" thành "PHHWPHDIWHUWKHWRJDSDUWB". Chẳng hạn M = 12, $12 + 3 = 15$ = P; Y = 24, $24 + 3 = 27 \equiv 1$ = B. Với ROT13, "HELLO" thành "URYYB", và "URYYB" lại thành "HELLO".
</div>

## Một chữ cái thì an toàn, hai chữ thì không

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu không gian bản rõ chỉ gồm các xâu **một** chữ cái, mã dịch chuyển là không phân biệt được hoàn hảo: với mọi $m \in \mathbb{Z}_{26}$ và mọi $c \in \mathbb{Z}_{26}$, $\Pr[\mathsf{Enc}_k(m) = c] = 1/26$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cố định $m$ và $c$. Ta có $\mathsf{Enc}_k(m) = c$ khi và chỉ khi $k \equiv c - m \pmod{26}$: đúng một khoá. Vì $k$ đều trên 26 giá trị, xác suất bằng $1/26$, không phụ thuộc $m$. Vậy phân phối của bản mã như nhau với $m_0$ và $m_1$, mọi kẻ tấn công có $\Pr[b' = 1 \mid b = 0] = \Pr[b' = 1 \mid b = 1]$, tức lợi thế bằng 0.
</div>

Với hai chữ cái thì không còn đúng: theo Ví dụ 1 của Bài 00.04, kẻ tấn công chọn "AA" và "AB", nhìn xem hai chữ của bản mã có giống nhau không, và thắng với lợi thế 1. Lý do: **một** khoá được dùng cho **nhiều** chữ cái, nên hiệu giữa các chữ cái được giữ nguyên. Chương 02 sẽ cho thấy đây là quy luật chung: muốn bí mật hoàn hảo, khoá phải có ít nhất bằng ấy khả năng như bản rõ.

## Phá bằng vét cạn

Chỉ có 26 khoá. Kẻ tấn công chỉ có bản mã (COA, Bài 00.03) giải mã thử với cả 26 khoá và chọn kết quả "đọc được". Với bản mã dài, máy tính làm việc chọn này thay người bằng cách so tần suất chữ cái của từng bản giải mã thử với tần suất của tiếng Anh.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Thống kê khi bình phương).** Với văn bản $t$ dài $n$ chữ, gọi $O_i$ là số lần chữ thứ $i$ xuất hiện và $p_i$ là tần suất của chữ đó trong tiếng Anh. Đặt $E_i = n p_i$. Thống kê

$\chi^2(t) = \sum_{i=0}^{25} \dfrac{(O_i - E_i)^2}{E_i}$

nhỏ khi $t$ có phân phối chữ cái giống tiếng Anh và lớn khi không giống.
</div>

Thuật toán phá: tính $\chi^2(\mathsf{Dec}_k(c))$ cho $k = 0, \dots, 25$ và chọn $k$ cho giá trị nhỏ nhất.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Bản mã "KLMLUKAOLLHZADHSSVMAOLJHZASL" (28 chữ). Ba khoá có $\chi^2$ nhỏ nhất là $k = 7$ ($\chi^2 \approx 18{,}5$), $k = 18$ ($\approx 34{,}4$) và $k = 25$ ($\approx 96{,}8$). Giải mã với $k = 7$: "DEFENDTHEEASTWALLOFTHECASTLE", tức "defend the east wall of the castle".

Với văn bản dài hơn, khoảng cách giữa khoá đúng và các khoá còn lại rất lớn. Trên đoạn mẫu 1170 chữ của lab, mã hoá với $k = 11$: khoá đúng cho $\chi^2 \approx 59{,}7$, khoá đứng thứ hai cho $\approx 2868$.
</div>

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Vét cạn chỉ cần hai điều: không gian khoá nhỏ, và một cách tự động nhận ra bản rõ đúng. Ngôn ngữ tự nhiên có nhiều dư thừa nên điều thứ hai gần như luôn có. Bài 02.05 sẽ đo lượng dư thừa này.
</div>

## Mã hoá hai lần không giúp gì

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Mã hoá bằng mã dịch chuyển với khoá $k_1$ rồi với khoá $k_2$ cho đúng kết quả của mã dịch chuyển với khoá $k_1 + k_2 \bmod 26$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với mỗi chữ: $((m_i + k_1) + k_2) \bmod 26 = (m_i + (k_1 + k_2)) \bmod 26$.
</div>

Nói cách khác, các phép mã hoá của mã dịch chuyển lập thành một **nhóm** (nhóm cyclic $\mathbb{Z}_{26}$): hợp hai phép vẫn là một phép trong họ. Kẻ tấn công vẫn chỉ cần thử 26 khoá. Điều tương tự xảy ra với mã affine và mã thay thế. Ngược lại, DES không lập thành nhóm (Campbell và Wiener, 1992), nên 3DES thực sự tăng độ an toàn (Bài 05.03).

## Thực hành với lab

~~~python
from english import SAMPLE_TEXT, clean
from lab01_caesar_freq import shift_encrypt, break_shift

c = shift_encrypt(clean(SAMPLE_TEXT), 11)
k, scores = break_shift(c)
print(k)                       # 11
print(scores[:3])              # [(59.7..., 11), (2868.4..., 22), (3918.1..., 17)]
~~~

Mã nguồn đầy đủ: `labs/chapter01/lab01_caesar_freq.py`, kiểm thử trong `labs/chapter01/test_lab01.py`.

## Bài tập

**Bài tập 1.** Giải mã "WKLV LV QRW D GULOO" (mã Caesar).

<details>
<summary>Đáp án</summary>

Dịch lùi 3: "THIS IS NOT A DRILL".

</details>

**Bài tập 2.** Bản mã "YMJXJHWJYNXNSYMJGTC" được mã bằng mã dịch chuyển. Tìm khoá và bản rõ bằng cách đoán rằng chữ hay gặp nhất là E.

<details>
<summary>Đáp án</summary>

Chữ hay gặp nhất là J (4 lần). Nếu J = E thì $k = 9 - 4 = 5$. Bản rõ: "THESECRETISINTHEBOX".

</details>

**Bài tập 3.** Chứng minh rằng nếu kẻ tấn công biết **một** cặp (chữ rõ, chữ mã) thì tìm được khoá của mã dịch chuyển (KPA). Mã affine cần bao nhiêu cặp?

<details>
<summary>Đáp án</summary>

$k \equiv c - m \pmod{26}$. Mã affine có hai ẩn $a, b$ nên cần hai cặp (và hiệu hai chữ rõ phải khả nghịch modulo 26), như Ví dụ 2 của Bài 00.03.

</details>

**Bài tập 4.** Một người đề xuất: dùng mã dịch chuyển nhưng mỗi thông điệp chọn khoá mới, và thông điệp chỉ dài một chữ cái. Hệ này an toàn hoàn hảo không? Vì sao không dùng được trong thực tế?

<details>
<summary>Đáp án</summary>

An toàn hoàn hảo (Định lý 1). Nhưng mỗi chữ cái cần một khoá mới dài bằng chính nó: đó là one-time pad trên chữ cái, và hai bên phải chia sẻ trước một lượng khoá bằng toàn bộ văn bản sẽ gửi (Chương 02).

</details>

## Tóm tắt

- Mã dịch chuyển cộng một khoá $k \in \mathbb{Z}_{26}$ vào mọi chữ; Caesar ($k = 3$) và ROT13 là trường hợp riêng.
- Một chữ cái: an toàn hoàn hảo. Từ hai chữ trở lên: hiệu giữa các chữ bị lộ, lợi thế 1.
- 26 khoá cộng với thống kê $\chi^2$ cho phép máy phá tự động; mã hoá hai lần không giúp vì các phép mã lập thành nhóm.

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Mục 1.4.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, Mục 2.1.
- K. W. Campbell, M. J. Wiener. "DES is not a Group". CRYPTO 1992.

---
layout: post
title: "An toàn tính toán, tham số bảo mật và lợi thế không đáng kể"
chapter: '03'
order: 1
lang: vi
categories:
- chapter03
excerpt: "Từ bỏ bí mật hoàn hảo để đổi lấy khoá ngắn: kẻ tấn công bị giới hạn tài nguyên, lợi thế nhỏ đến mức bỏ qua được; cách phát biểu cụ thể (t, ε) và cách phát biểu tiệm cận với tham số bảo mật, thời gian đa thức và hàm không đáng kể."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích hai nới lỏng so với bí mật hoàn hảo: giới hạn tài nguyên và cho phép lợi thế nhỏ;
- phát biểu an toàn theo cách cụ thể $(t, \varepsilon)$ và theo cách tiệm cận;
- định nghĩa hàm không đáng kể và chứng minh các tính chất đóng của nó;
- ước lượng thời gian vét cạn khoá theo độ dài khoá.

</div>

## Hai nới lỏng

Chương 02 kết thúc ở một bức tường: bí mật hoàn hảo cần khoá dài bằng thông điệp (Bài 02.04). Mật mã hiện đại vượt qua bằng hai nới lỏng, cả hai đều đã xuất hiện trong ví dụ AES-128 của Bài 02.04:

1. **Kẻ tấn công bị giới hạn tài nguyên.** Không cần chống lại kẻ liệt kê $2^{128}$ khoá, chỉ cần chống lại kẻ có thời gian chạy "hợp lý".
2. **Cho phép thắng với xác suất rất nhỏ.** Kẻ đoán bừa khoá 128 bit trúng với xác suất $2^{-128}$; không hệ mã khoá ngắn nào loại được khả năng này, nên ta chấp nhận nó.

Cả hai nới lỏng là cần thiết. Nếu không giới hạn tài nguyên, Mệnh đề 1 của Bài 02.04 cho kẻ tấn công thắng lớn. Nếu đòi lợi thế đúng bằng 0, kẻ đoán khoá trong một bước (thời gian rất nhỏ) đã có lợi thế dương.

## Cách phát biểu cụ thể

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (An toàn $(t, \varepsilon)$).** Một hệ mã là $(t, \varepsilon)$-an toàn (đối với một trò chơi, chẳng hạn $\mathsf{PrivK}^{\mathsf{eav}}$) nếu mọi kẻ tấn công chạy trong thời gian không quá $t$ đều có lợi thế không quá $\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giả sử cách tấn công tốt nhất vào một hệ mã khoá $n$ bit là vét cạn. Kẻ tấn công thử $t$ khoá thắng với xác suất khoảng $t / 2^n$, nên hệ là $(t, t/2^n)$-an toàn. Với $n = 128$ và $t = 2^{60}$ phép thử: $\varepsilon \approx 2^{-68}$.
</div>

Thời gian vét cạn với một hệ thống thử $10^{18}$ khoá mỗi giây. Đây là con số rất lớn: để so sánh, toàn bộ mạng khai thác Bitcoin năm 2025 tính khoảng $10^{20}$ đến $10^{21}$ phép băm SHA-256 mỗi giây, nhờ phần cứng chuyên dụng cho đúng một phép tính.

| Độ dài khoá | Số khoá | Thời gian |
|---|---|---|
| 56 bit (DES) | $$7{,}2 \cdot 10^{16}$$ | 0,07 giây |
| 64 bit | $$1{,}8 \cdot 10^{19}$$ | 18 giây |
| 80 bit | $$1{,}2 \cdot 10^{24}$$ | khoảng 14 ngày |
| 128 bit | $$3{,}4 \cdot 10^{38}$$ | khoảng $$10^{13}$$ năm |
| 256 bit | $$1{,}2 \cdot 10^{77}$$ | khoảng $$3{,}7 \cdot 10^{51}$$ năm |

Tuổi vũ trụ khoảng $1{,}4 \cdot 10^{10}$ năm. Đây là lý do khoá 128 bit được coi là đủ cho mã đối xứng, với điều kiện không có tấn công nào tốt hơn vét cạn.

Cách phát biểu cụ thể dùng trong thực tế để chọn tham số. Nhược điểm: phụ thuộc vào mô hình máy tính và đơn vị thời gian, và khó phát biểu định lý chung.

## Cách phát biểu tiệm cận

Thay vì cố định một độ dài khoá, ta coi hệ mã là một họ có **tham số bảo mật** $n$ (thường là độ dài khoá). Người dùng chạy thuật toán trong thời gian đa thức theo $n$; kẻ tấn công cũng vậy; và lợi thế phải giảm nhanh hơn mọi nghịch đảo đa thức.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hàm không đáng kể).** Hàm $\varepsilon : \mathbb{N} \to \mathbb{R}_{\ge 0}$ là **không đáng kể** (negligible) nếu với mọi đa thức $p$, tồn tại $N$ sao cho $\varepsilon(n) < 1/p(n)$ với mọi $n > N$. Tương đương: với mọi hằng số $c > 0$, $\varepsilon(n) < n^{-c}$ khi $n$ đủ lớn.
</div>

Ví dụ: $2^{-n}$, $2^{-\sqrt{n}}$, $n^{-\log_2 n}$ là không đáng kể; $n^{-10}$ và $1/n$ thì không.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (An toàn tiệm cận).** Hệ mã an toàn nếu với mọi kẻ tấn công xác suất chạy trong thời gian đa thức (PPT) $\mathcal{A}$, tồn tại hàm không đáng kể $\mathsf{negl}$ sao cho lợi thế của $\mathcal{A}$ ở tham số $n$ không vượt $\mathsf{negl}(n)$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Tính đóng).** Nếu $\varepsilon_1, \varepsilon_2$ không đáng kể và $p$ là đa thức thì:

1. $\varepsilon_1 + \varepsilon_2$ không đáng kể;
2. $p \cdot \varepsilon_1$ không đáng kể.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** (1) Cho hằng số $c$. Khi $n$ đủ lớn, $\varepsilon_1(n) < n^{-(c+1)}$ và $\varepsilon_2(n) < n^{-(c+1)}$, nên tổng nhỏ hơn $2n^{-(c+1)} \le n^{-c}$ khi $n \ge 2$.

(2) Giả sử $p(n) \le n^d$ khi $n$ đủ lớn. Cho $c$, lấy $n$ đủ lớn để $\varepsilon_1(n) < n^{-(c+d)}$; khi đó $p(n)\varepsilon_1(n) < n^{-c}$.
</div>

Ý nghĩa của (2): một kẻ tấn công lặp lại một thí nghiệm có xác suất thắng không đáng kể một số đa thức lần vẫn chỉ thắng với xác suất không đáng kể. Đó là lý do định nghĩa tiệm cận "ổn định": ghép nối các thành phần an toàn theo cách đa thức cho ra hệ an toàn.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (tiệm cận có thể đánh lừa).** $n^{-10}$ không đáng kể theo định nghĩa? Không: lấy $c = 11$ thì $n^{-10} > n^{-11}$ với mọi $n > 1$. Còn $2^{-n}$ thì không đáng kể. Tuy vậy, với $n < 59$ ta có $2^{-n} > n^{-10}$: chẳng hạn $n = 32$ cho $2^{-32} \approx 2{,}3 \cdot 10^{-10}$ nhưng $32^{-10} \approx 8{,}9 \cdot 10^{-16}$. Phát biểu tiệm cận chỉ nói về $n$ đủ lớn; khi chọn tham số thực tế, phải quay lại các con số cụ thể.
</div>

## Vì sao chọn "thời gian đa thức"?

- Thuật toán của người dùng hợp lệ (sinh khoá, mã hoá, giải mã) chạy trong thời gian đa thức; kẻ tấn công không nên bị giới hạn chặt hơn người dùng.
- Lớp đa thức đóng với phép hợp: kẻ tấn công gọi một thủ tục đa thức một số đa thức lần vẫn là đa thức. Điều này làm cho chứng minh bằng rút gọn (Bài 03.04) hoạt động.
- Tăng $n$ làm công việc của người dùng tăng theo đa thức, nhưng công việc của kẻ tấn công (vét cạn) tăng theo hàm mũ. Ví dụ: khoá dài gấp đôi làm mã hoá chậm hơn vài lần, còn vét cạn chậm hơn $2^n$ lần.

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** An toàn tính toán không chứng minh được vô điều kiện với kiến thức hiện nay: nếu chứng minh được một PRG an toàn tồn tại thì cũng chứng minh được $\mathrm{P} \ne \mathrm{NP}$. Vì vậy mật mã hiện đại chứng minh các mệnh đề có điều kiện: "nếu bài toán X khó thì hệ Y an toàn". Bài 03.04 trình bày kỹ thuật chứng minh đó.
</div>

## Bài tập

**Bài tập 1.** Xác định hàm nào không đáng kể: $\varepsilon_1(n) = 2^{-n/100}$, $\varepsilon_2(n) = n^{-100}$, $\varepsilon_3(n) = 2^{-\log_2^2 n}$, $\varepsilon_4(n) = 1/\log_2 n$.

<details>
<summary>Đáp án</summary>

$\varepsilon_1$: có (mũ âm theo $n$). $\varepsilon_2$: không (là nghịch đảo đa thức). $\varepsilon_3 = n^{-\log_2 n}$: có, vì $\log_2 n$ vượt mọi hằng số $c$. $\varepsilon_4$: không, giảm chậm hơn cả $1/n$.

</details>

**Bài tập 2.** Một hệ mã có $\varepsilon$-an toàn với $\varepsilon = 2^{-40}$ cho mỗi phiên. Nếu có $2^{30}$ phiên độc lập, xác suất kẻ tấn công thắng ít nhất một phiên không vượt quá bao nhiêu? Con số này có chấp nhận được không?

<details>
<summary>Đáp án</summary>

Theo bất đẳng thức hợp, không quá $2^{30} \cdot 2^{-40} = 2^{-10} \approx 0{,}001$. Một phần nghìn là quá cao cho hệ thống lớn; vì vậy mục tiêu thực tế thường là $\varepsilon$ cỡ $2^{-64}$ hoặc nhỏ hơn cho mỗi phiên.

</details>

**Bài tập 3.** Với hệ thống thử $10^{18}$ khoá mỗi giây, cần khoá ít nhất bao nhiêu bit để vét cạn mất hơn 100 năm?

<details>
<summary>Đáp án</summary>

100 năm $\approx 3{,}16 \cdot 10^9$ giây, tức $3{,}16 \cdot 10^{27}$ khoá $\approx 2^{91{,}4}$. Cần ít nhất 92 bit; trong thực tế chọn 128 bit để có dư địa lớn.

</details>

**Bài tập 4.** Chứng minh: nếu $\varepsilon$ không đáng kể thì $\sqrt{\varepsilon}$ cũng không đáng kể.

<details>
<summary>Đáp án</summary>

Cho $c$. Với $n$ đủ lớn, $\varepsilon(n) < n^{-2c}$, nên $\sqrt{\varepsilon(n)} < n^{-c}$.

</details>

## Tóm tắt

- An toàn tính toán: kẻ tấn công giới hạn tài nguyên, lợi thế nhỏ đến mức bỏ qua được.
- Cụ thể: $(t, \varepsilon)$-an toàn. Tiệm cận: mọi kẻ tấn công PPT có lợi thế không đáng kể theo tham số bảo mật $n$.
- Hàm không đáng kể đóng với phép cộng và nhân với đa thức.
- Khoá 128 bit chống vét cạn hàng nghìn tỷ năm; an toàn thật sự còn phụ thuộc vào việc không có tấn công tốt hơn vét cạn.

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chương 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản trực tuyến, chương 2 và 3.
- O. Goldreich. *Foundations of Cryptography, Volume 1: Basic Tools*, Cambridge University Press, 2001.
- NIST SP 800-57 Part 1 Rev. 5. *Recommendation for Key Management*, 2020.

---
layout: post
title: "Mã thay thế đơn bảng và phân tích tần suất"
chapter: '01'
order: 2
lang: vi
categories:
- chapter01
excerpt: "Mã thay thế có 26! khoá nhưng giữ nguyên tần suất chữ cái; phân tích tần suất tìm được các chữ hay gặp, và leo đồi với thống kê cặp chữ khôi phục gần hết bản rõ."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa mã thay thế đơn bảng và tính kích thước không gian khoá;
- chứng minh mã thay thế giữ nguyên biểu đồ tần suất (chỉ đổi nhãn các cột);
- dùng tần suất chữ cái, cặp chữ và từ thường gặp để phá mã bằng tay;
- mô tả thuật toán leo đồi phá mã tự động và giải thích các chữ cái còn sai;
- giải thích vì sao mã đồng âm (homophonic) làm phẳng tần suất chữ đơn nhưng vẫn để lộ cấu trúc.

</div>

## Bài toán mở đầu

Để thoát khỏi không gian khoá vỏn vẹn 26 phần tử của mã dịch chuyển, ý tưởng tự nhiên là cho phép thay mỗi chữ cái bằng một hoán vị tuỳ ý của 26 chữ cái: số khoá vọt lên $26! \approx 4 \times 10^{26} \approx 2^{88{,}4}$, vượt xa khả năng vét cạn bằng tay hay máy cổ điển. Thế nhưng mã thay thế đơn bảng lại bị phá dễ dàng chỉ bằng một cây bút chì.

**Câu hỏi:** Vì sao một hệ mã có tới $26!$ khoá vẫn sụp đổ trước phân tích tần suất, và làm thế nào tự động hoá việc phá mã bằng thuật toán leo đồi với thống kê cặp chữ (bigram)?

## Trực giác và Khám phá

Phép thay thế đơn bảng chỉ đổi *nhãn* của từng chữ cái chứ không hề thay đổi *phân phối thống kê* của ngôn ngữ: chữ `E` vẫn là chữ xuất hiện nhiều nhất, cặp `TH` vẫn là cặp phổ biến nhất. Khi kẻ thám mã dùng điểm log-xác suất cặp chữ để đánh giá bản giải mã ứng viên, bài toán phá mã biến thành bài toán tối ưu hoá cục bộ trên tập hoán vị.

### Điểm yếu: tần suất được giữ nguyên

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Gọi $O_x(t)$ là số lần chữ $x$ xuất hiện trong văn bản $t$. Với mọi khoá $\pi$ và mọi chữ $x$: $O_{\pi(x)}(\mathsf{Enc}_\pi(m)) = O_x(m)$. Tương tự, số lần cặp chữ $xy$ xuất hiện trong $m$ bằng số lần cặp $\pi(x)\pi(y)$ xuất hiện trong bản mã.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vị trí $i$ của bản mã là $\pi(x)$ khi và chỉ khi vị trí $i$ của bản rõ là $x$, vì $\pi$ là song ánh. Đếm hai vế theo $i$ được đẳng thức thứ nhất. Áp dụng cho hai vị trí liên tiếp được đẳng thức thứ hai.
</div>

Nói cách khác, biểu đồ tần suất của bản mã chính là biểu đồ của bản rõ, chỉ bị đổi nhãn các cột. Trong tiếng Anh, E chiếm khoảng 12,7%, T khoảng 9,1%, A khoảng 8,2%, O khoảng 7,5%, trong khi J, Q, X, Z đều dưới 0,2%.

<div class="textbook-statement" markdown="1">
**Quy tắc chung.** Mọi hệ mã luôn biến một chữ rõ cố định thành cùng một chữ mã (với cùng khoá) đều để lộ tần suất của bản rõ, bất kể không gian khoá lớn đến đâu.
</div>

## Định nghĩa và Kết quả chính

### Mã thay thế đơn bảng

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mã thay thế đơn bảng).** Khoá là một hoán vị $\pi$ của bảng chữ cái $\{A, \dots, Z\}$, chọn đều trong $26!$ hoán vị. Mã hoá thay mỗi chữ $m_i$ bằng $\pi(m_i)$; giải mã thay mỗi chữ $c_i$ bằng $\pi^{-1}(c_i)$.
</div>

Mã dịch chuyển ($\pi(x) = x + k$) và mã affine ($\pi(x) = ax + b$) là các trường hợp riêng. Số khoá là

$$
26! = 403\,291\,461\,126\,605\,635\,584\,000\,000 \approx 4{,}03 \cdot 10^{26} \approx 2^{88{,}4},
$$

quá lớn để vét cạn ngay cả với máy tính ngày nay (so với bảng ở Bài 00.02). Thế nhưng đây là ví dụ kinh điển cho thấy không gian khoá lớn là chưa đủ.

### Mã đồng âm và giới hạn của nó

Một cách chống phân tích tần suất là **mã đồng âm**: mỗi chữ rõ có nhiều ký hiệu mã, số ký hiệu tỷ lệ với tần suất (E có khoảng 12 ký hiệu, Z có 1), và khi mã hoá chọn ngẫu nhiên một ký hiệu. Khi đó các ký hiệu mã có tần suất gần bằng nhau. Nhưng cấu trúc cặp chữ vẫn còn: ký hiệu của Q hầu như luôn đứng trước một ký hiệu của U, và các ký hiệu của E có cùng "hàng xóm". Mã Zodiac Z340, một mã đồng âm có biến đổi thêm, được giải năm 2020 bằng chính các kỹ thuật thống kê này kết hợp với tìm kiếm trên máy tính.

## Ví dụ minh hoạ và Tính toán

### Phá bằng tay

Quy trình truyền thống, áp dụng cho một bản mã tiếng Anh dài vài trăm chữ:

1. Đếm tần suất chữ đơn. Chữ hay gặp nhất gần như chắc chắn là E, chữ thứ hai thường là T.
2. Tìm các cặp chữ và bộ ba hay gặp: TH, HE, IN, ER, AN; THE, AND, ING. Bộ ba hay gặp nhất bắt đầu bằng chữ đã đoán là T thường là THE, cho ta H.
3. Tìm cặp chữ lặp (SS, EE, TT, LL) và từ ngắn nếu còn dấu cách.
4. Điền dần các chữ đã biết vào bản mã; các từ dở dang gợi ý chữ còn thiếu.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lab).** Đoạn mẫu 1170 chữ trong `labs/chapter01/english.py` được mã bằng một hoán vị ngẫu nhiên. Sáu chữ mã hay gặp nhất là W (182 lần), O (132), U (93), X (87), H (79), Z (79). Trong bản rõ, sáu chữ hay gặp nhất là E (182), T (132), S (93), A (87), O (79), H (79). Ghép theo thứ tự tần suất thì W = E và O = T đúng ngay; các chữ ở giữa bảng có tần suất gần nhau nên dễ ghép nhầm (ở đoạn này S đứng thứ ba, trong khi bảng tiếng Anh xếp S thứ tám).

Chỉ ghép theo xếp hạng tần suất, bản giải mã đúng **28%** số chữ cái: "TNEATFLGIWAEUSETYSRT...". Thế là chưa đủ để đọc, nhưng đủ làm điểm xuất phát.
</div>

### Phá tự động: leo đồi với thống kê cặp chữ

Máy tính có thể làm bước 2–4 bằng cách tối ưu một hàm điểm đo mức "giống tiếng Anh".

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Điểm cặp chữ).** Từ một văn bản tiếng Anh huấn luyện, ước lượng $P(y \mid x)$, xác suất chữ $y$ đứng ngay sau chữ $x$ (cộng thêm 1 vào mọi số đếm để không có xác suất 0). Điểm của một bản giải mã thử $t = t_1 \dots t_n$ là

$S(t) = \sum_{i=1}^{n-1} \log P(t_{i+1} \mid t_i).$
</div>

Thuật toán leo đồi: bắt đầu từ khoá theo xếp hạng tần suất; lặp lại nhiều lần: đổi chỗ hai chữ trong khoá, nếu điểm tăng thì giữ, nếu không thì đổi lại. Thuật toán có thể kẹt ở cực đại địa phương, nên ta khởi động lại vài lần từ các khoá xáo nhẹ và giữ kết quả tốt nhất.

Một mẹo để chạy nhanh: theo Mệnh đề 1, chỉ cần đếm một lần số lần xuất hiện của mỗi cặp chữ **mã** $(a, b)$, rồi điểm của khoá $\pi$ là $\sum_{a,b} N_{ab} \log P(\pi^{-1}(b) \mid \pi^{-1}(a))$, tức 676 số hạng thay vì giải mã lại cả văn bản.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab, tiếp).** Văn bản huấn luyện là một đoạn khác (về thời tiết, khoảng 1100 chữ). Sau leo đồi, bản giải mã đúng **99%** số chữ: "THESTUDYOFSECRETWRITINGISVERYOLDSOLDIERSMERCHANTS...". Các chữ còn sai là J, K, X: trong bản rõ chúng chỉ xuất hiện 2, 7 và 5 lần, nên đổi chỗ chúng hầu như không làm đổi điểm. Người đọc sửa nốt trong vài giây.
</div>

~~~python
import random
from english import SAMPLE_TEXT, clean
from lab01_caesar_freq import (random_key, subst_encrypt, subst_decrypt,
                               frequency_guess, hill_climb, accuracy)

plain = clean(SAMPLE_TEXT)
rng = random.Random(1)
key = random_key(rng)
c = subst_encrypt(plain, key)
g = frequency_guess(c)
print(accuracy(subst_decrypt(c, g), plain))    # 0.28
k = hill_climb(c, g, rng)
print(accuracy(subst_decrypt(c, k), plain))    # 0.99
~~~

## Ứng dụng

Bài học từ mã thay thế đơn bảng là nền móng của tiêu chuẩn **nhiễu loạn (confusion)** do Shannon đề xuất: phép thay thế cục bộ (S-box trong AES) phải đi kèm phép khuếch tán (diffusion) giữa nhiều byte và thay đổi theo từng vị trí/vòng để triệt tiêu hoàn toàn dấu vết tần suất. Trong khoa học dữ liệu và NLP, kỹ thuật tối ưu hoá hoán vị bằng bigram/trigram cũng chính là tiền thân của các mô hình ngôn ngữ Markov.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính gần đúng $\log_2(26!)$ theo công thức Stirling $\ln(n!) \approx n\ln n - n$ và so sánh với kích thước không gian khoá của DES ($2^{56}$).

<details markdown="1">
<summary>Đáp án</summary>

$\ln(26!) \approx 26 \ln 26 - 26 \approx 26(3{,}258) - 26 \approx 58{,}7$, suy ra $\log_2(26!) \approx 58{,}7 / \ln 2 \approx 84{,}7$ (giá trị chính xác là $88{,}38$ bit), lớn hơn không gian khoá 56 bit của DES hàng tỷ lần nhưng vẫn dễ phá vì cấu trúc thống kê.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao phân tích tần suất chữ cái đơn lẻ đôi khi chưa đủ để xác định chính xác toàn bộ bảng hoán vị trên một bản mã ngắn (khoảng 60 chữ cái), và thông tin nào giúp thu hẹp nhanh nhất?

<details markdown="1">
<summary>Đáp án</summary>

Trên đoạn văn ngắn, tần suất thực nghiệm dao động mạnh so với tần suất chuẩn của tiếng Anh (các chữ có tần suất gần nhau như `T, A, O, I, N, S` dễ hoán vị lẫn nhau). Dùng thêm thống kê cặp chữ (`TH`, `HE`, `IN`), bộ ba (`THE`), chữ lặp đôi (`LL`, `EE`, `SS`) và từ một chữ cái (`A`, `I`) giúp khoá chặt hoán vị nhanh hơn nhiều.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong thuật toán leo đồi (hill climbing) phá mã thay thế, tại sao ta tối đa hoá tổng $\sum_i \log P(m_{i+1} \mid m_i)$ thay vì tích $\prod_i P(m_{i+1} \mid m_i)$, và vì sao cần khởi động lại ngẫu nhiên (random restarts)?

<details markdown="1">
<summary>Đáp án</summary>

Lấy logarit biến tích các xác suất rất nhỏ (dễ tràn số dấu phẩy động về $0$) thành tổng ổn định về mặt số học. Vì leo đồi chỉ chấp nhận bước hoán đổi cải thiện điểm, nó dễ mắc kẹt ở cực đại địa phương (hoán vị gần đúng); khởi động lại ngẫu nhiên nhiều lần (hoặc dùng simulated annealing) giúp tìm được cực đại toàn cục.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Mã đồng âm (homophonic substitution) gán nhiều ký hiệu bản mã cho các chữ cái hay gặp (như `E` có 12 ký hiệu, `Z` có 1 ký hiệu) để làm phẳng tần suất đơn chữ. Hệ mã này vẫn còn điểm yếu thống kê nào?

<details markdown="1">
<summary>Đáp án</summary>

Dù tần suất *ký hiệu đơn* đã phẳng, mối tương quan giữa các ký hiệu kề nhau (cặp chữ/bigram, vị trí đầu–cuối từ) vẫn tồn tại: ví dụ bất kỳ ký hiệu nào đại diện cho `Q` gần như luôn kéo theo ký hiệu đại diện cho `U`. Phân tích cặp chữ và mô hình Markov ẩn (HMM) vẫn phá được mã đồng âm khi bản mã đủ dài.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vụ phá mã **Zodiac 340** (được giải mã thành công năm 2020 sau 51 năm) — một biến thể kết hợp mã đồng âm với hoán vị đường chéo — và nêu cách nhóm nghiên cứu dùng phần mềm tối ưu hoá thống kê n-gram để tìm lời giải.

**Luyện tập thêm.**

**Bài tập 1.** Mã thay thế có bao nhiêu khoá mà không chữ nào được giữ nguyên ($\pi(x) \ne x$ với mọi $x$)? Tính tỷ lệ so với $26!$.

<details markdown="1">
<summary>Đáp án</summary>

Đó là số hoán vị không điểm bất động $D_{26} = 26! \sum_{j=0}^{26} (-1)^j / j!$, xấp xỉ $26!/e$. Tỷ lệ khoảng $1/e \approx 0{,}368$.

</details>

**Bài tập 2.** Giải mã bằng tay (mã thay thế, có giữ dấu cách): "ZIT JXOEA WKGVF YGB PXDHL GSTK ZIT CQMN RGU". Gợi ý: từ ba chữ lặp lại hai lần.

<details markdown="1">
<summary>Đáp án</summary>

"ZIT" xuất hiện hai lần, đoán là THE: Z = T, I = H, T = E. Câu là "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG" (câu chứa đủ 26 chữ cái, nên tần suất không giúp nhiều; phải dựa vào cấu trúc từ).

</details>

**Bài tập 3.** Chứng minh rằng hợp của hai mã thay thế là một mã thay thế. Mã hoá hai lần có làm khó kẻ tấn công hơn không?

<details markdown="1">
<summary>Đáp án</summary>

Hợp hai hoán vị $\pi_2 \circ \pi_1$ là một hoán vị. Không: kẻ tấn công phá trực tiếp hoán vị hợp bằng phân tích tần suất, như với một lần mã.

</details>

**Bài tập 4 (lab).** Chạy `hill_climb` trên 200, 100 và 50 chữ đầu của đoạn mẫu thay vì cả đoạn. Tỷ lệ chữ đúng thay đổi thế nào? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Trong một thử nghiệm với 5 khoá ngẫu nhiên: 200 chữ vẫn cho khoảng 93% chữ đúng; 100 chữ chỉ còn từ 3% đến 45%; với khoảng 50 chữ thì gần như không đọc được. Với ít chữ, số đếm cặp chữ nhỏ và nhiễu, nhiều khoá sai có điểm bằng hoặc cao hơn khoá đúng. Bài 02.05 (khoảng duy nhất) cho biết cần khoảng bao nhiêu chữ để bản rõ đúng là duy nhất; con số đó (vài chục chữ) là giới hạn lý thuyết, còn một thuật toán cụ thể như leo đồi cần nhiều hơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mã thay thế có $26! \approx 2^{88}$ khoá nhưng giữ nguyên tần suất chữ đơn và cặp chữ.
- Xếp hạng tần suất cho điểm xuất phát; leo đồi với điểm cặp chữ khôi phục gần hết bản rõ; các chữ hiếm có thể còn sai.
- Mã đồng âm làm phẳng tần suất chữ đơn nhưng không xoá được cấu trúc cặp chữ.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Mục 1.2.
- R. Lewand. *Cryptological Mathematics*, MAA, 2000 (bảng tần suất chữ cái tiếng Anh).
- T. Jakobsen. "A Fast Method for Cryptanalysis of Substitution Ciphers". *Cryptologia* 19(3), 1995.
- D. Oranchak, S. Blankenship, J. Van Eycke. Lời giải mã Zodiac Z340, công bố tháng 12 năm 2020.

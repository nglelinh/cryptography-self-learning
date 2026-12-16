---
layout: post
title: "Vigenère, chỉ số trùng hợp và phương pháp Kasiski"
chapter: '01'
order: 3
lang: vi
categories:
- chapter01
excerpt: "Mã Vigenère dùng một từ khoá để dịch mỗi chữ một khác; Kasiski và chỉ số trùng hợp tìm ra độ dài khoá, sau đó mỗi cột chỉ còn là một mã dịch chuyển."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mã hoá và giải mã bằng mã Vigenère;
- định nghĩa chỉ số trùng hợp (IC), tính giá trị kỳ vọng của nó cho tiếng Anh và cho văn bản ngẫu nhiên;
- dùng phương pháp Kasiski và IC để tìm độ dài khoá;
- khôi phục từng chữ của khoá bằng thống kê khi bình phương trên từng cột;
- giải thích vì sao khoá lặp lại là điểm yếu, và điều gì xảy ra khi khoá dài bằng bản rõ.

</div>

## Bài toán mở đầu

Trong hơn ba thế kỷ, mã Vigenère được mệnh danh là *le chiffre indéchiffrable* (mật mã không thể phá) vì cùng một chữ cái bản rõ (như `E`) có thể biến thành nhiều chữ cái bản mã khác nhau tuỳ vị trí, làm phẳng hoàn toàn biểu đồ tần suất toàn cục. Thế nhưng một lỗ hổng ẩn trong tính tuần hoàn của khoá lại cho phép tách bài toán phá mã thành hai bước đơn giản.

**Câu hỏi:** Làm thế nào phát hiện đúng độ dài khoá $L$ của mã Vigenère bằng phép thử Kasiski và Chỉ số trùng khớp (Index of Coincidence), rồi khôi phục từng chữ cái của khoá một cách độc lập?

## Trực giác và Khám phá

Khoá độ dài $L$ lặp lại tuần hoàn có nghĩa là các vị trí cách nhau đúng bội số của $L$ đều dùng *cùng một mã dịch chuyển*. Chỉ số trùng khớp (IC) đo xác suất chọn ngẫu nhiên hai chữ cái giống nhau trong chuỗi: tiếng Anh (hay bất kỳ mã dịch chuyển nào của nó) có $\mathrm{IC} \approx 0{,}065$, còn chuỗi ngẫu nhiên đều chỉ có $\mathrm{IC} \approx 1/26 \approx 0{,}0385$. Khi chia bản mã thành $L$ cột đúng độ dài khoá, IC trung bình của các cột vọt lên ngưỡng $0{,}065$.

## Định nghĩa và Kết quả chính

### Mã Vigenère

Mã thay thế đơn bảng thua vì một chữ rõ luôn thành cùng một chữ mã. Mã **đa bảng** đổi phép thay thế theo vị trí. Mã Vigenère là dạng đơn giản nhất: dùng một từ khoá để chọn phép dịch cho từng vị trí.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mã Vigenère).** Khoá là một xâu $k = k_0 k_1 \dots k_{L-1}$ gồm $L$ chữ cái ($L$ gọi là độ dài khoá hay chu kỳ). Với bản rõ $m_0 m_1 \dots$ (đánh số từ 0):

$c_i = (m_i + k_{i \bmod L}) \bmod 26, \qquad m_i = (c_i - k_{i \bmod L}) \bmod 26.$

Với $L = 1$ ta có lại mã dịch chuyển.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Bản rõ "ATTACKATDAWN", khoá "LEMON":

| Bản rõ | A | T | T | A | C | K | A | T | D | A | W | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Khoá | L | E | M | O | N | L | E | M | O | N | L | E |
| Bản mã | L | X | F | O | P | V | E | F | R | N | H | R |

Chẳng hạn T + E: $19 + 4 = 23$ = X; T + M: $19 + 12 = 31 \equiv 5$ = F. Chú ý hai chữ T liên tiếp cho X và F, còn hai chữ A ở vị trí 0 và 3 cho L và O: tần suất chữ đơn đã bị trộn.
</div>

Không gian khoá với độ dài $L$ có $26^L$ phần tử; với $L = 10$ đã khoảng $1{,}4 \cdot 10^{14}$. Trong ba thế kỷ, Vigenère được coi là "không thể phá". Điểm yếu nằm ở chỗ khoá **lặp lại**: nếu biết $L$, các chữ ở vị trí $i, i + L, i + 2L, \dots$ đều được dịch cùng một lượng $k_{i \bmod L}$, nên mỗi cột là một mã dịch chuyển (Bài 01.01).

### Bước 1: tìm độ dài khoá

#### Phương pháp Kasiski

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Kasiski, 1863).** Nếu cùng một đoạn bản rõ xuất hiện ở hai vị trí $i$ và $j$ với $j - i$ chia hết cho $L$, thì hai đoạn bản mã tương ứng giống hệt nhau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với mọi $t$, $k_{(i+t) \bmod L} = k_{(j+t) \bmod L}$ vì $j - i \equiv 0 \pmod L$; cùng chữ rõ cộng cùng chữ khoá cho cùng chữ mã.
</div>

Trong văn bản tiếng Anh dài, các từ như THE, AND, ING lặp lại nhiều lần, và khoảng một phần $L$ số lần lặp rơi vào vị trí cách nhau bội của $L$. Vì vậy: tìm các đoạn 3 chữ lặp lại trong bản mã, đo khoảng cách giữa chúng, và độ dài khoá thường là ước chung của phần lớn các khoảng cách. Một số lần lặp là ngẫu nhiên, nên ta đếm xem mỗi $L$ chia hết bao nhiêu khoảng cách thay vì lấy ước chung lớn nhất của tất cả.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab).** Đoạn mẫu 1170 chữ, khoá "LEMON". Bộ ba "ELQ" (chính là THE cộng với LEM) xuất hiện ở các vị trí 0, 195, 320, 605, 800, 1080, 1100. Các khoảng cách 195, 125, 285, 195, 280, 20 đều chia hết cho 5. Tính trên mọi bộ ba lặp: $L = 5$ chia hết 208 khoảng cách, $L = 2$ chia hết 97, $L = 10$ chia hết 87. Độ dài khoá rất có thể là 5.
</div>

Với khoá "CRYPTO" ($L = 6$), đếm như trên cho $L = 3$ đứng đầu (191), sát sau là $L = 2$ (190) và $L = 6$ (185): các ước của độ dài khoá cũng chia hết mọi khoảng cách đúng. Phương pháp tiếp theo phân biệt được các trường hợp này.

#### Chỉ số trùng hợp

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chỉ số trùng hợp, Friedman 1920).** Với văn bản $t$ dài $n$ chữ, gọi $f_x$ là số lần chữ $x$ xuất hiện. Chỉ số trùng hợp là xác suất hai vị trí khác nhau chọn ngẫu nhiên có cùng chữ cái:

$\mathrm{IC}(t) = \dfrac{\sum_{x} f_x (f_x - 1)}{n (n - 1)}.$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu các chữ cái của văn bản là độc lập, cùng phân phối với xác suất $p_x$ cho chữ $x$, thì kỳ vọng của IC là $\kappa = \sum_x p_x^2$. Với tiếng Anh, $\kappa_{\mathrm{en}} \approx 0{,}0655$; với chữ cái đều, $\kappa_{\mathrm{r}} = 1/26 \approx 0{,}0385$. Phép thay thế bất kỳ (chẳng hạn một phép dịch) không làm đổi IC.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\mathrm{IC}(t)$ là tỷ lệ các cặp vị trí $(u, v)$, $u \ne v$, có $t_u = t_v$. Với mỗi cặp cố định, $\Pr[t_u = t_v] = \sum_x \Pr[t_u = x]\Pr[t_v = x] = \sum_x p_x^2$ do độc lập. Lấy trung bình trên mọi cặp (tuyến tính của kỳ vọng) được $\mathbb{E}[\mathrm{IC}] = \sum_x p_x^2$. Thay số tần suất tiếng Anh được $0{,}0655$; với $p_x = 1/26$ được $26 \cdot (1/26)^2 = 1/26$. Một phép thay thế chỉ đổi tên các chữ, nên bộ số $\{f_x\}$ và do đó IC không đổi.
</div>

Hệ quả để tìm $L$: chia bản mã thành $L'$ cột (cột $j$ gồm các chữ ở vị trí $j, j + L', \dots$) và tính IC trung bình của các cột. Nếu $L'$ là bội của độ dài khoá thật, mỗi cột là một mã dịch chuyển của tiếng Anh, IC gần $0{,}0655$. Nếu không, mỗi cột là hỗn hợp của nhiều phép dịch, IC gần $0{,}0385$ hơn.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (lab, tiếp).** IC của bản rõ là $0{,}0733$, của bản mã Vigenère là $0{,}0446$. IC trung bình các cột:

| $$L'$$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| IC | 0,0446 | 0,0447 | 0,0447 | 0,0450 | **0,0736** | 0,0444 | 0,0453 | 0,0442 | 0,0454 | **0,0741** |

Giá trị nhảy vọt ở $L' = 5$ và $L' = 10$; độ dài nhỏ nhất là $L = 5$.
</div>

Friedman cũng cho một ước lượng trực tiếp từ IC của cả bản mã: $L \approx (\kappa_{\mathrm{en}} - \kappa_{\mathrm{r}}) / (\mathrm{IC} - \kappa_{\mathrm{r}})$. Ở đây $(0{,}0655 - 0{,}0385)/(0{,}0446 - 0{,}0385) \approx 4{,}4$, gần với 5. Ước lượng này thô, chỉ dùng để biết nên thử $L$ ở khoảng nào.

## Ví dụ minh hoạ và Tính toán

### Bước 2: tìm từng chữ của khoá

Khi đã biết $L$, cột $j$ là văn bản tiếng Anh bị dịch đi $k_j$. Dùng đúng thuật toán của Bài 01.01: thử 26 phép dịch, chọn phép cho $\chi^2$ nhỏ nhất.

<div class="textbook-example" markdown="1">
**Ví dụ 4 (lab, tiếp).** Mỗi cột có 234 chữ. Phép dịch tốt nhất và tốt nhì của từng cột:

| Cột | Tốt nhất | $$\chi^2$$ | Tốt nhì | $$\chi^2$$ |
|---|---|---|---|---|
| 0 | L | 28,5 | W | 642,7 |
| 1 | E | 41,4 | P | 680,9 |
| 2 | M | 23,6 | X | 640,0 |
| 3 | O | 38,1 | B | 613,9 |
| 4 | N | 39,1 | Y | 622,4 |

Khoá là "LEMON", và giải mã cho lại đúng bản rõ.
</div>

~~~python
from english import SAMPLE_TEXT, clean
from lab01_vigenere_kasiski import (vigenere_encrypt, kasiski_candidates,
                                    guess_key_length, recover_key, vigenere_decrypt)

p = clean(SAMPLE_TEXT)
c = vigenere_encrypt(p, "LEMON")
print(kasiski_candidates(c)[:3])       # [(208, 5), (97, 2), (87, 10)]
L = guess_key_length(c)                # 5
k = recover_key(c, L)                  # 'LEMON'
assert vigenere_decrypt(c, k) == p
~~~

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Vigenère thua vì khoá ngắn được dùng lại theo chu kỳ: mỗi cột chỉ là một mã dịch chuyển. Nếu khoá ngẫu nhiên, dài bằng bản rõ và không bao giờ dùng lại, ta có one-time pad trên chữ cái, và cả Kasiski lẫn IC đều vô dụng (Chương 02).
</div>

## Ứng dụng

Kỹ thuật tìm chu kỳ bằng **tự tương quan** (autocorrelation / Friedman IC) vượt xa mã cổ điển: nó là công cụ chuẩn trong phân tích tín hiệu, phát hiện khoá lặp lại trong các cài đặt mã dòng lỗi (repeating-key XOR ở CTF và mã độc), và đánh giá tính ngẫu nhiên sơ bộ của chuỗi đầu ra từ bộ sinh giả ngẫu nhiên.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Mã hoá thông điệp `ATTACKATDAWN` bằng mã Vigenère với khoá `KEY` ($K=10, E=4, Y=24$).

<details markdown="1">
<summary>Đáp án</summary>

Lặp khoá `KEYKEYKEYKEY`: `A+K=K`, `T+E=X`, `T+Y=R`, `A+K=K`, `C+E=G`, `K+Y=I`, `A+K=K`, `T+E=X`, `D+Y=B`, `A+K=K`, `W+E=A`, `N+Y=L`. Bản mã là `KXRKGIKXBKAL`.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong một bản mã Vigenère, cụm 3 chữ cái `VXY` xuất hiện ở các vị trí bắt đầu $12$, $48$ và $84$. Theo phép thử Kasiski, những giá trị nào là ứng viên hàng đầu cho độ dài khoá $L$?

<details markdown="1">
<summary>Đáp án</summary>

Khoảng cách giữa các lần xuất hiện là $48 - 12 = 36$ và $84 - 48 = 36$, có $\gcd(36, 36) = 36$. Các ước lớn hơn $1$ của $36$ là $2, 3, 4, 6, 9, 12, 18, 36$ — đây là tập ứng viên độ dài khoá cần kiểm tra bằng IC.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng với một chuỗi $N$ ký tự trên bảng chữ cái 26 chữ có tần suất $f_0, \dots, f_{25}$ ($\sum f_i = N$), phép dịch chuyển $x \mapsto (x + k) \bmod 26$ giữ nguyên tuyệt đối giá trị Chỉ số trùng khớp $\mathrm{IC} = \frac{\sum_{i=0}^{25} f_i(f_i - 1)}{N(N - 1)}$.

<details markdown="1">
<summary>Đáp án</summary>

Phép dịch chuyển chỉ là một song ánh hoán vị tập tần suất $\{f_0, \dots, f_{25}\}$ sang $\{f_{(0-k)\bmod 26}, \dots, f_{(25-k)\bmod 26}\}$. Vì phép cộng giao hoán, tổng $\sum_{i=0}^{25} f_i(f_i - 1)$ không đổi và $N$ không đổi, nên $\mathrm{IC}$ bất biến dưới mọi mã dịch chuyển.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Điều gì xảy ra với phép thử Kasiski và Chỉ số trùng khớp khi độ dài khoá $L$ tăng lên bằng đúng độ dài thông điệp $N$ và khoá được chọn ngẫu nhiên đều, chỉ dùng một lần?

<details markdown="1">
<summary>Đáp án</summary>

Khi $L = N$, mỗi cột chỉ có đúng $1$ ký tự nên không thể tính IC cột hay tìm khoảng cách lặp lại do trùng khoá. Lúc đó mã Vigenère biến thành **One-Time Pad** modulo $26$ và đạt bí mật hoàn hảo theo Định lý Shannon (Chương 02).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu khái niệm *khoảng cách Hamming chuẩn hoá* (normalized Hamming distance) dùng để tìm độ dài khoá trong tấn công repeating-key XOR trên dữ liệu nhị phân (bài toán Cryptopals Set 1 Challenge 6) và so sánh nó với Chỉ số trùng khớp của Friedman.

**Luyện tập thêm.**

**Bài tập 1.** Giải mã "LXFOPVEFRNHR" với khoá "LEMON" và kiểm tra lại Ví dụ 1.

<details markdown="1">
<summary>Đáp án</summary>

L − L = A, X − E = T, F − M: $5 - 12 = -7 \equiv 19$ = T, ... được "ATTACKATDAWN".

</details>

**Bài tập 2.** Chứng minh rằng mã hoá Vigenère hai lần với khoá độ dài 4 rồi khoá độ dài 6 tương đương một mã Vigenère với khoá độ dài 12.

<details markdown="1">
<summary>Đáp án</summary>

Vị trí $i$ được dịch $k_{i \bmod 4} + k'_{i \bmod 6}$; lượng dịch này chỉ phụ thuộc $i \bmod \mathrm{lcm}(4, 6) = i \bmod 12$. Nói chung là độ dài $\mathrm{lcm}(L_1, L_2)$.

</details>

**Bài tập 3.** Một văn bản 26 chữ chứa mỗi chữ cái đúng một lần. Tính IC. Một văn bản chỉ gồm chữ E thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi $f_x = 1$ nên tử số bằng 0: $\mathrm{IC} = 0$. Văn bản toàn E: $f_E = n$, $\mathrm{IC} = n(n-1)/(n(n-1)) = 1$.

</details>

**Bài tập 4.** Vì sao phương pháp Kasiski kém hiệu quả với bản mã ngắn (ví dụ 60 chữ, khoá dài 8)?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi cột chỉ có khoảng 7 chữ, rất ít đoạn 3 chữ lặp lại đúng vị trí, và các lần lặp ngẫu nhiên chiếm phần lớn. IC trên cột 7 chữ cũng dao động quá mạnh để phân biệt $0{,}0655$ với $0{,}0385$.

</details>

**Bài tập 5 (lab).** Dùng lab để phá bản mã của đoạn mẫu với khoá "CRYPTO". Kasiski xếp $L = 3$ lên đầu; giải thích vì sao IC vẫn cho ra $L = 6$.

<details markdown="1">
<summary>Đáp án</summary>

Với $L' = 3$, cột $j$ chứa các chữ ở vị trí $j, j + 3, \dots$, tức trộn hai phép dịch $k_j$ và $k_{j+3}$ ("C" và "P", "R" và "T", "Y" và "O"), nên IC thấp. Chỉ khi $L' = 6$ (hoặc bội của 6) mỗi cột mới là một phép dịch đơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Vigenère dịch chữ thứ $i$ đi $k_{i \bmod L}$; tần suất chữ đơn bị trộn, nhưng khoá lặp theo chu kỳ.
- Kasiski: đoạn lặp lại cách nhau bội của $L$. IC: cột đúng có IC gần $0{,}0655$, cột trộn gần $0{,}0385$.
- Biết $L$ thì mỗi cột là một mã dịch chuyển, phá bằng $\chi^2$.

</div>

## Tài liệu tham khảo

- F. W. Kasiski. *Die Geheimschriften und die Dechiffrir-Kunst*, Berlin, 1863.
- W. F. Friedman. *The Index of Coincidence and Its Applications in Cryptography*, Riverbank Publication No. 22, 1920.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 1.3.
- D. R. Stinson, M. B. Paterson. *Cryptography: Theory and Practice*, 4th ed., CRC Press, 2018, Mục 2.2.

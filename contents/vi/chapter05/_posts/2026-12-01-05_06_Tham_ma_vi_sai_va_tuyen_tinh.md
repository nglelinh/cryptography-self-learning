---
layout: post
title: "Thám mã vi sai và tuyến tính"
chapter: '05'
order: 6
lang: vi
categories:
- chapter05
excerpt: "Hai phương pháp thám mã mã khối kinh điển: thám mã vi sai (Biham–Shamir) dựa trên bảng phân phối vi sai DDT, thám mã tuyến tính (Matsui) dựa trên bổ đề chất đống, và cách S-box AES kháng cả hai."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- xây dựng **bảng phân phối vi sai (DDT)** của một S-box và tính xác suất truyền hiệu $\Delta x \to \Delta y$;
- thực hiện một cuộc tấn công thám mã vi sai hoàn chỉnh trên mã đồ chơi 2 vòng để khôi phục khoá vòng cuối bằng Python;
- giải thích ý tưởng của **thám mã tuyến tính** (Matsui 1993) và phát biểu **Bổ đề chất đống** (Piling-Up Lemma);
- nêu các chỉ số kháng vi sai ($4/256 = 2^{-6}$) và kháng tuyến tính của S-box AES.

</div>

## Bài toán mở đầu

Với một mã khối 128 bit, vét cạn $2^{128}$ khoá là bất khả thi. Để đánh giá độ an toàn của một mã khối thiết kế mới, các nhà mật mã không thử đoán khoá mù quáng — họ tìm kiếm những **vết nứt thống kê** sống sót qua nhiều vòng trộn.

**Câu hỏi:** Làm thế nào hai kỹ thuật lừng danh nhất của mật mã đối xứng — **thám mã vi sai** (chosen-plaintext) và **thám mã tuyến tính** (known-plaintext) — có thể bóc tách khoá vòng cuối của một mạng SPN mà không cần vét cạn toàn bộ khoá?

## Trực giác và Khám phá

- **Thám mã vi sai (Differential Cryptanalysis — Biham & Shamir 1990):** thay vì nhìn một bản rõ $x$, kẻ tấn công chọn các **cặp bản rõ** $(x, x')$ có hiệu cố định $\Delta x = x \oplus x'$. Chú ý một phép màu: phép XOR khoá vòng **triệt tiêu hoàn toàn** trong hiệu!

$$(x \oplus K) \oplus (x' \oplus K) = x \oplus x' = \Delta x.$$

Tầng tuyến tính (`ShiftRows`, `MixColumns`) cũng bảo toàn hiệu một cách tất định. Chỉ có tầng **S-box** làm thay đổi hiệu theo xác suất. Nếu tìm được một vết vi sai (differential trail) $\Delta x \to \Delta y$ đi qua $r - 1$ vòng với xác suất $p$ lớn hơn hẳn $2^{-n}$, kẻ tấn công thử từng ứng viên khoá vòng cuối $K_r$, giải mã ngược 1 vòng và đếm xem ứng viên nào làm xuất hiện đúng hiệu $\Delta y$ nhiều lần nhất!
- **Thám mã tuyến tính (Linear Cryptanalysis — Matsui 1993):** thay vì dùng hiệu, kẻ tấn công tìm một xấp xỉ tuyến tính $\alpha \cdot x \oplus \beta \cdot y = \gamma \cdot K$ đúng với xác suất $1/2 + \varepsilon$ (độ lệch $\lvert \varepsilon \rvert > 0$), rồi dùng khoảng $O(1/\varepsilon^2)$ cặp bản rõ – bản mã để bỏ phiếu tìm bit khoá.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bảng phân phối vi sai — DDT).** Cho S-box $S : \{0, 1\}^m \to \{0, 1\}^m$. Phần tử ở hàng $\Delta x$ và cột $\Delta y$ của bảng DDT là số lượng đầu vào $x$ thoả mãn hiệu đầu ra bằng $\Delta y$:

$$\mathrm{DDT}[\Delta x, \Delta y] = \big\lvert \{ x \in \{0, 1\}^m \mid S(x) \oplus S(x \oplus \Delta x) = \Delta y \} \big\rvert.$$

Xác suất chuyển hiệu là $\Pr[\Delta x \to \Delta y] = \mathrm{DDT}[\Delta x, \Delta y] / 2^m$. Độ đồng đều vi sai (differential uniformity) của $S$ là $\delta(S) = \max_{\Delta x \neq 0,\, \Delta y} \mathrm{DDT}[\Delta x, \Delta y]$.
</div>

<div class="textbook-theorem" markdown="1">
**Bổ đề 1 (Bổ đề chất đống — Piling-Up Lemma, Matsui 1993).** Cho $X_1, \dots, X_k \in \{0, 1\}$ là các biến ngẫu nhiên độc lập với $\Pr[X_i = 0] = \frac{1}{2} + \varepsilon_i$. Khi đó độ lệch của tổng XOR thoả mãn:

$$\Pr[X_1 \oplus X_2 \oplus \dots \oplus X_k = 0] = \frac{1}{2} + 2^{k-1} \prod_{i=1}^{k} \varepsilon_i.$$
</div>

<div class="textbook-statement" markdown="1">
**Vì sao AES kháng mạnh cả hai kỹ thuật?** Với S-box 8 bit của AES, mọi phần tử không tầm thường của bảng DDT đều không quá **4** ($\delta = 4$, tức xác suất tối đa $4/256 = 2^{-6}$ — tốt gần như cực đại trên $\mathbb{F}_2^8$). Kết hợp với tối thiểu **25 S-box hoạt động** trên 4 vòng, xác suất bất kỳ vết vi sai 4 vòng nào cũng bị chặn trên bởi $(2^{-6})^{25} = 2^{-150} \ll 2^{-128}$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khôi phục khoá vòng cuối $k_2$ trên mã đồ chơi 2 vòng — kiểm chứng bằng lab).** Xét S-box 4 bit kinh điển của Heys trong `labs/chapter05/lab05_diff_toy.py` và mã đồ chơi 2 vòng $y = S(S(x \oplus k_0) \oplus k_1) \oplus k_2$ với khoá bí mật $(k_0, k_1, k_2) = (\texttt{0x3}, \texttt{0xA}, \texttt{0xD})$.

Tính bảng DDT $16 \times 16$, ta thấy hai vết vi sai xác suất cao nổi bật:
- $\Delta x = \texttt{0xB} \to \Delta y = \texttt{0x2}$ có $\mathrm{DDT}[\texttt{0xB}, \texttt{0x2}] = 8$ (xác suất $8/16 = 0{,}5$);
- $\Delta x = \texttt{0x4} \to \Delta y = \texttt{0x6}$ có $\mathrm{DDT}[\texttt{0x4}, \texttt{0x6}] = 6$ (xác suất $6/16 = 0{,}375$).

Thử tất cả 16 ứng viên $k_2$, bóc ngược 1 vòng $u_2 = S^{-1}(y \oplus k_2)$ và đếm số cặp khớp cả hai vết vi sai: đúng khoá thật $k_2 = \texttt{0xD}$ đạt đỉnh duy nhất **14 lần khớp**, vượt mọi ứng viên sai khác!
</div>

~~~python
from lab05_diff_toy import difference_distribution_table, recover_last_round_key

ddt = difference_distribution_table()
assert ddt[0xB][0x2] == 8 and ddt[0x4][0x6] == 6

best_k2, counts = recover_last_round_key(k0=0x3, k1=0xA, k2=0xD)
assert best_k2 == 0xD and counts[0xD] == 14
~~~

## Ứng dụng

Thám mã vi sai và tuyến tính không chỉ để "phá" mã yếu, mà là **thước đo thiết kế bắt buộc** cho mọi mã khối và hàm băm hiện đại (AES, PRESENT, ChaCha20, SHA-3/Keccak). Nhờ chuẩn hoá bảng DDT và bảng LAT (Linear Approximation Table), các nhà thiết kế có thể **chứng minh cận trên** cho xác suất vết tấn công trước khi công bố thuật toán.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu hai xấp xỉ tuyến tính độc lập có độ lệch lần lượt là $\varepsilon_1 = 1/4$ và $\varepsilon_2 = -1/8$, tính độ lệch tổng hợp $\varepsilon_{1,2}$ của tổng XOR theo Bổ đề chất đống.

<details markdown="1">
<summary>Đáp án</summary>

$\varepsilon_{1,2} = 2^{2-1} \cdot \varepsilon_1 \cdot \varepsilon_2 = 2 \cdot (1/4) \cdot (-1/8) = -1/16$, tức xác suất bằng $1/2 - 1/16 = 7/16$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao mọi phần tử trong bảng DDT của một S-box đều luôn là **số chẵn**?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $x$ thoả mãn $S(x) \oplus S(x \oplus \Delta x) = \Delta y$ thì $x' = x \oplus \Delta x$ cũng thoả mãn đúng đẳng thức đó. Khi $\Delta x \neq 0$, $x \neq x'$ nên các nghiệm luôn đi theo từng cặp.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh Bổ đề chất đống cho trường hợp $k = 2$: nếu $\Pr[X_1 = 0] = \frac{1}{2} + \varepsilon_1$ và $\Pr[X_2 = 0] = \frac{1}{2} + \varepsilon_2$ độc lập, thì $\Pr[X_1 \oplus X_2 = 0] = \frac{1}{2} + 2\varepsilon_1\varepsilon_2$.

<details markdown="1">
<summary>Đáp án</summary>

$\Pr[X_1 \oplus X_2 = 0] = \Pr[X_1=0]\Pr[X_2=0] + \Pr[X_1=1]\Pr[X_2=1] = (\frac{1}{2}+\varepsilon_1)(\frac{1}{2}+\varepsilon_2) + (\frac{1}{2}-\varepsilon_1)(\frac{1}{2}-\varepsilon_2) = \frac{1}{2} + 2\varepsilon_1\varepsilon_2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh mô hình kẻ tấn công của thám mã vi sai (CPA — chọn bản rõ) và thám mã tuyến tính (KPA — biết bản rõ). Trên DES 16 vòng, kỹ thuật nào cần ít dữ liệu hơn?

<details markdown="1">
<summary>Đáp án</summary>

Thám mã vi sai cần $2^{47}$ bản rõ **chọn trước** (CPA — khó thu thập trong thực tế), còn thám mã tuyến tính của Matsui chỉ cần $2^{43}$ cặp bản rõ **biết trước** (KPA — ít dữ liệu hơn và giả định yếu hơn).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu khái niệm **hàm APN** (Almost Perfect Nonlinear — $\delta(S) = 2$ trên $\mathbb{F}_2^m$). Tại sao trên chiều chẵn $m = 8$ của AES, người ta chọn $x \mapsto x^{-1}$ có $\delta = 4$ thay vì một song ánh APN (bài toán "Big APN problem" trên $m = 8$ là một bài toán mở nổi tiếng trong đại số mật mã)?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Thám mã vi sai theo dõi hiệu $\Delta x \to \Delta y$ (bảng DDT, bỏ qua XOR khoá) để khôi phục khoá vòng cuối; thám mã tuyến tính ghép xấp xỉ tuyến tính qua Bổ đề chất đống.
- S-box AES có $\delta = 4$ kết hợp 25 S-box hoạt động mỗi 4 vòng, chặn xác suất vết 4 vòng dưới $2^{-150}$.

</div>

## Tài liệu tham khảo

- E. Biham, A. Shamir. "Differential Cryptanalysis of DES-like Cryptosystems". *Journal of Cryptology* 4(1), 1991.
- M. Matsui. "Linear Cryptanalysis Method for DES Cipher". *EUROCRYPT 1993*, LNCS 765, Springer, 1994.
- H. M. Heys. "A Tutorial on Linear and Differential Cryptanalysis". *Cryptologia* 26(3), 2002.

---
layout: post
title: "Tấn công Håstad (e nhỏ) và Tấn công Wiener (d nhỏ)"
chapter: '10'
order: 5
lang: vi
categories:
- chapter10
excerpt: "Khai thác hai sai lầm chọn tham số RSA: gửi cùng bản rõ dưới e nhỏ tới nhiều người nhận (tấn công Håstad bằng CRT) và chọn khoá bí mật d quá nhỏ (tấn công liên phân số Wiener)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu và thực hiện **tấn công quảng bá Håstad (Håstad's Broadcast Attack)** khi $e$ nhỏ và cùng một thông điệp $m$ được gửi tới $e$ người nhận;
- chứng minh điều kiện $d < \frac{1}{3} n^{1/4}$ của **Định lý Wiener** và dùng liên phân số của $e/n$ để khôi phục $d, p, q$;
- giải thích cách phòng tránh cả hai tấn công trong thiết kế giao thức thực tế.

</div>

## Bài toán mở đầu

Để tăng tốc máy chủ, hai kỹ sư mắc hai sai lầm trái ngược nhau: người thứ nhất chọn số mũ công khai cực nhỏ $e = 3$ và gửi cùng một bản rõ không đệm $m$ tới $3$ người nhận khác nhau; người thứ hai để chữ ký nhanh hơn đã chọn trực tiếp khoá bí mật $d$ nhỏ (rồi tính ngược $e = d^{-1} \bmod \varphi(n)$). Cả hai quyết định tưởng chừng vô hại đó đều bị phá vỡ hoàn toàn trong thời gian đa thức mà không cần phân tích thừa số $n$.

**Câu hỏi:** Vì sao nhận được $3$ bản mã $c_i = m^3 \bmod n_i$ lại khôi phục được $m$, và vì sao $d$ nhỏ để lại dấu vết ngay trong phân số $e/n$?

## Trực giác và Khám phá

1. **Tấn công Håstad ($e = 3$):** Với một người nhận, $m^3 \ge n_1$ nên phép lấy modulo $n_1$ đã xáo trộn $m^3$. Nhưng khi có $3$ bản mã $c_i = m^3 \bmod n_i$ (với $n_1, n_2, n_3$ đôi một nguyên tố cùng nhau), Định lý Thặng dư Trung Hoa (CRT) ghép chúng lại thành $M \equiv m^3 \pmod{n_1 n_2 n_3}$. Vì $m < \min(n_i)$ nên $m^3 < n_1 n_2 n_3$: phép lấy modulo biến mất hoàn toàn, và $m = \lfloor M^{1/3} \rfloor$.
2. **Tấn công Wiener ($d$ nhỏ):** Từ $ed - k\varphi(n) = 1$, chia hai vế cho $dn$:

$$
\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert = \left\lvert \frac{1 - k(n - \varphi(n))}{dn} \right\rvert < \frac{1}{2d^2}
$$

khi $d < \frac{1}{3} n^{1/4}$. Theo Định lý Legendre về liên phân số, mọi phân số $\frac{k}{d}$ xấp xỉ $\frac{e}{n}$ tốt hơn $\frac{1}{2d^2}$ **bắt buộc phải xuất hiện như một hội tụ (convergent)** của liên phân số $e/n$!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Tấn công quảng bá Håstad).** Giả sử cùng một bản rõ $m$ ($0 \le m < \min_i n_i$) được mã hoá bằng RSA sách giáo khoa với $e$ khoá công khai $(n_1, e), \dots, (n_e, e)$ trong đó $\gcd(n_i, n_j) = 1$. Khi đó từ $c_i = m^e \bmod n_i$ ($i = 1, \dots, e$), kẻ tấn công giải hệ đồng dư CRT tìm $M \in [0, N)$ với $N = \prod_{i=1}^e n_i$, rồi lấy căn bậc $e$ trên $\mathbb{Z}$ để thu chính xác $m = M^{1/e}$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 2 (Tấn công Wiener, 1990).** Cho khoá công khai RSA $(n, e)$ với $n = pq$, $q < p < 2q$, và $e < \varphi(n)$. Nếu khoá bí mật thoả

$$
d < \frac{1}{3} n^{1/4},
$$

thì $\frac{k}{d}$ là một trong các hội tụ của liên phân số $\frac{e}{n}$, và từ mỗi hội tụ ứng viên $\frac{k}{d}$ ta kiểm tra được $\varphi(n) = \frac{ed - 1}{k}$ rồi giải $x^2 - (n - \varphi(n) + 1)x + n = 0$ để tách $p, q$ trong thời gian $O(\log^2 n)$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Tấn công Wiener trên $(n, e) = (90581, 17993)$).**

1. Khai triển liên phân số của $\frac{17993}{90581}$: $[0; 5, 29, 4, 1, 3, 2, 4, 3]$.
2. Các hội tụ đầu tiên: $\frac{0}{1}, \frac{1}{5}, \frac{29}{146}, \dots$
3. Thử hội tụ $\frac{k}{d} = \frac{1}{5}$ ($k = 1, d = 5$):
   - $\varphi(n) = \frac{17993 \cdot 5 - 1}{1} = 89964$.
   - $S = n - \varphi(n) + 1 = 90581 - 89964 + 1 = 618$.
   - Giải $x^2 - 618x + 90581 = 0$: $\Delta = 618^2 - 4 \cdot 90581 = 381924 - 362324 = 19600 = 140^2$.
   - Nghiệm $p = \frac{618 + 140}{2} = 379$, $q = \frac{618 - 140}{2} = 239$. Kiểm tra $379 \cdot 239 = 90581$ chính xác!

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Tấn công Håstad với $e = 3$).** Ba người nhận có $n_1 = 323, n_2 = 391, n_3 = 437$ nhận cùng bản rõ $m = 215$:

- $c_1 = 215^3 \bmod 323 = 181$, $c_2 = 215^3 \bmod 391 = 169$, $c_3 = 215^3 \bmod 437 = 285$.
- Giải hệ CRT modulo $N = 323 \cdot 391 \cdot 437 = 55190021$, thu được $M = 9938375$.
- Lấy căn bậc ba nguyên: $\sqrt[3]{9938375} = 215$.

</div>

## Ứng dụng

Từ hai kết quả kinh điển này, toàn bộ chuẩn mật mã hiện đại áp dụng nguyên tắc:

1. Luôn chọn $e = 65537$ (thay vì $e = 3$) trước, rồi mới tính $d = e^{-1} \bmod \lambda(n)$, bảo đảm $d$ có độ dài xấp xỉ $n$ (xa hơn nhiều ngưỡng $n^{1/4}$ của Wiener lẫn ngưỡng $n^{0.292}$ của mở rộng Boneh–Durfee).
2. Luôn đệm ngẫu nhiên bằng **RSA-OAEP** để mỗi người nhận nhận được bản mã của một chuỗi ngẫu nhiên hoàn toàn khác nhau, vô hiệu hoá tấn công Håstad.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Áp dụng thuật toán Wiener cho khoá công khai $(n, e) = (160523347, 60728973)$ để tìm $d, p, q$ (có thể dùng Tab 2 của Minh hoạ tương tác ở Bài 8 hoặc `labs/chapter10/lab10_rsa_attacks.py`).

<details markdown="1">
<summary>Đáp án</summary>

Khai triển liên phân số của $60728973 / 160523347$ cho hội tụ $k/d = 15/41$ với $d = 41$, $\varphi(n) = 160498048$, tách được $p = 13007, q = 12341$.

</details>

### Bậc 2: Hiểu khái niệm

Nếu Alice gửi **cùng một thông điệp $m$** tới $3$ người nhận dùng $e = 3$, nhưng mỗi bản rõ được mã hoá bằng **RSA-OAEP** với `seed` ngẫu nhiên độc lập, tấn công Håstad có còn hoạt động không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Không. Với RSA-OAEP, ba người nhận thực chất nhận bản mã của ba số nguyên ngẫu nhiên $EM_1, EM_2, EM_3$ hoàn toàn độc lập chứ không phải cùng một $m$, nên hệ CRT không còn biểu diễn cùng $m^3$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh bất đẳng thức cốt lõi trong Định lý Wiener: với $q < p < 2q$, ta có $p + q < 3\sqrt{n}$, từ đó suy ra nếu $d < \frac{1}{3} n^{1/4}$ thì $\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert < \frac{1}{2d^2}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $q < \sqrt{n} < p < 2q$, ta có $p < 2\sqrt{n}$ và $q < \sqrt{n}$, nên $n - \varphi(n) = p + q - 1 < 3\sqrt{n}$. Vì $k < d$ (do $e < \varphi(n) < n$ và $ed - k\varphi(n)=1$), $\left\lvert \frac{e}{n} - \frac{k}{d} \right\rvert = \frac{\lvert 1 - k(n-\varphi(n))\rvert}{dn} < \frac{k \cdot 3\sqrt{n}}{dn} < \frac{3d\sqrt{n}}{dn} = \frac{3}{\sqrt{n}} \cdot \dots$ Chính xác hơn: $\frac{3k\sqrt{n}}{dn} < \frac{3\sqrt{n}}{n} = \frac{3}{\sqrt{n}}$ sai? Khoan: $\frac{k \cdot 3\sqrt{n}}{dn} = \frac{3k}{d\sqrt{n}} < \frac{3}{\sqrt{n}}$ (vì $k < d$). Khi $d < \frac{1}{3}n^{1/4}$, ta có $\frac{3}{\sqrt{n}} < \frac{1}{3d^2}$ hay $\frac{3}{9d^2}$? Từ $d < \frac{1}{3}n^{1/4} \implies d^2 < \frac{1}{9}\sqrt{n} \implies \frac{1}{\sqrt{n}} < \frac{1}{9d^2} \implies \frac{3}{\sqrt{n}} < \frac{1}{3d^2} < \frac{1}{2d^2}$. $\blacksquare$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi có hai bản mã của cùng một thông điệp $m$ gửi với $e = 3$ tới hai người nhận $n_1, n_2$ (chỉ $2$ người chứ chưa đủ $3$ người), kẻ tấn công có thể phá bằng Håstad trực tiếp không? Còn nếu biết hai thông điệp có quan hệ tuyến tính $m_2 = m_1 + 1$ gửi tới cùng một $n$ với $e = 3$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Với chỉ $2$ người nhận ($e=3$), $m^3$ vẫn có thể lớn hơn $n_1 n_2$ nên chưa giải trực tiếp bằng căn bậc ba. Tuy nhiên nếu $m_2 = m_1 + 1$ trên cùng $(n, e=3)$, thuật toán **Franklin–Reiter Related Message Attack** tính $\gcd(x^3 - c_1, (x+1)^3 - c_2)$ trên vành đa thức $(\mathbb{Z}/n\mathbb{Z})[x]$ sẽ cho ra ngay nhân tử tuyến tính $(x - m_1)$!

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu kết quả của **Boneh và Durfee (1999)**: bằng kỹ thuật lưới LLL (Coppersmith), ngưỡng khoá bí mật yếu của Wiener được nâng từ $d < n^{0.25}$ lên tới bao nhiêu?

**Luyện tập thêm.** Chạy `python3 labs/chapter10/test_lab10.py` và thử thay đổi các tham số trong Tab 2 của Minh hoạ tương tác ở Bài 8.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tấn công Håstad khôi phục $m$ từ $e$ bản mã $c_i = m^e \bmod n_i$ bằng CRT và căn bậc $e$ nguyên.
- Tấn công Wiener khôi phục $d < \frac{1}{3}n^{1/4}$ từ các hội tụ liên phân số của $e/n$.
- Dùng $e = 65537$ và padding ngẫu nhiên (RSA-OAEP) loại bỏ cả hai lỗ hổng này.

</div>

## Tài liệu tham khảo

- J. Håstad, *Solving Simultaneous Modular Equations of Low Degree*, SIAM J. Comput., 1988.
- M. Wiener, *Cryptanalysis of Short RSA Secret Exponents*, IEEE Trans. Inf. Theory, 1990.

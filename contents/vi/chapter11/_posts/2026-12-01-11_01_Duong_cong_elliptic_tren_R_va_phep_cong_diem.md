---
layout: post
title: "Đường cong Elliptic trên số thực và Phép cộng điểm"
chapter: '11'
order: 1
lang: vi
categories:
- chapter11
excerpt: "Phương trình Weierstrass y² = x³ + ax + b trên ℝ, điều kiện không suy biến Δ ≠ 0, quy tắc dây cung – tiếp tuyến (chord-and-tangent) và cấu trúc nhóm Abel với điểm vô cực O."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết phương trình Weierstrass rút gọn $y^2 = x^3 + ax + b$ và kiểm tra điều kiện không suy biến $4a^3 + 27b^2 \neq 0$;
- mô tả trực quan quy tắc hình học **dây cung và tiếp tuyến (chord-and-tangent)** để cộng hai điểm trên đường cong;
- áp dụng chính xác công thức đại số tính $P + Q$ và $2P$ trên $\mathbb{R}$ cũng như giải thích vai trò phần tử đơn vị của **điểm ở vô cực $\mathcal{O}$**.

</div>

## Bài toán mở đầu

Trong Chương 09 và Chương 10, chúng ta làm việc trên nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$ hoặc $(\mathbb{Z}/n\mathbb{Z})^\times$, nơi phép toán nhóm là phép nhân số nguyên quen thuộc. Để có được mức bảo mật $128$-bit mà chỉ cần khoá dài $256$-bit (nhỏ hơn $12$ lần so với RSA-$3072$), các nhà mật mã đã tìm đến một đối tượng hình học tưởng chừng không liên quan gì đến số học: **đường cong elliptic**.

**Câu hỏi:** Làm thế nào một đường cong trơn trên mặt phẳng tọa độ $\mathbb{R}^2$ lại có thể biến thành một **nhóm Abel** với phép "cộng điểm" chặt chẽ?

## Trực giác và Khám phá

Xét đường cong $E: y^2 = x^3 + ax + b$ trên $\mathbb{R}^2$. Đường cong này đối xứng qua trục hoành $Ox$: nếu $P = (x, y)$ nằm trên $E$ thì $-P = (x, -y)$ cũng nằm trên $E$.

Quy tắc **dây cung – tiếp tuyến** định nghĩa phép cộng như sau:

1. **Cộng hai điểm phân biệt $P \neq \pm Q$:** Kẻ đường thẳng đi qua $P$ và $Q$. Vì phương trình bậc ba theo $x$ có tối đa $3$ nghiệm thực và đã biết $2$ nghiệm là $x_P, x_Q$, đường thẳng chắc chắn cắt $E$ tại một điểm thứ ba duy nhất $R'$. Lấy đối xứng $R'$ qua trục $Ox$, ta được $P + Q = -R'$.
2. **Nhân đôi một điểm $P + P = 2P$ (với $y_P \neq 0$):** Kẻ tiếp tuyến với $E$ tại $P$ (tức giới hạn khi $Q \to P$). Tiếp tuyến cắt $E$ tại điểm $R'$ nữa, lấy đối xứng qua $Ox$ thu được $2P = -R'$.
3. **Điểm đối và Điểm ở vô cực $\mathcal{O}$:** Đường thẳng nối $P = (x, y)$ và $-P = (x, -y)$ là đường thẳng đứng $x = x_P$, không cắt $E$ thêm ở điểm hữu hạn nào — ta quy ước nó cắt tại **điểm ở vô cực $\mathcal{O}$**, đóng vai trò phần tử trung hoà: $P + (-P) = \mathcal{O}$ và $P + \mathcal{O} = P$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Đường cong Elliptic trên $\mathbb{R}$).** Với $a, b \in \mathbb{R}$ thoả biệt thức $\Delta_E = 4a^3 + 27b^2 \neq 0$ (đảm bảo đa thức $x^3 + ax + b$ không có nghiệm bội, đường cong không có điểm nhọn hay tự cắt), tập hợp

$$
E(\mathbb{R}) = \{(x, y) \in \mathbb{R}^2 : y^2 = x^3 + ax + b\} \cup \{\mathcal{O}\}
$$

tạo thành một **nhóm Abel** dưới phép cộng điểm.

</div>

<div class="textbook-statement" markdown="1">

**Công thức cộng điểm đại số ($P = (x_1, y_1), Q = (x_2, y_2) \neq \mathcal{O}$):**

- Nếu $x_1 = x_2$ và $y_1 = -y_2$: $P + Q = \mathcal{O}$.
- Ngược lại, hệ số góc $\lambda$ của đường thẳng là:

$$
\lambda = \begin{cases}
\dfrac{y_2 - y_1}{x_2 - x_1}, & \text{nếu } P \neq Q,\\[6pt]
\dfrac{3x_1^2 + a}{2y_1}, & \text{nếu } P = Q \text{ và } y_1 \neq 0.
\end{cases}
$$

- Toạ độ của $P + Q = (x_3, y_3)$ được cho bởi:

$$
x_3 = \lambda^2 - x_1 - x_2, \qquad y_3 = \lambda(x_1 - x_3) - y_1.
$$

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1.** Xét đường cong $E: y^2 = x^3 - 7x + 10$ trên $\mathbb{R}$. Kiểm tra $\Delta_E = 4(-7)^3 + 27(10)^2 = -1372 + 2700 = 1328 \neq 0$.

1. Cho $P = (1, 2)$ ($2^2 = 1 - 7 + 10 = 4$) và $Q = (3, 4)$ ($4^2 = 27 - 21 + 10 = 16$).
2. Tính $P + Q$: $\lambda = \frac{4 - 2}{3 - 1} = 1$, $x_3 = 1^2 - 1 - 3 = -3$, $y_3 = 1 \cdot (1 - (-3)) - 2 = 2$. Kiểm tra $(-3, 2)$: $2^2 = 4$ và $(-3)^3 - 7(-3) + 10 = -27 + 21 + 10 = 4$. Vậy $P + Q = (-3, 2)$.
3. Tính $2P$: $\lambda = \frac{3(1)^2 - 7}{2 \cdot 2} = -1$, $x_3 = (-1)^2 - 1 - 1 = -1$, $y_3 = (-1)(1 - (-1)) - 2 = -4$. Kiểm tra $(-1, -4)$: $(-4)^2 = 16 = (-1)^3 - 7(-1) + 10$. Vậy $2P = (-1, -4)$.

</div>

## Ứng dụng

Dù mật mã thực tế chạy trên trường hữu hạn $\mathbb{F}_p$ (để tránh sai số dấu phẩy động trên $\mathbb{R}$), **đúng nguyên vẹn các công thức đại số $\lambda, x_3, y_3$ ở trên** vẫn được dùng y hệt trên $\mathbb{F}_p$ (chỉ thay phép chia bằng nhân nghịch đảo modulo $p$). Hình ảnh dây cung và tiếp tuyến trên $\mathbb{R}$ chính là trực giác nền tảng để hiểu lý thuyết nhóm elliptic.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trên đường cong $y^2 = x^3 - 2x + 4$ trên $\mathbb{R}$, cho $P = (0, 2)$ và $Q = (2, 2\sqrt{2})$... Để phép tính hoàn toàn hữu tỷ, hãy dùng $P = (0, 2)$ và $Q = (1, \sqrt{3})$? Thay vào đó hãy xét $E: y^2 = x^3 + 17$ với $P = (-1, 4)$ và $Q = (2, 5)$. Tính $P + Q$ và $2P$.

<details markdown="1">
<summary>Đáp án</summary>

- Với $P+Q$: $\lambda = \frac{5 - 4}{2 - (-1)} = \frac{1}{3}$, $x_3 = \frac{1}{9} - (-1) - 2 = -\frac{8}{9}$, $y_3 = \frac{1}{3}(-1 + \frac{8}{9}) - 4 = -\frac{109}{27}$.
- Với $2P$: $\lambda = \frac{3(-1)^2}{2 \cdot 4} = \frac{3}{8}$, $x_3 = \frac{9}{64} + 2 = \frac{137}{64}$, $y_3 = \frac{3}{8}(-1 - \frac{137}{64}) - 4 = -\frac{2651}{512}$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao ta cần lấy đối xứng điểm giao thứ ba $R'$ qua trục $Ox$ để định nghĩa $P + Q = -R'$, chứ không đặt luôn $P + Q = R'$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu đặt $P + Q = R'$, phép toán sẽ không có phần tử đơn vị $\mathcal{O}$ và không thoả tính kết hợp! Nhờ lấy đối xứng $-R'$, khi đường thẳng đi qua $P, Q, R'$, ta có $P + Q + R' = \mathcal{O}$ đồng nhất và $\mathcal{O}$ đóng vai trò phần tử trung hoà thoả $(P + \mathcal{O}) = P$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng từ phương trình giao điểm của đường thẳng $y = \lambda x + \nu$ và đường cong $y^2 = x^3 + ax + b$, hoành độ giao điểm thứ ba $x_3$ luôn thoả $x_3 = \lambda^2 - x_1 - x_2$.

<details markdown="1">
<summary>Đáp án</summary>

Thế $y = \lambda x + \nu$ vào $y^2 = x^3 + ax + b$ cho phương trình bậc ba $x^3 - \lambda^2 x^2 + (a - 2\lambda\nu)x + (b - \nu^2) = 0$. Theo định lý Viète, tổng ba nghiệm bằng hệ số của $x^2$ đổi dấu: $x_1 + x_2 + x_3 = \lambda^2$, suy ra $x_3 = \lambda^2 - x_1 - x_2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Điều gì xảy ra về mặt hình học nếu $4a^3 + 27b^2 = 0$, chẳng hạn đường cong $y^2 = x^3$ ($a=0, b=0$) hoặc $y^2 = x^3 - 3x + 2$? Vì sao mật mã học cấm tuyệt đối các đường cong này?

<details markdown="1">
<summary>Đáp án</summary>

Khi $4a^3 + 27b^2 = 0$, đường cong có điểm kỳ dị (cusp tại $(0,0)$ với $y^2=x^3$ hoặc node tại $(1,0)$ với $y^2=(x-1)^2(x+2)$). Các điểm trơn trên đường cong kỳ dị đẳng cấu với nhóm cộng $(\mathbb{F}_p, +)$ hoặc nhóm nhân $\mathbb{F}_p^\times$ — nơi bài toán logarit rời rạc trở nên tầm thường hoặc dễ giải bằng Index Calculus!

</details>

### Bậc 5: Khám phá mở rộng

Kiểm chứng bằng tay hoặc Python tính kết hợp $(P + Q) + R = P + (Q + R)$ trên đường cong $y^2 = x^3 - 7x + 10$ với $P = (1, 2)$, $Q = (3, 4)$ và $R = (5, 10)$.

**Luyện tập thêm.** Viết một đoạn Python dùng kiểu `fractions.Fraction` tính chính xác cộng điểm trên $\mathbb{Q}$ cho đường cong $y^2 = x^3 - 7x + 10$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường cong elliptic $y^2 = x^3 + ax + b$ ($\Delta_E = 4a^3 + 27b^2 \neq 0$) cùng điểm vô cực $\mathcal{O}$ lập thành nhóm Abel dưới quy tắc dây cung – tiếp tuyến.
- Công thức đại số qua hệ số góc $\lambda$ và Viète cho $x_3 = \lambda^2 - x_1 - x_2$, $y_3 = \lambda(x_1 - x_3) - y_1$.
- Đây chính là bộ công thức được mang nguyên vẹn sang trường hữu hạn $\mathbb{F}_p$ trong mật mã ECC.

</div>

## Tài liệu tham khảo

- J. Silverman, J. Tate, *Rational Points on Elliptic Curves*, Chapter 1.
- D. Hankerson, A. Menezes, S. Vanstone, *Guide to Elliptic Curve Cryptography*, Chapter 3.

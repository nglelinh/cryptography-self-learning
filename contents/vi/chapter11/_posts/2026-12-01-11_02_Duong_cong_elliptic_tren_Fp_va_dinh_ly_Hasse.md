---
layout: post
title: "Đường cong Elliptic trên F_p, Định lý Hasse và Nhân vô hướng"
chapter: '11'
order: 2
lang: vi
categories:
- chapter11
excerpt: "Nhóm hữu hạn E(F_p) trên trường nguyên tố, Định lý Hasse giới hạn số điểm |#E(F_p) - (p+1)| ≤ 2√p, thuật toán nhân đôi và cộng (Double-and-Add) và hệ toạ độ xạ ảnh tránh phép nghịch đảo."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- liệt kê các điểm của đường cong $E(\mathbb{F}_p)$ và thực hiện phép cộng điểm modulo $p$;
- phát biểu **Định lý Hasse** về ước lượng số điểm $\#E(\mathbb{F}_p)$ trong đoạn $[p + 1 - 2\sqrt{p},\; p + 1 + 2\sqrt{p}]$;
- tính phép nhân vô hướng $[k]P$ bằng thuật toán **Double-and-Add** và hiểu vì sao **toạ độ xạ ảnh (Jacobian)** tăng tốc mạnh phép tính ECC.

</div>

## Bài toán mở đầu

Trên $\mathbb{R}$, đường cong elliptic có vô hạn điểm và phép tính số thực bị sai số làm tròn. Để xây dựng mật mã chính xác từng bit, ta thu gọn toàn bộ đường cong vào trường hữu hạn $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$ ($p > 3$ nguyên tố). Lúc này đường cong không còn là nét vẽ trơn liên tục mà biến thành một "đám mây điểm rời rạc" hữu hạn — nhưng mọi quy tắc nhóm Abel vẫn giữ nguyên!

**Câu hỏi:** Một đường cong elliptic trên $\mathbb{F}_p$ chứa khoảng bao nhiêu điểm, và làm sao tính $[k]P$ với $k$ dài $256$ bit chỉ trong vài phần nghìn giây?

## Trực giác và Khám phá

1. **Tại sao số điểm xấp xỉ $p + 1$?** Với mỗi $x \in \mathbb{F}_p$ ($p$ giá trị), vế phải $f(x) = x^3 + ax + b \bmod p$ là thặng dư bậc hai khoảng một nửa số lần (khi đó có $2$ nghiệm $\pm y$) và bất thặng dư một nửa số lần ($0$ nghiệm). Kỳ vọng tổng số điểm là $p \cdot (\frac{1}{2} \cdot 2) + 1_{\mathcal{O}} = p + 1$. **Định lý Hasse** chứng minh sai lệch khỏi $p+1$ không bao giờ vượt quá $2\sqrt{p}$.
2. **Nhân vô hướng $[k]P = \underbrace{P + P + \dots + P}_{k\text{ lần}}$:** Tương tự bình phương và nhân (Square-and-Multiply) trong $\mathbb{F}_p^\times$, ta dùng **Double-and-Add** duyệt các bit của $k$: với $k$ dài $256$ bit, chỉ cần $256$ phép nhân đôi (`point_double`) và trung bình $128$ phép cộng (`point_add`).
3. **Tránh phép nghịch đảo modulo $p$ tốn kém:** Tính $(x_2 - x_1)^{-1} \bmod p$ chậm hơn phép nhân modulo từ $10$ đến $50$ lần. Bằng cách chuyển sang **toạ độ Jacobian $(X : Y : Z)$** với $x = X/Z^2,\; y = Y/Z^3$, toàn bộ vòng lặp Double-and-Add chỉ dùng phép nhân và bình phương, rồi quy đổi về $(x, y)$ bằng **duy nhất $1$ phép nghịch đảo** ở bước cuối!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Đường cong Elliptic trên $\mathbb{F}_p$, $p > 3$).** Với $a, b \in \mathbb{F}_p$ thoả $4a^3 + 27b^2 \not\equiv 0 \pmod p$:

$$
E(\mathbb{F}_p) = \{(x, y) \in \mathbb{F}_p \times \mathbb{F}_p : y^2 \equiv x^3 + ax + b \pmod p\} \cup \{\mathcal{O}\}.
$$

Cộng điểm dùng đúng công thức Weierstrass ở Bài 1 nhưng mọi phép chia thay bằng nhân nghịch đảo modulo $p$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Định lý Hasse, 1933).** Số điểm $N = \#E(\mathbb{F}_p)$ luôn thoả

$$
\lvert N - (p + 1) \rvert \le 2\sqrt{p}, \qquad \text{tức } p + 1 - 2\sqrt{p} \le \#E(\mathbb{F}_p) \le p + 1 + 2\sqrt{p}.
$$

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 2 (Cấu trúc nhóm của $E(\mathbb{F}_p)$).** Với mọi trường hữu hạn $\mathbb{F}_p$, nhóm $E(\mathbb{F}_p)$ luôn đẳng cấu với $\mathbb{Z}/n_1\mathbb{Z} \times \mathbb{Z}/n_2\mathbb{Z}$ với $n_1 \mid n_2$ (tức là nhóm cyclic hoặc tích của hai nhóm cyclic). Trong mật mã, ta chọn tham số sao cho $\#E(\mathbb{F}_p) = h \cdot n$ với $n$ là số nguyên tố lớn và **cofactor** $h \in \{1, 4, 8\}$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1.** Xét đường cong $E: y^2 \equiv x^3 + 2x + 2 \pmod{17}$.

1. **Chặn Hasse:** $17 + 1 - 2\sqrt{17} \approx 9.75$ và $17 + 1 + 2\sqrt{17} \approx 26.25$, suy ra $10 \le \#E(\mathbb{F}_{17}) \le 26$.
2. **Đếm thực tế:** Với $G = (5, 1)$ ($1^2 = 1 \equiv 125 + 10 + 2 = 137 \equiv 1 \pmod{17}$):
   - Tính $[2]G$: $\lambda = (3 \cdot 25 + 2)(2 \cdot 1)^{-1} \equiv 77 \cdot 9 \equiv 9 \cdot 9 = 81 \equiv 13 \pmod{17}$.
   - $x_3 = 13^2 - 5 - 5 = 159 \equiv 6 \pmod{17}$, $y_3 = 13(5 - 6) - 1 = -14 \equiv 3 \pmod{17}$. Vậy $[2]G = (6, 3)$.
   - Tiếp tục nhân đôi và cộng, ta được cấp của nhóm là $\#E(\mathbb{F}_{17}) = 19$ (số nguyên tố, nằm gọn trong $[10, 26]$!).

</div>

## Ứng dụng

Trong các đường cong chuẩn như **NIST P-256** (`secp256r1`) hay **secp256k1** (Bitcoin/Ethereum), số nguyên tố $p$ dài $256$ bit được chọn đặc biệt (pseudo-Mersenne hoặc Solinas prime) để phép rút gọn modulo $p$ cực nhanh, kết hợp toạ độ Jacobian $(X:Y:Z)$ và cửa sổ trượt (wNAF) giúp ký hoặc trao đổi khoá chỉ mất dưới $0.1$ mili-giây trên CPU hiện đại. Để phòng tấn công kênh kề (timing/power analysis), thực thi sản phẩm thay Double-and-Add thường bằng các thuật toán thời gian hằng như **Montgomery Ladder** hoặc **Double-and-Add-Always**.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trên $E: y^2 \equiv x^3 + 2x + 2 \pmod{17}$ với $G = (5, 1)$ và $[2]G = (6, 3)$, hãy tính $[3]G = [2]G + G$ và kiểm tra $[3]G$ có nằm trên $E$ không.

<details markdown="1">
<summary>Đáp án</summary>

$\lambda = (1 - 3)(5 - 6)^{-1} \equiv (-2)(-1)^{-1} = 2 \pmod{17}$. $x_3 = 2^2 - 6 - 5 = -7 \equiv 10 \pmod{17}$, $y_3 = 2(6 - 10) - 3 = -11 \equiv 6 \pmod{17}$. Kiểm tra: $6^2 = 36 \equiv 2$, $10^3 + 20 + 2 = 1022 \equiv 2 \pmod{17}$. Vậy $[3]G = (10, 6)$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao mật mã ECC thường tìm đường cong có **cofactor $h = \#E(\mathbb{F}_p) / n = 1$** (hoặc $h = 4, 8$ được xử lý cẩn thận), chứ không để $h$ là một hợp số lớn?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $h$ có các ước nguyên tố nhỏ, đường cong chứa các nhóm con cấp nhỏ dễ bị tấn công **Small Subgroup Attack** (như Pohlig–Hellman ở Chương 09) làm lộ khoá bí mật modulo các ước nhỏ của $h$ nếu lập trình viên quên kiểm tra điểm đầu vào nằm trong nhóm con cấp $n$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng trong trường hữu hạn $\mathbb{F}_p$ ($p > 2$), trên đường cong $E: y^2 = x^3 + ax + b$, các điểm có bậc $2$ (tức $2P = \mathcal{O}$ với $P \neq \mathcal{O}$) chính xác là các điểm có $y = 0$, nên có tối đa $3$ điểm bậc $2$ trên $E(\mathbb{F}_p)$.

<details markdown="1">
<summary>Đáp án</summary>

$2P = \mathcal{O} \iff P = -P \iff (x, y) = (x, -y) \iff 2y \equiv 0 \pmod p \iff y = 0$ (vì $p > 2$). Khi $y = 0$, $x$ phải là nghiệm của đa thức bậc ba $x^3 + ax + b \equiv 0 \pmod p$, mà trên trường $\mathbb{F}_p$ đa thức bậc $3$ có tối đa $3$ nghiệm.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh chi phí thuật toán **Double-and-Add** chuẩn với $k$ ngẫu nhiên $256$-bit trên toạ độ Affine $(x, y)$ so với toạ độ Jacobian $(X:Y:Z)$: vì sao phép cộng chuẩn bị rò rỉ thông tin khi có nhánh `if k & 1:`?

<details markdown="1">
<summary>Đáp án</summary>

Trên toạ độ Affine mỗi bước tốn $1$ phép nghịch đảo modulo $p$ cực chậm; trên toạ độ Jacobian chỉ dùng phép nhân/bình phương và làm $1$ phép nghịch đảo duy nhất ở cuối. Về bảo mật, nhánh `if k & 1:` chỉ thực hiện `point_add` khi bit $k_i = 1$, tạo ra khác biệt thời gian và mức tiêu thụ điện năng (Simple Power Analysis — SPA) làm lộ từng bit của khoá bí mật $k$!

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu **thuật toán Schoof** (và cải tiến Schoof–Elkies–Atkin, SEA): làm thế nào các nhà toán học đếm chính xác $\#E(\mathbb{F}_p)$ cho $p$ dài $256$-bit trong vài mili-giây khi không thể duyệt hết $2^{256}$ giá trị $x$?

**Luyện tập thêm.** Dùng Tab 1 của Minh hoạ tương tác ở Bài 8 để thử nhiều bộ $(p, a, b)$ khác nhau và kiểm chứng Định lý Hasse.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường cong elliptic trên $\mathbb{F}_p$ là nhóm hữu hạn Abel với số điểm thoả Định lý Hasse: $\lvert \#E(\mathbb{F}_p) - (p+1) \rvert \le 2\sqrt{p}$.
- Phép nhân vô hướng $[k]P$ chạy trong $O(\log k)$ bước nhờ Double-and-Add, và tối ưu mạnh bằng toạ độ Jacobian để tránh nghịch đảo modulo.
- Tham số mật mã cần số điểm $\#E(\mathbb{F}_p) = h \cdot n$ với $n$ nguyên tố lớn và thực thi thời gian hằng chống SPA.

</div>

## Tài liệu tham khảo

- D. Hankerson, A. Menezes, S. Vanstone, *Guide to Elliptic Curve Cryptography*, Chapters 2–3.
- J. Silverman, *The Arithmetic of Elliptic Curves*, Chapter V (Hasse's Theorem).

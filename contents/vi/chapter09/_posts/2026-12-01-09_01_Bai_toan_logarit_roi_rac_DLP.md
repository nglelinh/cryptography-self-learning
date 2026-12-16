---
layout: post
title: "Bài toán Logarit rời rạc (DLP) và Hàm một chiều"
chapter: '09'
order: 1
lang: vi
categories:
- chapter09
excerpt: "Định nghĩa bài toán logarit rời rạc trên nhóm cyclic G = ⟨g⟩, sự bất đối xứng tính toán so với logarit số thực, và liên hệ với hàm một chiều."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu chính xác **Bài toán Logarit rời rạc (DLP)** trên một nhóm cyclic hữu hạn $G = \langle g \rangle$ bất kỳ;
- giải thích vì sao tìm $x$ từ $g^x$ trên $\mathbb{R}$ rất dễ nhưng trên $(\mathbb{Z}/p\mathbb{Z})^\times$ lại là bài toán khó bất đối xứng;
- phân biệt bài toán tổng quát trên nhóm trừu tượng (độ khó tối đa $O(\sqrt{\lvert G \rvert})$) với bài toán trên nhóm có cấu trúc riêng.

</div>

## Bài toán mở đầu

Tính $3^{45} \bmod 101$ chỉ mất $6$ phép nhân nhờ thuật toán bình phương và nhân (Bài 08.05): kết quả là $55$. Nhưng nếu cho trước $p = 101$, $g = 3$ và kết quả $h = 55$, làm sao tìm lại số mũ $x = 45$? Trên tập số thực, ta chỉ cần bấm $\log_3(55) = \ln(55)/\ln(3)$ là ra ngay, vì hàm $y = 3^x$ đơn điệu tăng liên tục! Nhưng trong số học mô-đun, $3^x \bmod p$ nhảy loạn xạ như tung xúc xắc!

**Câu hỏi:** Điều gì biến phép luỹ thừa mô-đun thành một **hàm một chiều (one-way function)** ứng viên trong mật mã học, và bài toán Logarit rời rạc (DLP) được phát biểu chặt chẽ như thế nào?

## Trực giác và Khám phá

Trên $\mathbb{R}$, nếu $3^x$ quá nhỏ so với $h$, bạn tăng $x$; nếu quá lớn, bạn giảm $x$ (tìm kiếm nhị phân ra ngay trong vài bước). Nhưng trên $(\mathbb{Z}/p\mathbb{Z})^\times$, phép chia lấy dư $\bmod p$ "gấp" trục số vô hạn lại thành một vòng tròn $p-1$ bước: tăng $x$ lên $1$ đơn vị làm giá trị $g^x \bmod p$ nhảy vọt hoàn toàn không theo thứ tự lớn nhỏ nào cả! Không có công cụ "tăng/giảm theo độ lớn", việc đảo ngược $x \mapsto g^x \bmod p$ trở nên cực kỳ khó khăn khi $p$ đủ lớn.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bài toán Logarit rời rạc — DLP).** Cho thuật toán sinh nhóm $\mathcal{G}(1^\lambda)$ xuất ra mô tả của một nhóm cyclic $G$ bậc $q$ cùng phần tử sinh $g$. Chọn ngẫu nhiên $x \leftarrow \mathbb{Z}_q$ và đặt $h = g^x$. Kẻ tấn công $\mathcal{A}$ được cho $(G, q, g, h)$ và phải xuất ra $x' \in \mathbb{Z}_q$ sao cho $g^{x'} = h$ (ký hiệu $x' = \log_g h$).

Ta nói bài toán DLP là **khó** trên $\mathcal{G}$ nếu với mọi thuật toán PPT $\mathcal{A}$:
$$\Pr\big[\mathcal{A}(G, q, g, g^x) = x\big] \le \operatorname{negl}(\lambda).$$
</div>

<div class="textbook-statement" markdown="1">
**Tính chất một chiều.** Nếu DLP là bài toán khó trên $\mathcal{G}$, thì họ hàm $f_{G,g} : \mathbb{Z}_q \to G$ định nghĩa bởi $f_{G,g}(x) = g^x$ là một **họ hàm một chiều** (tính thuận mất $O(\log q)$ phép toán nhóm, nhưng tính nghịch mất ít nhất $\Omega(\sqrt{q})$ phép toán nhóm trong mô hình nhóm tổng quát — Định lý Shoup 1997).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính chất hỗn loạn của $3^x \bmod 17$).**
Với $p = 17$, $g = 3$ (bậc $16$), xét bảng giá trị $x \mapsto 3^x \bmod 17$:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $3^x \bmod 17$ | 1 | 3 | 9 | 10 | 13 | 5 | 15 | 11 | 16 | 14 | 8 | 7 | 4 | 12 | 2 | 6 |

Nhìn vào hàng dưới ($1, 3, 9, 10, 13, 5, \dots$), giá trị $h$ nhảy ngẫu nhiên giữa lớn và nhỏ, không có quy luật đơn điệu nào để dò $x$.
</div>

## Ứng dụng

- **Trao đổi khoá Diffie–Hellman & X25519:** Bảo mật của hầu hết kết nối TLS 1.3 trên Internet dựa trên độ khó của DLP (cùng các giả thiết CDH/DDH liên quan) trên đường cong Elliptic hoặc nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$.
- **Chữ ký số Schnorr, DSA và EdDSA:** Khoá công khai là $Y = g^x$ và khoá bí mật là $x = \log_g Y$.
- **Hàm băm Pedersen & Cam kết (Pedersen Commitment):** Dùng $C = g^m h^r$ có tính chất đồng cấu cộng và ẩn thông tin tuyệt đối dưới giả thiết DLP.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Sử dụng bảng $3^x \bmod 17$ ở Ví dụ 1, tìm $\log_3 12 \pmod{17}$ và $\log_3 8 \pmod{17}$.

<details markdown="1">
<summary>Đáp án</summary>

Tra bảng: $3^{13} \equiv 12 \pmod{17} \implies \log_3 12 = 13$, và $3^{10} \equiv 8 \pmod{17} \implies \log_3 8 = 10$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao bài toán "tìm $x$ sao cho $g \cdot x \equiv h \pmod p$" (bài toán **nhân** trong nhóm cộng $\mathbb{Z}_p$) lại **cực kỳ dễ** (giải trong $O(\log p)$), còn "tìm $x$ sao cho $g^x \equiv h \pmod p$" (DLP trong nhóm nhân) lại **khó**?

<details markdown="1">
<summary>Đáp án</summary>

Trong nhóm cộng $(\mathbb{Z}_p, +)$, phép "luỹ thừa $x$ lần" chính là phép nhân $x \cdot g \equiv h \pmod p$, giải ngay bằng thuật toán Euclid mở rộng: $x \equiv h \cdot g^{-1} \pmod p$ trong $O(\log p)$! Trái lại, trong nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$, không có phép toán "chia mũ" tương ứng nhanh như Euclid mở rộng.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh quy tắc cộng của logarit rời rạc: nếu $g$ có bậc $q$, thì với mọi $h_1, h_2 \in \langle g \rangle$:
$$\log_g(h_1 \cdot h_2) \equiv \log_g(h_1) + \log_g(h_2) \pmod q.$$

<details markdown="1">
<summary>Đáp án</summary>

Đặt $x_1 = \log_g(h_1)$ và $x_2 = \log_g(h_2)$, tức $h_1 = g^{x_1}$ và $h_2 = g^{x_2}$. Khi đó $h_1 \cdot h_2 = g^{x_1} \cdot g^{x_2} = g^{x_1 + x_2} = g^{(x_1 + x_2) \bmod q}$ (vì $g^q = 1$). Do tính duy nhất của số mũ modulo $q$, suy ra $\log_g(h_1 \cdot h_2) \equiv x_1 + x_2 \pmod q$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Định lý Shoup (1997) chứng minh mọi thuật toán **nhóm tổng quát** (chỉ coi nhóm $G$ như hộp đen) giải DLP đều cần ít nhất $\Omega(\sqrt{q})$ bước. Vậy tại sao với $(\mathbb{Z}/p\mathbb{Z})^\times$, chuẩn an toàn lại bắt buộc $p$ phải dài tới **2048–3072 bit** thay vì chỉ cần $256$ bit (vốn đã đủ $\sqrt{2^{256}} = 2^{128}$)?

<details markdown="1">
<summary>Đáp án</summary>

Vì $(\mathbb{Z}/p\mathbb{Z})^\times$ **không** phải nhóm hộp đen: kẻ tấn công khai thác được biểu diễn số nguyên bên trong qua thuật toán **Index Calculus / Number Field Sieve (NFS)** đạt độ phức tạp dưới hàm mũ $L_p[1/3]$, làm $p = 256$ bit bị phá trong vài mili-giây! Chỉ các nhóm không có Index Calculus hữu hiệu như Đường cong Elliptic mới dùng kích thước $256$ bit cho mức an toàn $128$ bit.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **Thuật toán Shor (1994)** trên máy tính lượng tử: tại sao máy tính lượng tử đủ lớn có thể giải DLP trên cả $(\mathbb{Z}/p\mathbb{Z})^\times$ lẫn Đường cong Elliptic trong thời gian đa thức $O(\log^3 q)$, buộc thế giới phải chuyển sang Mật mã Hậu lượng tử?

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm tra lại toàn bộ bảng $3^x \bmod 17$ cho $x = 0, \dots, 15$ và kiểm chứng quy tắc cộng logarit cho $h_1 = 10$ và $h_2 = 11$.

<details markdown="1">
<summary>Đáp án</summary>

$\log_3(10) = 3$, $\log_3(11) = 7$, và $10 \times 11 \equiv 8 \pmod{17}$ có $\log_3(8) = 10 = 3 + 7 \pmod{16}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Bài toán Logarit rời rạc (DLP) yêu cầu tìm $x \in \mathbb{Z}_q$ từ $h = g^x$ trong nhóm cyclic $G = \langle g \rangle$.
- Nhờ phép chia lấy dư, $x \mapsto g^x$ mất tính đơn điệu và trở thành hàm một chiều ứng viên.
- Mọi thuật toán hộp đen cần $\Omega(\sqrt{q})$ bước, nhưng $(\mathbb{Z}/p\mathbb{Z})^\times$ còn chịu thêm các thuật toán khai thác cấu trúc số như Index Calculus.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.
- V. Shoup. "Lower Bounds for Discrete Logarithms and Related Problems", *EUROCRYPT 1997*.

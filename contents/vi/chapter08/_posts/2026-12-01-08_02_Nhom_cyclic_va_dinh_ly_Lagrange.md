---
layout: post
title: "Nhóm cyclic, Định lý Lagrange và Cấu trúc (Z/nZ)*"
chapter: '08'
order: 2
lang: vi
categories:
- chapter08
excerpt: "Định nghĩa nhóm hữu hạn, bậc của phần tử, định lý Lagrange, nhóm cyclic và phần tử sinh của (Z/pZ)* làm nền tảng cho Diffie–Hellman và ElGamal."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- kiểm tra bốn tiên đề của một nhóm $(G, \cdot)$ và phân biệt nhóm giao hoán (Abel) với nhóm cyclic;
- phát biểu và vận dụng **Định lý Lagrange**: bậc của mọi nhóm con và mọi phần tử đều chia hết bậc của nhóm $\lvert G \rvert$;
- tìm phần tử sinh (primitive root) của nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$ và nhận biết nhóm con bậc nguyên tố $q$ trong mật mã Diffie–Hellman.

</div>

## Bài toán mở đầu

Trong trao đổi khoá Diffie–Hellman, Alice và Bob chọn một số nguyên tố $p$ và một phần tử sinh $g$, rồi trao đổi $g^a \bmod p$ và $g^b \bmod p$. Nhưng nếu chẳng may chọn nhầm $g = p - 1$ (chỉ sinh ra đúng 2 giá trị $\{1, p-1\}$!) hay chọn $g$ rơi vào một nhóm con quá nhỏ, kẻ tấn công chỉ cần thử vài giá trị là bẻ khoá ngay lập tức.

**Câu hỏi:** Cấu trúc đại số nào chi phối tập các số khả nghịch $(\mathbb{Z}/n\mathbb{Z})^\times$, và tại sao **Định lý Lagrange** lại quyết định kích thước nhóm con an toàn cho mật mã?

## Trực giác và Khám phá

Xét đồng hồ nhân modulo $7$: tập $(\mathbb{Z}/7\mathbb{Z})^\times = \{1, 2, 3, 4, 5, 6\}$ có 6 phần tử.
- Nếu xuất phát từ $g = 2$: $2^1=2, 2^2=4, 2^3=1 \pmod 7$ — chỉ quay vòng qua 3 phần tử $\{1, 2, 4\}$ (bậc 3).
- Nếu xuất phát từ $g = 3$: $3^1=3, 3^2=2, 3^3=6, 3^4=4, 3^5=5, 3^6=1 \pmod 7$ — đi qua **toàn bộ 6 phần tử**!
Ta thấy 3 và 6 đều là ước của $6 = \lvert (\mathbb{Z}/7\mathbb{Z})^\times \rvert$! Không bao giờ có phần tử nào có chu kỳ 4 hay 5 trong nhóm bậc 6 — đó chính là Định lý Lagrange.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhóm và Nhóm cyclic).** Tập $G$ cùng phép toán hai ngôi $\cdot$ là một **nhóm** nếu thoả: (1) tính đóng; (2) kết hợp; (3) có phần tử đơn vị $e$; (4) mọi phần tử $a$ đều có nghịch đảo $a^{-1}$. Nhóm là **cyclic** nếu tồn tại **phần tử sinh** $g \in G$ sao cho $G = \langle g \rangle = \{g^k : k \in \mathbb{Z}\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Lagrange).** Nếu $G$ là nhóm hữu hạn và $H \le G$ là một nhóm con, thì $\lvert H \rvert$ luôn chia hết $\lvert G \rvert$. Hệ quả: với mọi phần tử $a \in G$, bậc $\operatorname{ord}(a) = \min\{k \ge 1 : a^k = e\}$ chia hết $\lvert G \rvert$, và luôn có $a^{\lvert G \rvert} = e$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Cấu trúc cyclic của $(\mathbb{Z}/p\mathbb{Z})^\times$ — Gauss).** Với mọi số nguyên tố $p$, nhóm nhân $(\mathbb{Z}/p\mathbb{Z})^\times$ có bậc $p - 1$ **luôn là nhóm cyclic**, và có đúng $\varphi(p - 1)$ phần tử sinh (căn nguyên thủy modulo $p$).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân rã nhóm con trong $(\mathbb{Z}/11\mathbb{Z})^\times$).** Nhóm $(\mathbb{Z}/11\mathbb{Z})^\times$ có bậc $10 = 2 \times 5$. Theo Định lý Lagrange, bậc của mọi phần tử chỉ có thể là $1, 2, 5,$ hoặc $10$:
- $\operatorname{ord}(1) = 1$, $\operatorname{ord}(10) = 2$ (vì $10 \equiv -1$).
- $2^1=2, 2^2=4, 2^3=8, 2^4=5, 2^5=10, \dots, 2^{10}=1 \implies \operatorname{ord}(2) = 10$ ($g=2$ là phần tử sinh).
- Lấy $h = 2^2 = 4$: $4^1=4, 4^2=5, 4^3=9, 4^4=3, 4^5=1 \implies \langle 4 \rangle = \{1, 3, 4, 5, 9\}$ là nhóm con bậc nguyên tố $q = 5$!
</div>

## Ứng dụng

- **Nhóm nguyên tố an toàn (Safe Prime $p = 2q + 1$) trong Diffie–Hellman:** Chọn $p = 2q + 1$ ($q$ nguyên tố) giúp bậc của $(\mathbb{Z}/p\mathbb{Z})^\times$ là $2q$, chỉ có các nhóm con tầm thường bậc $1, 2, q, 2q$. Bình phương một phần tử bất kỳ (khác $\pm 1$) sẽ rơi thẳng vào nhóm con bậc nguyên tố $q$ miễn nhiễm tấn công nhóm con nhỏ (small-subgroup attack)!
- **Mật mã Đường cong Elliptic (ECC):** Điểm trên đường cong $E(\mathbb{F}_p)$ cũng lập thành một nhóm Abel hữu hạn; người ta chọn nhóm con bậc nguyên tố $q$ (với $q \approx 2^{256}$) để bài toán logarit rời rạc đạt độ khó $2^{128}$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tìm bậc của $3$ và $5$ trong nhóm $(\mathbb{Z}/13\mathbb{Z})^\times$. Phần tử nào là phần tử sinh của $(\mathbb{Z}/13\mathbb{Z})^\times$?

<details markdown="1">
<summary>Đáp án</summary>

Nhóm có bậc $12$. Với $3$: $3^1=3, 3^2=9, 3^3=1 \implies \operatorname{ord}(3) = 3$. Với $2$: $2^6 = 64 \equiv 12 \equiv -1 \pmod{13}$ và $2^4 = 16 \equiv 3 \ne 1$, nên $\operatorname{ord}(2) = 12$ ($2$ là phần tử sinh). Với $5$: $5^2=12\equiv -1 \implies \operatorname{ord}(5)=4$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao $(\mathbb{Z}/8\mathbb{Z})^\times = \{1, 3, 5, 7\}$ lại **không** phải là nhóm cyclic, dù $(\mathbb{Z}/p\mathbb{Z})^\times$ luôn cyclic với $p$ nguyên tố?

<details markdown="1">
<summary>Đáp án</summary>

Tính bình phương mọi phần tử modulo $8$: $1^2 \equiv 1$, $3^2 = 9 \equiv 1$, $5^2 = 25 \equiv 1$, $7^2 = 49 \equiv 1 \pmod 8$. Mọi phần tử khác $1$ đều có bậc $2$, không có phần tử nào có bậc $4$! Thực tế $(\mathbb{Z}/8\mathbb{Z})^\times \cong \mathbb{Z}_2 \times \mathbb{Z}_2$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng trong một nhóm cyclic bậc nguyên tố $q$, **mọi** phần tử khác phần tử đơn vị $e$ đều là phần tử sinh của toàn nhóm.

<details markdown="1">
<summary>Đáp án</summary>

Lấy bất kỳ $a \in G$ với $a \ne e$. Theo Định lý Lagrange, $\operatorname{ord}(a) \mid q$. Vì $q$ là số nguyên tố nên $\operatorname{ord}(a) \in \{1, q\}$. Do $a \ne e$, $\operatorname{ord}(a) \ne 1$, suy ra $\operatorname{ord}(a) = q$, tức $\langle a \rangle = G$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Cho $p = 2q + 1$ với $q$ là số nguyên tố lớn. Trong giao thức Diffie–Hellman trên $(\mathbb{Z}/p\mathbb{Z})^\times$, tại sao chuẩn hiện đại khuyên làm việc trên nhóm con bậc $q$ (chọn $g$ có bậc $q$) thay vì dùng phần tử sinh bậc $2q$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu dùng phần tử sinh $g$ bậc $2q$, bit thấp nhất của khoá bí mật $a$ (tức $a \bmod 2$) sẽ bị lộ ngay lập tức bằng cách kiểm tra $(g^a)^q \equiv (-1)^a \pmod p$ (ký hiệu Legendre)! Ngược lại, trong nhóm con bậc nguyên tố $q$, không tồn tại nhóm con thực sự khác tầm thường và bài toán quyết định Diffie–Hellman (DDH) được tin là khó.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **tấn công Pohlig–Hellman**: thuật toán giải bài toán logarit rời rạc $g^x \equiv h \pmod p$ trong thời gian tỉ lệ với $\sqrt{q_{\max}}$, trong đó $q_{\max}$ là ước nguyên tố lớn nhất của $p - 1$.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm tra tổng số phần tử sinh của $(\mathbb{Z}/17\mathbb{Z})^\times$ và đối chiếu với giá trị $\varphi(16)$.

<details markdown="1">
<summary>Đáp án</summary>

$\varphi(16) = 8$, đúng bằng 8 phần tử sinh trong $(\mathbb{Z}/17\mathbb{Z})^\times$: $\{3, 5, 6, 7, 10, 11, 12, 14\}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Nhóm là cấu trúc có tính đóng, kết hợp, phần tử đơn vị và nghịch đảo.
- Định lý Lagrange: bậc mọi phần tử chia hết bậc nhóm $\lvert G \rvert$, nên $a^{\lvert G \rvert} = e$.
- $(\mathbb{Z}/p\mathbb{Z})^\times$ luôn cyclic bậc $p - 1$, và mật mã khoá công khai thường chọn nhóm con bậc nguyên tố $q$ để tránh lộ bit chẵn lẻ và tấn công nhóm con nhỏ.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chương 6–7.

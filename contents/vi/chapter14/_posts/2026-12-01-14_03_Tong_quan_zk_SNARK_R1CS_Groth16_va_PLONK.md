---
layout: post
title: "Tổng quan zk-SNARK: R1CS, QAP, Groth16 và PLONK"
chapter: '14'
order: 3
lang: vi
categories:
- chapter14
excerpt: "Cách chuyển bài toán tính toán thành mạch số học, hệ ràng buộc bậc một (R1CS), đa thức QAP và so sánh thiết kế Groth16 với PLONK."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích ý nghĩa từng chữ trong **zk-SNARK** (Zero-Knowledge Succinct Non-Interactive Argument of Knowledge);
- biểu diễn một hàm đơn giản thành **mạch số học** và **hệ ràng buộc bậc một (R1CS)**;
- phân biệt thiết lập tin cậy (**trusted setup**) của **Groth16** và **PLONK**.

</div>

## Bài toán mở đầu

Giao thức Schnorr chỉ chứng minh được mệnh đề đại số cực gọn như $y = g^x$. Trong thực tế, một bản tổng hợp giao dịch (zk-rollup) lại muốn chứng minh: *"tôi đã chạy đúng $1000$ giao dịch hợp lệ, kiểm tra đủ $1000$ chữ ký và cập nhật đúng gốc Merkle mới"*, nhưng bằng chứng gửi lên blockchain chỉ nặng vài trăm byte và kiểm chứng mất chưa tới $5$ mili-giây. Công nghệ đó chính là **zk-SNARK**.

## Trực giác và Khám phá

Để một bộ kiểm tra yếu có thể kiểm tra một phép tính khổng lồ trong thời gian rất ngắn (**succinct**), ta không kiểm tra từng cổng một mà **mã hoá toàn bộ phép tính thành các đa thức**. Nhờ bổ đề Schwartz–Zippel, hai đa thức bậc $d$ khác nhau trên trường hữu hạn lớn $\mathbb{F}_p$ ($p \gg d$) hầu như không bao giờ nhận cùng giá trị tại một điểm ngẫu nhiên $\tau$. Vì thế, kiểm tra hàng triệu ràng buộc quy về kiểm tra **một đẳng thức đa thức tại một điểm duy nhất** $\tau$ (được che giấu trong song ánh cặp bilinear / cam kết đa thức).

## Định nghĩa và Kết quả chính

**zk-SNARK** là hệ lập luận thoả bốn thuộc tính:

- **Zero-Knowledge:** không lộ nhân chứng bí mật $w$.
- **Succinct:** kích thước bằng chứng và thời gian kiểm chứng nhỏ hơn rất nhiều (thường $O(1)$ hoặc $O(\log n)$) so với kích thước phép tính $n$.
- **Non-Interactive:** chỉ gồm một thông điệp bằng chứng duy nhất.
- **Argument of Knowledge:** kẻ chứng minh bị chặn đa thức không thể tạo bằng chứng hợp lệ nếu không thực sự biết $w$.

Đường ống **số học hoá (arithmetization)** cổ điển:

1. **Mạch số học (Arithmetic Circuit):** phân rã chương trình thành các cổng cộng/nhân trên trường hữu hạn $\mathbb{F}_p$.
2. **R1CS (Rank-1 Constraint System):** với vectơ biến $\mathbf{z} = (1, \text{inputs}, \text{witness})$, mỗi cổng nhân được viết thành một ràng buộc:

$$(\mathbf{a}_i \cdot \mathbf{z}) \cdot (\mathbf{b}_i \cdot \mathbf{z}) = (\mathbf{c}_i \cdot \mathbf{z}).$$

3. **QAP (Quadratic Arithmetic Program):** nội suy các cột của ba ma trận $A, B, C$ thành các đa thức $u_j(X), v_j(X), w_j(X)$ tại các điểm đánh giá $r_1, \dots, r_m$, rồi định nghĩa đa thức triệt tiêu $t(X) = \prod_{i=1}^m (X - r_i)$. Khi đó $\mathbf{z}$ thoả mọi ràng buộc khi và chỉ khi $t(X)$ chia hết cho:

$$p(X) = \left(\sum_j z_j u_j(X)\right)\left(\sum_j z_j v_j(X)\right) - \sum_j z_j w_j(X).$$

4. **Cam kết và kiểm chứng:**

| Hệ chứng minh | Biểu diễn | Thiết lập tin cậy (Trusted Setup) | Kích thước bằng chứng | Tốc độ kiểm chứng |
| :--- | :--- | :--- | :--- | :--- |
| **Groth16** | R1CS / QAP | Riêng cho **từng mạch** (circuit-specific) | Rất nhỏ ($\sim 128$–$200$ byte, $3$ điểm nhóm) | Rất nhanh ($3$ pairings) |
| **PLONK** | PLONKish / gates + copy | **Phổ quát và cập nhật được** (universal SRS) | Trung bình ($\sim 400$–$800$ byte) | Nhanh (KZG commitments) |
| **STARK** | AIR (đại số chuyển trạng thái) | **Không cần** (transparent) | Lớn ($50$–$200$ KB) | Khá nhanh, hậu lượng tử |

## Ví dụ minh hoạ và Tính toán

Chuyển phương trình $f(x) = x^3 + x + 5 = y$ sang R1CS. Ta đặt hai biến trung gian $v_1 = x \cdot x$ và $v_2 = v_1 \cdot x$. Vectơ biến là $\mathbf{z} = (1, x, y, v_1, v_2)$. Ba ràng buộc bậc một:

- Ràng buộc 1 ($x \cdot x = v_1$): $\mathbf{a}_1 = (0,1,0,0,0)$, $\mathbf{b}_1 = (0,1,0,0,0)$, $\mathbf{c}_1 = (0,0,0,1,0)$.
- Ràng buộc 2 ($v_1 \cdot x = v_2$): $\mathbf{a}_2 = (0,0,0,1,0)$, $\mathbf{b}_2 = (0,1,0,0,0)$, $\mathbf{c}_2 = (0,0,0,0,1)$.
- Ràng buộc 3 ($(v_2 + x + 5) \cdot 1 = y$): $\mathbf{a}_3 = (5,1,0,0,1)$, $\mathbf{b}_3 = (1,0,0,0,0)$, $\mathbf{c}_3 = (0,0,1,0,0)$.

Với $x = 3$: $v_1 = 9, v_2 = 27, y = 35$, cả ba tích đều khớp: $3\cdot 3 = 9$, $9\cdot 3 = 27$, $(27+3+5)\cdot 1 = 35$.

## Ứng dụng

zk-SNARK được dùng trong **Zcash** (ẩn người gửi, người nhận và số tiền), các **zk-rollup** của Ethereum (zkSync, Scroll, Starknet) giúp tăng thông lượng giao dịch hàng chục lần, và **zkML** (chứng minh kết quả suy luận mô hình AI đúng mà không lộ trọng số mô hình).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Kiểm chứng vectơ $\mathbf{z} = (1, 2, 15, 4, 8)$ có thoả $3$ ràng buộc R1CS của ví dụ $x^3 + x + 5 = y$ hay không.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Ràng buộc 1: $2 \cdot 2 = 4$ (đúng). Ràng buộc 2: $4 \cdot 2 = 8$ (đúng). Ràng buộc 3: $(8 + 2 + 5) \cdot 1 = 15$ (đúng). Do đó $\mathbf{z}$ hợp lệ.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Viết hệ R1CS cho biểu thức $x \cdot (x - 1) = 0$ (ràng buộc biến nhị phân $x \in \{0, 1\}$) với $\mathbf{z} = (1, x)$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Chỉ cần $1$ ràng buộc: $\mathbf{a} = (0, 1)$, $\mathbf{b} = (-1, 1)$, $\mathbf{c} = (0, 0)$. Kiểm tra: $(x)(x - 1) = 0$ chỉ có nghiệm $x = 0$ hoặc $x = 1$ trên trường hữu hạn.
</details>

### Bậc 3: Phân tích

Vì sao nếu kẻ xấu biết được giá trị bí mật **toxic waste** $\tau$ trong bước thiết lập tin cậy của Groth16 thì hệ thống mất hoàn toàn tính đúng đắn?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Kẻ biết $\tau$ có thể đánh giá trực tiếp các đa thức tại $\tau$ và dựng $h(\tau) = p(\tau)/t(\tau)$ ngay cả khi $t(X)$ không chia hết cho $p(X)$, từ đó tạo bằng chứng giả cho các mệnh đề sai (ví dụ tự đúc tiền vô hạn).
</details>

### Bậc 4: Lập trình / Thực hành

Viết đoạn mã Python nhỏ kiểm tra đẳng thức chia hết $p(X) = h(X) \cdot t(X)$ tại $x = 3$ trên $\mathbb{F}_{97}$ cho $3$ ràng buộc R1CS bằng cách nội suy Lagrange.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Chọn $r_1 = 1, r_2 = 2, r_3 = 3$ nên $t(X) = (X-1)(X-2)(X-3)$. Khi $\mathbf{z}$ hợp lệ, $p(1) = p(2) = p(3) = 0 \pmod{97}$, nên theo định lý Bézout, $t(X)$ chia hết cho $p(X)$.
</details>

### Bậc 5: Khám phá mở rộng

So sánh **cam kết đa thức KZG** (dùng pairing, cần trusted setup) với **FRI** (dùng hàm băm, dùng trong STARK, không cần trusted setup) về kích thước bằng chứng, độ phức tạp tính toán và tính an toàn hậu lượng tử.

**Luyện tập thêm.**

1. Vì sao các phép toán bit như `XOR` hoặc `SHA-256` thường tốn rất nhiều ràng buộc R1CS so với hàm băm đại số như Poseidon?
2. Giải thích vì sao một buổi "ceremony" nhiều người (MPC trusted setup) chỉ cần **một người duy nhất trung thực** xoá $\tau_i$ là an toàn.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường ống zk-SNARK biến phép tính thành **mạch số học $\to$ R1CS $\to$ QAP**, chuyển hàng triệu phép kiểm tra thành một đẳng thức đa thức $t(X) \mid p(X)$.
- **Groth16** có bằng chứng nhỏ nhất nhưng cần trusted setup riêng cho từng mạch; **PLONK** dùng setup phổ quát cập nhật được.
- **STARK** bỏ qua trusted setup nhờ FRI và hàm băm, đổi lại kích thước bằng chứng lớn hơn.

</div>

## Tài liệu tham khảo

- Groth, J. (2016). *On the Size of Pairing-Based Non-interactive Arguments*. EUROCRYPT.
- Gabizon, A., Williamson, Z. J., & Ciobotaru, O. (2019). *PLONK: Permutations over Lagrange-bases for Oecumenical Noninteractive arguments of Knowledge*. ePrint.
- Buterin, V. *Quadratic Arithmetic Programs: from Zero to Hero*.

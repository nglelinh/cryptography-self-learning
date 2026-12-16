---
layout: post
title: "Thanh ghi dịch LFSR và thuật toán Berlekamp–Massey"
chapter: '04'
order: 2
lang: vi
categories:
- chapter04
excerpt: "LFSR sinh dãy bit chu kỳ cực đại trên GF(2) bằng phần cứng cực nhỏ, nhưng tính tuyến tính khiến chỉ cần 2L bit dòng khoá là thuật toán Berlekamp–Massey khôi phục toàn bộ đa thức phản hồi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết hệ thức truy hồi và đa thức kết nối trên $\mathbb{F}_2$ của một thanh ghi dịch phản hồi tuyến tính (LFSR) bậc $L$;
- giải thích điều kiện đa thức nguyên thuỷ để LFSR đạt chu kỳ cực đại $2^L - 1$;
- chứng minh chỉ cần $2L$ bit dòng khoá liên tiếp là khôi phục được toàn bộ hệ số phản hồi bằng hệ phương trình tuyến tính hoặc thuật toán Berlekamp–Massey trong thời gian $O(L^2)$;
- nêu lý do LFSR đơn lẻ không an toàn làm mã dòng và cách kết hợp phi tuyến để khắc phục.

</div>

## Bài toán mở đầu

Trong thiết kế mạch phần cứng (như điện thoại di động thế hệ đầu hoặc bộ phát tín hiệu vệ tinh), số cổng logic rất hạn chế. Một thanh ghi dịch $L$ bit kèm vài cổng XOR có thể chạy ở tốc độ hàng gigahertz và sinh ra dãy bit có chu kỳ cực dài $2^L - 1$, vượt qua nhiều phép thử thống kê cơ bản như đếm tỷ lệ bit 0 và bit 1.

**Câu hỏi:** Nếu một thanh ghi dịch dài $L = 128$ bit có chu kỳ $2^{128} - 1 \approx 3{,}4 \times 10^{38}$ bit, tại sao kẻ tấn công biết bản rõ chỉ cần đúng $256$ bit dòng khoá (32 byte) là đoán chính xác toàn bộ phần còn lại?

## Trực giác và Khám phá

Một **thanh ghi dịch phản hồi tuyến tính** (Linear Feedback Shift Register — LFSR) bậc $L$ lưu trạng thái hiện tại gồm $L$ bit $(s_{t-L}, \dots, s_{t-1})$. Ở mỗi nhịp đồng hồ, bit đầu ra mới được tính bằng tổng XOR của một số vị trí trích (tap) cố định trong thanh ghi, rồi toàn bộ thanh ghi dịch sang một bước.

Điểm chí tử của LFSR nằm ở đúng chữ **tuyến tính**: mọi bit đầu ra sau thời điểm $L$ đều là tổ hợp tuyến tính trên trường $\mathbb{F}_2$ của $L$ bit trước đó. Khi kẻ tấn công có $2L$ bit dòng khoá liên tiếp (ví dụ qua 32 byte tiêu đề gói tin quen thuộc), mỗi bit từ vị trí $L$ đến $2L - 1$ tạo ra một phương trình tuyến tính theo $L$ ẩn là các hệ số trích $(c_1, \dots, c_L)$. Giải hệ $L$ phương trình $L$ ẩn trên $\mathbb{F}_2$ (hoặc dùng thuật toán Berlekamp–Massey nhanh hơn) sẽ phơi bày toàn bộ cấu trúc thanh ghi.

{% include interactive-frame.html path="interactives/chapter04/stream_cipher_lab.html" title="Minh hoạ: LFSR, Berlekamp–Massey và ChaCha20 Quarter-Round" description="Chọn đa thức kết nối trên GF(2), sinh dãy bit LFSR và quan sát Berlekamp–Massey khôi phục đa thức từ 2L bit đầu." height="760px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (LFSR trên $\mathbb{F}_2$ và đa thức kết nối).** Một LFSR bậc $L$ trên $\mathbb{F}_2$ với các hệ số phản hồi $c_1, \dots, c_L \in \{0, 1\}$ ($c_L = 1$) và trạng thái ban đầu $(s_0, \dots, s_{L-1}) \in \mathbb{F}_2^L$ sinh dãy bit vô hạn $(s_t)_{t \ge 0}$ theo hệ thức truy hồi:

$$s_t = \sum_{j=1}^{L} c_j s_{t-j} \pmod 2 \qquad (\forall\, t \ge L).$$

**Đa thức kết nối** (connection polynomial) của LFSR là $C(D) = 1 + c_1 D + c_2 D^2 + \dots + c_L D^L \in \mathbb{F}_2[D]$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Chu kỳ cực đại của LFSR).** Một LFSR bậc $L$ trên $\mathbb{F}_2$ với trạng thái ban đầu khác $0^L$ có chu kỳ không vượt quá $2^L - 1$. Chu kỳ đạt cực đại $2^L - 1$ (dãy-$m$) khi và chỉ khi đa thức kết nối $C(D)$ là **đa thức nguyên thuỷ** bậc $L$ trên $\mathbb{F}_2$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Thanh ghi có đúng $2^L$ trạng thái. Nếu rơi vào trạng thái $0^L$, thanh ghi sẽ kẹt ở $0^L$ mãi mãi, nên mọi chu kỳ khác không chứa tối đa $2^L - 1$ trạng thái. Khi $C(D)$ nguyên thuỷ trên $\mathbb{F}_2$, nghiệm $\alpha$ của $C(D)$ trong trường mở rộng $\mathbb{F}_{2^L}$ là phần tử sinh của nhóm nhân $\mathbb{F}_{2^L}^\times$ có cấp đúng bằng $2^L - 1$, kéo theo ma trận đồng hành (companion matrix) có cấp $2^L - 1$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Khôi phục LFSR từ $2L$ bit — Berlekamp 1968, Massey 1969).** Nếu dãy bit $(s_t)$ được sinh bởi một LFSR bậc $L$ và độ phức tạp tuyến tính bằng đúng $L$, thì từ $2L$ bit liên tiếp $s_0, \dots, s_{2L-1}$:

1. hệ $L$ phương trình tuyến tính $s_t = \sum_{j=1}^L c_j s_{t-j}$ ($t = L, \dots, 2L-1$) có nghiệm duy nhất $(c_1, \dots, c_L)$ trên $\mathbb{F}_2$ (giải bằng khử Gauss trong $O(L^3)$);
2. thuật toán **Berlekamp–Massey** tìm ra đúng độ phức tạp tuyến tính $L$ và đa thức kết nối tối tiểu $C(D)$ chỉ trong $O(L^2)$ phép toán bit.
</div>

<div class="textbook-statement" markdown="1">
**Nguyên lý an toàn.** Không bao giờ dùng một LFSR đơn lẻ làm dòng khoá mã hoá. Dù $L$ lớn đến đâu, LFSR luôn bị phá hoàn toàn bằng tấn công biết bản rõ (KPA) với chỉ $2L$ bit dữ liệu.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (LFSR bậc 4 và khôi phục Berlekamp–Massey — kiểm chứng bằng lab).** Xét đa thức nguyên thuỷ $C(D) = 1 + D^3 + D^4$ trên $\mathbb{F}_2$, tức $s_t = s_{t-3} \oplus s_{t-4}$, với trạng thái đầu $(s_0, s_1, s_2, s_3) = (1, 0, 0, 1)$:

- $s_4 = s_1 \oplus s_0 = 0 \oplus 1 = 1$,
- $s_5 = s_2 \oplus s_1 = 0 \oplus 0 = 0$,
- $s_6 = s_3 \oplus s_2 = 1 \oplus 0 = 1$,
- $s_7 = s_4 \oplus s_3 = 1 \oplus 1 = 0$.

16 bit đầu là `1001101011110001` (bit thứ 15 bằng bit thứ 0, chu kỳ đúng bằng $2^4 - 1 = 15$). Đưa đúng $2L = 8$ bit đầu `10011010` vào `berlekamp_massey` trong `labs/chapter04/lab04_lfsr_bm.py`, thuật toán trả về $L = 4$ và $C = [1, 0, 0, 1, 1]$, khôi phục chính xác 100% toàn bộ các bit tiếp theo.
</div>

~~~python
from lab04_lfsr_bm import lfsr_generate, lfsr_period, berlekamp_massey, predict_lfsr

bits = lfsr_generate([3, 4], [1, 0, 0, 1], 16)
assert "".join(map(str, bits)) == "1001101011110001"
assert lfsr_period([3, 4], [1, 0, 0, 1]) == 15
assert berlekamp_massey(bits[:8]) == (4, [1, 0, 0, 1, 1])
assert predict_lfsr(bits[:8], 8) == bits[8:]
~~~

## Ứng dụng

Dù LFSR đơn lẻ không an toàn về mặt mật mã, nó vẫn xuất hiện rộng rãi ở hai lĩnh vực:

- **Mã hoá có lớp phi tuyến:** kết hợp nhiều LFSR với hàm lọc phi tuyến (nonlinear filter) hoặc điều khiển nhịp đồng hồ bất đều (irregular clocking) như trong Trivium (chuẩn ISO/IEC 29192-3), SNOW 3G (mạng 3G/4G) hay ZUC (mạng 4G/5G).
- **Kỹ thuật truyền thông không cần mật mã:** mã kiểm tra lỗi vòng (CRC), trải phổ CDMA và bộ sinh tín hiệu thử nghiệm phần cứng (BIST) dùng chính đa thức nguyên thuỷ để có chu kỳ tối đa với chi phí vài cổng logic.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính 8 bit đầu của LFSR có $C(D) = 1 + D + D^4$ ($s_t = s_{t-1} \oplus s_{t-4}$) với trạng thái đầu $(1, 0, 1, 1)$.

<details markdown="1">
<summary>Đáp án</summary>

$s_4 = s_3 \oplus s_0 = 1 \oplus 1 = 0$; $s_5 = s_4 \oplus s_1 = 0 \oplus 0 = 0$; $s_6 = s_5 \oplus s_2 = 0 \oplus 1 = 1$; $s_7 = s_6 \oplus s_3 = 1 \oplus 1 = 0$. 8 bit đầu là `10110010`.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao một LFSR bậc $L$ với trạng thái đầu toàn số $0$ không bao giờ sinh ra dãy có chu kỳ $2^L - 1$?

<details markdown="1">
<summary>Đáp án</summary>

Mọi tổng XOR của các bit bằng $0$ đều bằng $0$, nên thanh ghi chỉ xuất ra dãy toàn $0$ với chu kỳ $1$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Cho 8 bit đầu của một LFSR bậc $L = 4$ là `10011010`. Hãy lập hệ 4 phương trình tuyến tính 4 ẩn $(c_1, c_2, c_3, c_4)$ trên $\mathbb{F}_2$ và giải tay để tìm lại $C(D)$.

<details markdown="1">
<summary>Đáp án</summary>

Với $t = 4, 5, 6, 7$:
(1) $c_1 s_3 + c_2 s_2 + c_3 s_1 + c_4 s_0 = s_4 \Rightarrow c_1 + c_4 = 1$;
(2) $c_1 s_4 + c_2 s_3 + c_3 s_2 + c_4 s_1 = s_5 \Rightarrow c_1 + c_2 = 0$;
(3) $c_1 s_5 + c_2 s_4 + c_3 s_3 + c_4 s_2 = s_6 \Rightarrow c_2 + c_3 = 1$;
(4) $c_1 s_6 + c_2 s_5 + c_3 s_4 + c_4 s_3 = s_7 \Rightarrow c_1 + c_3 + c_4 = 0$.
Từ (1) và (4) suy ra $c_3 = 1$. Từ (3) suy ra $c_2 = 0$. Từ (2) suy ra $c_1 = 0$. Từ (1) suy ra $c_4 = 1$. Vậy $C(D) = 1 + D^3 + D^4$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Một chuỗi bit ngẫu nhiên thật dài $N$ bit có độ phức tạp tuyến tính kỳ vọng khoảng $N/2$, trong khi một LFSR 16 bit dài $N = 1000$ bit có độ phức tạp tuyến tính đúng bằng $16$. Điều đó cho phép xây dựng bộ phân biệt PRG nào (như ở Bài 03.02)?

<details markdown="1">
<summary>Đáp án</summary>

Chạy Berlekamp–Massey trên chuỗi $N$ bit: nếu $L < N/4$ thì kết luận là đầu ra LFSR, ngược lại kết luận là chuỗi ngẫu nhiên thật. Bộ phân biệt này chạy trong $O(N^2)$ và đạt lợi thế gần bằng $1$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Nếu ta kết hợp hai LFSR có độ phức tạp tuyến tính $L_1, L_2$ bằng hàm tích phi tuyến $z_t = a_t \cdot b_t$ (cổng AND trên $\mathbb{F}_2$), độ phức tạp tuyến tính tăng lên tối đa $L_1 L_2$, nhưng phân bố bit đầu ra bị lệch ($\Pr[z_t = 1] = 1/4$). Hãy tìm hiểu cách bộ kết hợp Geffe ($z = a b \oplus (1 \oplus a) c$) cân bằng xác suất bit và xem nó có miễn nhiễm với tấn công tương quan (correlation attack) hay không.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- LFSR bậc $L$ trên $\mathbb{F}_2$ đạt chu kỳ cực đại $2^L - 1$ khi và chỉ khi đa thức kết nối $C(D)$ là đa thức nguyên thuỷ.
- Vì tính tuyến tính, chỉ cần $2L$ bit dòng khoá là khử Gauss ($O(L^3)$) hoặc Berlekamp–Massey ($O(L^2)$) khôi phục hoàn toàn đa thức phản hồi.
- LFSR đơn lẻ không an toàn làm mã dòng; các hệ mật thực tế phải bổ sung lớp phi tuyến mạnh hoặc chuyển sang kiến trúc ARX.

</div>

## Tài liệu tham khảo

- J. L. Massey. "Shift-Register Synthesis and BCH Decoding". *IEEE Transactions on Information Theory* 15(1), 1969.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chương 2.
- A. J. Menezes, P. C. van Oorschot, S. A. Vanstone. *Handbook of Applied Cryptography*, CRC Press, 1996, Chương 6.

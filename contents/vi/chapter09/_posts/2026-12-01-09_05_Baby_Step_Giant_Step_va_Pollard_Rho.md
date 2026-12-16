---
layout: post
title: "Thuật toán giải DLP tổng quát: Baby-Step Giant-Step và Pollard's Rho"
chapter: '09'
order: 5
lang: vi
categories:
- chapter09
excerpt: "Thuật toán gặp nhau ở giữa Baby-Step Giant-Step của Shanks trong O(√q) thời gian & bộ nhớ, và thuật toán Pollard's Rho dùng rùa–thỏ Floyd giảm bộ nhớ xuống O(1)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- cài đặt **Baby-Step Giant-Step (BSGS)** của Shanks giải DLP trong $O(\sqrt{q})$ thời gian và $O(\sqrt{q})$ bộ nhớ;
- giải thích cách **Pollard's Rho** kết hợp bước nhảy giả ngẫu nhiên với phát hiện chu trình Floyd (rùa và thỏ) để đạt cùng tốc độ $O(\sqrt{q})$ nhưng chỉ tốn **$O(1)$ bộ nhớ**;
- lý giải vì sao muốn đạt $128$ bit an toàn trước BSGS/Rho, bậc nhóm nguyên tố $q$ phải dài ít nhất **$256$ bit**.

</div>

## Bài toán mở đầu

Cho nhóm bậc nguyên tố $q = 2^{256}$: vét cạn $x \in \{0, \dots, q-1\}$ mất $2^{256}$ bước (bất khả thi). Nhưng liệu có thuật toán hộp đen nào cắt giảm thời gian xuống căn bậc hai $O(\sqrt{q}) = 2^{128}$ không? Câu trả lời là **Có**: hai thuật toán kinh điển **Baby-Step Giant-Step** và **Pollard's Rho** đạt chính xác giới hạn dưới tối ưu $\Omega(\sqrt{q})$ của Shoup!

**Câu hỏi:** Hai thuật toán này cắt giảm độ phức tạp giải logarit rời rạc từ $O(q)$ xuống $O(\sqrt{q})$ như thế nào, và tại sao trên thực tế kẻ tấn công lại chọn Pollard's Rho thay vì BSGS?

## Trực giác và Khám phá

- **Baby-Step Giant-Step (Gặp nhau ở giữa — Meet-in-the-Middle):** Đặt $m = \lceil \sqrt{q} \rceil$ và viết $x = i \cdot m + j$ với $0 \le i, j < m$. Khi đó:
  $$g^x = h \iff g^{i m + j} = h \iff h \cdot (g^{-m})^i = g^j!$$
  Ta chỉ cần tính trước bảng băm $m$ giá trị $g^j$ (Baby steps), rồi bước từng bước lớn $m$ bằng cách nhân với $g^{-m}$ (Giant steps) cho đến khi đụng một giá trị trong bảng!
- **Pollard's Rho (Nghịch lý sinh nhật + Rùa & Thỏ):** Bảng băm $\sqrt{q}$ phần tử tốn quá nhiều RAM ($2^{128}$ byte là không tưởng!). Pollard's Rho đi lang thang giả ngẫu nhiên trên $G$ với $x_k = g^{a_k} h^{b_k}$. Theo nghịch lý sinh nhật, sau $O(\sqrt{q})$ bước chắc chắn xảy ra va chạm $x_k = x_{2k}$ (tìm bằng thuật toán rùa–thỏ Floyd chỉ dùng 2 con trỏ, bộ nhớ $O(1)$!), suy ra $g^{a_k} h^{b_k} = g^{a_{2k}} h^{b_{2k}} \implies x \equiv (a_{2k} - a_k)(b_k - b_{2k})^{-1} \pmod q$!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Độ phức tạp BSGS & Pollard's Rho).** Cho nhóm cyclic $G = \langle g \rangle$ bậc $q$:
1. **BSGS (Shanks 1971):** Giải DLP tất định trong thời gian $O(\sqrt{q})$ và bộ nhớ $O(\sqrt{q})$.
2. **Pollard's Rho (1978):** Giải DLP kỳ vọng trong thời gian $O(\sqrt{\pi q / 2}) \approx 1.25\sqrt{q}$ và bộ nhớ **$O(1)$**.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc định kích thước nhóm ECC / Schnorr.** Vì BSGS và Pollard's Rho chạy được trên **mọi** nhóm cyclic kể cả Đường cong Elliptic, để đạt mức an toàn $k$ bit ($2^k$ phép toán), bậc nhóm con nguyên tố $q$ bắt buộc phải có độ dài ít nhất **$2k$ bit** (tức $q \ge 2^{256}$ cho mức an toàn $128$ bit).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải $4^x \equiv 1823 \pmod{2039}$ bằng BSGS và Pollard's Rho).**
Trong `labs/chapter09/lab09_dlp_attacks.py` với $p = 2039$, $q = 1019$, $g = 4$:
- **BSGS:** Đặt $m = \lceil\sqrt{1019}\rceil = 32$. Lưu $32$ baby steps $4^0, 4^1, \dots, 4^{31} \bmod 2039$. Ở giant step $i = 22$, thấy $1823 \cdot (4^{-32})^{22} \bmod 2039$ trùng với baby step $j = 27 \implies x = 22 \times 32 + 27 = \mathbf{731}$!
- **Pollard's Rho:** Chia $G$ thành $3$ vùng theo $x \bmod 3$: nhân $x$ (bước $0$), nhân $g$ (bước $1$), nhân $h$ (bước $2$). Rùa $(x, a, b)$ và thỏ $(X, A, B)$ gặp nhau sau vài chục bước và cho ra ngay $x = 731$ mà không cần bảng băm!
</div>

## Ứng dụng

- **Song song hoá Pollard's Rho (van Oorschot–Wiener 1999):** Dùng kỹ thuật *Distinguished Points* (chỉ lưu các điểm kết thúc bằng nhiều bit `0` liên tiếp), hàng nghìn GPU có thể chạy độc lập tìm va chạm trên cùng một đồ thị để phá các đường cong Elliptic yếu (như kỷ lục phá bài toán ECC 112-bit trên PlayStation 3 và 114-bit trên GPU).
- **Chính xác hoá ngưỡng $2^{128}$:** Nhờ Pollard's Rho song song có chi phí $O(\sqrt{q} / N_{\text{cores}})$, các đường cong chuẩn như Curve25519 chọn $q \approx 2^{252}$ để ngay cả $10^9$ GPU chạy song song vẫn bất khả thi.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Dùng Baby-Step Giant-Step với $m = 4$ để giải $2^x \equiv 9 \pmod{13}$ (bậc nhóm $q = 12$).

<details markdown="1">
<summary>Đáp án</summary>

Baby steps ($j=0..3$): $2^0=1, 2^1=2, 2^2=4, 2^3=8 \pmod{13}$. Tính $2^{-4} \equiv 3^{-1} \equiv 9 \pmod{13}$ (vì $2^4=3$). Giant steps: $i=0 \to 9$; $i=1 \to 9 \cdot 9 = 81 \equiv 3$; $i=2 \to 3 \cdot 9 = 27 \equiv 1 = 2^0$! Khớp tại $i=2, j=0 \implies x = 2 \times 4 + 0 = 8$ (thử lại: $2^8 = 256 \equiv 9 \pmod{13}$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Một máy chủ có 64 GB RAM chạy BSGS phá khoá trên nhóm bậc $q \approx 2^{80}$. Tại sao BSGS **bị hết RAM (OOM)** trước khi kịp chạy xong, trong khi Pollard's Rho vẫn chạy bình thường?

<details markdown="1">
<summary>Đáp án</summary>

BSGS cần lưu $\sqrt{2^{80}} = 2^{40} \approx 1.1 \times 10^{12}$ mục vào bảng băm (mỗi mục ít nhất 16 byte $\implies$ khoảng $17{,}600$ GB RAM, vượt xa 64 GB!). Pollard's Rho chỉ giữ vài biến trạng thái $O(1)$ nên tốn chưa tới 1 KB RAM.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong Pollard's Rho, giả sử rùa và thỏ va chạm với $g^{a_1} h^{b_1} \equiv g^{a_2} h^{b_2} \pmod p$ (trong nhóm bậc nguyên tố $q$). Chứng minh rằng nếu $b_1 \not\equiv b_2 \pmod q$, ta luôn tìm được $x = \log_g h$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $h = g^x$ vào đẳng thức: $g^{a_1 + x b_1} = g^{a_2 + x b_2} \implies a_1 + x b_1 \equiv a_2 + x b_2 \pmod q \implies x (b_1 - b_2) \equiv a_2 - a_1 \pmod q$. Vì $q$ là số nguyên tố và $b_1 \not\equiv b_2 \pmod q$, $(b_1 - b_2)$ khả nghịch modulo $q$, nên $x \equiv (a_2 - a_1)(b_1 - b_2)^{-1} \pmod q$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao trong hàm bước nhảy Pollard's Rho ở `lab09_dlp_attacks.py`, ta phải có **ít nhất 3 nhánh** (nhân $g$, nhân $h$, bình phương $x^2$) chứ không chỉ dùng hai nhánh nhân $g$ và nhân $h$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu chỉ nhân với $g$ hoặc $h$, bước nhảy chỉ là phép cộng $x \mapsto x \cdot c$ (bước tuyến tính có chu kỳ rất dài, không có tính trộn ngẫu nhiên như phép bình phương $x \mapsto x^2$, dẫn đến xác suất va chạm sinh nhật giảm mạnh). Phép bình phương $x^2$ (tạo độ nhân đôi $(2a, 2b)$) giúp đồ thị trạng thái giống ánh xạ ngẫu nhiên hơn nhiều.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu thuật toán **Pollard's Kangaroo (Lambda)** giải DLP khi biết trước $x$ nằm trong một **khoảng hẹp** $[A, B]$ (chỉ mất $O(\sqrt{B - A})$ bước thay vì $O(\sqrt{q})$).

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_bsgs_and_pollard_rho()` trong `labs/chapter09/test_lab09.py` để xác nhận cả `baby_step_giant_step` lẫn `pollard_rho_dlog` đều tìm ra `secret = 731`.

<details markdown="1">
<summary>Đáp án</summary>

Cả hai hàm đều trả về `731`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Baby-Step Giant-Step (BSGS)** giải DLP tất định trong $O(\sqrt{q})$ thời gian và $O(\sqrt{q})$ bộ nhớ.
- **Pollard's Rho** đạt cùng thời gian $O(\sqrt{q})$ nhưng chỉ tốn **$O(1)$ bộ nhớ** nhờ nghịch lý sinh nhật và thuật toán rùa–thỏ Floyd.
- Để đạt $128$ bit an toàn trước BSGS/Rho, bậc nhóm nguyên tố $q$ phải dài ít nhất **$256$ bit**.

</div>

## Tài liệu tham khảo

- J. Pollard. "Monte Carlo Methods for Index Computation (mod p)", *Mathematics of Computation*, 1978.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 10.

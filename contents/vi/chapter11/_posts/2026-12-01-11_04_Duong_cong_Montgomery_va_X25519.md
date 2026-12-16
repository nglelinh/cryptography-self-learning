---
layout: post
title: "Đường cong Montgomery, Thang Montgomery và X25519"
chapter: '11'
order: 4
lang: vi
categories:
- chapter11
excerpt: "Dạng phương trình Montgomery By² = x³ + Ax² + x, thuật toán thang Montgomery chỉ dùng toạ độ x (x-only) chạy ở thời gian hằng, và giao thức trao đổi khoá X25519 (Curve25519) của Daniel J. Bernstein."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết phương trình đường cong Montgomery $B y^2 = x^3 + A x^2 + x$ và bộ tham số của **Curve25519** ($p = 2^{255} - 19$, $A = 486662$);
- giải thích cơ chế **thang Montgomery (Montgomery Ladder)** chỉ dùng toạ độ $x$ và luôn thực hiện số phép toán cố định ở mọi bước bit;
- hiểu lý do **X25519 (RFC 7748)** miễn nhiễm với Invalid Curve Attack, SPA và dễ triển khai an toàn hơn hẳn NIST P-256.

</div>

## Bài toán mở đầu

Trong Bài 2 và Bài 3, chúng ta thấy đường cong Weierstrass cổ điển đòi hỏi quá nhiều biện pháp phòng vệ phức tạp: kiểm tra điểm đầu vào ($y^2 = x^3 + ax + b$, nhóm con cấp $n$), tránh nhánh rẽ `if` trong Double-and-Add, và tránh điểm kỳ dị khi $P = Q$ hay $P = \mathcal{O}$. Năm 2006, Daniel J. Bernstein đặt câu hỏi: có thể thiết kế một đường cong sao cho **tất cả các bẫy triển khai đó tự động biến mất** ngay từ cấu trúc toán học không? Câu trả lời là **Curve25519 / X25519**.

**Câu hỏi:** Vì sao chỉ truyền duy nhất toạ độ $u = x$ ($32$ byte) lại đủ để thực hiện trao đổi khoá ECDH mà không cần $y$, và thang Montgomery đạt thời gian hằng như thế nào?

## Trực giác và Khám phá

1. **Chỉ dùng toạ độ $x$ ($x$-only arithmetic):** Trên đường cong Montgomery $B y^2 = x^3 + A x^2 + x$, cặp điểm $P$ và $-P$ có **cùng toạ độ $x$**. Nếu ta không cần phân biệt $P$ với $-P$ (vì trong ECDH, khoá chung cuối cùng cũng chỉ lấy toạ độ $x$!), Peter Montgomery (1987) chứng minh ta có thể tính $[k]P$ chỉ bằng hai điểm $(X_2 : Z_2)$ và $(X_3 : Z_3)$ luôn giữ bất biến hiệu $P_3 - P_2 = P_1$:
   - Nếu bit $k_i = 0$: cập nhật $(P_2, P_3) \leftarrow (2P_2,\; P_2 + P_3)$.
   - Nếu bit $k_i = 1$: cập nhật $(P_2, P_3) \leftarrow (P_2 + P_3,\; 2P_3)$.
   Ở **mọi bit** ($0$ hay $1$), ta luôn làm đúng **$1$ phép nhân đôi và $1$ phép cộng vi sai**, chỉ hoán đổi con trỏ bằng phép XOR `cswap` (không có nhánh rẽ `if`!) $\implies$ **miễn nhiễm tự nhiên với SPA / timing attack**.
2. **An toàn trước Invalid Curve Attack (Twist Security):** Với mọi giá trị $32$-byte $u \in \mathbb{F}_p$, điểm đó hoặc nằm trên Curve25519 (cấp $8 \cdot n_1$), hoặc nằm trên **đường cong xoắn bậc hai (quadratic twist)** của nó! Bernstein chọn $A = 486662$ sao cho **cả Curve25519 lẫn twist của nó đều có cấp $h \cdot n_{\text{lớn}}$ an toàn** ($\sim 2^{252}$), và thao tác **clamping** ép $3$ bit thấp của $d$ bằng $0$ (chia hết cho $8$) để loại bỏ hoàn toàn thành phần nhóm con nhỏ $h \in \{4, 8\}$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Curve25519 — RFC 7748).** Đường cong Montgomery trên trường nguyên tố $p = 2^{255} - 19$:

$$
y^2 = x^3 + 486662 x^2 + x \pmod{2^{255} - 19},
$$

điểm cơ sở $u_G = 9$, cấp nhóm $\#E(\mathbb{F}_p) = 8 \cdot n$ với $n = 2^{252} + 27742317777372353535851937790883648493$ (nguyên tố $253$-bit), và cấp của twist là $4 \cdot n'$ với $n'$ cũng là số nguyên tố $253$-bit.

</div>

<div class="textbook-statement" markdown="1">

**Thao tác Clamping của X25519 (với khoá bí mật $32$-byte $k$):**

1. Xoá $3$ bit thấp nhất (`k[0] &= 248`) $\implies k \equiv 0 \pmod 8$ (triệt tiêu nhóm con bậc $8$).
2. Xoá bit cao nhất (`k[31] &= 127`) và bật bit kế cao nhất (`k[31] |= 64`) $\implies k \in [2^{254},\; 2^{255}-8]$ (cố định độ dài bit cho thang Montgomery).

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kiểm chứng thang Montgomery trên đường cong đồ chơi).** Xét $p = 1009, A = 6$: $y^2 \equiv x^3 + 6x^2 + x \pmod{1009}$, $a_{24} = (6 - 2) \cdot 4^{-1} \bmod 1009 = 1$. Với $u = 5$, chạy hàm `montgomery_ladder_x(u=5, k, A=6, p=1009)` trong `labs/chapter11/lab11_ecc_core.py`:

- Tính $u_3 = \mathsf{Ladder}(5, 3)$, rồi tính $\mathsf{Ladder}(u_3, 2)$ cho kết quả khớp tuyệt đối với $\mathsf{Ladder}(5, 6)$ — xác nhận phép nhân vô hướng chỉ dùng toạ độ $x$ thoả mãn $[2]([3]P) = [6]P$ mà không hề cần toạ độ $y$.

</div>

## Ứng dụng

**X25519** hiện là thuật toán trao đổi khoá mặc định hàng đầu trong **TLS 1.3** (ưu tiên số 1 trên hầu hết trình duyệt và máy chủ), **WireGuard VPN**, giao thức **Signal**, **OpenSSH** (kết hợp hậu lượng tử `sntrup761x25519` hoặc `mlkem761x25519`), và **Noise Protocol Framework**. Kích thước khoá công khai và thông điệp trao đổi chỉ vỏn vẹn $32$ byte!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Số nguyên tố $p = 2^{255} - 19$ của Curve25519 có biểu diễn gần một luỹ thừa của $2$ rất đẹp. Hãy kiểm tra xem phép giảm modulo $p$ cho một số $510$-bit $T = T_{\text{hi}} \cdot 2^{255} + T_{\text{lo}}$ rút gọn thành biểu thức đơn giản nào modulo $p$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $2^{255} \equiv 19 \pmod{2^{255}-19}$, ta có $T \equiv 19 \cdot T_{\text{hi}} + T_{\text{lo}} \pmod p$ — chỉ cần dịch bit và nhân với $19$, nhanh hơn rất nhiều so với phép chia cho một số nguyên tố tuỳ ý!

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong X25519 ta **không cần** kiểm tra điểm công khai $u$ nhận từ đối phương có nằm trên Curve25519 hay không (miễn là không dùng $u$ tạo kết quả toàn byte `0`)?

<details markdown="1">
<summary>Đáp án</summary>

Vì mọi $u \in \mathbb{F}_p$ đều thuộc Curve25519 hoặc quadratic twist của nó, và cả hai đều được thiết kế với nhóm con nguyên tố lớn $\approx 2^{252}$ (twist-secure), đồng thời phép clamping nhân $k$ với bội của $8$ đã triệt tiêu các điểm bậc nhỏ $2, 4, 8$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng sau khi clamping, mọi khoá bí mật X25519 $k$ đều chia hết cho $8$ và thoả $2^{254} \le k < 2^{255}$.

<details markdown="1">
<summary>Đáp án</summary>

`k[0] &= 248` (`0b11111000`) đặt $3$ bit thấp nhất (bit $0, 1, 2$) về $0$, nên $8 \mid k$. Ở byte cao nhất `k[31]`: `& 127` (`0b01111111`) đặt bit $255$ về $0$ nên $k < 2^{255}$, còn `| 64` (`0b01000000`) đặt bit $254$ thành $1$ nên $k \ge 2^{254}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **X25519** và **ECDH NIST P-256** theo $3$ tiêu chí: thời gian hằng, nguy cơ đường cong không hợp lệ (invalid curve), và hỗ trợ phần cứng / chuẩn chính phủ.

<details markdown="1">
<summary>Đáp án</summary>

X25519 vượt trội về thời gian hằng tự nhiên (Montgomery ladder + không nhánh rẽ) và miễn nhiễm Invalid Curve Attack nhờ twist-security; ngược lại NIST P-256 bắt buộc kiểm tra điểm hợp lệ và khó viết thời gian hằng bằng C thuần, nhưng lại được FIPS 140-3 chứng nhận rộng rãi và có tập lệnh tăng tốc phần cứng trên nhiều chip doanh nghiệp.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu lý do X25519 luôn kiểm tra kết quả đầu ra shared secret có bằng toàn `0x00` hay không (all-zero check trong RFC 7748) và điều này liên quan gì đến các điểm bậc nhỏ ($1, 2, 4, 8$) trên Curve25519.

**Luyện tập thêm.** Đọc mã nguồn `montgomery_ladder_x` trong `labs/chapter11/lab11_ecc_core.py` và đếm số phép nhân/bình phương trên mỗi bit của $k$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường cong Montgomery và thang Montgomery cho phép nhân vô hướng chỉ dùng toạ độ $x$ trong thời gian hằng.
- Curve25519 ($p = 2^{255}-19, A = 486662$) an toàn trên cả đường cong chính lẫn twist, kết hợp clamping để chặn tấn công nhóm con nhỏ.
- X25519 là lựa chọn trao đổi khoá hàng đầu trong TLS 1.3, WireGuard và Signal.

</div>

## Tài liệu tham khảo

- D. J. Bernstein, *Curve25519: New Diffie-Hellman Speed Records*, PKC 2006.
- RFC 7748, *Elliptic Curves for Security*.

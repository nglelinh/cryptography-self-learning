---
layout: post
title: "Đường cong Twisted Edwards và Chữ ký Ed25519"
chapter: '11'
order: 6
lang: vi
categories:
- chapter11
excerpt: "Phương trình Twisted Edwards ax² + y² = 1 + dx²y², công thức cộng đầy đủ (complete addition law) không điểm ngoại lệ, và thiết kế EdDSA / Ed25519 (RFC 8032)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết phương trình đường cong **Twisted Edwards** $a x^2 + y^2 = 1 + d x^2 y^2$ và xác định phần tử trung hoà $(0, 1)$;
- giải thích ưu điểm của **công thức cộng đầy đủ (complete addition)** — cùng một công thức chạy cho cả $P + Q$, $P + P$ lẫn $P + (-P)$ mà không chia cho $0$;
- mô tả quy trình ký và xác minh của **Ed25519 (RFC 8032)** dựa trên chữ ký Schnorr tất định.

</div>

## Bài toán mở đầu

Ở đường cong Weierstrass ($y^2 = x^3 + ax + b$), phép cộng điểm có nhiều trường hợp ngoại lệ phải rẽ nhánh: $P = \mathcal{O}$, $P = -Q$, hoặc $P = Q$ (phải chuyển công thức tiếp tuyến). Các nhánh `if/else` đó vừa làm chậm thuật toán vừa mở cửa cho tấn công kênh kề. Liệu có dạng phương trình nào mà phép cộng hai điểm **luôn dùng đúng một công thức duy nhất cho mọi cặp điểm trên đường cong** không?

**Câu hỏi:** Đường cong Edwards xoắn đạt được công thức cộng đầy đủ như thế nào, và **Ed25519** khắc phục nhược điểm nào của ECDSA?

## Trực giác và Khám phá

1. **Ý tưởng của Harold Edwards (2007) & Bernstein–Lange:** Thay vì phương trình bất đối xứng Weierstrass, xét đường cong đối xứng dạng tròn $x^2 + y^2 = 1 + d x^2 y^2$ (hoặc dạng xoắn $a x^2 + y^2 = 1 + d x^2 y^2$ tương đương song hữu tỷ với Curve25519!).
2. **Công thức cộng thống nhất không bao giờ chia cho $0$:** Với phần tử đơn vị là $(0, 1)$ và điểm đối của $(x, y)$ là $(-x, y)$:

$$
(x_1, y_1) + (x_2, y_2) = \left(\frac{x_1 y_2 + y_1 x_2}{1 + d x_1 x_2 y_1 y_2},\; \frac{y_1 y_2 - a x_1 x_2}{1 - d x_1 x_2 y_1 y_2}\right).
$$

Nếu $a$ là thặng dư bậc hai modulo $p$ còn $d$ là **bất thặng dư bậc hai** modulo $p$, người ta chứng minh được hai mẫu số $1 \pm d x_1 x_2 y_1 y_2$ **không bao giờ bằng $0$** với mọi cặp điểm trên đường cong! Do đó một công thức duy nhất xử lý hết mọi phép cộng, nhân đôi và cộng phần tử đơn vị trong thời gian hằng.
3. **Ed25519 (EdDSA trên Edwards25519):** Kết hợp chữ ký **Schnorr** ($S = r + H(R, A, M) \cdot s \bmod \ell$, không cần phép nghịch đảo $k^{-1}$ hay $s^{-1}$ như ECDSA!) với sinh nonce tất định $r = H(\text{prefix}, M)$, cho chữ ký chỉ $64$ byte và tốc độ ký/xác minh nhanh vượt trội.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Edwards25519 — RFC 8032).** Trên $p = 2^{255}-19$, phương trình:

$$
-x^2 + y^2 \equiv 1 + d x^2 y^2 \pmod p, \qquad a = -1,\quad d = -\frac{121665}{121666} \bmod p.
$$

Vì $p \equiv 5 \pmod 8$, $-1$ là thặng dư bậc hai còn $d$ là bất thặng dư bậc hai $\implies$ công thức cộng **đầy đủ (complete)** trên toàn bộ $E(\mathbb{F}_p)$.

</div>

<div class="textbook-statement" markdown="1">

**Giao thức Ed25519 (Tóm tắt):**

1. **Sinh khoá:** Băm hạt giống $32$-byte $sk$ qua SHA-512 $\to (h_{\text{lo}}, \text{prefix})$. Clamp $h_{\text{lo}}$ thành số nguyên $s$, khoá công khai $A = [s]B$ (nén thành $32$ byte).
2. **Ký $(sk, A, M)$:**
   - Tính nonce tất định $r = \mathsf{SHA512}(\text{prefix} \parallel M) \bmod \ell$ và điểm $R = [r]B$.
   - Tính $k = \mathsf{SHA512}(R \parallel A \parallel M) \bmod \ell$ và $S = (r + k \cdot s) \bmod \ell$.
   - Xuất chữ ký $64$-byte $(R, S)$.
3. **Xác minh $(A, M, (R, S))$:** Kiểm tra $[8 \cdot S]B == [8]R + [8 \cdot k]A$ (nhân $8$ để triệt tiêu cofactor).

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kiểm tra phần tử trung hoà và phép cộng trên Twisted Edwards).** Với $(x_1, y_1)$ bất kỳ và phần tử trung hoà $(0, 1)$:

$$
x_3 = \frac{x_1 \cdot 1 + y_1 \cdot 0}{1 + d \cdot x_1 \cdot 0 \cdot y_1 \cdot 1} = x_1, \qquad y_3 = \frac{y_1 \cdot 1 - a \cdot x_1 \cdot 0}{1 - 0} = y_1.
$$

Kiểm tra cộng điểm đối $(-x_1, y_1)$: tử số của $x_3$ là $x_1 y_1 + y_1 (-x_1) = 0$, còn $y_3 = \frac{y_1^2 + a x_1^2}{1 - d(-x_1^2 y_1^2)} = \frac{1 + d x_1^2 y_1^2}{1 + d x_1^2 y_1^2} = 1$, cho đúng điểm đơn vị $(0, 1)$ mà không cần điểm ở vô cực $\mathcal{O}$!

</div>

## Ứng dụng

**Ed25519** là chuẩn chữ ký số mặc định được khuyên dùng hàng đầu hiện nay: dùng trong **OpenSSH** (`ssh-ed25519`), **TLS 1.3**, **Signal**, **WireGuard**, **Solana / Cardano / Polkadot**, **age encryption**, và ký commit Git (`ssh-keygen -t ed25519`). So với ECDSA P-256, Ed25519 nhanh hơn, khoá và chữ ký gọn ($32$ / $64$ byte), miễn nhiễm lỗi RNG khi ký và có thể **xác minh hàng loạt (batch verification)** nhanh hơn nữa.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trên đường cong Edwards $-x^2 + y^2 \equiv 1 + 5 x^2 y^2 \pmod{101}$ ($a = -1 \equiv 100$, $d = 5$), kiểm tra điểm $P = (0, 1)$ và tính điểm đối $-P$ của một điểm $(x, y) = (2, 10)$ nếu nó nằm trên đường cong.

<details markdown="1">
<summary>Đáp án</summary>

Với $(0, 1)$: $-0 + 1 = 1 = 1 + 0$, hợp lệ. Điểm đối của $(x, y)$ trên đường cong Twisted Edwards là $(-x, y) \bmod p$, nên đối của $(2, 10)$ là $(99, 10)$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao chữ ký Ed25519 hoàn toàn **không cần** phép tính nghịch đảo modulo $\ell$ (như $k^{-1} \bmod n$ và $s^{-1} \bmod n$ của ECDSA)?

<details markdown="1">
<summary>Đáp án</summary>

Vì Ed25519 dựa trên phương trình chữ ký Schnorr tuyến tính $S \equiv r + k \cdot s \pmod \ell$, chỉ gồm $1$ phép nhân và $1$ phép cộng modulo $\ell$; khi xác minh $[S]B = R + [k]A$ cũng chỉ dùng nhân vô hướng và cộng điểm.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng trong trường hữu hạn $\mathbb{F}_p$, nếu $a$ là số chính phương (thặng dư bậc hai) và $d$ không phải số chính phương, thì $1 + d x_1 x_2 y_1 y_2 \not\equiv 0 \pmod p$ và $1 - d x_1 x_2 y_1 y_2 \not\equiv 0 \pmod p$ với mọi $(x_1, y_1), (x_2, y_2)$ trên đường cong $a x^2 + y^2 = 1 + d x^2 y^2$.

<details markdown="1">
<summary>Đáp án</summary>

Giả sử phản chứng $d x_1 x_2 y_1 y_2 = \epsilon \in \{1, -1\}$. Khi đó $a x_1^2 + y_1^2 = 1 + d x_1^2 y_1^2$ và $a x_2^2 + y_2^2 = 1 + d x_2^2 y_2^2$. Nhân biểu thức thứ hai với $\epsilon^2 = 1$ và kết hợp $x_1 y_1 \cdot d x_2 y_2 = \epsilon$ dẫn đến $(x_1 y_2 \pm y_1 x_2)^2 \cdot \dots$ hoặc trực tiếp: đặt $a = \alpha^2$, ta có $(\alpha x_1 + y_1)^2$ liên quan đến $d = \frac{1}{x_1 x_2 y_1 y_2} \epsilon$ — chi tiết hơn, xét $d (x_1 y_1)^2 (x_2 y_2)^2 = \epsilon (x_1 y_1)(x_2 y_2)$ và bình phương hai vế của $d x_1 x_2 y_1 y_2 = \epsilon$: $(a x_1^2 + y_1^2)(a x_2^2 + y_2^2) = (1 + d x_1^2 y_1^2)(1 + d x_2^2 y_2^2)$, biến đổi cho $d = \frac{(x_1 y_2)^2 \text{ hoặc số chính phương}}{\dots}$ mâu thuẫn vì $d$ là bất thặng dư bậc hai! (Xem chứng minh đầy đủ trong Bernstein et al. 2008).

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu chuẩn hoá một hệ thống blockchain dùng **Ed25519** cho ví người dùng, tại sao các nhà thiết kế phải quy định rõ điều kiện kiểm tra biên $0 \le S < \ell$ (canonical $S$) và loại bỏ các điểm bậc nhỏ?

<details markdown="1">
<summary>Đáp án</summary>

Nếu không kiểm tra $S < \ell$, kẻ tấn công có thể cộng thêm $\ell$ vào $S$ tạo chữ ký giả mạo $S' = S + \ell$ vẫn qua được phương trình xác minh (signature malleability). Tương tự, một số điểm công khai $A$ chứa thành phần bậc $8$ có thể gây sai lệch trong kiểm tra đồng thuận giữa phương trình $[S]B = R + [k]A$ và $[8S]B = [8]R + [8k]A$ nếu các node cài đặt khác nhau (ZIP-215).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu sự tương đương song hữu tỷ (birational equivalence) giữa **Curve25519** ($v^2 = u^3 + 486662 u^2 + u$) và **Edwards25519** ($-x^2 + y^2 = 1 + d x^2 y^2$): phép đổi biến $y = \frac{u - 1}{u + 1},\; x = \sqrt{-486664}\frac{u}{v}$ ánh xạ qua lại giữa hai đường cong như thế nào?

**Luyện tập thêm.** Chạy `test_twisted_edwards()` trong `labs/chapter11/test_lab11.py` và kiểm chứng điểm đơn vị $(0, 1)$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường cong Twisted Edwards $a x^2 + y^2 = 1 + d x^2 y^2$ ($a$ chính phương, $d$ không chính phương) có công thức cộng đầy đủ không điểm ngoại lệ và không cần $\mathcal{O}$.
- Ed25519 kết hợp Edwards25519 với chữ ký Schnorr tất định, nhanh, gọn ($64$ byte) và an toàn trước lỗi RNG.
- Là chuẩn chữ ký được ưa chuộng trong SSH, Signal, WireGuard và nhiều blockchain hiện đại.

</div>

## Tài liệu tham khảo

- D. J. Bernstein et al., *Twisted Edwards Curves*, AFRICACRYPT 2008.
- RFC 8032, *Edwards-Curve Digital Signature Algorithm (EdDSA)*.

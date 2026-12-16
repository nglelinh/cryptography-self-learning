---
layout: post
title: "Thặng dư bậc hai, Ký hiệu Legendre–Jacobi và Căn bậc hai mô-đun"
chapter: '08'
order: 7
lang: vi
categories:
- chapter08
excerpt: "Nhóm thặng dư bậc hai QR_p, tiêu chuẩn Euler, ký hiệu Legendre và Jacobi (tính không cần phân tích thừa số), thuật toán Tonelli–Shanks và liên hệ với bài toán phân tích thừa số Rabin."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- xác định một phần tử $a \in (\mathbb{Z}/p\mathbb{Z})^\times$ có phải **thặng dư bậc hai (QR)** hay không qua tiêu chuẩn Euler $a^{(p-1)/2} \bmod p$;
- tính **ký hiệu Legendre** $(a/p)$ và **ký hiệu Jacobi** $(a/n)$ (bằng luật tương hỗ bậc hai mà không cần phân tích thừa số $n$);
- tính **căn bậc hai mô-đun** $r^2 \equiv a \pmod p$ bằng công thức $a^{(p+1)/4} \bmod p$ (khi $p \equiv 3 \pmod 4$) và thuật toán **Tonelli–Shanks**.

</div>

## Bài toán mở đầu

Cho một số nguyên tố $p$ lớn và $a \in \mathbb{F}_p$. Trong giao thức giải nén điểm đường cong Elliptic (compressed point $(x, \text{sign}_y)$), máy nhận chỉ nhận hoành độ $x$, sau đó phải giải phương trình $y^2 \equiv x^3 + a x + b \pmod p$ để tìm $y$! Ngược lại, trên mô-đun hợp số $n = p q$, **bài toán tìm căn bậc hai modulo $n$ khó tương đương phân tích $n$ thành $p \cdot q$** — chính là cơ sở của hệ mật mã **Rabin**!

**Câu hỏi:** Làm thế nào nhận biết $a$ có căn bậc hai modulo $p$ hay không, tính chính xác căn bậc hai đó trên $\mathbb{F}_p$, và tại sao trên mô-đun hợp số $n = pq$ thì bài toán này lại bất khả thi nếu không biết $p, q$?

## Trực giác và Khám phá

Với số nguyên tố lẻ $p$: tập các số bình phương khác $0$ ($\mathrm{QR}_p = \{x^2 \bmod p : x \in \mathbb{F}_p^\times\}$) chiếm **đúng một nửa** nhóm $\mathbb{F}_p^\times$ (vì $x$ và $-x$ cho cùng bình phương, nên mỗi bình phương có đúng 2 căn). Nếu chọn một phần tử sinh $g$ của $\mathbb{F}_p^\times$, mọi luỹ thừa **chẵn** $g^{2k}$ là thặng dư bậc hai, còn mọi luỹ thừa **lẻ** $g^{2k+1}$ là phi thặng dư bậc hai! Khi nâng lên luỹ thừa $(p-1)/2$, luỹ thừa chẵn ra $1$, còn luỹ thừa lẻ ra $g^{(p-1)/2} \equiv -1 \pmod p$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thặng dư bậc hai & Ký hiệu Legendre).** Với $p$ nguyên tố lẻ và $a \in \mathbb{Z}$, $a$ là **thặng dư bậc hai** modulo $p$ nếu tồn tại $x$ sao cho $x^2 \equiv a \pmod p$. **Ký hiệu Legendre** $\left(\frac{a}{p}\right)$ nhận giá trị:
$$\left(\frac{a}{p}\right) = \begin{cases} 0 & \text{nếu } p \mid a, \\ +1 & \text{nếu } a \in \mathrm{QR}_p, \\ -1 & \text{nếu } a \notin \mathrm{QR}_p \text{ (phi thặng dư)}. \end{cases}$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tiêu chuẩn Euler & Luật Tương hỗ Bậc hai).**
1. **Tiêu chuẩn Euler:** $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$.
2. **Ký hiệu Jacobi** $\left(\frac{a}{n}\right) = \prod_i \left(\frac{a}{p_i}\right)^{e_i}$ (với $n = \prod p_i^{e_i}$ lẻ) tính được trong $O(\log^2 n)$ **không cần biết phân tích thừa số của $n$** nhờ luật tương hỗ bậc hai Gauss:
$$\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}, \qquad \left(\frac{2}{n}\right) = (-1)^{(n^2 - 1)/8}.$$
</div>

<div class="textbook-statement" markdown="1">
**Căn bậc hai khi $p \equiv 3 \pmod 4$.** Nếu $\left(\frac{a}{p}\right) = +1$ và $p \equiv 3 \pmod 4$, thì:
$$r = a^{(p+1)/4} \bmod p \implies r^2 \equiv a^{(p+1)/2} = a \cdot a^{(p-1)/2} \equiv a \cdot 1 = a \pmod p!$$
Khi $p \equiv 1 \pmod 4$, thuật toán **Tonelli–Shanks** tìm căn bậc hai trong $O(\log^2 p)$ phép nhân.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân biệt QR và tìm căn bậc hai trong $\mathbb{F}_7$ và $\mathbb{F}_{10^9+7}$).**
- Trên $\mathbb{F}_7$: các bình phương là $1^2=1, 2^2=4, 3^2=2 \pmod 7$, nên $\mathrm{QR}_7 = \{1, 2, 4\}$ và $\mathrm{QNR}_7 = \{3, 5, 6\}$.
- Kiểm tra $a = 2$ modulo $p = 7$ (lưu ý $7 \equiv 3 \pmod 4$):
  $\left(\frac{2}{7}\right) \equiv 2^3 = 8 \equiv +1 \pmod 7$.
  Căn bậc hai: $r = 2^{(7+1)/4} = 2^2 = \mathbf{4} \pmod 7$ (và $-4 \equiv 3 \pmod 7$). Thử lại: $4^2 = 16 \equiv 2 \pmod 7$!
</div>

## Ứng dụng

- **Giải nén điểm ECC (secp256k1 / P-256):** Chữ ký và khoá công khai nén chỉ lưu toạ độ $x$ và $1$ bit dấu của $y$, dùng $p \equiv 3 \pmod 4$ (secp256k1, P-256 đều thoả!) để tính $y = (x^3 + ax + b)^{(p+1)/4} \bmod p$ chỉ bằng một phép luỹ thừa.
- **Hệ mật mã Rabin & Giả thiết Thặng dư Bậc hai (QRA):** Trên $n = p q$, có **4 căn bậc hai** của $a \in \mathrm{QR}_n$ ($\pm x, \pm y$); nếu biết 2 căn không đối nhau ($x \not\equiv \pm y \pmod n$), $\gcd(x - y, n)$ lập tức phân tích ra $p$ hoặc $q$!
- **Hệ mật mã Goldwasser–Micali (1982):** Hệ mật mã khoá công khai đầu tiên đạt an toàn ngữ nghĩa (IND-CPA) dựa trên bài toán **không phân biệt được số có Jacobi $= +1$ nhưng thực chất là QNR** với một QR thực sự modulo $n = pq$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính $\left(\frac{3}{11}\right)$ bằng tiêu chuẩn Euler và tìm cả hai căn bậc hai của $3$ modulo $11$.

<details markdown="1">
<summary>Đáp án</summary>

$3^{(11-1)/2} = 3^5 = 243 \equiv 1 \pmod{11} \implies \left(\frac{3}{11}\right) = +1$. Vì $11 \equiv 3 \pmod 4$, $r = 3^{(11+1)/4} = 3^3 = 27 \equiv 5 \pmod{11}$. Hai căn là $5$ và $-5 \equiv 6 \pmod{11}$ ($5^2=25 \equiv 3, 6^2=36 \equiv 3$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Cho $n = 15 = 3 \times 5$. Tìm một số $a \in (\mathbb{Z}/15\mathbb{Z})^\times$ có ký hiệu Jacobi $\left(\frac{a}{15}\right) = +1$ nhưng $a$ **không** phải là thặng dư bậc hai modulo $15$.

<details markdown="1">
<summary>Đáp án</summary>

Chọn $a$ sao cho $\left(\frac{a}{3}\right) = -1$ và $\left(\frac{a}{5}\right) = -1$, khi đó Jacobi $\left(\frac{a}{15}\right) = (-1)(-1) = +1$, nhưng vì $a$ không có căn modulo $3$ lẫn $5$ nên không có căn modulo $15$. Ví dụ $a = 2$: $2 \notin \mathrm{QR}_3 = \{1\}$ và $2 \notin \mathrm{QR}_5 = \{1, 4\}$, nên $\left(\frac{2}{15}\right) = +1$ nhưng $2$ là giả thặng dư!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng với $n = p q$ ($p \ne q$ lẻ) và $a \in \mathrm{QR}_n$, $x^2 \equiv a \pmod n$ có đúng $4$ nghiệm; nếu biết hai nghiệm $x \not\equiv \pm y \pmod n$, chứng minh $\gcd(x - y, n)$ là một thừa số không tầm thường của $n$.

<details markdown="1">
<summary>Đáp án</summary>

Theo CRT, $x^2 \equiv a \pmod{pq}$ tương đương với $x^2 \equiv a \pmod p$ (2 nghiệm $\pm r_p$) và $x^2 \equiv a \pmod q$ (2 nghiệm $\pm r_q$), ghép thành $2 \times 2 = 4$ nghiệm modulo $pq$. Nếu $x \not\equiv \pm y \pmod n$, thì $n \nmid (x - y)$ và $n \nmid (x + y)$. Nhưng $n \mid (x^2 - y^2) = (x - y)(x + y)$, nên $p$ hoặc $q$ (chính xác một trong hai) phải chia hết $(x - y)$, kéo theo $\gcd(x - y, n) \in \{p, q\}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao ký hiệu Jacobi $\left(\frac{a}{n}\right)$ có thể tính nhanh trong $O(\log^2 n)$ mà **không cần biết phân tích thừa số** của $n$, trong khi câu hỏi "$a$ có thuộc $\mathrm{QR}_n$ không" lại được giả thiết là **khó** khi không biết $p, q$?

<details markdown="1">
<summary>Đáp án</summary>

Ký hiệu Jacobi là tích của các ký hiệu Legendre và nhờ luật tương hỗ bậc hai Gauss, ta có thể "lật ngược" $(a/n) \leftrightarrow (n/a)$ giống hệt thuật toán Euclid mà không cần phân tích $n$. Nhưng khi $\left(\frac{a}{n}\right) = +1$, ta vẫn không phân biệt được trường hợp $(+1)(+1)$ (QR thật) với trường hợp $(-1)(-1)$ (giả thặng dư) nếu không biết $p$ và $q$!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **Kiểm tra nguyên tố Solovay–Strassen (1977)** — thuật toán xác suất đầu tiên kiểm tra nguyên tố dựa trên tiêu chuẩn Euler $\left(\frac{a}{n}\right) \equiv a^{(n-1)/2} \pmod n$ (tiền thân lịch sử trực tiếp của Miller–Rabin).

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_qr_and_tonelli_shanks()` trong `labs/chapter08/test_lab08.py` để kiểm tra `tonelli_shanks(a, p)` trên cả $p \equiv 1 \pmod 4$ ($17, 41, 97$) lẫn $p \equiv 3 \pmod 4$ ($10^9 + 7$).

<details markdown="1">
<summary>Đáp án</summary>

`tonelli_shanks` trả về $r$ thoả $(r^2) \bmod p = a \bmod p$ cho mọi trường hợp kiểm thử.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Một nửa phần tử của $\mathbb{F}_p^\times$ là thặng dư bậc hai, nhận biết qua tiêu chuẩn Euler $a^{(p-1)/2} \equiv \pm 1 \pmod p$.
- Ký hiệu Jacobi tính nhanh không cần phân tích $n$, nhưng không phân biệt được $(+1)(+1)$ với $(-1)(-1)$.
- Tìm căn bậc hai modulo $p$ dễ ($O(\log^2 p)$ via Tonelli–Shanks), nhưng tìm căn bậc hai modulo $n = pq$ tương đương phân tích $n$.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 14.
- V. Shoup. *A Computational Introduction to Number Theory and Algebra*, 2nd ed., Cambridge University Press, 2009, Chương 12.

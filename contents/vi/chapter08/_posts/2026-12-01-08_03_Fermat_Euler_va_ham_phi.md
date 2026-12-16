---
layout: post
title: "Định lý Fermat nhỏ, Định lý Euler và Hàm Phi"
chapter: '08'
order: 3
lang: vi
categories:
- chapter08
excerpt: "Hàm phi Euler φ(n), công thức nhân tính, định lý Fermat nhỏ, định lý Euler và chứng minh tính đúng đắn của thuật toán mã hoá – giải mã RSA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- tính hàm phi Euler $\varphi(n)$ từ phân tích thừa số nguyên tố của $n$;
- phát biểu và chứng minh **Định lý Fermat nhỏ** và **Định lý Euler**;
- chứng minh tính đúng đắn hoàn chỉnh của phép giải mã RSA $(m^e)^d \equiv m \pmod{pq}$ cho **mọi** $m \in \mathbb{Z}_{pq}$ (kể cả khi $\gcd(m, pq) \ne 1$).

</div>

## Bài toán mở đầu

RSA hoạt động chỉ bằng một phép lũy thừa: mã hoá $c = m^e \bmod n$ và giải mã $c^d \bmod n$. Tại sao sau khi nâng lên luỹ thừa $e \cdot d$ (với $e \cdot d = 1 + k \cdot \varphi(n)$), số $m$ ban đầu lại hiện ra nguyên vẹn? Bí mật nằm ở **Định lý Euler**, định lý biến đổi số mũ khổng lồ thành số dư gọn gàng modulo $\varphi(n)$.

**Câu hỏi:** Tại sao định lý Euler lại đúng cho mọi số nguyên tố cùng nhau với $n$, và điều gì bảo đảm giải mã RSA vẫn đúng ngay cả khi thông điệp $m$ vô tình chia hết cho $p$ hoặc $q$?

## Trực giác và Khám phá

Số lượng các số trong $\{1, \dots, n\}$ nguyên tố cùng nhau với $n$ chính là bậc của nhóm nhân $(\mathbb{Z}/n\mathbb{Z})^\times$, ký hiệu là $\varphi(n)$. Theo Định lý Lagrange (Bài 08.02), với mọi $a \in (\mathbb{Z}/n\mathbb{Z})^\times$, nâng $a$ lên luỹ thừa bằng đúng bậc của nhóm $\varphi(n)$ luôn quay về $1 \pmod n$. Khi $n = p$ nguyên tố, có đúng $p - 1$ số nguyên tố cùng nhau với $p$, cho ta Định lý Fermat nhỏ $a^{p-1} \equiv 1 \pmod p$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm Phi Euler $\varphi(n)$).** Với $n \ge 1$, $\varphi(n) = \lvert \{a \in \{1, \dots, n\} : \gcd(a, n) = 1\} \rvert = \lvert (\mathbb{Z}/n\mathbb{Z})^\times \rvert$.
Nếu $n = \prod_{i=1}^r p_i^{e_i}$ thì:
$$\varphi(n) = n \prod_{i=1}^r \left(1 - \frac{1}{p_i}\right) = \prod_{i=1}^r p_i^{e_i - 1}(p_i - 1).$$
Đặc biệt, với $n = p q$ ($p \ne q$ nguyên tố): $\varphi(pq) = (p - 1)(q - 1)$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Euler & Fermat nhỏ).**
- **Định lý Euler:** Nếu $\gcd(a, n) = 1$, thì $a^{\varphi(n)} \equiv 1 \pmod n$.
- **Định lý Fermat nhỏ:** Nếu $p$ nguyên tố, thì $a^p \equiv a \pmod p$ với mọi $a \in \mathbb{Z}$, và $a^{p-1} \equiv 1 \pmod p$ khi $p \nmid a$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Tính đúng đắn của RSA trên toàn $\mathbb{Z}_n$).** Cho $n = p q$ ($p \ne q$ nguyên tố) và $e d \equiv 1 \pmod{\varphi(n)}$. Khi đó với **mọi** $m \in \mathbb{Z}$ (kể cả khi $\gcd(m, n) > 1$):
$$m^{e d} \equiv m \pmod n.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $e d = 1 + k (p - 1)(q - 1)$ với $k \ge 0$. Xét modulo $p$:
- Nếu $p \mid m$, cả $m^{ed}$ và $m$ đều đồng dư $0 \pmod p$.
- Nếu $p \nmid m$, theo Fermat nhỏ $m^{p-1} \equiv 1 \pmod p$, nên $m^{ed} = m \cdot (m^{p-1})^{k(q-1)} \equiv m \cdot 1 = m \pmod p$.
Tương tự $m^{ed} \equiv m \pmod q$. Vì $\gcd(p, q) = 1$, suy ra $m^{ed} \equiv m \pmod{pq}$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Rút gọn luỹ thừa khổng lồ bằng Euler & Fermat).** Tính $7^{256} \bmod 13$:
Vì $13$ nguyên tố và $13 \nmid 7$, theo Fermat nhỏ $7^{12} \equiv 1 \pmod{13}$.
Chia $256 = 21 \times 12 + 4$, ta có:
$$7^{256} \equiv (7^{12})^{21} \cdot 7^4 \equiv 1^{21} \cdot 49^2 \equiv 10^2 = 100 \equiv \mathbf{9} \pmod{13}.$$
</div>

## Ứng dụng

- **RSA & Rabin:** Bảo đảm $(m^e)^d \equiv m \pmod n$ luôn đúng trên toàn không gian thông điệp $\mathbb{Z}_n$.
- **Số học Trường $\mathbb{F}_p$:** Tính nghịch đảo $a^{-1} \equiv a^{p-2} \pmod p$ theo thời gian hằng (constant-time) trongCurve25519/Ed25519 ($p = 2^{255} - 19$).
- **Rút gọn độ phức tạp tính $\varphi(n)$:** Nếu biết $n = pq$ và $\varphi(n)$, ta tìm ngay $p + q = n - \varphi(n) + 1$, giải phương trình bậc hai ra ngay $p, q$! Vì vậy giấu $\varphi(n)$ quan trọng ngang bằng giấu $p, q$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính $\varphi(1000)$ và tìm số dư của $3^{1002} \bmod 100$.

<details markdown="1">
<summary>Đáp án</summary>

$1000 = 2^3 \cdot 5^3 \implies \varphi(1000) = 1000(1 - 1/2)(1 - 1/5) = 400$. Với $3^{1002} \bmod 100$: $\varphi(100) = 40$ và $\gcd(3, 100) = 1$, nên $3^{40} \equiv 1 \pmod{100}$. Vì $1002 = 25 \times 40 + 2$, ta được $3^{1002} \equiv 3^2 = 9 \pmod{100}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Nếu ta biết $n = 3233$ và $\varphi(n) = 3120$, hãy khôi phục hai thừa số nguyên tố $p, q$ mà không cần thử chia!

<details markdown="1">
<summary>Đáp án</summary>

Vì $\varphi(n) = (p-1)(q-1) = pq - (p+q) + 1 = n - (p+q) + 1$, ta có $p + q = n - \varphi(n) + 1 = 3233 - 3120 + 1 = 114$. Giải phương trình bậc hai $x^2 - 114x + 3233 = 0$ ($\Delta = 114^2 - 4\cdot 3233 = 64 = 8^2$) cho ra $p = (114+8)/2 = 61$ và $q = (114-8)/2 = 53$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh Định lý Fermat nhỏ bằng cách xét tập $S = \{a, 2a, 3a, \dots, (p-1)a\} \pmod p$ khi $p \nmid a$.

<details markdown="1">
<summary>Đáp án</summary>

Không có hai phần tử nào trong $S$ đồng dư nhau modulo $p$, vì nếu $i a \equiv j a \pmod p$ với $1 \le i, j \le p-1$, do $\gcd(a, p) = 1$ suy ra $i \equiv j \pmod p$. Vậy $S$ chính là hoán vị của $\{1, 2, \dots, p-1\} \pmod p$. Nhân tất cả phần tử của $S$ lại: $a^{p-1}(p-1)! \equiv (p-1)! \pmod p$. Vì $\gcd((p-1)!, p) = 1$, giản ước hai vế được $a^{p-1} \equiv 1 \pmod p$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Định lý Euler khẳng định $a^{\varphi(n)} \equiv 1 \pmod n$ với $\gcd(a, n) = 1$, nhưng **Hàm Carmichael $\lambda(n) = \operatorname{lcm}(p-1, q-1)$** (với $n = pq$) mới là số mũ nhỏ nhất bảo đảm $a^{\lambda(n)} \equiv 1 \pmod n$. Giải thích tại sao chuẩn PKCS #1 / FIPS 186 cho phép chọn $d = e^{-1} \bmod \lambda(n)$ thay vì $\varphi(n)$ và lợi ích của nó.

<details markdown="1">
<summary>Đáp án</summary>

Vì $\lambda(n) \mid \varphi(n)$ và $a^{\lambda(n)} \equiv 1 \pmod p$ lẫn $\pmod q$, mọi $e d \equiv 1 \pmod{\lambda(n)}$ vẫn bảo đảm $m^{ed} \equiv m \pmod n$. Hơn nữa $\lambda(n)$ có thể nhỏ hơn $\varphi(n)$ (ít nhất một nửa vì $p-1, q-1$ đều chẵn), giúp số mũ $d$ nhỏ hơn một chút hoặc tránh một số điều kiện dư thừa khi $d$ cần thoả chuẩn an toàn.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **số Carmichael** (hợp số $n$ thoả $a^{n-1} \equiv 1 \pmod n$ với mọi $\gcd(a, n) = 1$, nhỏ nhất là $561 = 3 \times 11 \times 17$) và **tiêu chuẩn Korselt** giải thích tại sao phép thử Fermat thuần bị đánh lừa bởi chúng.

**Luyện tập thêm.**

**Bài tập 6.** Chạy `modexp(7, 256, 13)` trong `labs/chapter08/lab08_euclid_crt.py` để kiểm chứng lại kết quả của Ví dụ 1.

<details markdown="1">
<summary>Đáp án</summary>

`modexp(7, 256, 13)` trả về đúng `9`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- $\varphi(n)$ đếm số phần tử khả nghịch modulo $n$; với $n = pq$, $\varphi(n) = (p-1)(q-1)$.
- Định lý Euler ($a^{\varphi(n)} \equiv 1 \pmod n$) và Fermat nhỏ ($a^{p-1} \equiv 1 \pmod p$) rút gọn số mũ lớn và chứng minh giải mã RSA đúng trên toàn $\mathbb{Z}_n$.
- Biết $n$ và $\varphi(n)$ đồng nghĩa với việc phân tích được ngay $p, q$.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.
- K. Rosen. *Elementary Number Theory and Its Applications*, 6th ed., Pearson, 2011.

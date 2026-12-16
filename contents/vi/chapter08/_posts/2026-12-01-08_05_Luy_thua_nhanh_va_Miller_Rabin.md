---
layout: post
title: "Lũy thừa nhanh và Kiểm tra nguyên tố Miller–Rabin"
chapter: '08'
order: 5
lang: vi
categories:
- chapter08
excerpt: "Thuật toán bình phương và nhân (Square-and-Multiply) trong O(log e), kiểm tra nguyên tố xác suất Miller–Rabin, đánh bại số Carmichael và mật độ số nguyên tố."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- cài đặt **thuật toán bình phương và nhân (Square-and-Multiply)** để tính $a^e \bmod n$ trong $O(\log e)$ phép nhân;
- giải thích vì sao phép thử Fermat thuần thất bại trên **số Carmichael** và cách **Miller–Rabin** khắc phục bằng phân tích $n - 1 = 2^s d$;
- ước lượng xác suất sai sót $\le 4^{-k}$ sau $k$ vòng Miller–Rabin và mật độ số nguyên tố $\approx 1/\ln N$ để sinh số nguyên tố $1024$-bit.

</div>

## Bài toán mở đầu

Mỗi khoá RSA-2048 cần tìm hai số nguyên tố $p, q$ dài $1024$ bit (khoảng $10^{308}$). Ta không thể kiểm tra nguyên tố bằng cách thử chia tới $\sqrt{p} \approx 10^{154}$, và cũng không thể tính $a^{p-1} \bmod p$ bằng cách nhân $a$ với chính nó $10^{308}$ lần! Làm thế nào máy tính tìm ra một số nguyên tố $1024$-bit chỉ trong chưa đầy một phần mười giây?

**Câu hỏi:** Hai thuật toán nền tảng nào cho phép tính $a^e \bmod n$ trong vài trăm bước và phân biệt số nguyên tố thật với mọi hợp số (kể cả số Carmichael) với sai số nhỏ hơn $2^{-80}$?

## Trực giác và Khám phá

- **Lũy thừa nhanh:** Viết số mũ $e$ ở dạng nhị phân (ví dụ $13 = 1101_2 = 8 + 4 + 1$). Thay vì nhân $13$ lần, ta chỉ cần bình phương liên tiếp $a^1, a^2, a^4, a^8$ và nhân lại các vị trí có bit `1`! Với số mũ $2048$ bit, chỉ cần tối đa $2048$ phép bình phương và $2048$ phép nhân.
- **Miller–Rabin:** Nếu $n$ là số nguyên tố lẻ, phương trình $x^2 \equiv 1 \pmod n$ **chỉ có đúng 2 nghiệm tầm thường** là $\pm 1$. Khi viết $n - 1 = 2^s d$ và bình phương $a^d$ tối đa $s$ lần để tiến tới $1$, nếu thấy một số $x \not\equiv \pm 1 \pmod n$ nhưng $x^2 \equiv 1 \pmod n$, ta bắt quả tang một "căn bậc hai phi tầm thường của $1$" — chứng cứ thép rằng $n$ là hợp số!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhân chứng Miller–Rabin).** Cho $n > 2$ lẻ với $n - 1 = 2^s d$ ($d$ lẻ). Cơ số $a \in \{2, \dots, n-2\}$ là **nhân chứng hợp số** của $n$ nếu cả hai điều kiện sau xảy ra:
1. $a^d \not\equiv 1 \pmod n$, **và**
2. $a^{2^r d} \not\equiv -1 \pmod n$ với mọi $r \in \{0, 1, \dots, s - 1\}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Rabin 1980).** Nếu $n > 2$ là **hợp số lẻ** bất kỳ (kể cả số Carmichael), thì ít nhất $\mathbf{3/4}$ số cơ số $a \in \{1, \dots, n-1\}$ là nhân chứng hợp số. Do đó, nếu $n$ vượt qua $k$ vòng thử độc lập ngẫu nhiên, xác suất $n$ là hợp số nhỏ hơn hoặc bằng $(1/4)^k = 4^{-k}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Định lý Số nguyên tố — Prime Number Theorem).** Số lượng số nguyên tố $\le N$ xấp xỉ $N / \ln N$. Một số lẻ ngẫu nhiên dài $1024$ bit có xác suất là số nguyên tố khoảng $2 / (1024 \ln 2) \approx 1 / 355$, tức trung bình chỉ cần thử khoảng $355$ số lẻ!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bắt quả tang số Carmichael $n = 561$ bằng Miller–Rabin).**
Với $n = 561 = 3 \times 11 \times 17$: Fermat luôn bị lừa vì $a^{560} \equiv 1 \pmod{561}$ với mọi $\gcd(a, 561)=1$.
Viết $561 - 1 = 560 = 2^4 \times 35$ ($s = 4, d = 35$). Thử cơ số $a = 2$:
- $2^{35} \bmod 561 = 263 \not\equiv \pm 1$.
- Bình phương lần 1 ($r=1$): $263^2 \bmod 561 = 166 \not\equiv -1$.
- Bình phương lần 2 ($r=2$): $166^2 \bmod 561 = 67 \not\equiv -1$.
- Bình phương lần 3 ($r=3$): $67^2 \bmod 561 = \mathbf{1}$ (nhưng số đứng trước nó là $67 \not\equiv -1$)!
Ta phát hiện căn bậc hai phi tầm thường $67^2 \equiv 1 \pmod{561}$ ($\gcd(67-1, 561) = 33$): **561 chắc chắn là hợp số** ngay từ vòng đầu tiên với $a = 2$!
</div>

## Ứng dụng

- **Sinh khoá RSA & Tham số Diffie–Hellman:** Dùng sàng nguyên tố nhỏ (chia thử cho các số nguyên tố $\le 1000$ để loại nhanh $85\%$ hợp số), rồi chạy $k = 40$ đến $64$ vòng Miller–Rabin ($\implies$ sai số $\le 4^{-40} = 2^{-80}$ hoặc $2^{-128}$).
- **Lũy thừa hằng thời gian (Montgomery Ladder):** Để tránh lộ bit của khoá bí mật $d$ qua thời gian hay tiêu thụ điện năng (SPA/DPA), các thư viện thực tế luôn chạy cả phép bình phương lẫn phép nhân ở mỗi bit rồi chọn kết quả theo bit $d_i$ bằng thao tác bit hằng thời gian.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Theo dõi từng bước thuật toán bình phương và nhân (Square-and-Multiply) tính $4^{13} \bmod 497$ với $13 = (1101)_2$.

<details markdown="1">
<summary>Đáp án</summary>

Khởi tạo `res = 1`. Bit `1`: `1^2 * 4 = 4`; Bit `1`: `4^2 * 4 = 64`; Bit `0`: `64^2 = 4096 ≡ 120 (mod 497)`; Bit `1`: `120^2 * 4 = 57600 ≡ 445 (mod 497)`. Kết quả `445`.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Cần tối thiểu bao nhiêu vòng Miller–Rabin độc lập ($k$) để xác suất nhận nhầm một hợp số làm số nguyên tố nhỏ hơn $2^{-128}$?

<details markdown="1">
<summary>Đáp án</summary>

Vì $(1/4)^k = 2^{-2k} \le 2^{-128}$, ta cần $2k \ge 128 \implies k \ge 64$ vòng.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng nếu $n$ là số nguyên tố lẻ, mọi nghiệm của phương trình $x^2 \equiv 1 \pmod n$ chỉ có thể là $x \equiv 1$ hoặc $x \equiv -1 \pmod n$.

<details markdown="1">
<summary>Đáp án</summary>

$x^2 \equiv 1 \pmod n \iff n \mid (x - 1)(x + 1)$. Vì $n$ nguyên tố, $n$ phải chia hết ít nhất một trong hai thừa số: $n \mid (x - 1) \implies x \equiv 1$ hoặc $n \mid (x + 1) \implies x \equiv -1 \pmod n$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao dù đã có **thuật toán tất định AKS (2002)** kiểm tra nguyên tố chính xác $100\%$ trong thời gian đa thức $\tilde{O}(\log^6 n)$, mọi thư viện mật mã thực tế (OpenSSL, BoringSSL, libsodium) vẫn dùng **Miller–Rabin**?

<details markdown="1">
<summary>Đáp án</summary>

AKS có hằng số ẩn và bậc đa thức $\log^6 n$ quá chậm với số $2048$ bit (tốn hàng giây đến hàng phút mỗi số), trong khi $64$ vòng Miller–Rabin chỉ mất vài mili-giây với xác suất sai $\le 2^{-128}$ (còn nhỏ hơn xác suất tia vũ trụ làm lật bit RAM CPU!).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **Kiểm tra Baillie–PSW** (kết hợp Miller–Rabin cơ số $2$ với phép thử Lucas mạnh): đến nay vẫn chưa có bất kỳ phản ví dụ hợp số nào được tìm thấy cho Baillie–PSW trên mọi số nguyên dương!

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_miller_rabin_and_carmichael()` trong `labs/chapter08/test_lab08.py` để xem `is_probable_prime` loại bỏ cả 7 số Carmichael kinh điển và xác nhận hai số nguyên tố Mersenne $2^{61}-1, 2^{89}-1$.

<details markdown="1">
<summary>Đáp án</summary>

Tất cả các số Carmichael đều trả về `False`, trong khi $2^{61}-1$ và $2^{89}-1$ đều trả về `True`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Lũy thừa nhanh (Square-and-Multiply) tính $a^e \bmod n$ trong $O(\log e)$ phép toán.
- Miller–Rabin phân tích $n - 1 = 2^s d$ để tìm căn bậc hai phi tầm thường của $1$, đạt sai số $\le 4^{-k}$ trên mọi hợp số (kể cả số Carmichael).
- Nhờ mật độ $1/\ln N$, việc tìm số nguyên tố 1024-bit chỉ mất vài trăm lần thử ngẫu nhiên.

</div>

## Tài liệu tham khảo

- M. Rabin. "Probabilistic Algorithm for Testing Primality", *Journal of Number Theory*, 1980.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9.

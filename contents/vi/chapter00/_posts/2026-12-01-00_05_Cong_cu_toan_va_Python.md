---
layout: post
title: "Công cụ toán và Python dùng xuyên suốt khoá (xác suất, modulo, SymPy)"
chapter: '00'
order: 5
lang: vi
categories:
- chapter00
excerpt: "Xác suất rời rạc và chặn hợp, nghịch lý ngày sinh, số học modulo với thuật toán Euclid mở rộng và luỹ thừa nhanh, cùng các thao tác byte, XOR, sinh số ngẫu nhiên an toàn và SymPy trong Python."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- dùng chặn hợp (union bound) và chặn ngày sinh để ước lượng xác suất trong các chứng minh an toàn;
- tính ước chung lớn nhất, nghịch đảo modulo bằng thuật toán Euclid mở rộng;
- tính luỹ thừa modulo bằng bình phương liên tiếp và đếm số phép nhân;
- thao tác với byte, XOR, chuyển đổi số nguyên – byte trong Python;
- phân biệt mô-đun `random` và `secrets`, và dùng SymPy để kiểm tra kết quả.

</div>

Bài này gom các công cụ sẽ dùng ở mọi chương. Phần số học được nhắc lại ngắn gọn ở đây và mở rộng ở Chương 08.

## Bài toán mở đầu

Mọi thuật toán mật mã — từ mã dịch chuyển modulo 26 đến AES trên trường hữu hạn và RSA với số nguyên 2048 bit — đều được xây trên hai trụ cột: xác suất rời rạc để đo lợi thế của kẻ tấn công, và số học modulo để tính toán chính xác trên tập hữu hạn. Nhưng ngay cả khi toán học đúng, cài đặt bằng Python thông thường vẫn có thể sập bẫy nếu dùng bộ sinh ngẫu nhiên `random` hoặc phép so sánh `==` không hằng thời gian.

**Câu hỏi:** Những công cụ xác suất rời rạc, số học modulo và mô-đun Python chuẩn nào là hành trang tối thiểu để vừa chứng minh toán học vừa lập trình mật mã an toàn?

## Trực giác và Khám phá

Xác suất rời rạc cho ta ngôn ngữ phát biểu "xác suất thành công không đáng kể", còn số học modulo $\mathbb{Z}_n$ biến phép cộng, nhân và nghịch đảo thành những phép biến đổi đóng trên tập hữu hạn không bị tràn số. Khi chuyển sang Python, `secrets` thay cho `random`, `hmac.compare_digest` thay cho `==`, và `pow(a, e, n)` tính luỹ thừa modulo tức thì cho số hàng nghìn bit.

## Định nghĩa và Kết quả chính

### Xác suất rời rạc

Trong mật mã, hầu hết xác suất là trên một tập hữu hạn chọn đều: khoá chọn đều trong $\{0,1\}^n$, bit $b$ chọn đều trong $\{0,1\}$. Với tập hữu hạn $\Omega$ chọn đều, $\Pr[E] = \lvert E \rvert / \lvert \Omega \rvert$.

<div class="textbook-theorem" markdown="1">
**Bổ đề 1 (Chặn hợp).** Với các biến cố bất kỳ $E_1, \dots, E_q$: $\Pr[E_1 \cup \dots \cup E_q] \le \sum_{i=1}^{q} \Pr[E_i]$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Với $q = 2$: $\Pr[E_1 \cup E_2] = \Pr[E_1] + \Pr[E_2] - \Pr[E_1 \cap E_2] \le \Pr[E_1] + \Pr[E_2]$. Trường hợp tổng quát suy ra bằng quy nạp: $\Pr[(E_1 \cup \dots \cup E_{q-1}) \cup E_q] \le \Pr[E_1 \cup \dots \cup E_{q-1}] + \Pr[E_q]$.
</div>

Chặn hợp xuất hiện trong hầu hết chứng minh an toàn: "kẻ tấn công thắng chỉ khi một trong $q$ sự kiện xấu xảy ra, mỗi sự kiện có xác suất nhỏ hơn $\varepsilon$, nên xác suất thắng nhỏ hơn $q\varepsilon$".

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Kẻ tấn công thử đoán khoá 128 bit $2^{40}$ lần. Gọi $E_i$ là biến cố lần thứ $i$ đoán đúng; $\Pr[E_i] = 2^{-128}$. Theo chặn hợp, xác suất thành công không quá $2^{40} \cdot 2^{-128} = 2^{-88}$.
</div>

#### Nghịch lý ngày sinh

Chọn ngẫu nhiên $q$ phần tử độc lập, đều trong một tập $N$ phần tử. Xác suất có hai phần tử trùng nhau (một **va chạm**) lớn hơn nhiều so với trực giác.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Chặn ngày sinh).** Gọi $\mathsf{coll}(q, N)$ là xác suất có va chạm khi chọn $q$ phần tử độc lập, đều trong tập $N$ phần tử. Khi đó

- $\mathsf{coll}(q, N) \le \dfrac{q(q-1)}{2N}$;
- $\mathsf{coll}(q, N) \ge 1 - e^{-q(q-1)/(2N)}$.

Do đó với $q \approx \sqrt{N}$ thì xác suất va chạm đã vào khoảng một nửa (chính xác hơn, $q \approx 1{,}18\sqrt{N}$ cho xác suất $1/2$).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Chặn trên: có $\binom{q}{2} = q(q-1)/2$ cặp, mỗi cặp trùng nhau với xác suất $1/N$; dùng chặn hợp.

Chặn dưới: xác suất không va chạm là $\prod_{i=1}^{q-1}\left(1 - \frac{i}{N}\right)$ (phần tử thứ $i+1$ phải tránh $i$ giá trị trước). Vì $1 - x \le e^{-x}$, tích này không quá $\exp\left(-\sum_{i=1}^{q-1} \frac{i}{N}\right) = e^{-q(q-1)/(2N)}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Với $N = 365$ và $q = 23$: xác suất chính xác là $1 - \prod_{i=0}^{22}\frac{365 - i}{365} \approx 0{,}507$. Chặn dưới cho $1 - e^{-253/365} \approx 0{,}500$, chặn trên cho $253/365 \approx 0{,}693$.

Hệ quả cho mật mã: hàm băm có đầu ra $n$ bit chỉ chống va chạm cỡ $2^{n/2}$ phép thử (Chương 07); khối 64 bit của 3DES bắt đầu lặp sau khoảng $2^{32}$ khối, tức khoảng 32 GB dữ liệu (tấn công Sweet32, 2016).
</div>

### Số học modulo

Với số nguyên $n \ge 2$, $\mathbb{Z}_n = \{0, 1, \dots, n-1\}$ với phép cộng và nhân lấy dư cho $n$. Viết $a \equiv b \pmod n$ nếu $n$ chia hết $a - b$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nghịch đảo modulo).** Số $a \in \mathbb{Z}_n$ **khả nghịch** nếu có $x \in \mathbb{Z}_n$ với $a x \equiv 1 \pmod n$; khi đó $x$ duy nhất, ký hiệu $a^{-1} \bmod n$. Tập các phần tử khả nghịch ký hiệu là $\mathbb{Z}_n^*$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2 (Bézout và tiêu chuẩn khả nghịch).** Với mọi số nguyên $a, b$ không đồng thời bằng 0, tồn tại số nguyên $x, y$ sao cho $a x + b y = \gcd(a, b)$. Do đó $a$ khả nghịch modulo $n$ khi và chỉ khi $\gcd(a, n) = 1$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét tập $S = \{ax + by > 0 : x, y \in \mathbb{Z}\}$, khác rỗng; gọi $d$ là phần tử nhỏ nhất. Chia $a = qd + r$ với $0 \le r < d$; thì $r = a - q(ax_0 + by_0)$ cũng có dạng $ax + by$, nên $r = 0$ (nếu không thì mâu thuẫn với tính nhỏ nhất của $d$). Vậy $d \mid a$, tương tự $d \mid b$. Mặt khác mọi ước chung của $a, b$ chia hết $d$. Do đó $d = \gcd(a, b)$.

Nếu $\gcd(a, n) = 1$ thì $ax + ny = 1$, tức $ax \equiv 1 \pmod n$. Ngược lại, nếu $ax \equiv 1$ thì $ax - 1 = ny$, mọi ước chung của $a$ và $n$ chia hết 1.
</div>

Thuật toán Euclid mở rộng tìm $x, y$ bằng cách chia liên tiếp rồi thế ngược.

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Euclid mở rộng với $240$ và $46$).** Chia liên tiếp:

- $240 = 5 \cdot 46 + 10$
- $46 = 4 \cdot 10 + 6$
- $10 = 1 \cdot 6 + 4$
- $6 = 1 \cdot 4 + 2$
- $4 = 2 \cdot 2 + 0$

nên $\gcd(240, 46) = 2$. Thế ngược: $2 = 6 - 4 = 6 - (10 - 6) = 2 \cdot 6 - 10 = 2(46 - 4 \cdot 10) - 10 = 2 \cdot 46 - 9 \cdot 10 = 2 \cdot 46 - 9(240 - 5 \cdot 46) = 47 \cdot 46 - 9 \cdot 240$. Vậy $x = -9$, $y = 47$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Nghịch đảo dùng trong RSA).** Tìm $17^{-1} \bmod 3120$. Euclid mở rộng cho $17 \cdot (-367) + 3120 \cdot 2 = 1$, nên $17^{-1} \equiv -367 \equiv 2753 \pmod{3120}$. Kiểm tra: $17 \cdot 2753 = 46\,801 = 15 \cdot 3120 + 1$.
</div>

#### Luỹ thừa nhanh

Tính $a^e \bmod n$ bằng cách nhân $a$ với chính nó $e - 1$ lần là không khả thi khi $e$ có hàng trăm chữ số (RSA dùng $e$, $d$ cỡ 2048 bit). Thuật toán **bình phương và nhân** dùng biểu diễn nhị phân của $e$.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Bình phương và nhân).** Nếu $e$ có $\ell$ bit thì $a^e \bmod n$ tính được bằng không quá $2(\ell - 1)$ phép nhân modulo $n$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Viết $e = \sum_{i=0}^{\ell-1} e_i 2^i$. Tính $a, a^2, a^4, \dots, a^{2^{\ell-1}}$ bằng $\ell - 1$ phép bình phương, rồi nhân các $a^{2^i}$ với $e_i = 1$: thêm không quá $\ell - 1$ phép nhân. Lấy dư cho $n$ sau mỗi phép nhân để các số luôn nhỏ hơn $n$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 5.** Tính $7^{13} \bmod 11$. Ta có $13 = 1101_2 = 8 + 4 + 1$. Bình phương liên tiếp: $7^1 \equiv 7$, $7^2 = 49 \equiv 5$, $7^4 \equiv 25 \equiv 3$, $7^8 \equiv 9$. Vậy $7^{13} \equiv 9 \cdot 3 \cdot 7 = 189 \equiv 2 \pmod{11}$.
</div>

## Ví dụ minh hoạ và Tính toán

### Python cho mật mã

#### Byte, số nguyên và XOR

Mật mã làm việc trên byte. Python có kiểu `bytes` (bất biến) và `bytearray` (sửa được).

~~~python
m = b"Hi"
print(m.hex())                         # '4869'
n = int.from_bytes(m, "big")           # 18537 = 0x4869
print(n.to_bytes(2, "big"))            # b'Hi'

def xor(a: bytes, b: bytes) -> bytes:
    assert len(a) == len(b)
    return bytes(x ^ y for x, y in zip(a, b))

print(xor(b"Hi", bytes([0x0F, 0xF0])).hex())   # '4799'
~~~

#### Số học modulo trong Python

~~~python
from math import gcd

def egcd(a, b):
    """Trả về (g, x, y) với a*x + b*y = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

print(egcd(240, 46))          # (2, -9, 47)
print(pow(17, -1, 3120))      # 2753  (Python 3.8+)
print(pow(7, 13, 11))         # 2     luỹ thừa nhanh có sẵn
~~~

#### Ngẫu nhiên: `random` và `secrets`

<div class="textbook-statement" markdown="1">
**Quy tắc.** Mô-đun `random` của Python dùng bộ sinh Mersenne Twister: đủ tốt cho mô phỏng nhưng **đoán được** (từ 624 giá trị 32 bit liên tiếp có thể khôi phục toàn bộ trạng thái). Mọi khoá, nonce, mật khẩu, token phải sinh bằng `secrets` hoặc `os.urandom`, vốn lấy từ bộ sinh an toàn của hệ điều hành (Chương 03).
</div>

~~~python
import secrets, os, random

key = secrets.token_bytes(16)      # khoá 128 bit
nonce = os.urandom(12)             # nonce 96 bit
k = secrets.randbelow(26)          # số nguyên đều trong [0, 26)

rng = random.Random(2026)          # chỉ cho mô phỏng có thể lặp lại (như trong lab)
~~~

Trong các lab, ta dùng `random.Random(seed)` để kết quả kiểm thử lặp lại được; đó là mô phỏng, không phải sinh khoá thật.

#### SymPy để kiểm tra

~~~python
import sympy as sp

print(sp.isprime(2**127 - 1))            # True: số nguyên tố Mersenne
print(sp.factorint(3120))                # {2: 4, 3: 1, 5: 1, 13: 1}
print(sp.totient(3120))                  # 768
print(sp.mod_inverse(17, 3120))          # 2753
print(sp.Matrix([[3, 3], [2, 5]]).inv_mod(26))   # nghịch đảo ma trận modulo 26 (mã Hill)
~~~

## Ứng dụng

Ba kỹ thuật trong bài này xuất hiện trực tiếp trong mọi thư viện mật mã thực tế: `pow(a, -1, n)` dùng thuật toán Euclid mở rộng để tìm khoá giải mã RSA; `secrets.token_bytes(32)` gọi trực tiếp bộ sinh ngẫu nhiên an toàn của hệ điều hành (`getrandom`/`CSPRNG`) để tạo khoá phiên; và `hmac.compare_digest` ngăn tấn công đo thời gian (timing attack) khi kiểm tra thẻ MAC hoặc mã OTP trên máy chủ web.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Tính bằng tay nghịch đảo modulo $7^{-1} \bmod 26$ và kiểm tra lại bằng phép nhân modulo $26$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $7 \cdot 15 = 105 = 4 \cdot 26 + 1 \equiv 1 \pmod{26}$, vậy $7^{-1} \equiv 15 \pmod{26}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Cho biến cố $A$ xảy ra với xác suất $2^{-40}$ và biến cố $B$ xảy ra với xác suất $2^{-40}$. Sử dụng bất đẳng thức hợp (union bound), chặn trên xác suất $\Pr[A \cup B]$ mà không cần biết $A$ và $B$ có độc lập hay không.

<details markdown="1">
<summary>Đáp án</summary>

Theo bất đẳng thức hợp, $\Pr[A \cup B] \le \Pr[A] + \Pr[B] = 2^{-40} + 2^{-40} = 2^{-39}$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng $a \in \mathbb{Z}_n$ có nghịch đảo nhân modulo $n$ khi và chỉ khi $\gcd(a, n) = 1$.

<details markdown="1">
<summary>Đáp án</summary>

Chiều thuận: nếu $ax \equiv 1 \pmod{n}$ thì tồn tại $y \in \mathbb{Z}$ sao cho $ax + ny = 1$; mọi ước chung của $a$ và $n$ đều chia hết $1$, suy ra $\gcd(a, n) = 1$. Chiều đảo: nếu $\gcd(a, n) = 1$, theo đẳng thức Bézout tồn tại $x, y \in \mathbb{Z}$ sao cho $ax + ny = 1$, tức $ax \equiv 1 \pmod{n}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Giải thích vì sao trong Python không bao giờ được dùng `random.randbytes(16)` để sinh khoá AES, và không được dùng `tag1 == tag2` để kiểm tra thẻ xác thực MAC.

<details markdown="1">
<summary>Đáp án</summary>

`random` dùng Mersenne Twister (tất định, khôi phục được trạng thái sau 624 đầu ra 32 bit), không an toàn mật mã; phải dùng `secrets.token_bytes(16)`. Phép so sánh `==` dừng ngay ở byte khác nhau đầu tiên nên rò rỉ vị trí byte khớp qua thời gian chạy; phải dùng `hmac.compare_digest(tag1, tag2)`.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Viết một đoạn mã Python ngắn sử dụng `timeit` để đo chênh lệch thời gian chạy của `pow(2, 10**6, 10**9 + 7)` so với `(2 ** (10**6)) % (10**9 + 7)`, và giải thích độ phức tạp thời gian của thuật toán bình phương và nhân (square-and-multiply).

**Luyện tập thêm.**

**Bài tập 1.** Dùng thuật toán Euclid mở rộng, tìm $15^{-1} \bmod 26$ và $11^{-1} \bmod 26$.

<details markdown="1">
<summary>Đáp án</summary>

$15 \cdot 7 = 105 = 4 \cdot 26 + 1$ nên $15^{-1} \equiv 7$. $11 \cdot 19 = 209 = 8 \cdot 26 + 1$ nên $11^{-1} \equiv 19$.

</details>

**Bài tập 2.** Tính $3^{45} \bmod 7$ bằng bình phương và nhân, đếm số phép nhân.

<details markdown="1">
<summary>Đáp án</summary>

$45 = 101101_2 = 32 + 8 + 4 + 1$. $3^1 = 3$, $3^2 \equiv 2$, $3^4 \equiv 4$, $3^8 \equiv 2$, $3^{16} \equiv 4$, $3^{32} \equiv 2$ (5 phép bình phương). $3^{45} \equiv 2 \cdot 2 \cdot 4 \cdot 3 = 48 \equiv 6$ (3 phép nhân). Tổng 8 phép nhân, đúng bằng $2(\ell - 1) - 2$ với $\ell = 6$. Kiểm tra: `pow(3, 45, 7) == 6`.

</details>

**Bài tập 3.** Một hệ thống sinh ngẫu nhiên nonce 32 bit cho mỗi thông điệp. Sau khoảng bao nhiêu thông điệp thì xác suất có hai nonce trùng nhau vượt $1/2$?

<details markdown="1">
<summary>Đáp án</summary>

$q \approx 1{,}18 \sqrt{2^{32}} = 1{,}18 \cdot 65\,536 \approx 77\,000$ thông điệp. Đây là lý do nonce ngẫu nhiên phải đủ dài (AES-GCM với nonce ngẫu nhiên 96 bit chỉ nên mã hoá tối đa $2^{32}$ thông điệp với một khoá, theo NIST SP 800-38D).

</details>

**Bài tập 4.** Chứng minh rằng $\lvert \mathbb{Z}_{26}^* \rvert = 12$ và liệt kê các phần tử.

<details markdown="1">
<summary>Đáp án</summary>

$a$ khả nghịch khi $\gcd(a, 26) = 1$, tức $a$ lẻ và khác 13: $1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25$, có 12 phần tử $= \varphi(26) = 26(1 - 1/2)(1 - 1/13)$.

</details>

**Bài tập 5.** Chứng minh rằng XOR với một khoá đều, độc lập biến mọi bản rõ $m \in \{0,1\}^n$ thành một chuỗi đều trên $\{0,1\}^n$.

<details markdown="1">
<summary>Đáp án</summary>

Với $c$ cố định, $m \oplus k = c$ khi và chỉ khi $k = m \oplus c$: đúng một khoá. Vậy $\Pr[m \oplus k = c] = 2^{-n}$ với mọi $c$. Đây là bước chính của chứng minh one-time pad ở Chương 02.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chặn hợp và chặn ngày sinh là hai công cụ xác suất dùng nhiều nhất; va chạm xuất hiện sau khoảng $\sqrt{N}$ lần chọn.
- $a$ khả nghịch modulo $n$ khi $\gcd(a, n) = 1$; Euclid mở rộng tìm nghịch đảo; bình phương và nhân tính luỹ thừa với $O(\log e)$ phép nhân.
- Trong Python: `bytes`, `int.from_bytes`, `pow(a, e, n)`, `pow(a, -1, n)`; sinh khoá bằng `secrets`, không bằng `random`; kiểm tra bằng SymPy.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Phụ lục A và B.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, Phụ lục A và B.
- K. Bhargavan, G. Leurent. "On the Practical (In-)Security of 64-bit Block Ciphers: Collision Attacks on HTTP over TLS and OpenVPN" (Sweet32). ACM CCS 2016.
- NIST SP 800-38D. *Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*, 2007.
- Tài liệu Python: mô-đun `secrets` (PEP 506).

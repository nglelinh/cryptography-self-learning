---
layout: post
title: "Mô hình mật mã và nguyên lý Kerckhoffs"
chapter: '00'
order: 2
lang: vi
categories:
- chapter00
excerpt: "Hệ mã đối xứng gồm ba thuật toán Gen, Enc, Dec; thuật toán công khai, chỉ khoá là bí mật; không gian khoá phải đủ lớn để vét cạn không khả thi."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa hệ mã đối xứng $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ và điều kiện đúng đắn;
- viết một hệ mã cổ điển (mã dịch chuyển) dưới dạng ba thuật toán;
- phát biểu nguyên lý Kerckhoffs và giải thích vì sao các hệ thống hiện đại tuân theo nó;
- ước lượng thời gian vét cạn khoá theo số bit khoá;
- giải thích vì sao không gian khoá lớn là điều kiện cần nhưng chưa đủ.

</div>

## Bài toán mở đầu

Nhiều công ty phần mềm từng tin rằng nếu giấu kín mã nguồn thuật toán mã hoá nội bộ thì kẻ tấn công sẽ không thể phá được. Thế nhưng ngay khi một thiết bị bị dịch ngược hoặc một nhân viên rời đi, toàn bộ hệ thống sụp đổ và mọi thiết bị đang vận hành đều phải thiết kế lại từ đầu.

**Câu hỏi:** Ta cần mô hình hoá một hệ mã đối xứng như thế nào, và vì sao bí mật của toàn bộ hệ thống phải nằm trọn trong khoá $k$ thay vì trong thiết kế thuật toán?

## Trực giác và Khám phá

Bí mật thuật toán rất khó thay đổi, khó kiểm định và dễ bị rò rỉ vĩnh viễn; ngược lại, khoá mật mã chỉ là một chuỗi bit ngắn có thể thay mới trong vài mili-giây. Để một hệ mã vừa đúng đắn vừa chống được thử sai, ta tách rạch ròi ba thuật toán $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ và đòi hỏi không gian khoá đủ lớn để vét cạn là bất khả thi.

### Video ngắn: Nguyên lý Kerckhoffs và không gian khoá

{% include reel.html src="ch00_kerckhoffs_va_vet_can.mp4" caption="Mô hình hệ mã đối xứng (Gen, Enc, Dec), nguyên lý Kerckhoffs, thang đo vét cạn khoá và phản ví dụ mã thay thế đơn bảng (3 phút 05 giây)." %}

### Nguyên lý Kerckhoffs

Năm 1883, Auguste Kerckhoffs công bố bài *La cryptographie militaire* với sáu yêu cầu cho một hệ mã quân sự. Yêu cầu thứ hai trở thành nguyên tắc chung của mật mã học hiện đại.

<div class="textbook-statement" markdown="1">
**Nguyên lý Kerckhoffs.** Hệ mã phải an toàn ngay cả khi kẻ tấn công biết mọi chi tiết của hệ thống (các thuật toán $\mathsf{Gen}$, $\mathsf{Enc}$, $\mathsf{Dec}$), chỉ trừ khoá. Mọi bí mật phải nằm trong khoá.
</div>

Có ba lý do để tuân theo nguyên lý này:

1. **Thuật toán khó giữ bí mật hơn khoá.** Thuật toán được cài vào phần mềm và thiết bị phát hành hàng triệu bản; người ta có thể dịch ngược. Khoá chỉ dài vài chục byte và có thể cất trong thiết bị an toàn.
2. **Đổi khoá rẻ, đổi thuật toán đắt.** Khi khoá bị lộ, sinh khoá mới. Khi thuật toán bí mật bị lộ, phải thay toàn bộ phần mềm và phần cứng.
3. **Thuật toán công khai được kiểm tra bởi nhiều người.** AES (FIPS 197) được chọn qua một cuộc thi công khai kéo dài từ 1997 đến 2000 và được nghiên cứu từ đó đến nay. Một thuật toán chỉ vài người từng xem thì không có bằng chứng tương tự.

Lịch sử có nhiều thuật toán bí mật bị dịch ngược rồi bị phá: hệ CSS bảo vệ đĩa DVD (dịch ngược năm 1999), mã A5/1 của mạng GSM (công bố qua dịch ngược năm 1999), và Crypto-1 trong thẻ MIFARE Classic (dịch ngược năm 2008). Trong cả ba trường hợp, điểm yếu đã có sẵn trong thiết kế; việc giữ bí mật chỉ làm chậm lúc người ngoài phát hiện ra.

Nguyên lý Kerckhoffs không cấm giữ bí mật thuật toán; nó nói rằng *an toàn* không được *phụ thuộc* vào điều đó. Cách làm ngược lại thường được gọi là "an toàn nhờ che giấu" (security through obscurity).

## Định nghĩa và Kết quả chính

### Ba thuật toán của một hệ mã

Trong bài trước, An và Bình muốn trao đổi thông điệp bí mật. Mô hình chuẩn của mật mã đối xứng tách việc này thành ba bước: sinh khoá một lần, mã hoá mỗi khi gửi, giải mã mỗi khi nhận.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ mã đối xứng).** Một hệ mã đối xứng $\Pi$ trên không gian bản rõ $\mathcal{M}$ gồm ba thuật toán:

- $\mathsf{Gen}$: thuật toán sinh khoá, có dùng ngẫu nhiên, trả về một khoá $k$ thuộc không gian khoá $\mathcal{K}$;
- $\mathsf{Enc}$: nhận khoá $k$ và bản rõ $m \in \mathcal{M}$, trả về bản mã $c \leftarrow \mathsf{Enc}_k(m)$ thuộc không gian bản mã $\mathcal{C}$; $\mathsf{Enc}$ có thể dùng ngẫu nhiên;
- $\mathsf{Dec}$: nhận khoá $k$ và bản mã $c$, trả về bản rõ $m := \mathsf{Dec}_k(c)$; $\mathsf{Dec}$ là tất định.

**Đúng đắn:** với mọi khoá $k$ do $\mathsf{Gen}$ sinh ra và mọi $m \in \mathcal{M}$, ta có $\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$.
</div>

Ký hiệu $c \leftarrow \mathsf{Enc}_k(m)$ (mũi tên) nhấn mạnh rằng $\mathsf{Enc}$ có thể trả về các bản mã khác nhau cho cùng $m$; ký hiệu $:=$ dùng cho phép gán tất định. Bài 00.03 sẽ chỉ ra rằng mã hoá *có ngẫu nhiên* là bắt buộc nếu muốn an toàn khi cùng một khoá mã hoá nhiều thông điệp.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mã dịch chuyển dưới dạng ba thuật toán).** Đồng nhất chữ cái A, B, ..., Z với $0, 1, \dots, 25$. Đặt $\mathcal{K} = \mathbb{Z}_{26}$ và $\mathcal{M} = \mathcal{C}$ là các xâu chữ cái.

- $\mathsf{Gen}$: chọn $k$ đều trong $\{0, \dots, 25\}$.
- $\mathsf{Enc}_k(m_1 \dots m_\ell) = c_1 \dots c_\ell$ với $c_i = (m_i + k) \bmod 26$.
- $\mathsf{Dec}_k(c_1 \dots c_\ell) = m_1 \dots m_\ell$ với $m_i = (c_i - k) \bmod 26$.

Đúng đắn: $((m_i + k) - k) \bmod 26 = m_i$. Với $k = 3$, "HELLO" thành "KHOOR". Mã Caesar là trường hợp $k = 3$ cố định; khi đó không còn khoá bí mật, nên mã Caesar không phải hệ mã theo nghĩa hiện đại.
</div>

### Không gian khoá phải đủ lớn

Nếu thuật toán công khai, kẻ tấn công luôn có một cách: thử lần lượt mọi khoá (vét cạn, brute force). Với một cặp bản rõ – bản mã đã biết, kẻ tấn công giải mã thử với từng $k$ cho đến khi ra đúng bản rõ.

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Vét cạn).** Giả sử khoá được chọn đều trong $\mathcal{K}$ và kẻ tấn công thử $t$ khoá khác nhau. Xác suất khoá đúng nằm trong số các khoá đã thử là $t / \lvert\mathcal{K}\rvert$. Muốn thành công với xác suất $1/2$ cần thử khoảng $\lvert\mathcal{K}\rvert / 2$ khoá.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Tập $T$ các khoá đã thử có $t$ phần tử và không phụ thuộc vào khoá thật (kẻ tấn công không biết khoá). Vì khoá thật $k$ đều trên $\mathcal{K}$, $\Pr[k \in T] = \lvert T\rvert / \lvert\mathcal{K}\rvert = t / \lvert\mathcal{K}\rvert$. Đặt $t = \lvert\mathcal{K}\rvert / 2$ được xác suất $1/2$.
</div>

Bảng sau giả sử kẻ tấn công thử $10^{12}$ khoá mỗi giây (cỡ một cụm phần cứng chuyên dụng) và tính thời gian thử **hết** $2^n$ khoá:

| Độ dài khoá $$n$$ | Số khoá $$2^n$$ | Thời gian thử hết |
|---|---|---|
| 40 bit | $$\approx 1{,}1 \cdot 10^{12}$$ | khoảng 1,1 giây |
| 56 bit (DES) | $$\approx 7{,}2 \cdot 10^{16}$$ | khoảng 20 giờ |
| 64 bit | $$\approx 1{,}8 \cdot 10^{19}$$ | khoảng 7 tháng |
| 80 bit | $$\approx 1{,}2 \cdot 10^{24}$$ | khoảng 38 300 năm |
| 128 bit (AES-128) | $$\approx 3{,}4 \cdot 10^{38}$$ | khoảng $$1{,}1 \cdot 10^{19}$$ năm |
| 256 bit (AES-256) | $$\approx 1{,}2 \cdot 10^{77}$$ | khoảng $$3{,}7 \cdot 10^{57}$$ năm |

Để so sánh, tuổi của vũ trụ vào khoảng $$1{,}4 \cdot 10^{10}$$ năm. Mỗi bit khoá thêm vào làm thời gian vét cạn tăng gấp đôi. Năm 1998, cỗ máy chuyên dụng *Deep Crack* của tổ chức EFF đã tìm ra một khoá DES 56 bit trong khoảng 56 giờ; đó là lý do DES bị thay thế.

<div class="textbook-statement" markdown="1">
**Nguyên lý không gian khoá đủ lớn.** Một hệ mã an toàn phải có không gian khoá đủ lớn để vét cạn không khả thi. Ngày nay mức tối thiểu là khoảng 128 bit cho khoá đối xứng. Đây là điều kiện **cần**, không phải điều kiện **đủ**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khoá lớn nhưng hệ mã vẫn yếu).** Mã thay thế đơn bảng dùng một hoán vị bất kỳ của 26 chữ cái làm khoá. Số khoá là $26! \approx 4{,}03 \cdot 10^{26} \approx 2^{88{,}4}$, nhiều hơn số khoá của DES khoảng $2^{32}$ lần. Thế nhưng như Bài 01.02 sẽ chỉ ra, chỉ cần vài trăm chữ cái bản mã tiếng Anh là phân tích tần suất khôi phục được gần hết khoá, không cần thử khoá nào.
</div>

Ví dụ 2 cho thấy một định nghĩa an toàn không thể chỉ đếm số khoá. Ta cần nói rõ kẻ tấn công biết gì và cần đạt được gì; đó là nội dung của Bài 00.03 và 00.04.

## Ví dụ minh hoạ và Tính toán

### Thực hành với Python

~~~python
import secrets

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def gen():
    return secrets.randbelow(26)              # khoá đều trong Z_26

def enc(k, m):
    return "".join(ALPHA[(ALPHA.index(x) + k) % 26] for x in m)

def dec(k, c):
    return enc(-k % 26, c)

k = gen()
assert dec(k, enc(k, "HELLO")) == "HELLO"     # đúng đắn
c = enc(3, "HELLO")                           # 'KHOOR'
print([k for k in range(26) if dec(k, c) == "HELLO"])   # vét cạn: [3]
~~~

## Ứng dụng

Trong các chuẩn công nghiệp hiện đại như **TLS 1.3**, **AES (FIPS 197)** và **ChaCha20 (RFC 8439)**, toàn bộ đặc tả thuật toán được công bố hoàn toàn công khai để giới nghiên cứu toàn cầu phản biện suốt nhiều năm. Bảo mật của hàng tỷ kết nối Internet mỗi ngày dựa trên nguyên lý Kerckhoffs: thuật toán công khai, khoá phiên 128–256 bit được sinh mới cho từng kết nối và huỷ ngay sau khi phiên kết thúc.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một cụm máy tính thử được $2^{40}$ khoá mỗi giây, cần xấp xỉ bao nhiêu giây để vét cạn một nửa không gian khoá 64 bit?

<details markdown="1">
<summary>Đáp án</summary>

Một nửa không gian khoá 64 bit là $2^{63}$ khoá. Thời gian cần là $2^{63} / 2^{40} = 2^{23} = 8{,}388{,}608$ giây (khoảng $97{,}1$ ngày).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Điều kiện đúng đắn (correctness) của bộ ba $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ phát biểu điều gì, và vì sao một thuật toán nén có mất mát dữ liệu không thể dùng làm $\mathsf{Enc}$?

<details markdown="1">
<summary>Đáp án</summary>

Điều kiện đúng đắn yêu cầu với mọi khoá $k$ do $\mathsf{Gen}$ sinh ra và mọi $m \in \mathcal{M}$, ta có $\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$. Điều này buộc $\mathsf{Enc}_k$ phải là đơn ánh theo $m$; nén mất mát gộp nhiều bản rõ khác nhau vào cùng một đầu ra nên không thể giải mã duy nhất.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng với mọi hệ mã đối xứng tất định thoả điều kiện đúng đắn, kích thước không gian bản mã phải thoả $\lvert \mathcal{C} \rvert \ge \lvert \mathcal{M} \rvert$.

<details markdown="1">
<summary>Đáp án</summary>

Cố định một khoá $k$ hợp lệ. Nếu $\lvert \mathcal{C} \rvert < \lvert \mathcal{M} \rvert$, theo nguyên lý Dirichlet tồn tại hai bản rõ phân biệt $m_1 \ne m_2$ sao cho $\mathsf{Enc}_k(m_1) = \mathsf{Enc}_k(m_2) = c$. Khi đó $\mathsf{Dec}_k(c)$ chỉ có thể trả về tối đa một giá trị, vi phạm điều kiện đúng đắn cho ít nhất một trong hai bản rõ.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao một không gian khoá lớn ($\lvert \mathcal{K} \rvert = 2^{128}$) là điều kiện *cần* nhưng không *đủ* để hệ mã an toàn? Nêu một ví dụ cụ thể.

<details markdown="1">
<summary>Đáp án</summary>

Không gian khoá lớn chỉ chặn tấn công vét cạn, chứ không chặn các điểm yếu cấu trúc. Ví dụ mã thay thế đơn bảng trên bảng chữ cái tiếng Anh có $26! \approx 2^{88.4}$ khoá nhưng vẫn bị phá trong vài giây bằng phân tích tần suất.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu một sự cố lịch sử mà nguyên lý "bảo mật nhờ giấu kín" (security through obscurity) đã thất bại — chẳng hạn mã CSS trên đĩa DVD hoặc thuật toán A5/1 trên mạng GSM — và rút ra bài học cho việc lựa chọn chuẩn mã hoá mở.

**Luyện tập thêm.**

**Bài tập 1.** Viết mã affine $c_i = (a m_i + b) \bmod 26$ dưới dạng ba thuật toán. Những giá trị $a$ nào được phép, và không gian khoá có bao nhiêu phần tử?

<details markdown="1">
<summary>Đáp án</summary>

$\mathsf{Gen}$ chọn $a$ với $\gcd(a, 26) = 1$ và $b \in \mathbb{Z}_{26}$; $\mathsf{Dec}$: $m_i = a^{-1}(c_i - b) \bmod 26$. Có $\varphi(26) = 12$ giá trị $a$ và 26 giá trị $b$, tổng cộng $312$ khoá.

</details>

**Bài tập 2.** Một công ty bán thiết bị khoá cửa dùng thuật toán mã hoá tự thiết kế, giữ bí mật, với khoá 128 bit. Nêu hai lý do thiết kế này đáng lo dù khoá dài.

<div class="content-box note-box textbook-block" markdown="1">
Gợi ý: nghĩ về dịch ngược phần mềm của thiết bị và về Ví dụ 2.
</div>

<details markdown="1">
<summary>Đáp án</summary>

(1) Thiết bị được bán rộng rãi nên thuật toán sẽ bị dịch ngược, như CSS, A5/1, Crypto-1. (2) Khoá dài không bảo đảm an toàn: thuật toán chưa được cộng đồng phân tích có thể có cấu trúc cho phép phá mà không cần vét cạn.

</details>

**Bài tập 3.** Với tốc độ $10^{12}$ khoá mỗi giây, cần thử bao lâu để có xác suất $1/2$ tìm ra khoá 64 bit?

<details markdown="1">
<summary>Đáp án</summary>

$2^{63} / 10^{12} \approx 9{,}2 \cdot 10^{6}$ giây, khoảng 107 ngày.

</details>

**Bài tập 4.** Chứng minh rằng nếu $\mathsf{Enc}$ là tất định và hệ mã đúng đắn thì với mỗi khoá $k$, hàm $m \mapsto \mathsf{Enc}_k(m)$ là đơn ánh.

<details markdown="1">
<summary>Đáp án</summary>

Nếu $\mathsf{Enc}_k(m) = \mathsf{Enc}_k(m')$ thì $m = \mathsf{Dec}_k(\mathsf{Enc}_k(m)) = \mathsf{Dec}_k(\mathsf{Enc}_k(m')) = m'$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hệ mã đối xứng là bộ ba $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ thoả mãn $\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$.
- Nguyên lý Kerckhoffs: thuật toán công khai, mọi bí mật nằm trong khoá.
- Vét cạn luôn khả dụng, nên khoá phải từ khoảng 128 bit trở lên; nhưng khoá dài chưa đủ để an toàn.

</div>

## Tài liệu tham khảo

- A. Kerckhoffs. "La cryptographie militaire". *Journal des sciences militaires*, vol. IX, 1883.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 1.1–1.3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Mục 1.2–1.3.
- Electronic Frontier Foundation. *Cracking DES: Secrets of Encryption Research, Wiretap Politics, and Chip Design*. O'Reilly, 1998.

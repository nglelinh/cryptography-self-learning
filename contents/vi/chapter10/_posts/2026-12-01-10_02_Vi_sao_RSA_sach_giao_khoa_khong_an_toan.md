---
layout: post
title: "Vì sao RSA sách giáo khoa không an toàn"
chapter: '10'
order: 2
lang: vi
categories:
- chapter10
excerpt: "Phân tích các lỗ hổng chí mạng của RSA không đệm (textbook RSA): tính tất định, tính đồng hình nhân, bản rõ nhỏ và tấn công gặp nhau ở giữa."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao **RSA sách giáo khoa** ($c = m^e \bmod n$) thất bại hoàn toàn trước mô hình an toàn **IND-CPA** và **IND-CCA**;
- chứng minh và khai thác tính chất **đồng hình nhân (multiplicative malleability)** của RSA không đệm;
- nhận diện các cuộc tấn công thực tế như bản rõ nhỏ ($m^e < n$), tấn công gặp nhau ở giữa (meet-in-the-middle) và rò rỉ ký hiệu Jacobi.

</div>

## Bài toán mở đầu

Nhiều lập trình viên mới học mật mã viết thẳng hai dòng: `c = pow(m, e, n)` và `m = pow(c, d, n)`, tin rằng vì $n$ dài $2048$ bit nên bản mã $c$ đã bất khả xâm phạm. Thực tế, **RSA sách giáo khoa (textbook RSA)** bị phá vỡ ngay cả khi không ai phân tích được $n$: nếu bạn mã hoá một số điện thoại hoặc một khoá phiên AES chỉ từ tập giá trị nhỏ, kẻ nghe lén có thể đoán hoặc biến đổi bản mã chỉ bằng vài phép nhân sơ cấp.

**Câu hỏi:** Những cấu trúc đại số nào khiến $c = m^e \bmod n$ tự làm lộ thông tin ngay cả khi $d$ hoàn toàn bí mật?

## Trực giác và Khám phá

Bốn điểm yếu gốc rễ của RSA sách giáo khoa:

1. **Tính tất định (Deterministic):** Cùng một bản rõ $m$ và khoá $(n, e)$ luôn cho ra đúng một bản mã $c$. Kẻ tấn công dễ dàng kiểm tra giả thuyết $m = m^*$ chỉ bằng cách tự tính $(m^*)^e \bmod n$ và so sánh với $c$ — vi phạm trực tiếp định nghĩa **IND-CPA**.
2. **Tính đồng hình nhân (Multiplicative Homomorphism):** $(m_1^e)(m_2^e) \equiv (m_1 m_2)^e \pmod n$. Kẻ tấn công chủ động có thể nhân bản mã $c$ với $2^e \bmod n$ để thu được bản mã hợp lệ của $2m \bmod n$.
3. **Bản rõ nhỏ ($m^e < n$):** Nếu $e = 3$ và $m < n^{1/3}$, phép lấy modulo $n$ hoàn toàn không xảy ra, nên $m = \sqrt[3]{c}$ trên $\mathbb{Z}$.
4. **Rò rỉ thông tin từng phần:** RSA sách giáo khoa để lộ ký hiệu Jacobi $\left(\frac{m}{n}\right) = \left(\frac{c}{n}\right)$ vì $e$ luôn lẻ.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Tính chất 1 (Vi phạm IND-CPA).** Mọi hệ mã hoá khoá công khai tất định đều **không thể** đạt an toàn IND-CPA. Kẻ tấn công $\mathcal{A}$ chỉ cần gửi hai bản rõ phân biệt $m_0, m_1$, nhận $c^* = \mathsf{Enc}(pk, m_b)$, rồi tự tính $\mathsf{Enc}(pk, m_0)$ và so sánh với $c^*$ để đoán đúng $b$ với xác suất $1$.

</div>

<div class="textbook-statement" markdown="1">

**Tính chất 2 (Đồng hình nhân và Phá vỡ IND-CCA2).** Cho $c = m^e \bmod n$. Kẻ tấn công chọn $r \in (\mathbb{Z}/n\mathbb{Z})^\times$ (ví dụ $r = 2$) và tạo $c' = (c \cdot r^e) \bmod n$. Vì $c' \neq c$, máy giải mã (CCA oracle) chấp nhận giải mã $c'$ thành $m' = (m \cdot r) \bmod n$. Kẻ tấn công chỉ việc nhân $m'$ với $r^{-1} \bmod n$ để thu lại $m$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Tấn công gặp nhau ở giữa — Boneh, Joux, Nguyen).** Nếu bản rõ $m < 2^B$ có thể phân tích thành tích hai thừa số nhỏ $m = m_1 \cdot m_2$ với $m_1, m_2 \le 2^{B/2}$, ta có thể khôi phục $m$ từ $c = m^e \bmod n$ trong thời gian $O(2^{B/2})$ thay vì $O(2^B)$:

$$
c \cdot m_2^{-e} \equiv m_1^e \pmod n.
$$

Lập bảng băm $\{m_1^e \bmod n \mapsto m_1\}$ cho $1 \le m_1 \le 2^{B/2}$, rồi duyệt $m_2$ tìm va chạm. Với khoá DES $56$-bit hoặc AES $64$-bit mã hoá bằng textbook RSA, không gian tìm kiếm sụp đổ xuống còn $2^{28}$ hoặc $2^{32}$ phép thử.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Khai thác tính đồng hình nhân).** Dùng lại khoá ở Bài 1: $n = 3233, e = 17, d = 2753$. Alice gửi bản mã $c_1 = 2790$ (tương ứng $m_1 = 65$).

1. Mallory muốn biết $m_1$ nhưng không được phép gửi $c_1$ tới oracle giải mã.
2. Mallory chọn $r = 2$, tính $r^e \bmod n = 2^{17} \bmod 3233 = 131072 \bmod 3233 = 1752$.
3. Mallory gửi $c' = (2790 \cdot 1752) \bmod 3233 = 3199$ tới oracle.
4. Oracle giải mã $c'$ thành $m' = 3199^{2753} \bmod 3233 = 130$.
5. Mallory tính $m_1 = 130 \cdot 2^{-1} \bmod 3233 = 65$.

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Bản rõ nhỏ với $e = 3$).** Với $n = 3233$, $e = 3$ và $m = 10$: ta có $m^3 = 1000 < 3233$, nên $c = 1000$. Không cần biết $d$, ta lấy căn bậc ba nguyên $\sqrt[3]{1000} = 10$ là ra ngay bản rõ.

</div>

## Ứng dụng

Nhận thức về sự mong manh của RSA sách giáo khoa đã thúc đẩy hai hướng chuẩn hoá sống còn trong thực tế:

1. **Bổ sung ngẫu nhiên (Randomized Padding):** Trước khi luỹ thừa $m^e \bmod n$, bản rõ phải được biến đổi ngẫu nhiên bằng **RSA-OAEP** (Optimal Asymmetric Encryption Padding) sao cho cùng một thông điệp cho ra hai bản mã hoàn toàn khác nhau và mọi biến đổi đại số trên bản mã đều bị phát hiện khi giải mã.
2. **Dùng RSA làm cơ chế đóng gói khoá (RSA-KEM):** Trong các giao thức hiện đại (như TLS hoặc hệ thống lai), thay vì mã hoá trực tiếp dữ liệu bằng RSA, ta chọn một số ngẫu nhiên $r \xleftarrow{\$} \mathbb{Z}_n^\times$, truyền $c = r^e \bmod n$, rồi dẫn xuất khoá đối xứng $K = \mathsf{KDF}(r)$ cho AES-GCM hoặc ChaCha20-Poly1305.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Cho $n = 3233, e = 17$ và bản mã $c = 2790$. Hãy tạo một bản mã mới $c'$ sao cho khi giải mã $c'$ sẽ thu được $(3 \cdot m) \bmod n$.

<details markdown="1">
<summary>Đáp án</summary>

Tính $3^{17} \bmod 3233$: $3^8 = 6561 \equiv 95 \pmod{3233}$, $3^{16} \equiv 95^2 = 9025 \equiv 2559 \pmod{3233}$, $3^{17} \equiv 3 \cdot 2559 = 7677 \equiv 1211 \pmod{3233}$. Khi đó $c' = (2790 \cdot 1211) \bmod 3233 = 3378690 \bmod 3233 = 205$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao dùng RSA sách giáo khoa để mã hoá một phiếu bầu "Có" ($m=1$) hoặc "Không" ($m=0$) lại phá hỏng hoàn toàn tính bí mật của cuộc bỏ phiếu?

<details markdown="1">
<summary>Đáp án</summary>

Vì $1^e \bmod n = 1$ và $0^e \bmod n = 0$ với mọi khoá $(n, e)$. Kẻ quan sát chỉ cần nhìn vào bản mã $c \in \{0, 1\}$ là biết ngay lá phiếu.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng nếu $e$ là số lẻ và $n = pq$ là tích hai số nguyên tố lẻ, thì ký hiệu Jacobi thoả $\left(\frac{c}{n}\right) = \left(\frac{m}{n}\right)$ với $c = m^e \bmod n$.

<details markdown="1">
<summary>Đáp án</summary>

Do tính nhân của ký hiệu Jacobi, $\left(\frac{m^e}{n}\right) = \left(\frac{m}{n}\right)^e$. Vì $\left(\frac{m}{n}\right) \in \{-1, 0, 1\}$ và $e$ là số lẻ, luỹ thừa bậc $e$ giữ nguyên giá trị, tức $\left(\frac{m}{n}\right)^e = \left(\frac{m}{n}\right)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu chỉ thêm một chuỗi bit cố định (không ngẫu nhiên) vào đầu bản rõ $m$ trước khi tính $m^e \bmod n$ (ví dụ thêm `0x0002 || padding_cố_định || m`), cách này có khắc phục được vấn đề của textbook RSA không?

<details markdown="1">
<summary>Đáp án</summary>

Không. Thứ nhất, phép mã hoá vẫn tất định nên vẫn vi phạm IND-CPA. Thứ hai, ngay cả khi đệm ngẫu nhiên yếu như PKCS#1 v1.5, cấu trúc tuyến tính vẫn có thể bị khai thác bởi tấn công oracle (Bleichenbacher) hoặc tấn công Coppersmith nếu $e$ nhỏ.

</details>

### Bậc 5: Khám phá mở rộng

Tính xác suất một số nguyên $56$-bit ngẫu nhiên phân tích được thành tích $m = m_1 \cdot m_2$ với $m_1, m_2 \le 2^{30}$ (gợi ý: liên hệ ước lượng tỷ lệ số trơn hoặc thử nghiệm trên Python).

**Luyện tập thêm.** Dùng Tab 1 của Minh hoạ tương tác ở Bài 8 để kiểm chứng tính đồng hình nhân trên các cặp $(m_1, m_2)$ khác nhau.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- RSA sách giáo khoa tất định nên không thể đạt IND-CPA.
- Tính đồng hình nhân $(m_1 m_2)^e \equiv m_1^e m_2^e \pmod n$ làm hệ mã hoá dễ bị biến đổi bản mã (malleable) và bị phá vỡ dưới tấn công CCA.
- Bản rõ nhỏ ($m^e < n$), bản rõ phân tích được (meet-in-the-middle) và rò rỉ ký hiệu Jacobi cho thấy RSA bắt buộc phải đi kèm padding ngẫu nhiên chuẩn như OAEP hoặc dùng dạng RSA-KEM.

</div>

## Tài liệu tham khảo

- D. Boneh, A. Joux, P. Q. Nguyen, *Why Textbook ElGamal and RSA Encryption Are Insecure*, ASIACRYPT 2000.
- J. Katz, Y. Lindell, *Introduction to Modern Cryptography*, Chapter 12.

---
layout: post
title: "Trao đổi khoá Diffie–Hellman và các Giả thiết CDH, DDH"
chapter: '09'
order: 2
lang: vi
categories:
- chapter09
excerpt: "Giao thức trao đổi khoá Diffie–Hellman (1976), hệ phân cấp giả thiết DDH ⇒ CDH ⇒ DLP, và lý do cần dùng KDF (HKDF) trên khoá chung g^{ab}."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả đầy đủ giao thức trao đổi khoá **Diffie–Hellman (DH)** và chứng minh tính đúng đắn;
- phát biểu chính xác hai giả thiết **CDH (Computational Diffie–Hellman)** và **DDH (Decisional Diffie–Hellman)**, đồng thời chứng minh chuỗi suy luận $\text{DDH khó} \implies \text{CDH khó} \implies \text{DLP khó}$;
- giải thích vì sao giao thức thực tế luôn chạy **HKDF** trên $g^{ab}$ chứ không dùng trực tiếp $g^{ab}$ làm khoá AES.

</div>

## Bài toán mở đầu

Trước năm 1976, để dùng mã khối đối xứng như AES, Alice và Bob bắt buộc phải gặp mặt trực tiếp hoặc cử người đưa thư bí mật để trao trước một khoá chung $K$. Liệu hai người hoàn toàn xa lạ, chỉ nói chuyện qua một đường dây Internet bị nghe lén $100\%$, có thể tự tạo ra một **bí mật chung** mà kẻ nghe lén Eve bó tay không tính được không?

**Câu hỏi:** Phép màu toán học nào của **Diffie–Hellman** cho phép Alice và Bob đồng thuận được một bí mật chung công khai qua kênh nghe lén, và an toàn của nó đòi hỏi những giả thiết nào mạnh hơn DLP?

## Trực giác và Khám phá

Hãy tưởng tượng phép pha sơn một chiều (dễ trộn, khó tách):
1. Alice và Bob thống nhất công khai một màu nền $g$ (và nhóm $G$ bậc $q$).
2. Alice chọn bí mật $a$, pha thành $A = g^a$ gửi công khai cho Bob.
3. Bob chọn bí mật $b$, pha thành $B = g^b$ gửi công khai cho Alice.
4. Alice lấy $B$ của Bob và nâng lên bí mật $a$ của mình: $B^a = (g^b)^a = g^{ab}$.
5. Bob lấy $A$ của Alice và nâng lên bí mật $b$ của mình: $A^b = (g^a)^b = g^{ab}$.
Cả hai thu được **cùng một giá trị $K = g^{ab}$**, trong khi kẻ nghe lén Eve chỉ thấy $g, g^a, g^b$ mà không biết $a$ hay $b$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giả thiết CDH và DDH).** Cho $(G, q, g)$ và $a, b, c \leftarrow \mathbb{Z}_q$ độc lập ngẫu nhiên:
1. **CDH (Computational Diffie–Hellman):** Cho $(g, g^a, g^b)$, không thuật toán PPT nào tính được $g^{ab}$ với xác suất đáng kể.
2. **DDH (Decisional Diffie–Hellman):** Không thuật toán PPT nào phân biệt được bộ ba thật $(g, g^a, g^b, g^{ab})$ với bộ ba ngẫu nhiên $(g, g^a, g^b, g^c)$ với lợi thế đáng kể:
$$\Big\lvert \Pr[\mathcal{A}(g, g^a, g^b, g^{ab}) = 1] - \Pr[\mathcal{A}(g, g^a, g^b, g^c) = 1] \Big\rvert \le \operatorname{negl}(\lambda).$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Phân cấp Giả thiết).** Trên mọi nhóm cyclic:
$$\text{DDH khó} \implies \text{CDH khó} \implies \text{DLP khó}.$$
(Ngược lại không chắc đúng: tồn tại những nhóm ghép cặp trong đó CDH vẫn khó nhưng DDH bị phá ngay lập tức!)
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (Quy dẫn).**
- Nếu phá được DLP (tìm được $a$ từ $g^a$), kẻ tấn công tính ngay $(g^b)^a = g^{ab}$ để phá CDH. Vậy $\text{CDH khó} \implies \text{DLP khó}$.
- Nếu phá được CDH (tính được $z = g^{ab}$ từ $g^a, g^b$), kẻ phân biệt DDH chỉ cần kiểm tra xem thành phần thứ 4 có bằng $z$ hay không! Vậy $\text{DDH khó} \implies \text{CDH khó}$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chạy Diffie–Hellman và phá DDH trên nhóm toàn $(\mathbb{Z}/p\mathbb{Z})^\times$).**
Trong `labs/chapter09/lab09_dh_elgamal.py`, với $p = 2039$ (số nguyên tố an toàn $2 \times 1019 + 1$) và phần tử sinh toàn nhóm $g = 2$ (bậc $2038$):
- Nếu dùng $g = 2$ (bậc chẵn), bit chẵn lẻ của $a$ và $b$ lộ qua ký hiệu Legendre $\left(\frac{g^a}{p}\right) = (-1)^a$! Vì vậy DDH **bị phá** trên toàn nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$: nếu $a, b$ cùng lẻ thì $g^{ab}$ phải có Legendre $-1$, trong khi $g^c$ ngẫu nhiên có $50\%$ ra $+1$!
- **Cách sửa:** Chọn phần tử sinh $g = 2^2 = 4$ có bậc nguyên tố $q = 1019$ (hoặc trong thực tế $q$ dài $256$–$2048$ bit). Trên nhóm con bậc nguyên tố $q$, DDH được tin là khó!
</div>

## Ứng dụng

- **Trích xuất khoá đối xứng qua HKDF:** $g^{ab}$ là một phần tử nhóm không phân bố đều trên $\{0,1\}^{256}$ (ví dụ: không bao giờ là số chẵn hay chia hết hết dải bit đồng đều). Do đó TLS 1.3 và Signal luôn đưa $g^{ab}$ qua **HKDF-Extract** (Bài 07.05) để tạo khoá AES-256 phân bố đều.
- **Nhóm ghép cặp (Pairing Groups):** Trong chữ ký BLS12-381, ánh xạ song tuyến $e(g^a, g^b) = e(g, g)^{ab}$ cho phép kiểm tra $e(g^a, g^b) \stackrel{?}{=} e(g, g^c)$ để **phá DDH trong $O(1)$**, nhưng CDH vẫn khó!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Alice và Bob chọn $p = 23$, $g = 5$. Alice chọn $a = 6$, Bob chọn $b = 15$. Tính $A, B$ gửi công khai và khoá bí mật chung $K$.

<details markdown="1">
<summary>Đáp án</summary>

$A = 5^6 \bmod 23 = 8$; $B = 5^{15} \bmod 23 = 19$. Khoá chung: $K = B^a = 19^6 \bmod 23 = \mathbf{2}$ (và $A^b = 8^{15} \bmod 23 = \mathbf{2}$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Giả sử một kẻ tấn công có hộp đen giải được **CDH**, tức cho $(g^a, g^b)$ tính được $g^{ab}$, nhưng **chưa chắc** giải được DLP. Nếu Alice luôn dùng lại một khoá công khai tĩnh $A = g^a$, còn Bob luôn gửi $B = g^b$ mới mỗi phiên, kẻ tấn công dùng hộp đen CDH đọc trộm được toàn bộ các phiên không?

<details markdown="1">
<summary>Đáp án</summary>

Có! Với mỗi phiên, kẻ tấn công chỉ việc đưa $(A, B_i)$ vào hộp đen CDH để lấy ngay khoá phiên $K_i = g^{a b_i}$ mà chẳng cần tìm bí mật tĩnh $a$! (Điều này cho thấy CDH mạnh tương đương với việc bảo mật giao thức DH thụ động.)

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng trong nhóm $(\mathbb{Z}/p\mathbb{Z})^\times$ ($p > 2$ nguyên tố) với phần tử sinh toàn nhóm $g$ bậc $p - 1$, giả thiết **DDH không đúng** bằng cách chỉ ra một thuật toán phân biệt bộ $(g, g^a, g^b, g^{ab})$ với $(g, g^a, g^b, g^c)$ có lợi thế không nhỏ hơn $1/4$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $g$ là phần tử sinh bậc $p-1$ (chẵn), ký hiệu Legendre $\left(\frac{g^x}{p}\right) = (-1)^x$. Kẻ phân biệt tính $s_a = \left(\frac{g^a}{p}\right)$, $s_b = \left(\frac{g^b}{p}\right)$ và $s_z = \left(\frac{z}{p}\right)$ bằng tiêu chuẩn Euler. Với bộ DDH thật $z = g^{ab}$: $s_z = +1$ khi và chỉ khi $ab$ chẵn (xác suất $3/4$), và $s_z = -1$ khi và chỉ khi $s_a = s_b = -1$ (trùng khớp $100\%$!). Với bộ ngẫu nhiên $z = g^c$: $s_z$ bằng $\pm 1$ với xác suất $1/2$ độc lập. Tổng lợi thế phân biệt đạt $1 - 1/2 = 1/2$!

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Nếu dùng trực tiếp $g^{ab} \bmod p$ làm khoá 128 bit cho AES-128 (bằng cách lấy 128 bit thấp của $g^{ab}$), điều gì có thể xảy ra so với việc băm qua `HKDF(g^{ab})`?

<details markdown="1">
<summary>Đáp án</summary>

$g^{ab} \bmod p$ phân bố đều trên $\langle g \rangle \subset \mathbb{Z}_p^\times$ chứ **không** phân bố đều trên tập chuỗi bit $\{0,1\}^{128}$ (ví dụ nếu chỉ dùng nhóm bậc $q \mid (p-1)$, nhiều giá trị không bao giờ xuất hiện hoặc có độ lệch thống kê nhẹ nếu $p$ không phải luỹ thừa của $2$). `HKDF` băm phần tử nhóm thành chuỗi bit giả ngẫu nhiên chuẩn xác.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu giao thức **Diffie–Hellman 3 bên chỉ trong 1 vòng (Joux 2000)** dùng ánh xạ song tuyến $e(g^a, g^b)^c = e(g, g)^{abc}$, và lý do chính sự tồn tại của $e(\cdot, \cdot)$ khiến DDH bị phá trên nhóm gốc nhưng lại mở ra mật mã định danh (IBE) và chữ ký ngắn BLS!

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_dh_and_elgamal()` trong `labs/chapter09/test_lab09.py` để kiểm chứng Alice và Bob thu được cùng một khoá bí mật chung trên mô-đun $p = 2000000011$.

<details markdown="1">
<summary>Đáp án</summary>

`dh_shared_secret(b_pk, a_sk, p) == dh_shared_secret(a_pk, b_sk, p)` đúng tuyệt đối.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Diffie–Hellman** tạo bí mật chung $K = g^{ab}$ qua kênh công khai mà không cần chia sẻ bí mật trước.
- Phân cấp giả thiết: $\text{DDH khó} \implies \text{CDH khó} \implies \text{DLP khó}$.
- Luôn chạy Diffie–Hellman trong nhóm con bậc nguyên tố $q$ (tránh lộ Legendre) và trích xuất khoá qua **HKDF**.

</div>

## Tài liệu tham khảo

- W. Diffie, M. Hellman. "New Directions in Cryptography", *IEEE Trans. Information Theory*, 1976.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 9–11.

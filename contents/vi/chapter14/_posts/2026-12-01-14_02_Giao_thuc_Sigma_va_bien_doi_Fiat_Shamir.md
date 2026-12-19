---
layout: post
title: "Giao thức Σ và biến đổi Fiat–Shamir"
chapter: '14'
order: 2
lang: vi
categories:
- chapter14
excerpt: "Cấu trúc 3 bước cam kết–thử thách–phản hồi của giao thức Σ, độ đúng đắn đặc biệt, mô phỏng HVZK, giao thức Schnorr và biến đổi Fiat–Shamir."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả cấu trúc 3 lượt (**cam kết $a$ – thử thách $e$ – phản hồi $z$**) của giao thức $\Sigma$;
- chứng minh **độ đúng đắn đặc biệt (special soundness)** và **HVZK** cho giao thức Schnorr;
- áp dụng **biến đổi Fiat–Shamir** để chuyển giao thức tương tác thành chứng minh không tương tác (NIZK).

</div>

## Bài toán mở đầu

Giao thức 3-tô màu chứng minh được mọi bài toán NP nhưng quá chậm vì phải lặp hàng trăm vòng. Đối với các mệnh đề đại số có cấu trúc như "tôi biết logarit rời rạc $x$ sao cho $y = g^x$", liệu ta có thể chứng minh chỉ trong **một vòng $3$ bước duy nhất** — thậm chí đóng gói thành một tệp tin không cần người kiểm tra phải online?

## Trực giác và Khám phá

**Giao thức $\Sigma$** (đọc là Sigma, gợi hình chữ $\Sigma$ đi từ trái sang phải rồi quay lại) luôn có 3 lượt gửi: người chứng minh gửi **cam kết** $a$, người kiểm tra gửi **thử thách ngẫu nhiên** $e$, và người chứng minh trả lời **phản hồi** $z$. Ý tưởng cốt lõi là: $z$ phải kết hợp bí mật $x$ với số ngẫu nhiên $k$ sao cho từ *một* bản ghi $(a, e, z)$ thì không lộ $x$, nhưng nếu bị hỏi *hai* thử thách khác nhau $e_1 \ne e_2$ trên cùng một cam kết $a$ thì ta lập tức giải được hệ phương trình để **trích xuất $x$**.

## Định nghĩa và Kết quả chính

Một giao thức $\Sigma$ cho quan hệ NP $R = \{(x, w)\}$ thoả ba tính chất:

1. **Đầy đủ (Completeness):** nếu $(x, w) \in R$, người kiểm tra luôn chấp nhận bản ghi trung thực $(a, e, z)$.
2. **Đúng đắn đặc biệt (Special soundness):** tồn tại bộ trích xuất đa thức $\mathcal{E}$ nhận hai bản ghi chấp nhận $(a, e_1, z_1)$ và $(a, e_2, z_2)$ với $e_1 \ne e_2$ và xuất ra nhân chứng hợp lệ $w$.
3. **Không tiết lộ với người kiểm tra trung thực đặc biệt (SHVZK):** tồn tại bộ mô phỏng $S(x, e)$ sinh bản ghi $(a, e, z)$ phân phối giống hệt bản ghi thật.

Trong **giao thức Schnorr** trên nhóm con cấp nguyên tố $q$ của $\mathbb{F}_p^*$ với phần tử sinh $g$ và khoá công khai $y = g^x \bmod p$:

- $P$ chọn $k \xleftarrow{\$} \mathbb{Z}_q$, gửi $a = g^k \bmod p$.
- $V$ chọn $e \xleftarrow{\$} \mathbb{Z}_q$, gửi $e$.
- $P$ tính $z = (k + e x) \bmod q$, gửi $z$.
- $V$ kiểm tra $g^z \equiv a \cdot y^e \pmod p$.

**Trích xuất nhân chứng:** từ $g^{z_1} \equiv a y^{e_1}$ và $g^{z_2} \equiv a y^{e_2}$ suy ra $g^{z_1 - z_2} \equiv y^{e_1 - e_2}$, nên:

$$x \equiv (z_1 - z_2)(e_1 - e_2)^{-1} \pmod q.$$

**Mô phỏng SHVZK:** cho trước $e$, $S$ chọn ngẫu nhiên $z \xleftarrow{\$} \mathbb{Z}_q$ rồi đặt ngược $a = g^z \cdot y^{-e} \bmod p$. Khi đó $(a, e, z)$ chấp nhận chắc chắn và có phân phối giống hệt giao thức thật.

**Biến đổi Fiat–Shamir:** để loại bỏ tương tác, thay thử thách $e$ của người kiểm tra bằng đầu ra hàm băm $e = H(x, a) \bmod q$. Bằng chứng không tương tác là cặp $(a, z)$ (hoặc $(e, z)$). Trong mô hình tiên tri ngẫu nhiên (ROM), chứng minh thu được là an toàn và không tiết lộ tri thức.

## Ví dụ minh hoạ và Tính toán

Chọn $p = 23, q = 11, g = 4$ (vì $4^{11} \equiv 1 \pmod{23}$) và bí mật $x = 7$. Khoá công khai là $y = 4^7 \bmod 23 = 8$.

- Alice chọn $k = 5$, gửi $a = 4^5 \bmod 23 = 12$.
- Nếu $e_1 = 3$: $z_1 = (5 + 3 \cdot 7) \bmod 11 = 26 \bmod 11 = 4$. Kiểm tra: $4^4 \bmod 23 = 3$ và $12 \cdot 8^3 \bmod 23 = 3$ (đúng).
- Nếu Alice lỡ dùng lại $k = 5$ cho $e_2 = 8$: $z_2 = (5 + 8 \cdot 7) \bmod 11 = 61 \bmod 11 = 6$.
- Bộ trích xuất tính $(z_1 - z_2)(e_1 - e_2)^{-1} \equiv (4 - 6)(3 - 8)^{-1} \equiv (-2)(-5)^{-1} \equiv 9 \cdot 6^{-1} \equiv 9 \cdot 2 \equiv 7 = x \pmod{11}$.

## Ứng dụng

Giao thức $\Sigma$ và biến đổi Fiat–Shamir là động cơ phía sau chữ ký Schnorr, EdDSA, chứng minh bằng nhau của hai logarit rời rạc (Chaum–Pedersen) và chứng minh OR (cho phép chứng minh "tôi biết $w_0$ HOẶC $w_1$" mà không lộ bên nào — nền tảng của chữ ký vòng và bỏ phiếu kín).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với $p = 23, q = 11, g = 4, y = 8$, kiểm chứng bản ghi mô phỏng với $e = 2, z = 9$: tính $a = g^z y^{-e} \bmod 23$ và kiểm tra $g^z \equiv a y^e \pmod{23}$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Ta có $g^9 = 4^9 \equiv 18 \pmod{23}$, $y^2 = 8^2 = 64 \equiv 18 \pmod{23}$, nên $a = 18 \cdot 18^{-1} \equiv 1 \pmod{23}$. Kiểm tra: $1 \cdot 18 \equiv 18 \equiv 4^9 \pmod{23}$ (hợp lệ).
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Chứng minh rằng trong giao thức Schnorr, bộ trích xuất luôn thu được đúng $x$ nếu $e_1 \not\equiv e_2 \pmod q$ và $g$ là phần tử sinh của nhóm cấp nguyên tố $q$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Vì $g^{z_1 - z_2} \equiv y^{e_1 - e_2} \equiv g^{x(e_1 - e_2)} \pmod p$ và cấp của $g$ là $q$, ta có $z_1 - z_2 \equiv x(e_1 - e_2) \pmod q$. Do $q$ nguyên tố và $e_1 - e_2 \not\equiv 0 \pmod q$, nghịch đảo $(e_1 - e_2)^{-1} \bmod q$ tồn tại duy nhất, cho $x \equiv (z_1 - z_2)(e_1 - e_2)^{-1} \pmod q$.
</details>

### Bậc 3: Phân tích

Trong biến đổi Fiat–Shamir, nếu lập trình viên chỉ băm $e = H(a)$ mà quên đưa mệnh đề công khai $y$ (hoặc thông điệp $m$) vào đầu vào hàm băm, cuộc tấn công **đánh tráo (weak Fiat–Shamir)** diễn ra như thế nào?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Kẻ tấn công có thể chọn $a$ trước, tính $e = H(a)$, chọn $z$ bất kỳ, rồi chọn ngược $y = (g^z a^{-1})^{e^{-1}} \bmod p$ sao cho $(a, e, z)$ hợp lệ dù kẻ tấn công không biết logarit rời rạc của $y$. Do đó luôn phải băm cả ngữ cảnh công khai $y$ và thông điệp $m$.
</details>

### Bậc 4: Lập trình / Thực hành

Sử dụng các hàm `sigma_prove_dlog`, `sigma_verify_dlog` và `sigma_extract_witness` trong `labs/chapter14/lab14_shamir_pedersen.py` để kiểm nghiệm trường hợp dùng lại $k$ và trích xuất $x$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Chạy `python3 -m unittest test_lab14.py` trong `labs/chapter14/`. Hàm `sigma_extract_witness(e1, z1, e2, z2, q)` sẽ khôi phục chính xác $x = 7$ khi hai thử thách khác nhau chia sẻ cùng cam kết $a$.
</details>

### Bậc 5: Khám phá mở rộng

Trình bày kỹ thuật **chứng minh OR của Cramer–Damgård–Schoenmakers (CDS94)**: cho hai khoá công khai $y_0, y_1$, làm sao Alice chỉ biết $x_0$ có thể tạo một bản ghi $(a_0, a_1, e_0, e_1, z_0, z_1)$ với $e_0 \oplus e_1 = e$ mà không lộ cô biết $x_0$ hay $x_1$?

**Luyện tập thêm.**

1. Vì sao trong biến đổi Fiat–Shamir, nếu $P$ không chịu tương tác và thử thách chỉ $16$ bit thì $P$ có thể gian lận bằng cách thử $2^{16}$ giá trị $k$?
2. So sánh giao thức Schnorr với giao thức Chaum–Pedersen chứng minh $\log_g(y) = \log_h(z)$.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Giao thức $\Sigma$ gồm 3 lượt **cam kết $a$ – thử thách $e$ – phản hồi $z$**, bảo đảm đầy đủ, đúng đắn đặc biệt và SHVZK.
- Dùng lại số ngẫu nhiên $k$ cho hai thử thách khác nhau làm lộ trực tiếp bí mật $x = (z_1 - z_2)(e_1 - e_2)^{-1} \bmod q$.
- **Biến đổi Fiat–Shamir** $e = H(y, a)$ tạo bằng chứng không tương tác (NIZK), bắt buộc phải băm đầy đủ mệnh đề công khai.

</div>

## Tài liệu tham khảo

- Schnorr, C. P. (1991). *Efficient Signature Generation by Smart Cards*. Journal of Cryptology.
- Damgård, I. (2002). *On $\Sigma$-protocols*. Lecture Notes, Aarhus University.
- Fiat, A., & Shamir, A. (1986). *How to Prove Yourself: Practical Solutions to Identification and Signature Problems*. CRYPTO.

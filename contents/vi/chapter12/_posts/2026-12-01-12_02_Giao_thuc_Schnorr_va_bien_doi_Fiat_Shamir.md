---
layout: post
title: "Giao thức định danh Schnorr và Biến đổi Fiat–Shamir"
chapter: '12'
order: 2
lang: vi
categories:
- chapter12
excerpt: "Giao thức Sigma 3 bước (Cam kết – Thách thức – Phản hồi) của Claus-Peter Schnorr, chứng minh không tiết lộ thông tin (HVZK) và cách biến đổi Fiat–Shamir chuyển bằng chứng tương tác thành chữ ký số."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả cấu trúc $3$ bước (**Sigma protocol**: Commitment – Challenge – Response) của giao thức định danh Schnorr;
- chứng minh ba tính chất: **Completeness**, **Special Soundness** và **Honest-Verifier Zero-Knowledge (HVZK)**;
- giải thích cơ chế **Biến đổi Fiat–Shamir** dùng hàm băm $e = H(r, pk, m)$ để loại bỏ tương tác và tạo chữ ký số.

</div>

## Bài toán mở đầu

Giả sử Alice muốn chứng minh cho Bob thấy cô thực sự biết khoá bí mật $x$ tương ứng với khoá công khai $y = g^x \bmod p$, **nhưng tuyệt đối không được để lộ một bit nào về $x$**. Làm thế nào Alice chứng minh điều mình biết mà không gửi $x$, rồi làm sao biến cuộc đối thoại trực tiếp đó thành một chữ ký số tĩnh gửi qua email?

**Câu hỏi:** Ba bước đối thoại của Schnorr hoạt động ra sao, và hàm băm đã thay thế người kiểm chứng Bob trong biến đổi Fiat–Shamir như thế nào?

## Trực giác và Khám phá

1. **Giao thức định danh Schnorr (3 bước tương tác):**
   - **Bước 1 (Cam kết — Commit):** Alice chọn số ngẫu nhiên $k \xleftarrow{\$} \mathbb{Z}_q$, gửi $r = g^k \bmod p$ cho Bob. (Tạo một "khoá bí mật tạm" để che $x$).
   - **Bước 2 (Thách thức — Challenge):** Bob chọn ngẫu nhiên $e \xleftarrow{\$} \mathbb{Z}_q$ gửi lại cho Alice.
   - **Bước 3 (Phản hồi — Response):** Alice tính $s = (k + e \cdot x) \bmod q$ gửi Bob. Bob kiểm tra $g^s \stackrel{?}{\equiv} r \cdot y^e \pmod p$.
   - *Vì sao Bob tin?* Nếu Alice không biết $x$ mà chỉ đoán trước thử thách $e$, cô có thể gian lận đúng $1$ câu hỏi. Nhưng nếu Bob có thể hỏi hai thử thách $e_1 \neq e_2$ trên cùng cam kết $r$, chỉ ai biết $x$ mới trả lời được cả hai!
2. **Biến đổi Fiat–Shamir (1986):** Thay vì chờ Bob gửi số ngẫu nhiên $e$, Alice **tự tính thách thức bằng hàm băm mật mã**: $e = H(r \parallel y \parallel m)$! Vì hàm băm được mô hình hoá như một **Oracle Ngẫu nhiên** không thể đoán trước đầu ra trước khi cố định $r$ và $m$, Alice buộc phải cam kết $r = g^k$ trước khi biết $e$, biến bằng chứng tương tác thành chữ ký số không tương tác $\sigma = (r, s)$ gắn chặt vào thông điệp $m$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Ba tính chất của Giao thức Sigma).** Cho nhóm $G = \langle g \rangle$ cấp nguyên tố $q$ và quan hệ $(y, x)$ với $y = g^x$:

1. **Completeness (Đầy đủ):** Nếu Alice biết $x$ và làm đúng giao thức, Bob luôn chấp nhận ($g^{k + ex} = g^k (g^x)^e = r \cdot y^e$).
2. **Special Soundness (Độ tin cậy đặc biệt):** Từ bất kỳ hai bản ghi hợp lệ $(r, e_1, s_1)$ và $(r, e_2, s_2)$ có **cùng cam kết $r$** và $e_1 \neq e_2$, có thể trích xuất trực tiếp bí mật:

$$
x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod q.
$$

3. **HVZK (Không tiết lộ thông tin với người kiểm chứng trung thực):** Một bộ giả lập không biết $x$ vẫn sinh được bản ghi $(r, e, s)$ phân phối giống hệt thực tế bằng cách chọn $s, e \xleftarrow{\$} \mathbb{Z}_q$ trước rồi đặt $r = g^s y^{-e}$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (An toàn của Biến đổi Fiat–Shamir — Pointcheval, Stern 1996).** Nếu giao thức định danh gốc thoả Completeness, Special Soundness và HVZK (với không gian thách thức lớn $q \ge 2^{2\lambda}$), thì chữ ký số thu được từ Biến đổi Fiat–Shamir đạt an toàn **EUF-CMA** trong Mô hình Oracle Ngẫu nhiên (chứng minh qua **Forking Lemma**).

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Trích xuất khoá khi vi phạm quy tắc cam kết).** Trên nhóm con cấp $q = 1019$ modulo $p = 2039$, $g = 4$, Alice có $x = 317$ ($y = 4^{317} \bmod 2039$).

- Nếu dùng cùng $k = 123$ ($r = 4^{123} \bmod 2039$) cho hai thông điệp khác nhau dẫn tới $e_1, e_2$: ta tính $s_1 = (123 + 317 e_1) \bmod 1019$ và $s_2 = (123 + 317 e_2) \bmod 1019$.
- Kẻ quan sát lấy hiệu: $s_1 - s_2 \equiv 317(e_1 - e_2) \pmod{1019}$, suy ra $x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod 1019 = 317$. Đây chính là cơ chế vừa chứng minh Special Soundness, vừa cho thấy lý do **tuyệt đối không được lặp $k$** trong chữ ký Schnorr!

</div>

## Ứng dụng

Biến đổi Fiat–Shamir không chỉ tạo ra **chữ ký Schnorr** (nền tảng của Ed25519 và Bitcoin Taproot) mà còn là cầu nối biến mọi **bằng chứng tương tác Zero-Knowledge (ZKP)** thành **bằng chứng không tương tác (NIZK / zk-SNARKs / zk-STARKs)** — dùng rộng rãi trong hệ thống bỏ phiếu điện tử, tiền mã hoá bảo mật và mở rộng Layer-2 Rollups.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với $p = 23, q = 11, g = 2$ ($2^{11} \equiv 1 \pmod{23}$), Alice có $x = 6$, $y = 2^6 \bmod 23 = 18$. Chọn $k = 3$ ($r = 2^3 = 8$) và thách thức $e = 4$. Tính $s$ và kiểm tra $g^s \equiv r \cdot y^e \pmod{23}$.

<details markdown="1">
<summary>Đáp án</summary>

$s = (3 + 4 \cdot 6) \bmod 11 = 27 \bmod 11 = 5$. Kiểm tra: $g^s = 2^5 \bmod 23 = 32 \bmod 23 = 9$. Vế phải: $r \cdot y^e = 8 \cdot 18^4 \bmod 23$: $18 \equiv -5 \pmod{23}$, $(-5)^2 = 25 \equiv 2$, $(-5)^4 \equiv 4$, nên $8 \cdot 4 = 32 \equiv 9 \pmod{23}$. Khớp!

</details>

### Bậc 2: Hiểu khái niệm

Tại sao bộ giả lập HVZK có thể tạo ra bản ghi $(r, e, s)$ hợp lệ **mà không biết $x$**, nhưng lại **không** dùng được cách đó để giả mạo chữ ký Fiat–Shamir cho thông điệp $m$?

<details markdown="1">
<summary>Đáp án</summary>

Bộ giả lập HVZK phải **chọn $e$ trước** rồi mới suy ra $r = g^s y^{-e}$. Trong chữ ký Fiat–Shamir, giá trị $e = H(r \parallel y \parallel m)$ lại phụ thuộc vào $r$! Nếu chọn $e$ trước rồi tính $r$, xác suất để $H(r \parallel y \parallel m)$ rơi trúng lại đúng giá trị $e$ ban đầu chỉ là $1/q \approx 2^{-256}$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh tính **Special Soundness** của giao thức Schnorr: từ $g^{s_1} \equiv r y^{e_1} \pmod p$ và $g^{s_2} \equiv r y^{e_2} \pmod p$ với $e_1 \not\equiv e_2 \pmod q$, suy ra $x = (s_1 - s_2)(e_1 - e_2)^{-1} \bmod q$ thoả $g^x \equiv y \pmod p$.

<details markdown="1">
<summary>Đáp án</summary>

Chia hai đồng dư thức (vì $r, y \in \langle g \rangle$): $g^{s_1 - s_2} \equiv y^{e_1 - e_2} \pmod p$. Vì $q$ là số nguyên tố và $e_1 \not\equiv e_2 \pmod q$, tồn tại nghịch đảo $(e_1 - e_2)^{-1} \bmod q$. Luỹ thừa hai vế với $(e_1 - e_2)^{-1}$ cho $g^{(s_1 - s_2)(e_1 - e_2)^{-1}} \equiv y \pmod p$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu một lập trình viên cài đặt Biến đổi Fiat–Shamir cho chữ ký Schnorr nhưng quên đưa khoá công khai $y$ vào hàm băm (chỉ tính $e = H(r \parallel m)$ thay vì $e = H(r \parallel y \parallel m)$), điều gì có thể xảy ra trong hệ thống nhiều người dùng?

<details markdown="1">
<summary>Đáp án</summary>

Thiếu ràng buộc khoá công khai $y$ (weak Fiat–Shamir) có thể dẫn tới tấn công **related-key** hoặc tấn công đánh tráo khoá trong chữ ký đa bên (cho phép tạo $(y', r, s)$ hợp lệ cho một $y'$ giả mạo từ một chữ ký có sẵn). Luôn đưa đầy đủ cả thông số công khai và cam kết $(r \parallel y \parallel m)$ vào hàm băm!

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu **Bổ đề Phân nhánh (Forking Lemma)** của Pointcheval và Stern (1996): vì sao khi lập trình lại bộ Oracle Ngẫu nhiên tại thời điểm truy vấn $H(r \parallel y \parallel m)$ với hai giá trị $e_1 \neq e_2$, ta thu được hai bản ghi cùng $r$ để giải bài toán logarit rời rạc?

**Luyện tập thêm.** Chạy Tab 1 của Minh hoạ tương tác ở Bài 8 và `test_schnorr()` trong `labs/chapter12/test_lab12.py`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Giao thức định danh Schnorr ($r = g^k$, $e$, $s = k + ex \bmod q$) là giao thức Sigma $3$ bước thoả Completeness, Special Soundness và HVZK.
- Biến đổi Fiat–Shamir đặt $e = H(r \parallel y \parallel m)$, biến giao thức tương tác thành chữ ký số không tương tác EUF-CMA.
- Special Soundness vừa là công cụ chứng minh an toàn, vừa cảnh báo tuyệt đối không dùng lặp $k$.

</div>

## Tài liệu tham khảo

- C.-P. Schnorr, *Efficient Identification and Signatures for Smart Cards*, CRYPTO 1989.
- A. Fiat, A. Shamir, *How to Prove Yourself: Practical Solutions to Identification and Signature Problems*, CRYPTO 1986.
- D. Pointcheval, J. Stern, *Security Proofs for Signature Schemes*, EUROCRYPT 1996.

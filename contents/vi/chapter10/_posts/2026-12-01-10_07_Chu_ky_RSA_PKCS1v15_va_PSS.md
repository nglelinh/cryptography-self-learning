---
layout: post
title: "Chữ ký số RSA: PKCS#1 v1.5 và RSA-PSS"
chapter: '10'
order: 7
lang: vi
categories:
- chapter10
excerpt: "Cơ chế chữ ký số RSA theo mô hình Hash-and-Sign, sự khác biệt giữa chuẩn tất định PKCS#1 v1.5 và chuẩn ngẫu nhiên hoá có chứng minh an toàn EUF-CMA là RSA-PSS."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao chữ ký RSA sách giáo khoa ($\sigma = m^d \bmod n$) bị giả mạo tồn tại (existential forgery) và cách mô hình **Full-Domain Hash (FDH)** khắc phục;
- phân biệt cấu trúc chữ ký **RSASSA-PKCS1-v1_5** và **RSASSA-PSS (Probabilistic Signature Scheme)**;
- giải thích vì sao **RSA-PSS** có chứng minh quy giản chặt chẽ về an toàn **EUF-CMA** và được bắt buộc trong TLS 1.3.

</div>

## Bài toán mở đầu

Trong Bài 2 ta đã thấy tính đồng hình nhân làm sụp đổ mã hoá RSA sách giáo khoa. Điều tương tự xảy ra với chữ ký số: nếu Bob ký thông điệp $m$ bằng công thức trần $\sigma = m^d \bmod n$, kẻ tấn công thậm chí **không cần xin chữ ký của Bob** vẫn tự tạo được cặp $(m, \sigma)$ hợp lệ bằng cách chọn ngược $\sigma$ trước rồi đặt $m = \sigma^e \bmod n$!

**Câu hỏi:** Cần thêm lớp cấu trúc băm và đệm nào vào trước phép luỹ thừa $d$ để biến RSA thành chữ ký số đạt chuẩn **EUF-CMA** (không thể giả mạo dưới tấn công chọn thông điệp)?

## Trực giác và Khám phá

1. **Từ Textbook Sign đến Full-Domain Hash (FDH):** Thay vì ký trực tiếp $m$, người ký tính $y = H_{\mathrm{FDH}}(m) \in (\mathbb{Z}/n\mathbb{Z})^\times$ và xuất $\sigma = y^d \bmod n$. Nếu kẻ tấn công chọn trước $\sigma$ rồi tính $y = \sigma^e \bmod n$, họ không thể nghịch đảo hàm băm $H_{\mathrm{FDH}}$ để tìm ra $m$ tương ứng.
2. **PKCS#1 v1.5 Signature:** Định dạng tất định `0x00 || 0x01 || FF..FF || 0x00 || DigestInfo(Hash(m))`. Dù không có lỗi oracle như mã hoá, các trình phân tích ASN.1 sơ sài từng để lọt **lỗ hổng chữ ký $e=3$ của Bleichenbacher (2006)**: nếu verifier quên kiểm tra phần đệm kết thúc đúng vị trí cuối khối, kẻ tấn công có thể nhét dữ liệu rác vào cuối và lấy căn bậc ba để giả mạo chữ ký!
3. **RSA-PSS (Bellare–Rogaway, 1996):** Đưa thêm **muối ngẫu nhiên `salt`** cùng hàm sinh mặt nạ `MGF1` (tương tự OAEP nhưng dành cho chữ ký), cho phép chứng minh quy giản chặt (tight reduction) về Bài toán RSA và loại bỏ hoàn toàn các bẫy phân tích ASN.1.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (RSASSA-PKCS1-v1_5 — RFC 8017).** Với modulus $n$ dài $k$ byte và $T = \mathrm{ASN.1}(\mathsf{OID}_{\text{hash}} \parallel \mathsf{Hash}(M))$:

$$
EM = \texttt{0x00} \parallel \texttt{0x01} \parallel \underbrace{\texttt{0xFF}\dots\texttt{0xFF}}_{k - \lvert T \rvert - 3\text{ byte}} \parallel \texttt{0x00} \parallel T,
$$

chữ ký là $\sigma = EM^d \bmod n$. Khi kiểm tra, verifier phải tính lại $EM$ chuẩn và **so sánh từng byte toàn khối** $\sigma^e \bmod n \stackrel{?}{=} EM$.

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (RSASSA-PSS — RFC 8017).** Cho muối ngẫu nhiên `salt` ($sLen$ byte) và thông điệp $M$:

1. Tính $mHash = \mathsf{Hash}(M)$ và $M' = \texttt{0x00}^8 \parallel mHash \parallel salt$.
2. Tính $H = \mathsf{Hash}(M')$ ($hLen$ byte).
3. Tạo $DB = \texttt{0x00}\dots\texttt{0x00} \parallel \texttt{0x01} \parallel salt$ và $maskedDB = DB \oplus \mathsf{MGF1}(H, k - hLen - 1)$ (đặt các bit dư ở đầu thành $0$ để $EM < n$).
4. Tạo $EM = maskedDB \parallel H \parallel \texttt{0xBC}$ và xuất chữ ký $\sigma = EM^d \bmod n$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (An toàn của RSA-PSS — Bellare, Rogaway 1996; Coron 2002).** Trong Mô hình Oracle Ngẫu nhiên, nếu Bài toán RSA khó, thì **RSA-PSS** đạt an toàn **EUF-CMA** với quy giản **chặt (tight)** — không bị mất hệ số $q_S$ (số lần truy vấn ký) như FDH tất định.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Giả mạo chữ ký RSA sách giáo khoa và lỗi kiểm tra $e=3$).**

- *Giả mạo tồn tại:* Kẻ tấn công chọn $\sigma = 5$, tính $m = 5^{17} \bmod 3233 = 3070$. Cặp $(m = 3070, \sigma = 5)$ tự động vượt qua kiểm tra $\sigma^e \equiv m \pmod n$ dù không biết $d = 2753$.
- *Bài học PKCS#1 v1.5 với $e=3$:* Với $k = 256$ byte ($2048$ bit), nếu kẻ tấn công đặt `0x00 0x01 0xFF...0xFF 0x00 <ASN1_SHA256> <rác>` ở các bit cao của $EM$ và chỉnh các bit thấp `<rác>` sao cho $EM$ là một lập phương đúng ($EM = \sigma^3$), verifier nào chỉ kiểm tra từ đầu tới hết `<ASN1_SHA256>` mà quên kiểm tra độ dài phần đệm `0xFF` sẽ chấp nhận chữ ký giả $\sigma$!

</div>

## Ứng dụng

Trong **TLS 1.3 (RFC 8446)**, mọi chứng chỉ RSA khi ký thông điệp bắt tay `CertificateVerify` bắt buộc phải dùng **RSA-PSS** (`rsa_pss_rsae_sha256`, `rsa_pss_pss_sha256`); PKCS#1 v1.5 bị cấm hoàn toàn cho chữ ký phiên. Tuy vậy, PKCS#1 v1.5 vẫn xuất hiện rộng rãi trong các chứng chỉ X.509 cũ và chuẩn JWT `RS256` (bên cạnh `PS256` là RSA-PSS).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với $n = 3233, e = 17$, hãy tự tạo một cặp chữ ký giả mạo tồn tại $(m, \sigma)$ cho RSA sách giáo khoa bằng cách chọn $\sigma = 2$.

<details markdown="1">
<summary>Đáp án</summary>

Chọn $\sigma = 2$, tính $m = 2^{17} \bmod 3233 = 131072 \bmod 3233 = 1752$. Cặp $(m = 1752, \sigma = 2)$ là chữ ký hợp lệ của textbook RSA.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong kiểm tra chữ ký PKCS#1 v1.5, cách an toàn nhất là người kiểm tra **tự dựng lại toàn bộ chuỗi $EM$ mong đợi** rồi so sánh $\sigma^e \bmod n == EM$ thay vì dùng bộ phân tích (parser) đọc từng trường từ trái sang phải?

<details markdown="1">
<summary>Đáp án</summary>

Vì khi tự dựng $EM$ và so sánh bằng thời gian hằng toàn bộ $k$ byte, mọi biến dạng vị trí padding, số lượng byte `0xFF` sai, hay dữ liệu rác chèn vào cuối (tấn công Bleichenbacher $e=3$) đều bị loại bỏ tuyệt đối.

</details>

### Bậc 3: Phân tích và Chứng minh

Nếu Bob có hai chữ ký RSA sách giáo khoa hợp lệ $\sigma_1 = m_1^d \bmod n$ và $\sigma_2 = m_2^d \bmod n$, chứng minh kẻ tấn công tính được chữ ký cho $m_3 = m_1 m_2 \bmod n$ mà không cần gọi Bob.

<details markdown="1">
<summary>Đáp án</summary>

Tính $\sigma_3 = \sigma_1 \sigma_2 \bmod n$. Khi đó $\sigma_3^e \equiv \sigma_1^e \sigma_2^e \equiv m_1 m_2 \equiv m_3 \pmod n$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh `RS256` (PKCS#1 v1.5) và `PS256` (RSA-PSS) trong JWT: ký cùng một token JWT hai lần bằng cùng khoá bí mật, kết quả của thuật toán nào thay đổi mỗi lần ký và điều đó mang lại lợi ích gì về mặt chứng minh an toàn?

<details markdown="1">
<summary>Đáp án</summary>

`RS256` là tất định nên $2$ lần ký cho ra chữ ký giống hệt nhau; `PS256` dùng `salt` ngẫu nhiên nên mỗi lần ký cho ra một chữ ký khác nhau. Nhờ `salt` ngẫu nhiên, chứng minh an toàn quy giản trong Mô hình Oracle Ngẫu nhiên tránh được suy giảm xác suất theo số truy vấn ký $q_S$ (quy giản chặt).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chuẩn **Deterministic RSA-PSS** hoặc trường hợp $sLen = 0$ trong RFC 8017: khi đặt độ dài muối bằng $0$, tính chất gì của RSA-PSS thay đổi?

**Luyện tập thêm.** Kiểm tra hàm `pkcs1` và `pss` trong tài liệu RFC 8017 hoặc dùng thư viện `cryptography` của Python để ký và xác minh cùng một thông điệp bằng cả `PKCS1v15()` và `PSS()`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chữ ký RSA sách giáo khoa dễ bị giả mạo tồn tại và giả mạo nhân; cần mô hình Hash-and-Sign.
- PKCS#1 v1.5 là chữ ký tất định, đòi hỏi verifier dựng lại toàn bộ khối $EM$ để tránh lỗ hổng phân tích ASN.1 (đặc biệt khi $e=3$).
- RSA-PSS bổ sung muối ngẫu nhiên và `MGF1`, đạt chứng minh EUF-CMA chặt và là chuẩn bắt buộc trong TLS 1.3.

</div>

## Tài liệu tham khảo

- M. Bellare, P. Rogaway, *The Exact Security of Digital Signatures: How to Sign with RSA and Rabin*, EUROCRYPT 1996.
- RFC 8017, *PKCS #1 v2.2* & RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*.

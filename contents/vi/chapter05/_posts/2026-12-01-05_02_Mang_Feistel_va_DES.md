---
layout: post
title: "Mạng Feistel và DES"
chapter: '05'
order: 2
lang: vi
categories:
- chapter05
excerpt: "Mạng Feistel biến bất kỳ hàm vòng nào — kể cả không khả nghịch — thành một hoán vị khả nghịch với mạch mã hoá và giải mã giống hệt nhau; cấu trúc 16 vòng của DES và định lý Luby–Rackoff."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết công thức một vòng mạng Feistel và chứng minh nó luôn khả nghịch với mọi hàm vòng $F$;
- phát biểu định lý Luby–Rackoff về số vòng cần thiết để Feistel đạt PRP (3 vòng) và strong PRP (4 vòng);
- mô tả cấu trúc 16 vòng của DES (khối 64 bit, khoá hiệu dụng 56 bit, hàm $F$ gồm mở rộng $E$, 8 S-box $6 \to 4$ bit và hoán vị $P$);
- giải thích vì sao khoá 56 bit của DES không còn an toàn trước vét cạn phần cứng.

</div>

## Bài toán mở đầu

Trong mạng SPN, mỗi thành phần đều phải có mạch đảo ngược riêng để giải mã, làm tăng gấp đôi diện tích phần cứng. Năm 1973 tại IBM, Horst Feistel đề xuất một cấu trúc kỳ diệu cho phép dùng **đúng một hàm vòng $F$ duy nhất** — thậm chí $F$ không cần khả nghịch — mà cả khối vẫn giải mã được chính xác.

**Câu hỏi:** Phép toán đơn giản nào trên hai nửa $(L, R)$ của một khối $n$ bit đảm bảo tính khả nghịch tuyệt đối cho mọi hàm $F$, và cần bao nhiêu vòng Feistel để đạt an toàn PRP?

## Trực giác và Khám phá

Chia khối $n$ bit thành hai nửa đều nhau $(L_0, R_0) \in \{0, 1\}^{n/2} \times \{0, 1\}^{n/2}$. Ở vòng $i$ ($i = 1, \dots, r$) với khoá vòng $K_i$:

$$L_i = R_{i-1}, \qquad R_i = L_{i-1} \oplus F(R_{i-1}, K_i).$$

Điều kỳ diệu hiện ra ngay khi ta đảo ngược: vì $L_i = R_{i-1}$, ta đã biết ngay $R_{i-1}$! Chỉ cần tính $F(L_i, K_i)$ theo **chiều xuôi** rồi XOR với $R_i$ là thu lại $L_{i-1} = R_i \oplus F(L_i, K_i)$. Mạch giải mã giống hệt mạch mã hoá, chỉ cần đảo thứ tự khoá vòng từ $K_r$ về $K_1$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mạng Feistel $r$ vòng).** Cho họ hàm $F_K : \{0, 1\}^{n/2} \to \{0, 1\}^{n/2}$. Mạng Feistel $r$ vòng nhận đầu vào $(L_0, R_0)$ và khoá vòng $(K_1, \dots, K_r)$, tính lần lượt với $i = 1, \dots, r$:

$$L_i = R_{i-1}, \qquad R_i = L_{i-1} \oplus F_{K_i}(R_{i-1}),$$

và xuất $(R_r, L_r)$ (hoán đổi nửa cuối để mạch giải mã đồng nhất hoàn toàn với mạch mã hoá).
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tính khả nghịch vô điều kiện và Định lý Luby–Rackoff 1988).**

1. Với **mọi** hàm $F_{K_i}$ (kể cả hàm hằng hoặc không đơn ánh), mạng Feistel $r$ vòng luôn là một song ánh trên $\{0, 1\}^n$.
2. Nếu $F_{K_1}, \dots, F_{K_r}$ là các hàm giả ngẫu nhiên (PRF) độc lập, thì mạng Feistel **3 vòng** là một PRP an toàn, và mạng Feistel **4 vòng** là một **strong PRP** an toàn.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh ý 1.** Từ $(L_i, R_i)$, ta khôi phục duy nhất $(L_{i-1}, R_{i-1}) = \big(R_i \oplus F_{K_i}(L_i),\, L_i\big)$, bởi $R_i \oplus F_{K_i}(L_i) = L_{i-1} \oplus F_{K_i}(R_{i-1}) \oplus F_{K_i}(R_{i-1}) = L_{i-1}$. Hợp của $r$ song ánh là một song ánh. (Chứng minh ý 2 của Luby–Rackoff dùng chặn va chạm sinh nhật trên các đầu vào $R_i$.)
</div>

**DES (Data Encryption Standard — FIPS 46, 1977)** là mạng Feistel 16 vòng trên khối 64 bit với khoá 64 bit (8 bit kiểm tra chẵn lẻ, **56 bit khoá hiệu dụng**). Hàm vòng $F(R, K_i)$ biến đổi $R$ (32 bit) qua bốn bước: (1) mở rộng $E$ từ 32 lên 48 bit; (2) XOR với khoá vòng $K_i$ 48 bit; (3) chia thành tám nhóm 6 bit đi qua tám hộp thế **S-box** $6 \to 4$ bit tạo ra 32 bit; (4) hoán vị bit $P$.

<div class="textbook-statement" markdown="1">
**Vì sao DES bị loại bỏ?** Dù cấu trúc 16 vòng và 8 S-box của DES được thiết kế rất khéo (kháng thám mã vi sai đáng kinh ngạc vào thời điểm 1977), không gian khoá chỉ $2^{56} \approx 7{,}2 \times 10^{16}$ quá nhỏ. Năm 1998, cỗ máy **EFF Deep Crack** (chi phí 250 000 USD) vét cạn khoá DES trong 56 giờ; ngày nay cụm FPGA phá DES trong chưa đầy một ngày.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải mã tay một vòng Feistel với hàm $F$ không khả nghịch).** Xét khối 8 bit $(L_0, R_0) = (\texttt{1011}, \texttt{0101})$ và hàm vòng $F_K(R) = (R \mathbin{\&} K)$ (phép AND theo bit — rõ ràng không khả nghịch!) với $K_1 = \texttt{1100}$.

- **Mã hoá 1 vòng:** $F_{K_1}(R_0) = \texttt{0101} \mathbin{\&} \texttt{1100} = \texttt{0100}$. Do đó $L_1 = R_0 = \texttt{0101}$ và $R_1 = L_0 \oplus \texttt{0100} = \texttt{1011} \oplus \texttt{0100} = \texttt{1111}$.
- **Giải mã:** $R_0 = L_1 = \texttt{0101}$, và $L_0 = R_1 \oplus F_{K_1}(L_1) = \texttt{1111} \oplus (\texttt{0101} \mathbin{\&} \texttt{1100}) = \texttt{1111} \oplus \texttt{0100} = \texttt{1011}$. Khôi phục hoàn hảo dù hàm AND làm mất thông tin!
</div>

## Ứng dụng

Kiến trúc Feistel không chỉ tạo nên DES mà còn xuất hiện trong hàng loạt thiết kế hiện đại: **Blowfish**, **Twofish**, **Camellia**, chuẩn **OAEP** cho đệm RSA (Chương 10 — dùng Feistel 2 vòng với hàm băm làm hàm $F$), và các lược đồ mã hoá bảo toàn định dạng (Format-Preserving Encryption — NIST SP 800-38G FF1/FF3).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Thực hiện 2 vòng Feistel với $(L_0, R_0) = (\texttt{0110}, \texttt{1001})$, $F_K(R) = R \oplus K$, $K_1 = \texttt{1111}$, $K_2 = \texttt{0011}$. Kiểm tra lại bằng cách giải mã ngược.

<details markdown="1">
<summary>Đáp án</summary>

Vòng 1: $L_1 = \texttt{1001}$, $R_1 = \texttt{0110} \oplus (\texttt{1001} \oplus \texttt{1111}) = \texttt{0110} \oplus \texttt{0110} = \texttt{0000}$.
Vòng 2: $L_2 = \texttt{0000}$, $R_2 = \texttt{1001} \oplus (\texttt{0000} \oplus \texttt{0011}) = \texttt{1010}$.
Giải mã: $R_1 = L_2 = \texttt{0000}$, $L_1 = \texttt{1010} \oplus \texttt{0011} = \texttt{1001}$; tiếp tục $R_0 = \texttt{1001}$, $L_0 = \texttt{0000} \oplus (\texttt{1001} \oplus \texttt{1111}) = \texttt{0110}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao mạng Feistel **1 vòng** không bao giờ là một PRP an toàn, dù $F$ là PRF hoàn hảo?

<details markdown="1">
<summary>Đáp án</summary>

Ở 1 vòng, nửa trái đầu ra $L_1 = R_0$ lộ nguyên vẹn nửa phải đầu vào mà không qua biến đổi nào. Bộ phân biệt chỉ cần hỏi $E(0^{n/2} \parallel 0^{n/2})$ và kiểm tra nửa trái có bằng $0^{n/2}$ hay không.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Dựng một bộ phân biệt chỉ dùng **2 truy vấn** phá tính an toàn PRP của mạng Feistel **2 vòng**.

<details markdown="1">
<summary>Đáp án</summary>

Hỏi hai đầu vào có cùng nửa phải $R_0$: $(L_0, R_0)$ và $(L'_0, R_0)$ với $L_0 \neq L'_0$. Sau vòng 1: $L_1 = L'_1 = R_0$, còn $R_1 \oplus R'_1 = L_0 \oplus L'_0$. Sang vòng 2: $L_2 = R_1$ và $L'_2 = R'_1$, nên $L_2 \oplus L'_2 = L_0 \oplus L'_0$ luôn đúng với xác suất $1$! Với hoán vị ngẫu nhiên, đẳng thức này chỉ xảy ra với xác suất $2^{-n/2}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** DES có tính chất **bù khoá** (complementation property): $E_{\overline{K}}(\overline{x}) = \overline{E_K(x)}$, trong đó $\overline{u}$ là đảo mọi bit của $u$. Tính chất này giúp kẻ tấn công chọn bản rõ giảm thời gian vét cạn DES đi bao nhiêu lần?

<details markdown="1">
<summary>Đáp án</summary>

Giảm đi đúng **2 lần** (từ $2^{56}$ xuống $2^{55}$ phép mã hoá): kẻ tấn công xin hai bản mã $y_1 = E_K(x)$ và $y_2 = E_K(\overline{x})$. Khi thử một khoá $K'$, phép tính $E_{K'}(x)$ đồng thời kiểm tra cả $K'$ (so với $y_1$) lẫn $\overline{K'}$ (so $\overline{E_{K'}(x)}$ với $y_2$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao định lý Luby–Rackoff cần tới **4 vòng** (thay vì 3 vòng) để đạt **strong PRP**: hãy tự phác thảo cuộc tấn công 3 truy vấn (2 xuôi, 1 ngược) phân biệt mạng Feistel 3 vòng với một hoán vị ngẫu nhiên.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mạng Feistel đảm bảo khả nghịch vô điều kiện cho mọi hàm vòng $F$ và dùng chung một mạch cho mã hoá lẫn giải mã.
- Theo Luby–Rackoff, 3 vòng Feistel với PRF độc lập cho PRP, 4 vòng cho strong PRP.
- DES (Feistel 16 vòng, khối 64 bit, khoá 56 bit) đã lỗi thời do không gian khoá $2^{56}$ quá nhỏ trước phần cứng hiện đại.

</div>

## Tài liệu tham khảo

- M. Luby, C. Rackoff. "How to Construct Pseudorandom Permutations from Pseudorandom Functions". *SIAM Journal on Computing* 17(2), 1988.
- NIST. FIPS PUB 46-3, *Data Encryption Standard (DES)*, 1999.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 6.

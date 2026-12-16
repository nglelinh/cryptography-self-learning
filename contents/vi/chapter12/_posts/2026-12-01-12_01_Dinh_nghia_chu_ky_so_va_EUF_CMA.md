---
layout: post
title: "Định nghĩa Chữ ký số, EUF-CMA và Hash-and-Sign"
chapter: '12'
order: 1
lang: vi
categories:
- chapter12
excerpt: "Định nghĩa hình thức lược đồ chữ ký số (KeyGen, Sign, Verify), trò chơi an toàn EUF-CMA (không thể giả mạo dưới tấn công chọn thông điệp thích nghi) và mô hình Hash-and-Sign."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu định nghĩa hình thức ba thuật toán $(\mathsf{KeyGen}, \mathsf{Sign}, \mathsf{Verify})$ của một lược đồ chữ ký số;
- mô tả chính xác trò chơi an toàn **EUF-CMA** (Existential Unforgeability under Chosen-Message Attacks) và biến thể **SUF-CMA**;
- chứng minh vai trò của **hàm băm kháng va chạm** trong mô hình **Hash-and-Sign** và phân biệt chữ ký số với MAC.

</div>

## Bài toán mở đầu

Trong Chương 07, chúng ta đã biết **MAC** (như HMAC-SHA256) giúp Alice và Bob xác thực thông điệp nhờ dùng chung một khoá bí mật $K$. Nhưng MAC không thể giải quyết hai bài toán: (1) Alice muốn gửi một bản cập nhật phần mềm tới $10$ triệu người dùng mà không thể chia sẻ khoá $K$ cho tất cả (ai có $K$ đều tự giả mạo được bản cập nhật!); (2) khi tranh chấp xảy ra trước toà án, Bob có thể tự tạo ra MAC rồi vu khống cho Alice (không có tính **chống chối bỏ — non-repudiation**).

**Câu hỏi:** Cần yêu cầu an toàn toán học khắt khe nào để một chữ ký số thực sự không thể bị giả mạo dù kẻ tấn công được phép xin chữ ký lên hàng triệu thông điệp tuỳ ý?

## Trực giác và Khám phá

Khác với mã hoá đối xứng hay MAC (đối xứng), chữ ký số tách quyền **ký** (dùng khoá bí mật $sk$) khỏi quyền **xác minh** (dùng khoá công khai $pk$):

1. **Mức an toàn chuẩn vàng EUF-CMA:** Cho kẻ tấn công $\mathcal{A}$ toàn quyền nhận $pk$ và gửi hàng triệu thông điệp $m_1, m_2, \dots, m_q$ tuỳ chọn tới máy ký để nhận $\sigma_i = \mathsf{Sign}(sk, m_i)$. $\mathcal{A}$ chỉ cần tạo ra **duy nhất một** cặp $(m^*, \sigma^*)$ hợp lệ với $m^* \notin \{m_1, \dots, m_q\}$ (thông điệp $m^*$ thậm chí không cần có ý nghĩa tiếng người — *existential forgery*) là đã thắng cuộc! Một chữ ký đạt EUF-CMA bảo đảm xác suất thắng của $\mathcal{A}$ là không đáng kể.
2. **Hash-and-Sign:** Các thuật toán ký toán học (RSA, Schnorr, ECDSA) chỉ nhận đầu vào có độ dài cố định (ví dụ $256$ bit). Mô hình **Hash-and-Sign** băm thông điệp dài tuỳ ý $m \in \{0,1\}^*$ bằng hàm băm kháng va chạm $H$ rồi ký lên $H(m)$. Nếu $H$ bị tìm thấy va chạm $H(m_1) = H(m_2)$, kẻ tấn công chỉ việc xin chữ ký trên $m_1$ vô hại rồi tráo sang $m_2$ độc hại!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Lược đồ Chữ ký số).** Gồm ba thuật toán thời gian đa thức:

- $\mathsf{KeyGen}(1^\lambda) \to (pk, sk)$: sinh cặp khoá công khai / bí mật.
- $\mathsf{Sign}(sk, m) \to \sigma$: tạo chữ ký $\sigma$ cho thông điệp $m$.
- $\mathsf{Verify}(pk, m, \sigma) \to \{\texttt{True}, \texttt{False}\}$: xác minh chữ ký.

*Tính đúng đắn:* Với mọi $(pk, sk) \leftarrow \mathsf{KeyGen}(1^\lambda)$ và mọi $m$, $\Pr[\mathsf{Verify}(pk, m, \mathsf{Sign}(sk, m)) = \texttt{True}] = 1$.

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (An toàn EUF-CMA & SUF-CMA).** Trong trò chơi $\mathsf{Forge}_{\mathcal{A},\Pi}(\lambda)$:

1. Trọng tài sinh $(pk, sk) \leftarrow \mathsf{KeyGen}(1^\lambda)$ và gửi $pk$ cho $\mathcal{A}$.
2. $\mathcal{A}$ truy vấn thích nghi oracle $\mathcal{O}_{\mathsf{Sign}}(sk, \cdot)$ với các thông điệp $m_1, \dots, m_q$ thuộc tập $Q$, nhận lại $\sigma_i$.
3. $\mathcal{A}$ xuất $(m^*, \sigma^*)$.

- **EUF-CMA:** $\mathcal{A}$ thắng nếu $\mathsf{Verify}(pk, m^*, \sigma^*) = \texttt{True}$ và $m^* \notin Q$.
- **SUF-CMA (Strong Unforgeability):** $\mathcal{A}$ thắng nếu $\mathsf{Verify}(pk, m^*, \sigma^*) = \texttt{True}$ và $(m^*, \sigma^*) \notin \{(m_i, \sigma_i)\}_{i=1}^q$ (cấm cả việc biến đổi thành chữ ký khác $\sigma' \neq \sigma_i$ trên cùng $m_i$).

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (An toàn của mô hình Hash-and-Sign).** Nếu $\Pi$ là lược đồ chữ ký EUF-CMA trên không gian thông điệp cố định $\{0,1\}^\ell$ và $H: \{0,1\}^* \to \{0,1\}^\ell$ là hàm băm kháng va chạm (CRHF), thì lược đồ $\Pi_H$ định nghĩa bởi $\mathsf{Sign}_H(sk, m) = \mathsf{Sign}(sk, H(m))$ đạt an toàn **EUF-CMA** trên toàn bộ $\{0,1\}^*$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Phá vỡ Hash-and-Sign khi hàm băm mất tính kháng va chạm — sự cố MD5 năm 2008).** Năm 2008, nhóm nghiên cứu Sotirov và cộng sự đã lợi dụng va chạm **Chosen-Prefix MD5** để tạo ra hai chứng chỉ X.509 khác nhau nhưng có **cùng giá trị băm MD5**: một chứng chỉ là tên miền hợp pháp, còn chứng chỉ kia là một **Intermediate CA giả mạo** có quyền ký chứng chỉ cho mọi website trên thế giới! Sau khi nộp chứng chỉ hợp pháp cho một CA thương mại ký bằng `MD5 + RSA`, họ bê nguyên chữ ký $\sigma$ đó gắn vào chứng chỉ CA giả mạo — vượt qua kiểm tra `Verify(pk, MD5(cert_giả), σ) == True`!

</div>

## Ứng dụng

Chuẩn chữ ký số hiện đại (Ed25519, RSA-PSS, ECDSA với Low-$S$) đều hướng tới **SUF-CMA** thay vì chỉ EUF-CMA, vì trong các giao thức blockchain (như ID giao dịch Bitcoin `txid = SHA256(SHA256(tx))` trước SegWit), nếu kẻ tấn công biến đổi chữ ký $\sigma \to \sigma'$ trên cùng giao dịch $m$ (vi phạm SUF-CMA dù vẫn giữ EUF-CMA), mã `txid` sẽ thay đổi làm rối loạn hệ thống theo dõi giao dịch.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Một lược đồ chữ ký tạo cặp $(r, s)$ sao cho với mọi chữ ký hợp lệ $(r, s)$, cặp $(r, -s \bmod n)$ cũng là chữ ký hợp lệ cho cùng $m$. Lược đồ này có đạt **EUF-CMA** không và có đạt **SUF-CMA** không?

<details markdown="1">
<summary>Đáp án</summary>

Nó vẫn có thể đạt **EUF-CMA** (vì kẻ tấn công không tạo được chữ ký cho thông điệp *mới* $m^* \notin Q$), nhưng chắc chắn **không đạt SUF-CMA** vì từ $(m_1, (r, s))$ đã biết, kẻ tấn công tạo ngay được $(m_1, (r, -s \bmod n))$ hợp lệ mà chưa từng được ký.

</details>

### Bậc 2: Hiểu khái niệm

So sánh **Chữ ký số** và **MAC (Message Authentication Code)** trên ba tiêu chí: chia sẻ khoá, khả năng kiểm chứng công khai và tính chống chối bỏ.

<details markdown="1">
<summary>Đáp án</summary>

MAC dùng chung khoá bí mật $K$, chỉ các bên giữ $K$ mới kiểm tra được và không có tính chống chối bỏ (bất kỳ ai giữ $K$ đều tạo được thẻ tag). Chữ ký số dùng khoá công khai $pk$ để ai cũng kiểm tra được, chỉ duy nhất chủ nhân $sk$ tạo được chữ ký nên hỗ trợ phân phối công khai và chống chối bỏ.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh Định lý 1 (Hash-and-Sign): giả sử tồn tại kẻ tấn công $\mathcal{A}$ phá vỡ EUF-CMA của $\Pi_H$ với xác suất $\varepsilon$, hãy chỉ ra cách dùng $\mathcal{A}$ để hoặc phá kháng va chạm của $H$, hoặc phá EUF-CMA của $\Pi$.

<details markdown="1">
<summary>Đáp án</summary>

Khi $\mathcal{A}$ xuất giả mạo $(m^*, \sigma^*)$ với $m^* \notin Q$: xét hai trường hợp. (1) Nếu tồn tại $m_i \in Q$ sao cho $H(m^*) = H(m_i)$: cặp $(m^*, m_i)$ với $m^* \neq m_i$ là một va chạm tường minh của $H$! (2) Nếu $H(m^*) \notin \{H(m_i)\}_{i=1}^q$: cặp $(H(m^*), \sigma^*)$ là một giả mạo EUF-CMA hợp lệ cho lược đồ gốc $\Pi$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Nếu một hệ thống ký hợp đồng điện tử dùng SHA-256 làm hàm băm trong Hash-and-Sign, nhưng lại cho phép người dùng ký trực tiếp lên giá trị băm `digest` mà không kiểm tra định dạng thông điệp (blind/raw digest signing), điều gì xảy ra nếu có hai chuẩn định dạng khác nhau?

<details markdown="1">
<summary>Đáp án</summary>

Kẻ tấn công có thể lấy một tệp PDF độc hại, tính `d = SHA256(pdf)`, rồi lừa người dùng ký lên một chuỗi bytes ngẫu nhiên hoặc một yêu cầu xác thực có cùng giá trị băm đầu vào (cross-protocol attack). Do đó các chuẩn hiện đại (như Ed25519ctx hay domain separation) luôn thêm tiền tố ngữ cảnh rõ ràng trước khi băm.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chi tiết kỹ thuật vụ tạo chứng chỉ Rogue CA bằng **Chosen-Prefix MD5 Collision (2008)** của Sotirov và cộng sự: họ đã phải dự đoán những trường nào của chứng chỉ X.509 (serial number, timestamp `notBefore`/`notAfter`) để cuộc tấn công khớp đúng giây CA ký?

**Luyện tập thêm.** Đọc lại bài học về va chạm hàm băm ở Chương 07 và đối chiếu với Định lý 1 của bài này.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chữ ký số $(\mathsf{KeyGen}, \mathsf{Sign}, \mathsf{Verify})$ tách biệt quyền ký ($sk$) và quyền xác minh công khai ($pk$).
- **EUF-CMA** cấm giả mạo trên bất kỳ thông điệp mới nào; **SUF-CMA** cấm cả việc biến đổi chữ ký trên thông điệp cũ.
- **Hash-and-Sign** bảo toàn an toàn EUF-CMA miễn là hàm băm $H$ còn giữ được tính kháng va chạm.

</div>

## Tài liệu tham khảo

- S. Goldwasser, S. Micali, R. Rivest, *A Digital Signature Scheme Secure Against Adaptive Chosen-Message Attacks*, SIAM J. Comput., 1988.
- A. Sotirov et al., *MD5 Considered Harmful Today: Creating a Rogue CA Certificate*, 25C3, 2008.

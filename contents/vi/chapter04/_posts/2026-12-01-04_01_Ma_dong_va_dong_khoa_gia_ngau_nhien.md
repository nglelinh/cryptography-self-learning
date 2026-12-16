---
layout: post
title: "Mã dòng và dòng khoá giả ngẫu nhiên"
chapter: '04'
order: 1
lang: vi
categories:
- chapter04
excerpt: "Mã dòng thay khoá ngẫu nhiên thật của one-time pad bằng dòng khoá giả ngẫu nhiên sinh từ khoá ngắn và nonce; định nghĩa an toàn IND-CPA và chứng minh rút gọn từ PRG."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cách mã dòng khắc phục giới hạn độ dài khoá của one-time pad bằng máy sinh giả ngẫu nhiên (PRG) và nonce;
- phân biệt mã dòng đồng bộ (synchronous) và mã dòng tự đồng bộ (self-synchronizing);
- phát biểu định nghĩa an toàn IND-EAV và IND-CPA cho mã dòng dùng nonce, và chứng minh rút gọn từ tính giả ngẫu nhiên của PRG;
- phân tích vì sao mã dòng thuần chỉ bảo mật chứ không đảm bảo tính toàn vẹn.

</div>

## Bài toán mở đầu

Ở Chương 02, Định lý Shannon chỉ ra một rào cản nghiệt ngã: muốn đạt bí mật hoàn hảo như one-time pad, khoá phải dài ít nhất bằng tổng độ dài mọi thông điệp cần gửi. Nếu một phiên gọi video truyền 2 gigabyte dữ liệu, hai bên không thể trao đổi trước một khoá 2 gigabyte.

**Câu hỏi:** Làm thế nào chỉ với một khoá bí mật ngắn 256 bit, hai bên vẫn mã hoá được hàng gigabyte dữ liệu một cách nhanh gọn, theo từng byte ngay khi dữ liệu tới, mà kẻ nghe lén thời gian đa thức không thể phân biệt được bản mã với chuỗi bit ngẫu nhiên?

## Trực giác và Khám phá

Ý tưởng của **mã dòng** (stream cipher) rất tự nhiên: giữ nguyên phép XOR đơn giản của one-time pad, nhưng thay băng khoá ngẫu nhiên thật bằng một **dòng khoá giả ngẫu nhiên** (pseudorandom keystream) sinh ra từ khoá ngắn $k$ (và một giá trị khởi tạo không lặp lại gọi là **nonce** hoặc **IV**).

- Với một thông điệp duy nhất, ta dùng máy sinh giả ngẫu nhiên $G(k)$ để giãn khoá $k \in \{0, 1\}^n$ thành dòng khoá dài $\ell$ bit, rồi tính $c = m \oplus G(k)$.
- Với nhiều thông điệp dùng chung khoá $k$, ta không được sinh lại cùng một dòng khoá $G(k)$; thay vào đó, bộ sinh nhận thêm một **nonce** $N$ công khai và đổi mới cho từng thông điệp: $c = (N, m \oplus \mathsf{KS}(k, N))$.

Trong mã dòng **đồng bộ** (như RC4, ChaCha20, AES-CTR), dòng khoá chỉ phụ thuộc vào $(k, N)$ và vị trí bit, không phụ thuộc bản rõ hay bản mã trước đó. Do vậy, một bit bị nhiễu trên đường truyền chỉ làm hỏng đúng 1 bit bản rõ tương ứng (không lan truyền lỗi), nhưng mất 1 bit trên kênh sẽ làm lệch đồng bộ toàn bộ phần sau nếu không có chỉ số gói. Ngược lại, mã dòng **tự đồng bộ** (như chế độ CFB, Chương 06) đưa vài bit bản mã gần nhất trở lại làm đầu vào trạng thái, giúp tự đồng bộ lại sau vài khối khi mất bit.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mã dòng một lần dùng PRG).** Cho $G : \{0, 1\}^n \to \{0, 1\}^{\ell(n)}$ là một máy sinh giả ngẫu nhiên (Bài 03.02). Mã dòng một lần $\Pi_G = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ trên không gian thông điệp $\{0, 1\}^{\ell(n)}$ được xác định bởi:

- $\mathsf{Gen}(1^n)$: chọn khoá $k \leftarrow \{0, 1\}^n$ đều.
- $\mathsf{Enc}_k(m) = G(k) \oplus m$.
- $\mathsf{Dec}_k(c) = G(k) \oplus c$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (An toàn IND-EAV của mã dòng từ PRG).** Nếu $G$ là một máy sinh giả ngẫu nhiên an toàn, thì mã dòng một lần $\Pi_G$ an toàn trước kẻ nghe lén thụ động (IND-EAV, Bài 03.01). Cụ thể, với mọi kẻ tấn công thời gian đa thức $\mathcal{A}$, tồn tại bộ phân biệt $\mathcal{D}$ chạy trong thời gian tương đương sao cho

$$\mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A}) \le \mathrm{Adv}^{\mathsf{prg}}_G(\mathcal{D}).$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta dùng kỹ thuật rút gọn (Bài 03.04). Từ kẻ tấn công $\mathcal{A}$ chống lại $\Pi_G$, dựng bộ phân biệt $\mathcal{D}$ nhận chuỗi đầu vào $w \in \{0, 1\}^{\ell(n)}$ (hoặc là $G(k)$ với $k$ đều, hoặc là $r$ chọn đều trên $\{0, 1\}^{\ell(n)}$):

1. $\mathcal{D}$ chạy $\mathcal{A}$ để nhận cặp thông điệp $(m_0, m_1)$ cùng độ dài $\ell(n)$.
2. $\mathcal{D}$ chọn bit ngẫu nhiên $b \leftarrow \{0, 1\}$, tính $c = w \oplus m_b$ và gửi $c$ cho $\mathcal{A}$.
3. $\mathcal{A}$ trả về dự đoán $b'$; $\mathcal{D}$ xuất $1$ nếu $b' = b$, và $0$ nếu ngược lại.

Khi $w = G(k)$, góc nhìn của $\mathcal{A}$ giống hệt trò chơi $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G}$, nên $\Pr[\mathcal{D}(G(k)) = 1] = \frac{1}{2} + \mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A})$. Khi $w = r$ ngẫu nhiên thật, $c = r \oplus m_b$ là bản mã one-time pad có bí mật hoàn hảo (Bài 02.03), nên $\Pr[\mathcal{D}(r) = 1] = \frac{1}{2}$. Lấy hiệu hai xác suất cho $\mathrm{Adv}^{\mathsf{prg}}_G(\mathcal{D}) = \mathrm{Adv}^{\mathsf{eav}}_{\Pi_G}(\mathcal{A})$. Vì $G$ là PRG, lợi thế này không đáng kể.
</div>

Để mã hoá **nhiều** thông điệp (an toàn IND-CPA), ta dùng một hàm giả ngẫu nhiên (PRF, Bài 03.03) hoặc một bộ sinh dòng khoá nhận cặp $(k, N)$ trong đó $N$ là **nonce** không bao giờ lặp lại với cùng khoá $k$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Mã dòng dùng nonce).** Một mã dòng dùng nonce $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ với không gian khoá $\mathcal{K}$ và không gian nonce $\mathcal{N}$ xác định $\mathsf{Enc}_k(N, m) = \mathsf{KS}(k, N, \lvert m \rvert) \oplus m$, trong đó $\mathsf{KS}(k, N, \ell)$ sinh $\ell$ bit dòng khoá từ khoá $k$ và nonce $N$. Yêu cầu sử dụng: với mỗi khoá $k$, mỗi giá trị $N \in \mathcal{N}$ được dùng tối đa một lần.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc an toàn cốt lõi.** Mã dòng đồng bộ **dễ uốn** (malleable) hệt như one-time pad: nếu kẻ tấn công lật một mặt nạ $\Delta$ trên bản mã $c' = c \oplus \Delta$, bản rõ giải mã sẽ là $m' = m \oplus \Delta$. Vì vậy, mã dòng thực tế **luôn** phải ghép với mã xác thực thông điệp (MAC) thành mã hoá có xác thực AEAD (ví dụ ChaCha20-Poly1305, Chương 06).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính dễ uốn của mã dòng).** Giả sử một giao dịch chuyển tiền có bản rõ ASCII $m = \text{"PAY 0100"}$ (8 byte) được mã hoá bằng mã dòng đồng bộ thành $c = m \oplus \mathsf{KS}(k, N)$. Kẻ đứng giữa không biết khoá $k$, nhưng biết byte thứ 4 (chỉ số 4, tính từ 0) chứa chữ số `'0'` (mã ASCII `0x30`) và muốn đổi thành `'9'` (`0x39`).

Kẻ tấn công tính mặt nạ tại byte thứ 4 là $\Delta_4 = \texttt{0x30} \oplus \texttt{0x39} = \texttt{0x09}$, rồi sửa $c'_4 = c_4 \oplus \texttt{0x09}$. Khi người nhận giải mã:

$$m'_4 = c'_4 \oplus \mathsf{KS}_4 = (m_4 \oplus \mathsf{KS}_4 \oplus \texttt{0x09}) \oplus \mathsf{KS}_4 = \texttt{0x30} \oplus \texttt{0x09} = \texttt{0x39} = \text{'9'}.$$

Số tiền biến từ `0100` thành `9100` mà không hề cần biết khoá $k$.
</div>

## Ứng dụng

Mã dòng đóng vai trò trụ cột trong các giao thức cần thông lượng cao, độ trễ thấp hoặc không có phần cứng tăng tốc AES:

- **Truyền thông di động và IoT:** mã hoá khung thoại/dữ liệu theo từng gói nhỏ với chi phí phần cứng rất thấp (lịch sử dùng A5/1, hiện nay dùng SNOW 3G, ZUC và ChaCha20).
- **Internet hiện đại (TLS 1.3, QUIC, WireGuard):** bộ mã hoá AEAD **ChaCha20-Poly1305** cho tốc độ cao và chạy theo thời gian hằng (chống tấn công kênh kề bộ nhớ đệm) trên mọi CPU điện thoại không có tập lệnh AES-NI.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Cho dòng khoá 2 byte đầu là `a5 3c` (hệ 16) và bản rõ là `48 69` (`"Hi"`). Tính bản mã, rồi kiểm tra giải mã ngược lại.

<details markdown="1">
<summary>Đáp án</summary>

`0x48 ^ 0xa5 = 0xed`, `0x69 ^ 0x3c = 0x55`. Bản mã là `ed 55`. Giải mã: `0xed ^ 0xa5 = 0x48`, `0x55 ^ 0x3c = 0x69`.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Một kênh truyền vô tuyến hay bị lật ngẫu nhiên 1 bit trên đường truyền (không mất bit). So sánh tác động của lỗi 1 bit này lên bản rõ giải mã khi dùng mã dòng đồng bộ so với mã khối chế độ CBC (nơi 1 bit sai làm hỏng cả khối 128 bit).

<details markdown="1">
<summary>Đáp án</summary>

Trong mã dòng đồng bộ, $m'_i = c'_i \oplus z_i$, nên lật 1 bit bản mã chỉ làm lật đúng 1 bit bản rõ tại cùng vị trí; không có lan truyền lỗi. Tuy nhiên, tính chất này cũng đồng nghĩa với việc không có bảo vệ toàn vẹn nếu thiếu MAC.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử trong Định nghĩa 1, máy sinh $G(k)$ luôn có bit cuối cùng bằng tổng XOR của tất cả các bit trước đó. Hãy dựng một kẻ tấn công $\mathcal{A}$ phá tính an toàn IND-EAV của $\Pi_G$ với lợi thế chính xác bằng $1/2$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $m_0 = 0^{\ell}$ (tổng chẵn lẻ bằng $0$) và $m_1 = 0^{\ell - 1}1$ (tổng chẵn lẻ bằng $1$). Với mọi $k$, $G(k)$ có tổng chẵn lẻ bằng $0$, nên bản mã $c = G(k) \oplus m_b$ có tổng chẵn lẻ bằng đúng $b$. $\mathcal{A}$ chỉ cần tính XOR tất cả các bit của $c$ và xuất kết quả đó: thắng với xác suất $1$, tức lợi thế $\lvert 1 - 1/2 \rvert = 1/2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao một mã dòng tất định không dùng nonce ($\mathsf{Enc}_k(m) = G(k) \oplus m$) có thể đạt an toàn IND-EAV nhưng **không bao giờ** đạt an toàn IND-CPA?

<details markdown="1">
<summary>Đáp án</summary>

Trong trò chơi IND-CPA, kẻ tấn công được hỏi hàm tiên tri mã hoá trước. Chỉ cần gửi $m = 0^{\ell}$ để nhận $c = G(k) \oplus 0^{\ell} = G(k)$, kẻ tấn công thu được toàn bộ dòng khoá và giải mã ngay bản mã thử thách $c^* = G(k) \oplus m_b$. Vì vậy mã hoá đa thông điệp bắt buộc phải dùng nonce mới hoặc mã hoá xác suất.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Giả sử một giao thức cần mã hoá hàng tỷ gói tin ngắn dưới cùng một khoá phiên 256 bit. Nếu nonce chỉ dài 32 bit và được chọn ngẫu nhiên cho mỗi gói, hãy ước lượng theo nghịch lý sinh nhật (Bài 03.03) sau bao nhiêu gói thì xác suất trùng nonce vượt quá $50\%$, và đề xuất cách chọn nonce an toàn hơn (bộ đếm so với ngẫu nhiên 96 bit hoặc 192 bit như XChaCha20).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mã dòng thay băng khoá ngẫu nhiên thật của OTP bằng dòng khoá giả ngẫu nhiên sinh từ khoá ngắn và nonce.
- Nếu $G$ là PRG an toàn, mã dòng một lần $\Pi_G$ đạt IND-EAV với lợi thế bị chặn bởi lợi thế phá $G$.
- Dùng đa thông điệp đòi hỏi nonce không bao giờ lặp lại; mọi mã dòng đồng bộ đều dễ uốn nên phải đi kèm MAC (AEAD).

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 3.
- C. Paar, J. Pelzl. *Understanding Cryptography*, Springer, 2010, Chương 2.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản thảo v0.6, Chương 3.

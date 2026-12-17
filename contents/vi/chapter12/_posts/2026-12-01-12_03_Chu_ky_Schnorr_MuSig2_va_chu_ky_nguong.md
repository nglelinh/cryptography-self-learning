---
layout: post
title: "Chữ ký Schnorr, MuSig2 và Chữ ký ngưỡng"
chapter: '12'
order: 3
lang: vi
categories:
- chapter12
excerpt: "Xác minh hàng loạt (batch verification) trên chữ ký Schnorr, giao thức đa chữ ký tuyến tính MuSig2 (2 vòng), tấn công Wagner nếu không có hệ số gộp khoá, và chữ ký ngưỡng FROST."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cơ chế **xác minh hàng loạt (batch verification)** bằng hệ số ngẫu nhiên $a_i$ cho chữ ký Schnorr;
- mô tả cách **MuSig2** ($2$ vòng) gộp nhiều khoá công khai và chữ ký thành một chữ ký Schnorr chuẩn $64$-byte duy nhất;
- hiểu lý do **tấn công Rogue-Key / Wagner** xảy ra nếu gộp khoá đơn giản và nguyên lý **chữ ký ngưỡng $(t, n)$ FROST**.

</div>

## Bài toán mở đầu

Trong một hệ thống cần $3$ giám đốc cùng ký duyệt giao dịch (3-of-3 multisig) hoặc $2$-trên-$3$ thành viên phê duyệt (2-of-3 threshold), nếu dùng ECDSA truyền thống, ta phải đính kèm cả $3$ chữ ký và $3$ khoá công khai lên sổ cái, làm lộ rõ ai đã ký và tốn gấp $3$ lần dung lượng. Chữ ký Schnorr có một siêu năng lực đại số: **tính tuyến tính** $s = k + e \cdot x$, cho phép gộp nhiều bên thành **một chữ ký đơn duy nhất** không thể phân biệt với chữ ký của $1$ cá nhân!

**Câu hỏi:** Tính tuyến tính của Schnorr giúp gộp chữ ký như thế nào, và vì sao MuSig2 cần hệ số băm khoá công khai và hai cam kết ngẫu nhiên?

## Trực giác và Khám phá

1. **Xác minh hàng loạt (Batch Verification):** Thay vì kiểm tra từng phương trình $g^{s_i} = r_i y_i^{e_i}$ ($N$ lần luỹ thừa tách rời), ta chọn các hệ số ngẫu nhiên $a_1, \dots, a_N \xleftarrow{\$} \{1, \dots, 2^{128}\}$ và kiểm tra **duy nhất một phương trình**:

$$
g^{\sum a_i s_i} \stackrel{?}{=} \prod_{i=1}^N r_i^{a_i} \prod_{i=1}^N y_i^{a_i e_i}.
$$

Phép kiểm tra đa luỹ thừa (multi-exponentiation với thuật toán Pippenger) nhanh hơn kiểm tra riêng lẻ từ $2\times$ đến $4\times$. (Bắt buộc phải có hệ số ngẫu nhiên $a_i$ để kẻ tấn công không bù trừ hai chữ ký sai thành đúng!).
2. **Đa chữ ký MuSig2 (2 vòng):**
   - Nếu gộp ngây thơ $Y_{\text{agg}} = \sum Y_i$, kẻ tấn công đăng ký $Y_2 = [x_2']G - Y_1$ sẽ tự ký được cho cả nhóm (Rogue-Key Attack). Hơn nữa, trong phiên bản 2 vòng ngây thơ, **tấn công tổng $k$ phần tử của Wagner (Drijvers et al., 2019)** phá được chữ ký đa bên khi mở nhiều phiên song song!
   - **MuSig2** giải quyết triệt để bằng hai kỹ thuật: (a) **Key Aggregation** với trọng số băm $Y_{\text{agg}} = \sum \ell_i Y_i$ ($\ell_i = H_{\text{agg}}(L, Y_i)$); (b) mỗi người gửi **hai** (hoặc nhiều) cam kết $(R_{i,1}, R_{i,2})$ ở Vòng 1, rồi trộn tuyến tính bằng hệ số $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$ thành $R = R_1 + [b]R_2$ để chặn tấn công Wagner.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Giao thức MuSig2 (Tóm tắt 2 vòng trên đường cong cấp $q$, điểm cơ sở $G$):**

- **Gộp khoá:** $L = (Y_1, \dots, Y_n)$, $\ell_i = H_{\text{agg}}(L, Y_i)$, $Y_{\text{agg}} = \sum_{i=1}^n [\ell_i] Y_i$.
- **Vòng 1 (có thể tiền tính trước khi biết $m$):** Mỗi bên $i$ chọn $(k_{i,1}, k_{i,2})$ và gửi $(R_{i,1}, R_{i,2}) = ([k_{i,1}]G, [k_{i,2}]G)$. Gom $R_1 = \sum R_{i,1}$, $R_2 = \sum R_{i,2}$.
- **Vòng 2:** Tính $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$, $R = R_1 + [b]R_2$, thách thức $e = H_{\text{sig}}(R, Y_{\text{agg}}, m)$. Mỗi bên gửi chữ ký thành phần:

$$
s_i = (k_{i,1} + b \cdot k_{i,2} + e \cdot \ell_i \cdot x_i) \bmod q.
$$

- **Tổng hợp:** $s = \sum_{i=1}^n s_i \bmod q$. Kết quả $(R, s)$ là một chữ ký Schnorr hợp lệ dưới khoá duy nhất $Y_{\text{agg}}$!

</div>

<div class="textbook-statement" markdown="1">

**Chữ ký ngưỡng $(t, n)$ FROST:** Dùng chia sẻ bí mật Shamir (Shamir Secret Sharing) phân mảnh $x$ thành $n$ phần $x_i$ sao cho bất kỳ **$t$ trên $n$** người tham gia (dùng hệ số nội suy Lagrange $\lambda_i$) cùng chạy $2$ vòng tương tự MuSig2 để tạo ra đúng $1$ chữ ký Schnorr $(R, s)$ duy nhất mà không cần tập hợp lại $x$ tại một máy chủ nào!

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kiểm chứng tổng hợp $s$ trong MuSig2).** Với $n = 2$ người ký, khi cộng $s = s_1 + s_2 \bmod q$:

$$
[s]G = [(k_{1,1} + k_{2,1}) + b(k_{1,2} + k_{2,2}) + e(\ell_1 x_1 + \ell_2 x_2)]G = R_1 + [b]R_2 + [e]Y_{\text{agg}} = R + [e]Y_{\text{agg}}.
$$

Người xác minh chỉ cần kiểm tra đúng $1$ chữ ký $(R, s)$ trước khoá $Y_{\text{agg}}$ — hoàn toàn không biết có $2$ hay $100$ người đứng sau đồng ký!

</div>

## Ứng dụng

- **Bitcoin Taproot (BIP-340 + BIP-327 MuSig2):** Cho phép các kênh Lightning Network và ví đa chữ ký trông y hệt giao dịch thông thường, giảm phí giao dịch và bảo vệ quyền riêng tư trên chuỗi.
- **Ví lưu ký tổ chức (MPC / Custody):** Giao thức **FROST** (RFC 9591) giúp các sàn giao dịch và tổ chức tài chính bảo vệ khoá gốc theo mô hình $t$-of-$n$ (ví dụ $3$-trên-$5$) với độ trễ chỉ $2$ vòng mạng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong bài toán kiểm tra chữ ký hàng loạt $g^{\sum a_i s_i} \stackrel{?}{=} \prod r_i^{a_i} y_i^{a_i e_i}$, giải thích chuyện gì xảy ra nếu ta đặt $a_1 = a_2 = 1$ (không chọn $a_i$ ngẫu nhiên) và có $2$ chữ ký giả $(r_1, s_1), (r_2, s_2)$ với $s_1 = s_1^{\text{đúng}} + 1$ và $s_2 = s_2^{\text{đúng}} - 1$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu cố định $a_1 = a_2 = 1$, sai số $+1$ và $-1$ ở $s_1 + s_2$ tự triệt tiêu nhau, khiến phương trình tổng vẫn thoả mãn dù cả hai chữ ký đều giả! Chọn ngẫu nhiên $a_i \in [1, 2^{128}]$ khiến xác suất triệt tiêu chỉ còn $2^{-128}$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trong MuSig2, Vòng 1 lại có thể **tiền tính trước (precompute)** khi chưa hề biết thông điệp $m$ cần ký?

<details markdown="1">
<summary>Đáp án</summary>

Vì $(R_{i,1}, R_{i,2}) = ([k_{i,1}]G, [k_{i,2}]G)$ chỉ phụ thuộc vào hai số ngẫu nhiên mới $k_{i,1}, k_{i,2}$ mà không phụ thuộc vào $m$. Khi có thông điệp $m$, các bên chỉ cần trao đổi **duy nhất $1$ vòng** cho $s_i$!

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao hệ số trộn $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$ (với 2 nonce $R_1, R_2$) ngăn được tấn công song song của Drijvers–Wagner lên giao thức đa chữ ký 2 vòng.

<details markdown="1">
<summary>Đáp án</summary>

Nếu chỉ có $1$ nonce $R$, kẻ tấn công mở nhiều phiên song song có thể cố định $R_i$ của người trung thực rồi dùng thuật toán Wagner ($k$-sum problem) tìm ra tổ hợp giá trị $e$ làm giả chữ ký. Khi có $2$ nonce trộn qua $b = H_{\text{non}}(R_1, R_2, Y_{\text{agg}}, m)$, kẻ tấn công không thể điều khiển được hiệu ứng cộng tuyến tính của $R = R_1 + [b]R_2$ trước khi cam kết xong toàn bộ $R_1, R_2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **Multisig truyền thống trên chuỗi** ($3$ chữ ký riêng lẻ), **MuSig2** ($n$-of-$n$) và **FROST** ($t$-of-$n$): khi nào nên dùng MuSig2 và khi nào bắt buộc dùng FROST?

<details markdown="1">
<summary>Đáp án</summary>

Cả MuSig2 và FROST đều xuất ra $1$ chữ ký Schnorr gọn $64$-byte. Dùng **MuSig2** khi mọi bên đều bắt buộc đồng ý ($n$-of-$n$, như kênh thanh toán 2 bên Lightning) vì không cần bước chia sẻ khoá phức tạp (DKG). Dùng **FROST** khi cần khả năng chịu lỗi/mất một vài thiết bị ($t$-of-$n$, ví dụ $2$-trên-$3$).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chuẩn **RFC 9591 (FROST: Flexible Round-Optimized Schnorr Threshold Signatures)**: xem cách FROST xử lý hệ số Lagrange $\lambda_i$ của nội suy Shamir khi chuyển từ phiên bản $n$-of-$n$ sang $t$-of-$n$.

**Luyện tập thêm.** Chạy hàm `schnorr_batch_verify` trong `labs/chapter12/lab12_schnorr.py` với danh sách $5$ chữ ký hợp lệ và thử thay $1$ chữ ký giả vào danh sách để kiểm chứng.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tính tuyến tính của Schnorr cho phép **xác minh hàng loạt** (dùng hệ số ngẫu nhiên $a_i$) nhanh gấp nhiều lần.
- **MuSig2** gộp khoá bằng trọng số $H_{\text{agg}}$ và dùng cặp nonce $(R_1, R_2)$ chống tấn công Wagner để tạo $1$ chữ ký duy nhất trong $2$ vòng.
- **FROST** mở rộng sang chữ ký ngưỡng $(t, n)$ qua chia sẻ bí mật Shamir, là chuẩn MPC hiện đại (RFC 9591).

</div>

## Tài liệu tham khảo

- J. Nick, T. Ruffing, Y. Seurin, *MuSig2: Simple Two-Round Schnorr Multi-Signatures*, CRYPTO 2021 (BIP-327).
- C. Komlo, I. Goldberg, *FROST: Flexible Round-Optimized Schnorr Threshold Signatures*, SAC 2020 (RFC 9591).

---
layout: post
title: "Tấn công Người đứng giữa (MITM) và Trao đổi khoá Xác thực"
chapter: '09'
order: 3
lang: vi
categories:
- chapter09
excerpt: "Vì sao Diffie–Hellman thuần tuý sụp đổ trước kẻ tấn công chủ động (MITM), vai trò của chữ ký số và chứng chỉ PKI trong TLS 1.3 (SIGMA / AKE), và ràng buộc ngữ cảnh transcript."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô phỏng chi tiết **tấn công Người đứng giữa (Man-in-the-Middle — MITM)** phá vỡ Diffie–Hellman không xác thực;
- giải thích cách kết hợp **chữ ký số / chứng chỉ PKI** và **băm toàn bộ bản ghi phiên (transcript hash)** để xây dựng Trao đổi khoá Xác thực (**AKE** / mẫu **SIGMA** của TLS 1.3);
- phân biệt an toàn **thụ động** (kẻ nghe lén Eve) với an toàn **chủ động** (kẻ chặn sửa gói tin Mallory).

</div>

## Bài toán mở đầu

Giao thức Diffie–Hellman thuần tuý bảo vệ hoàn hảo trước kẻ nghe lén thụ động Eve. Nhưng trên Internet thực tế, bộ định tuyến, Wi-Fi công cộng hay ISP hoàn toàn có thể **chặn, xoá và thay đổi** gói tin đang bay! Khi Alice nhận được giá trị $B$, làm sao Alice biết chắc $B$ thực sự đến từ Bob chứ không phải do Mallory tự bịa ra?

**Câu hỏi:** Tấn công Người đứng giữa (MITM) đánh gục Diffie–Hellman thuần tuý như thế nào, và tại sao chỉ ký đơn thuần lên $g^b$ vẫn chưa đủ nếu thiếu **xác thực bản ghi (transcript binding)**?

## Trực giác và Khám phá

Nếu Alice và Bob không xác thực lẫn nhau:
- Alice gửi $A = g^a$ đi; Mallory chặn lại, giữ $A$ và gửi $M = g^m$ sang cho Bob.
- Bob gửi $B = g^b$ đi; Mallory chặn lại, giữ $B$ và gửi $M = g^m$ sang cho Alice.
- Alice tưởng $M$ là của Bob nên tính khoá $K_{AM} = g^{am}$; Bob tưởng $M$ là của Alice nên tính khoá $K_{MB} = g^{mb}$.
- Mallory nắm cả $K_{AM}$ lẫn $K_{MB}$: giải mã mọi tin từ Alice, đọc/sửa tuỳ thích, rồi mã hoá lại gửi sang Bob mà cả hai nạn nhân đều không hề hay biết!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Trao đổi khoá Xác thực — AKE).** Một giao thức AKE bảo đảm:
1. **Tính đúng đắn:** Hai bên trung thực kết thúc với cùng một khoá phiên $K$ và đồng thuận về danh tính đối tác.
2. **An toàn khoá phiên (CK / eCK):** Ngay cả khi kẻ tấn công chủ động kiểm soát hoàn toàn mạng (chặn, chèn, phát lại, làm lộ khoá phiên cũ), khoá $K$ của phiên mục tiêu vẫn không phân biệt được với chuỗi ngẫu nhiên.
</div>

<div class="textbook-statement" markdown="1">
**Mẫu SIGMA (Sign-and-MAC — Nền tảng của IKEv2 và TLS 1.3).** Để chống MITM lẫn tấn công phản chiếu danh tính (UKSV), Bob ký bằng khoá dài hạn của mình lên **toàn bộ bản ghi trao đổi** $\mathsf{H}(A \parallel B \parallel \text{metadata})$ (không chỉ ký mỗi $B$!), đồng thời dùng MAC bằng khoá dẫn xuất từ $g^{ab}$ để chứng minh mình thực sự sở hữu khoá phiên.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bẫy ký thiếu ngữ cảnh trong DH).**
Giả sử Bob chỉ ký mỗi giá trị công khai của mình: $\sigma_B = \mathsf{Sign}_{sk_B}(B)$, rồi gửi $(B, \sigma_B)$ cho Alice. Nếu không gắn danh tính Alice hoặc bản ghi phiên $(A, B)$ vào chữ ký, kẻ tấn công có thể dùng lại $(B, \sigma_B)$ trong một phiên khác hoặc khiến Bob hiểu nhầm mình đang nói chuyện với Mallory thay vì Alice (**Unknown Key-Share Attack**).
Trong **TLS 1.3**, máy chủ ký `CertificateVerify` lên `SHA-256("TLS 1.3, server CertificateVerify" || Transcript-Hash(ClientHello || ServerHello || Certificate))`, khoá chặt cả $A$ của client lẫn $B$ của server!
</div>

## Ứng dụng

- **TLS 1.3 (HTTPS):** Xác thực 1 chiều (Server gửi chứng chỉ X.509 + `CertificateVerify` ký lên transcript ECDHE) hoặc 2 chiều (mTLS).
- **SSH (`ssh-ed25519`):** Máy chủ ký lên **exchange hash $H$** (chứa cookie, khoá DH $A, B$, khoá chủ công khai), lần đầu kết nối hiện vân tay khoá (TOFU — Trust On First Use).
- **Xác minh ngoài băng tần (Safety Numbers trong Signal / WhatsApp):** Hai người dùng đối chiếu mã QR / 60 chữ số (hàm băm khoá định danh dài hạn) để phát hiện 100% tấn công MITM của máy chủ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Dùng số liệu trong Tab 1 của `dlog_dh_lab.html` ($p = 2039, g = 4, a = 317, b = 642$) khi bật MITM ($m = 555$). Tính giá trị $K_{AM} = g^{am} \bmod p$ và $K_{MB} = g^{mb} \bmod p$ mà Mallory thiết lập với Alice và Bob.

<details markdown="1">
<summary>Đáp án</summary>

Với $p = 2039, g = 4$: Alice gửi $A = 4^{317} \bmod 2039 = 558$, Bob gửi $B = 4^{642} \bmod 2039 = 577$, Mallory gửi $M = 4^{555} \bmod 2039 = 1712$. Khi đó $K_{AM} = 1712^{317} \bmod 2039 = 123$ và $K_{MB} = 1712^{642} \bmod 2039 = 99$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao bật HTTPS (biểu tượng ổ khoá trên trình duyệt) lại ngăn chặn được tấn công MITM trên Wi-Fi quán cà phê, trong khi Diffie–Hellman thuần tuý trên HTTP lại thất bại?

<details markdown="1">
<summary>Đáp án</summary>

HTTPS xác thực tham số ECDHE của máy chủ bằng chữ ký số gắn với **Chứng chỉ số (X.509)** do Tổ chức Chứng thực (CA) tin cậy cấp. Bộ định tuyến Wi-Fi giả mạo không có khoá bí mật khớp với chứng chỉ tên miền đích nên không thể giả mạo chữ ký `CertificateVerify`.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Mô tả **Tấn công Chia sẻ khoá không rõ nguồn (Unknown Key-Share Attack — UKS)** nếu Bob ký lên $(A, B)$ mà **không** bao gồm danh tính người nhận và không có bước xác nhận MAC (như trong mẫu SIGMA).

<details markdown="1">
<summary>Đáp án</summary>

Mallory chặn $A = g^a$ của Alice, chuyển tiếp nguyên vẹn $A$ cho Bob dưới danh nghĩa "Tôi là Mallory". Bob tính $K = A^b = g^{ab}$ và tưởng đang chia sẻ $K$ với Mallory! Nếu một giao thức thiếu xác thực danh tính hai bên và xác nhận khoá MAC, Alice lại tưởng $K$ chia sẻ với Bob, gây lệch danh tính nghiêm trọng trong giao dịch tài chính hoặc kiểm soát truy cập.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh hai cách phòng chống MITM: **PKI / Chứng chỉ CA tập trung** (HTTPS) và **TOFU + Safety Numbers** (SSH / Signal). Cách nào dễ triển khai đại trà hơn, cách nào chống lại được chính nhà cung cấp dịch vụ bị xâm nhập?

<details markdown="1">
<summary>Đáp án</summary>

PKI/CA cho phép trình duyệt tin ngay lập tức hàng triệu website lạ nhờ các Root CA cài sẵn (dễ dùng đại trà, nhưng phụ thuộc vào độ tin cậy của hàng trăm CA). TOFU + Safety Numbers không cần bên thứ ba CA: nếu người dùng đối chiếu Safety Numbers trực tiếp hoặc qua kênh phụ tin cậy, ngay cả máy chủ Signal/CA giả mạo cũng bị phát hiện 100%.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu giao thức **PAKE (Password-Authenticated Key Exchange)** như **OPAQUE** và **SPAKE2**: làm thế nào hai bên chỉ chia sẻ một mật khẩu ngắn 6 chữ số vẫn thiết lập được khoá DH mạnh chống MITM lẫn tấn công từ điển ngoại tuyến (offline dictionary attack)?

**Luyện tập thêm.**

**Bài tập 6.** Mở Tab 1 của `dlog_dh_lab.html` (Bài 09.08), chuyển chế độ sang `Mallory đứng giữa (MITM)` và quan sát sự khác biệt giữa $K_{AM}$ và $K_{MB}$.

<details markdown="1">
<summary>Đáp án</summary>

Alice và Bob không có chung khoá ($K_{AM} \ne K_{MB}$), còn Mallory tính được cả hai khoá từ $A^m$ và $B^m$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Diffie–Hellman thuần tuý dễ bị **tấn công Người đứng giữa (MITM)** vì không xác thực nguồn gốc $A$ và $B$.
- Giao thức AKE hiện đại (như mẫu **SIGMA** trong TLS 1.3) ký khoá dài hạn lên toàn bộ **transcript hash** và gắn kết chứng chỉ PKI.
- Ngoài PKI, các hệ thống E2EE còn dùng **TOFU / Safety Numbers** hoặc **PAKE**.

</div>

## Tài liệu tham khảo

- H. Krawczyk. "SIGMA: The 'SIGn-and-MAc' Approach to Authenticated Diffie–Hellman and Its Use in the IKE Protocols", *CRYPTO 2003*.
- RFC 8446. *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018.

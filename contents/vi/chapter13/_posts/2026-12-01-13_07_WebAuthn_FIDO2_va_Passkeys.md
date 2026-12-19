---
layout: post
title: "WebAuthn, FIDO2 và Passkeys: Xác thực không mật khẩu"
chapter: '13'
order: 7
lang: vi
categories:
- chapter13
excerpt: "Cách FIDO2 / WebAuthn thay thế mật khẩu và OTP bằng chữ ký số khoá công khai gắn chặt tên miền (origin binding), ngăn chặn hoàn toàn phishing và cơ chế đồng bộ Passkeys."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao mật khẩu và mã OTP $6$ số (TOTP/SMS) vẫn thất bại trước tấn công **phishing theo thời gian thực (AiTM)**;
- mô tả hai pha của **WebAuthn**: **Registration** (tạo cặp khoá riêng theo domain `rpId`) và **Authentication** (ký thử thách `challenge` + `origin`);
- phân tích sự khác biệt giữa **Passkey gắn phần cứng** (YubiKey / DBSC) và **Synced Passkey** (iCloud Keychain / Google Password Manager).

</div>

## Bài toán mở đầu

Mật khẩu bị lộ qua rò rỉ cơ sở dữ liệu; còn mã OTP $6$ số (SMS hay ứng dụng Authenticator) vẫn bị kẻ tấn công **AiTM (Adversary-in-the-Middle)** đánh cắp dễ dàng bằng một trang web giả mạo `nganhang-login.evil.com`: nạn nhân gõ mật khẩu và OTP vào trang giả, trang giả chuyển tiếp tức thì sang trang thật và cướp mất session cookie! **WebAuthn / FIDO2 / Passkeys** chấm dứt tận gốc nạn phishing bằng **chữ ký số khoá công khai được trình duyệt ràng buộc cứng vào tên miền**.

**Câu hỏi:** Bằng cách nào một chữ ký số trong trình duyệt chặn đứng được ngay cả khi người dùng lỡ bấm vào đường link phishing giống hệt $100\%$ trang thật?

## Trực giác và Khám phá

**Biến đổi cốt lõi của WebAuthn (W3C + FIDO Alliance):**

1. **Mỗi website có một cặp khoá hoàn toàn riêng biệt:** Khi bạn đăng ký Passkey tại `bank.com`, thiết bị (Secure Enclave, TPM, hoặc YubiKey) sinh một cặp khoá ECDSA P-256 (hoặc Ed25519) gắn chặt với **`rpId = "bank.com"`** và chỉ gửi **khoá công khai** lên server. (Nếu DB của `bank.com` bị hack, tin tặc chỉ lấy được khoá công khai vô dụng!).
2. **Trình duyệt tự đóng dấu `origin` trước khi ký:** Khi bạn mở trang giả `bank-login.evil.com`, trình duyệt **không bao giờ tin mã JavaScript trên trang**. Chính mã nguồn nhân trình duyệt tự tạo JSON `clientDataJSON = {challenge, origin: "https://bank-login.evil.com"}` rồi yêu cầu thiết bị ký!
   - Vì `origin` là `bank-login.evil.com` $\neq$ `bank.com`, thiết bị **từ chối trả về khoá** của `bank.com` (và kể cả có bị lừa gửi đi, chữ ký chứa `origin` giả sẽ bị server `bank.com` từ chối ngay lập tức!).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Hai pha giao thức WebAuthn).**

- **Pha Đăng ký (`navigator.credentials.create`):**
  1. Server gửi `challenge` ngẫu nhiên và `rpId` (vd. `"example.com"`).
  2. Authenticator sinh cặp khoá mới $(pk, sk)$ cho `rpId` (bảo vệ bằng vân tay / Face ID / PIN cục bộ — dữ liệu sinh trắc **không bao giờ rời thiết bị**).
  3. Trình duyệt gửi `pk`, `credentialId` và `attestation` về server lưu trữ.
- **Pha Đăng nhập (`navigator.credentials.get`):**
  1. Server gửi `challenge` mới ($\ge 16$ byte ngẫu nhiên).
  2. Authenticator ký bằng $sk$ lên: `authenticatorData (chứa SHA256(rpId), cờ UP/UV, signCount) || SHA256(clientDataJSON (chứa challenge, origin))`.
  3. Server kiểm tra `origin == "https://example.com"`, khớp `challenge`, và xác minh chữ ký bằng `pk` đã lưu.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Phòng chống phishing AiTM từng bước).** Nạn nhân nhấp link `https://my-bank.co` (trang giả giống hệt `https://mybank.com`):
- *Nếu dùng Mật khẩu + OTP:* Trang giả chuyển tiếp cả mật khẩu lẫn mã $6$ số sang `mybank.com` $\to$ **bị chiếm tài khoản!**
- *Nếu dùng Passkey:* Trình duyệt thấy `origin` là `https://my-bank.co`, không tìm thấy khoá nào có `rpId = "my-bank.co"` $\to$ nút Passkey **im lặng không hoạt động**, cuộc tấn công phishing sụp đổ ngay lập tức!

</div>

## Ứng dụng

Passkeys hiện đã được triển khai rộng rãi trên Google, Apple, Microsoft, GitHub, Cloudflare và các ứng dụng ngân hàng. Có hai dạng triển khai chính: **Device-bound Passkey** (khoá nằm chết trong YubiKey/TPM — bắt buộc cho tài khoản quản trị cấp cao/quân sự) và **Synced Passkey** (đồng bộ mã hoá đầu cuối qua iCloud Keychain / Google Password Manager / 1Password — cân bằng bảo mật và tiện lợi cho người dùng phổ thông).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong `authenticatorData` của WebAuthn có hai cờ bit: **UP (User Present)** và **UV (User Verified)**. Phân biệt ý nghĩa thực tế của `UP = 1, UV = 0` so với `UP = 1, UV = 1`.

<details markdown="1">
<summary>Đáp án</summary>

`UP = 1, UV = 0` nghĩa là người dùng đã chạm vào thiết bị (chứng tỏ có người thật ngồi đó, vd. chạm YubiKey khi làm lớp 2FA sau mật khẩu). `UP = 1, UV = 1` nghĩa là thiết bị đã xác minh *đúng chủ nhân* qua sinh trắc học hoặc mã PIN cục bộ (bắt buộc cho đăng nhập không mật khẩu bằng Passkey).

</details>

### Bậc 2: Hiểu khái niệm

Trong Passkeys dùng Face ID hoặc vân tay để đăng nhập, dữ liệu khuôn mặt/vân tay của bạn có được gửi lên máy chủ website (như Google/GitHub) không?

<details markdown="1">
<summary>Đáp án</summary>

**Tuyệt đối không.** Face ID / vân tay chỉ dùng cục bộ để mở khoá phần tử bảo mật phần cứng (Secure Enclave) trên thiết bị để thiết bị ký chữ ký ECDSA/Ed25519; máy chủ chỉ nhận một chữ ký số thông thường.

</details>

### Bậc 3: Phân tích và Chứng minh

Tại sao kẻ tấn công sao chép cơ sở dữ liệu chứa **khoá công khai WebAuthn** của một ngân hàng lại không thể mạo danh người dùng (khác hoàn toàn với rò rỉ bảng `password_hash`)?

<details markdown="1">
<summary>Đáp án</summary>

Bảng `password_hash` chứa giá trị băm của bí mật — kẻ tấn công có thể chạy dò mật khẩu ngoại tuyến (brute-force/dictionary). Ngược lại, WebAuthn chỉ lưu khoá công khai $pk$ trên một đường cong elliptic $256$-bit; biết $pk$ không hề giúp tìm $sk$ (bài toán ECDLP $2^{128}$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **Device-bound Passkey (YubiKey)** và **Synced Passkey (iCloud / Google Password Manager)**: đánh đổi giữa rủi ro mất thiết bị và nguy cơ bị xâm nhập tài khoản đám mây là gì?

<details markdown="1">
<summary>Đáp án</summary>

**Device-bound** chống được cả trường hợp tài khoản đám mây bị hack (khoá không bao giờ rời chip vật lý), nhưng người dùng phải mua ít nhất $2$ khoá dự phòng phòng mất. **Synced Passkey** tiện lợi hơn khi đổi/mất điện thoại nhưng dựa thêm vào độ an toàn của tài khoản đám mây đồng bộ (dù dữ liệu đồng bộ vẫn được mã hoá đầu cuối).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu chuẩn **Device Bound Session Credentials (DBSC)** đang được trình duyệt triển khai để dùng chip TPM gắn chặt **session cookie** vào thiết bị — ngăn chặn malware đánh cắp cookie sau khi đã đăng nhập Passkey thành công!

**Luyện tập thêm.** Kiểm tra trang thử nghiệm `webauthn.io` trên trình duyệt của bạn để quan sát dữ liệu JSON của `clientDataJSON` và `authenticatorData`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **WebAuthn / FIDO2 / Passkeys** thay mật khẩu/OTP bằng chữ ký khoá công khai gắn cứng theo `rpId`.
- Nhân trình duyệt tự đóng dấu `origin` vào `clientDataJSON` trước khi ký, vô hiệu hoá hoàn toàn tấn công phishing AiTM.
- Sinh trắc học chỉ mở khoá phần cứng cục bộ, không bao giờ rời thiết bị.

</div>

## Tài liệu tham khảo

- W3C Recommendation, *Web Authentication (WebAuthn) Level 2 / Level 3*.
- FIDO Alliance, *Client to Authenticator Protocol (CTAP2)*.

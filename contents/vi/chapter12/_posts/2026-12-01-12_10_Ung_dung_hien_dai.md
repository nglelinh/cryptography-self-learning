---
layout: post
title: "Ứng dụng hiện đại: Web PKI, Sigstore, Code Signing & SLH-DSA"
chapter: '12'
order: 10
lang: vi
categories:
- chapter12
excerpt: "Hệ sinh thái chữ ký số và PKI hiện đại: Web PKI / mTLS, ký phần mềm không khoá dài hạn với Sigstore (Fulcio + Rekor), chuỗi cung ứng phần mềm SLSA và lộ trình chữ ký hậu lượng tử ML-DSA / SLH-DSA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích kiến trúc **Sigstore (Fulcio + Rekor)** dùng danh tính OIDC và nhật ký minh bạch Rekor để ký phần mềm mã nguồn mở mà không cần quản lý khoá dài hạn;
- phân biệt các ứng dụng thực tế: **Web PKI / mTLS**, **Code Signing** (Windows/macOS/npm/PyPI) và **Document Signing** (eIDAS / PDF);
- nắm vững lộ trình chuyển đổi chữ ký hậu lượng tử theo chuẩn **NIST FIPS 204 (ML-DSA)** và **FIPS 205 (SLH-DSA)**.

</div>

## Bài toán mở đầu

Trong phát triển phần mềm mã nguồn mở (như gói thư viện trên PyPI, npm, hay ảnh Docker container), phần lớn lập trình viên ngại dùng chữ ký GPG truyền thống vì việc giữ gìn khoá bí mật GPG suốt $10$ năm quá phức tạp và dễ mất hoặc lộ khoá. Năm 2021, dự án **Sigstore** (Linux Foundation) ra đời với một ý tưởng đột phá kết hợp toàn bộ kiến thức của Chương 12: *OIDC + Chứng chỉ ngắn hạn $10$ phút + Nhật ký Merkle bất biến!*

**Câu hỏi:** Sigstore giải quyết bài toán ký phần mềm "không cần giữ khoá dài hạn" (keyless signing) như thế nào?

## Trực giác và Khám phá

1. **Sigstore (Keyless Signing — Fulcio + Rekor):**
   - Lập trình viên (hoặc CI/CD GitHub Actions) sinh một cặp khoá tạm thời **trong bộ nhớ RAM** $(pk_{\text{tạm}}, sk_{\text{tạm}})$.
   - Đăng nhập qua OIDC (GitHub/Google) để nhận token xác thực danh tính `user@example.com`, gửi lên **Fulcio** (một CA chuyên dụng). Fulcio cấp một chứng chỉ X.509 **chỉ có hạn $10$ phút** gắn danh tính OIDC đó với $pk_{\text{tạm}}$.
   - Dùng $sk_{\text{tạm}}$ ký tệp phần mềm, ghi cả chữ ký lẫn chứng chỉ $10$-phút lên **Rekor** (một nhật ký Merkle bất biến tương tự Certificate Transparency!), **rồi xoá ngay $sk_{\text{tạm}}$ khỏi RAM**.
   - Về sau, ai kiểm tra gói phần mềm chỉ cần kiểm chứng Rekor Inclusion Proof xác nhận chữ ký được tạo **trong đúng cửa sổ $10$ phút** mà chứng chỉ còn hiệu lực! Không có khoá dài hạn nào để bị đánh cắp!
2. **mTLS (Mutual TLS) trong Microservices:** Thay vì chỉ server trình chứng chỉ cho client, cả hai microservice đều xuất trình chứng chỉ X.509 ngắn hạn (SPIFFE/SPIRE) tự động xoay vòng mỗi vài giờ để xác thực lẫn nhau.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Bản đồ chuẩn Chữ ký số Hiện đại và Hậu lượng tử:**

| Lĩnh vực | Chuẩn / Công nghệ hiện tại | Chuẩn Hậu lượng tử thay thế |
| :--- | :--- | :--- |
| **Web PKI / TLS 1.3** | ECDSA P-256, RSA-PSS, Ed25519 + CT | **ML-DSA (FIPS 204)**, **SLH-DSA (FIPS 205)** |
| **Ký phần mềm & Container** | **Sigstore** (Cosign, Fulcio, Rekor), Authenticode | Tích hợp ML-DSA / SLH-DSA vào Rekor |
| **Firmware / Bootloader** | RSA-PSS, ECDSA | **LMS / XMSS** (Stateful Hash-Based) hoặc **SLH-DSA** |
| **mTLS / Zero Trust** | SPIFFE / SPIRE (X.509 ngắn hạn) | X.509 PQC / Hybrid signatures |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Vì sao chữ ký Sigstore vẫn hợp lệ nhiều năm sau khi chứng chỉ $10$-phút đã hết hạn).** Giả sử tác giả ký một container image lúc `10:00` ngày 16/12/2026 (chứng chỉ Fulcio có hạn `10:00`–`10:10`). Nhật ký **Rekor** đóng dấu thời gian Merkle tại `10:01` và xuất Inclusion Proof. Hai năm sau (2028), người dùng tải container về:

1. Kiểm tra chữ ký trên container khớp $pk_{\text{tạm}}$ trong chứng chỉ Fulcio.
2. Kiểm tra Inclusion Proof của Rekor xác nhận chữ ký đã được ghi vào cây Merkle lúc `10:01` — nằm gọn trong hạn `10:00`–`10:10`!
3. Vì $sk_{\text{tạm}}$ đã bị xoá lúc `10:01`, kẻ tấn công không thể ký thêm bất kỳ thứ gì khác bằng chứng chỉ đó.

</div>

## Ứng dụng

Kubernetes, Homebrew, PyPI, npm và GitHub Artifact Attestations đều đã tích hợp **Sigstore** để bảo vệ chuỗi cung ứng phần mềm (SLSA). Đồng thời, các tổ chức quản lý phần cứng nhúng (như chip máy chủ, bộ định tuyến) đã chuyển sang dùng **LMS / XMSS** cho Secure Boot để bảo đảm các thiết bị có tuổi đời $15$–$20$ năm không bị lỗi thời trước máy tính lượng tử.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong Sigstore, nếu chứng chỉ Fulcio chỉ có hiệu lực $10$ phút nhưng không dùng nhật ký thời gian công khai **Rekor**, điều gì xảy ra khi người dùng kiểm tra chữ ký vào ngày hôm sau?

<details markdown="1">
<summary>Đáp án</summary>

Không có bằng chứng đáng tin cậy nào chứng minh chữ ký được tạo *trong* $10$ phút hợp lệ hay được tạo sau khi chứng chỉ hết hạn (nếu kẻ tấn công giả sử lấy được khoá hoặc chỉnh đồng hồ), nên người dùng sẽ buộc phải từ chối chữ ký hết hạn! Rekor cung cấp mốc thời gian bất biến giải quyết đúng điểm này.

</details>

### Bậc 2: Hiểu khái niệm

So sánh **keyless signing** của Sigstore với cách ký GPG truyền thống về rủi ro mất/lộ khoá bí mật dài hạn.

<details markdown="1">
<summary>Đáp án</summary>

Khoá GPG dài hạn nếu bị đánh cắp sẽ cho phép giả mạo mọi bản phát hành cho tới khi thu hồi, còn mất khoá thì không ký tiếp được nữa. Sigstore dùng khoá tạm tồn tại vài giây trong RAM gắn với danh tính OIDC hiện hành và xoá ngay sau khi ký, loại bỏ hoàn toàn việc lưu trữ khoá bí mật dài hạn trên đĩa.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao các nhà sản xuất phần cứng (BIOS/UEFI, bộ định tuyến) lại chọn **LMS / XMSS** (chữ ký hàm băm *có trạng thái*) cho Secure Boot sớm hơn cả khi **ML-DSA** được NIST hoàn thiện.

<details markdown="1">
<summary>Đáp án</summary>

Thứ nhất, trong Secure Boot phần cứng chỉ **xác minh** chữ ký (không giữ khoá ký trong thiết bị người dùng), mà xác minh LMS/XMSS cực kỳ đơn giản và nhỏ gọn (chỉ cần vài KB RAM và hàm SHA-256 có sẵn trong phần cứng!). Thứ hai, máy ký firmware nằm tập trung tại nhà máy với HSM có bộ đếm đơn điệu, dễ quản lý trạng thái hơn hẳn môi trường đám mây phân tán.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **ML-DSA (FIPS 204, dựa trên lưới)** và **SLH-DSA (FIPS 205, dựa trên hàm băm)** khi chọn thay thế RSA/ECDSA trong chứng chỉ X.509 trên Web PKI: đánh đổi về kích thước chứng chỉ trong bắt tay TLS là gì?

<details markdown="1">
<summary>Đáp án</summary>

Chữ ký + khoá công khai của **ML-DSA-65** tổng cộng khoảng $5.2$ KB, trong khi **SLH-DSA** ($128$-bit) có chữ ký từ $7.8$ KB đến $17$–$30$ KB (tức gấp $3$–$6$ lần ML-DSA và gấp hàng trăm lần Ed25519 $96$ byte!). Vì vậy Web PKI ưu tiên ML-DSA cho chứng chỉ lá/trung gian thường xuyên truyền qua mạng, còn SLH-DSA dùng làm phương án dự phòng bảo thủ cho Root CA hoặc ký phần mềm ít nhạy cảm băng thông.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu kiến trúc **SPIFFE / SPIRE** dùng X.509 SVID ngắn hạn cho xác thực dịch vụ (mTLS) trong cụm Kubernetes.

**Luyện tập thêm.** Hoàn thành toàn bộ kiểm thử Chương 12 bằng lệnh `python3 labs/chapter12/test_lab12.py`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Sigstore (Fulcio + Rekor)** kết hợp OIDC, chứng chỉ X.509 $10$-phút và nhật ký Merkle để ký phần mềm không cần lưu khoá dài hạn.
- **mTLS (SPIFFE)** dùng chứng chỉ ngắn hạn xoay vòng tự động thay thế mật khẩu/API key tĩnh.
- Hệ sinh thái chữ ký đang chuyển dịch sang **ML-DSA (FIPS 204)** và **SLH-DSA (FIPS 205)** cho kỷ nguyên hậu lượng tử.

</div>

## Tài liệu tham khảo

- Z. Newman et al., *Sigstore: Software Signing for Everybody*, ACM CCS 2022.
- NIST FIPS 204 (*ML-DSA*) & NIST FIPS 205 (*SLH-DSA*), 2024.

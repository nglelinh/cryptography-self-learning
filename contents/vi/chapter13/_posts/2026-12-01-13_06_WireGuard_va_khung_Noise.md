---
layout: post
title: "WireGuard và Khung giao thức Noise"
chapter: '13'
order: 6
lang: vi
categories:
- chapter13
excerpt: "Triết lý thiết kế tối giản của WireGuard (không thoả thuận thuật toán — crypto agility tối thiểu), khung giao thức Noise_IKpsk2 và bảo vệ DoS bằng Cookie / TAI64N."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích ý nghĩa ký hiệu **`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`** của khung giao thức Noise;
- mô tả cơ chế bắt tay **1-RTT** không trạng thái (**stateless**), chống phản hồi quét cổng (**silent drop**) và chống phát lại (**TAI64N**) của WireGuard;
- hiểu lý do WireGuard chỉ khoảng $4.000$ dòng mã C so với hàng trăm nghìn dòng của IPsec/OpenVPN.

</div>

## Bài toán mở đầu

Các giao thức VPN truyền thống như **IPsec** hay **OpenVPN** có tới hàng trăm nghìn dòng mã nguồn, hàng chục tuỳ chọn mã hoá cũ mới lẫn lộn (crypto agility) khiến cấu hình dễ sai sót và thường xuyên xuất hiện lỗ hổng. Năm 2015–2020, Jason Donenfeld tạo ra **WireGuard** — VPN đi thẳng vào nhân Linux với chưa tới **$4.000$ dòng code**, loại bỏ hoàn toàn quá trình đàm phán thuật toán!

**Câu hỏi:** Khung giao thức **Noise** giúp WireGuard gói gọn toàn bộ mật mã học VPN an toàn trong đúng $1$ vòng bắt tay và miễn nhiễm với quét cổng mạng như thế nào?

## Trực giác và Khám phá

1. **Khung giao thức Noise (Trevor Perrin):** Định nghĩa một họ mẫu bắt tay Diffie–Hellman có chứng minh an toàn dựa trên bộ tên chuẩn hoá: **`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`**:
   - **`I` (Initiator):** Khoá tĩnh của client ($S_i$) được truyền ngay (có mã hoá) cho responder ở thông điệp đầu.
   - **`K` (Known Responder):** Khoá tĩnh của server ($S_r$) **đã được client biết trước** (giống SSH public key!).
   - **`psk2`:** Có thể trộn thêm một khoá đối xứng `PSK` (để tăng cường kháng lượng tử thụ động) sau thông điệp thứ hai.
   - Bộ nguyên thuỷ cố định (opinionated): `X25519` (trao đổi khoá), `ChaCha20-Poly1305` (AEAD), `BLAKE2s` (hàm băm / HKDF).
2. **Ẩn mình trên Internet (Silent Drop):** WireGuard chạy trên **UDP**. Mọi gói tin không xác thực được đúng khoá tĩnh $S_r$ và nhãn MAC (`mac1`) đều bị **lặng lẽ loại bỏ (không trả lời bất kỳ byte nào)** — khiến máy chủ VPN hoàn toàn tàng hình trước trình quét cổng như Nmap!
3. **Chống phát lại bằng `TAI64N`:** Gói khởi tạo đầu tiên chứa dấu thời gian đơn điệu tăng `TAI64N` ($12$ byte). Server nhớ dấu thời gian lớn nhất từng thấy của từng client; gói tin nào có dấu thời gian cũ hơn hoặc bằng sẽ bị loại ngay.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Các tính chất mật mã nổi bật của WireGuard:**

| Thành phần | Thiết kế của WireGuard | Mục tiêu bảo mật |
| :--- | :--- | :--- |
| Bộ mật mã | **Cố định** (X25519, ChaCha20-Poly1305, BLAKE2s) | Xoá bỏ tấn công hạ cấp (downgrade) & giảm diện tích lỗi |
| `mac1` & `mac2` (cookie) | `mac1` xác thực gói biết `pk_server`; `mac2` kích hoạt khi tải cao | Chống khuếch đại DDoS & tiêu hao CPU |
| **Cryptokey Routing** | Ánh xạ $1$-$1$ giữa `(PublicKey, AllowedIPs)` | Tự động định tuyến & xác thực nguồn gói IP |
| Xoay khoá phiên | Tự động đổi cặp khoá tạm mỗi $120$ giây (hoặc $2^{60}$ gói) | Forward Secrecy & PCS liên tục |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Thương lượng `Noise_IKpsk2` chỉ trong 1-RTT = $2$ gói UDP).**
1. **Initiator $\to$ Responder ($148$ byte):** Gửi khoá tạm $E_i$, khoá tĩnh $S_i$ (đã mã hoá bằng $\mathsf{DH}(E_i, S_r)$), dấu thời gian `TAI64N` (mã hoá bằng $\mathsf{DH}(S_i, S_r)$), kèm `mac1`.
2. **Responder $\to$ Initiator ($92$ byte):** Kiểm tra `mac1` và `TAI64N` mới hơn lần trước; gửi khoá tạm $E_r$, tính bí mật chung trộn $\mathsf{DH}(E_r, E_i)$, $\mathsf{DH}(E_r, S_i)$ và `PSK`! Ngay sau $2$ gói tin đó, đường hầm IP đã sẵn sàng truyền dữ liệu với khoá phiên đối xứng mới.

</div>

## Ứng dụng

WireGuard đã được tích hợp chính thức vào nhân Linux (từ bản 5.6), macOS/iOS, Windows, Android, và trở thành nền tảng của hàng loạt giải pháp mạng Mesh Zero-Trust hiện đại như **Tailscale**, **Netbird**, **Headscale**, cũng như Cloudflare WARP. Trong khi đó, **Noise Protocol Framework** còn được dùng trong **WhatsApp** (`Noise_XX`), **Lightning Network** (`Noise_XK`) và **I2P**.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Nếu WireGuard xoay vòng khoá phiên mỗi $120$ giây ($2$ phút), trong $24$ giờ ($1$ ngày) hoạt động liên tục, hai peer sẽ thực hiện bao nhiêu lần bắt tay làm mới khoá?

<details markdown="1">
<summary>Đáp án</summary>

$\frac{24 \times 3600}{120} = 720$ lần bắt tay (mỗi lần chỉ trao đổi đúng $2$ gói UDP rất nhỏ).

</details>

### Bậc 2: Hiểu khái niệm

Tại sao WireGuard lựa chọn **cấm hoàn toàn việc đàm phán thuật toán (no cipher-suite negotiation)** trong giao thức?

<details markdown="1">
<summary>Đáp án</summary>

Mọi giao thức có đàm phán thuật toán đều chịu rủi ro tấn công hạ cấp (downgrade) và phình to mã nguồn. Nếu trong tương lai một nguyên thuỷ (ví dụ ChaCha20) bị yếu, WireGuard tăng **version number** của cả giao thức thay vì pha trộn bộ mã cũ và mới trong cùng một gói bắt tay.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vai trò của cơ chế **Cookie reply (`mac2`)** khi một máy chủ WireGuard bị tấn công tràn ngập gói bắt tay (DoS flooding).

<details markdown="1">
<summary>Đáp án</summary>

Tính phép nhân vô hướng X25519 tốn CPU hơn rất nhiều so với băm BLAKE2s. Khi tải cao, server từ chối làm phép DH mà chỉ kiểm tra `mac2` (tính bằng khoá bí mật ngắn hạn trộn với IP nguồn). Nếu thiếu `mac2`, server trả về một gói cookie mã hoá — buộc kẻ tấn công muốn làm server tốn CPU phải sở hữu đúng địa chỉ IP thật (không thể giả mạo IP nguồn).

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh mẫu **`Noise_IK`** (WireGuard) và **`Noise_XX`** (WhatsApp / Lightning): trong trường hợp nào **không thể** dùng `Noise_IK` mà bắt buộc phải dùng `Noise_XX`?

<details markdown="1">
<summary>Đáp án</summary>

Trong `Noise_IK`, initiator bắt buộc phải **biết trước** khoá công khai tĩnh của responder (`K` = Known). Khi hai nút mới gặp nhau lần đầu trên mạng P2P (chưa biết khoá của nhau trước), phải dùng **`Noise_XX`** ($3$ thông điệp, truyền cả hai khoá tĩnh được bảo vệ bởi DH tạm thời).

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu cách **Tailscale** kết hợp WireGuard với máy chủ điều phối (control plane) để tự động phân phối khoá công khai, vượt NAT (DERP / ICE) và xoay khoá định kỳ cho hàng nghìn thiết bị mà không cần tự sửa file cấu hình.

**Luyện tập thêm.** Đối chiếu $3$ nguyên thuỷ của WireGuard (`X25519`, `ChaCha20-Poly1305`, `BLAKE2s`) với các chương tương ứng trong khoá học (Chương 04, 07, 11).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **WireGuard** dựa trên mẫu **`Noise_IKpsk2_25519_ChaChaPoly_BLAKE2s`**: tối giản ($<4.000$ dòng code), không đàm phán thuật toán, bắt tay 1-RTT.
- **Silent drop**, **`TAI64N`** và **`mac2` cookie** bảo vệ VPN trước quét cổng, phát lại và tấn công DoS.
- **Cryptokey Routing** gắn chặt từng dải IP với đúng khoá công khai của peer.

</div>

## Tài liệu tham khảo

- J. A. Donenfeld, *WireGuard: Next Generation Kernel Network Tunnel*, NDSS 2017.
- T. Perrin, *The Noise Protocol Framework Specification*, Revision 34, 2018.

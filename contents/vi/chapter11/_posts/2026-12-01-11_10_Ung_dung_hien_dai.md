---
layout: post
title: "Ứng dụng hiện đại: TLS 1.3, Bitcoin/Ethereum, SSH và Signal"
chapter: '11'
order: 10
lang: vi
categories:
- chapter11
excerpt: "Bức tranh ứng dụng ECC năm 2026: X25519 và P-256 trong TLS 1.3, secp256k1 trong Bitcoin/Ethereum, Ed25519 trong OpenSSH/Signal, BLS12-381 trong Ethereum 2.0 và bước chuyển sang lai hậu lượng tử."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- lập bản đồ các đường cong elliptic chuẩn (`X25519`, `Ed25519`, `P-256`, `secp256k1`, `BLS12-381`) với từng hệ thống thực tế;
- giải thích lý do các blockchain chọn `secp256k1` hoặc `Ed25519`/`BLS12-381` và cơ chế khôi phục khoá công khai từ chữ ký (`ecrecover`);
- nắm được xu hướng chuyển tiếp từ ECC thuần sang **Hybrid Post-Quantum (X25519 + ML-KEM)** trong TLS 1.3 và SSH.

</div>

## Bài toán mở đầu

Mỗi lần bạn mở một trang web HTTPS, đẩy code lên Git qua SSH, gửi tin nhắn Signal, hoặc thực hiện một giao dịch trên Ethereum, hàng triệu phép cộng điểm trên đường cong elliptic đang âm thầm chạy phía sau. Tuy nhiên không có một đường cong "vạn năng" duy nhất: mỗi hệ sinh thái chọn một đường cong riêng tuỳ theo yêu cầu về phần cứng, tuân thủ chuẩn, tốc độ hoặc khả năng gộp chữ ký.

**Câu hỏi:** Tại sao thế giới thực dùng nhiều đường cong elliptic khác nhau như vậy, và ECC đang kết hợp với mật mã hậu lượng tử như thế nào?

## Trực giác và Khám phá

Bảng phân vai các đường cong elliptic chủ lực trong hạ tầng số hiện đại:

| Đường cong | Dạng phương trình | Trường / Bit | Hệ sinh thái tiêu biểu | Lý do lựa chọn |
| :--- | :--- | :--- | :--- | :--- |
| **X25519** | Montgomery | $2^{255}-19$ ($255$b) | TLS 1.3, WireGuard, Signal | Thời gian hằng, $32$ byte, an toàn twist |
| **Ed25519** | Twisted Edwards | $2^{255}-19$ ($255$b) | OpenSSH, Git, Solana, Signal | Công thức cộng đầy đủ, ký/xác minh rất nhanh |
| **NIST P-256** | Short Weierstrass | $256$-bit Solinas | WebAuthn / Passkeys, FIPS TLS | Được FIPS 140-3 & phần cứng Secure Enclave hỗ trợ |
| **secp256k1** | Short Weierstrass ($a=0, b=7$) | $256$-bit | Bitcoin, Ethereum (ECDSA) | Khai báo minh bạch (Koblitz curve), có endomorphism GLV tăng tốc |
| **BLS12-381** | Pairing-friendly | $381$-bit ($k=12$) | Ethereum 2.0, Filecoin, Zcash | Gộp hàng vạn chữ ký thành $48$ byte, hỗ trợ zk-SNARKs |

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**Đường cong Koblitz `secp256k1` ($y^2 = x^3 + 7$):** Vì $a = 0$ và $b = 7$, đường cong có phép tự đồng cấu (endomorphism) hiệu quả $\phi(x, y) = (\beta x, y)$ với $\beta^3 \equiv 1 \pmod p$, giúp tách số vô hướng $256$-bit thành hai nửa $128$-bit (thuật toán **GLV** của Gallant–Lambert–Vanstone) tăng tốc xác minh chữ ký thêm $\approx 30$–$40\%$.

</div>

<div class="textbook-statement" markdown="1">

**Xu hướng Hybrid Post-Quantum (X25519MLKEM768):** Vì thuật toán lượng tử Shor phá được ECDLP trong thời gian đa thức, trình duyệt (Chrome, Firefox), Cloudflare và OpenSSH hiện mặc định kết hợp **X25519 + ML-KEM-768** (trao đổi khoá lai): kẻ tấn công phải phá được **cả hai** bài toán (ECDLP lẫn bài toán lưới MLWE) mới giải mã được khoá phiên!

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Cơ chế `ecrecover` trên Ethereum).** Trên Ethereum, giao dịch chỉ đính kèm chữ ký $(r, s, v)$ ($65$ byte) mà **không cần gửi kèm khoá công khai $64$-byte**! Từ $(r, s)$ và bit chẵn lẻ $v \in \{27, 28\}$ của toạ độ $y_R$, máy ảo EVM dựng lại điểm $R = (r, y_R)$ rồi tính ngược ngay khoá công khai của người gửi:

$$
Q = r^{-1}\big([s]R - [z]G\big),
$$

sau đó băm `Keccak256(Q)[-20:]` để ra địa chỉ Ethereum $20$-byte và kiểm tra khớp `msg.sender`.

</div>

## Ứng dụng

- **Xác thực không mật khẩu (Passkeys / FIDO2 / WebAuthn):** Chip TPM, Apple Secure Enclave và Android Keystore dùng **NIST P-256** (ES256) lưu khoá bí mật trong phần cứng an toàn để ký xác thực đăng nhập chống phishing.
- **Bảo mật đầu cuối (Signal / WhatsApp):** Giao thức **X3DH** (Extended Triple Diffie–Hellman) dùng **X25519** kết hợp $3$–$4$ cặp khoá danh tính và khoá một lần để thiết lập phiên trò chuyện an toàn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với công thức `ecrecover`: biết $s \equiv k^{-1}(z + rd) \pmod n$, kiểm tra nhanh vì sao $r^{-1}([s]R - [z]G)$ luôn bằng đúng $Q = [d]G$ (khi $R = [k]G$).

<details markdown="1">
<summary>Đáp án</summary>

$[s]R - [z]G = [sk - z]G$. Vì $sk \equiv z + rd \pmod n$, ta có $sk - z \equiv rd \pmod n$, nên $r^{-1}[rd]G = [d]G = Q$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trên trình duyệt web hiện đại (WebAuthn / Passkeys) lại phổ biến `NIST P-256` hơn `secp256k1` hay `Ed25519`?

<details markdown="1">
<summary>Đáp án</summary>

Các phần tử bảo mật phần cứng (TPM, HSM, Secure Enclave) được chứng nhận FIPS 140-3 đã tích hợp mạch tăng tốc phần cứng cho P-256 từ nhiều năm trước, khiến chuẩn FIDO2 chọn ES256 (P-256) làm thuật toán bắt buộc tương thích rộng nhất.

</details>

### Bậc 3: Phân tích và Chứng minh

Trong trao đổi khoá lai `X25519MLKEM768` ($K = \mathsf{KDF}(ss_{\text{X25519}} \parallel ss_{\text{MLKEM}})$), chứng minh rằng nếu một trong hai thành phần (hoặc X25519 an toàn cổ điển, hoặc ML-KEM an toàn lượng tử) chưa bị phá, thì khoá $K$ vẫn giữ được tính giả ngẫu nhiên.

<details markdown="1">
<summary>Đáp án</summary>

Khi $\mathsf{KDF}$ được mô hình hoá như Oracle Ngẫu nhiên (hoặc bộ trích xuất entropy), chỉ cần một trong hai đầu vào $ss_{\text{X25519}}$ hoặc $ss_{\text{MLKEM}}$ có min-entropy cao và không thể đoán trước đối với kẻ tấn công, đầu ra $\mathsf{KDF}(ss_{\text{X25519}} \parallel ss_{\text{MLKEM}})$ vẫn không thể phân biệt với chuỗi ngẫu nhiên đều.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **ECDSA trên `secp256k1`** (Bitcoin trước Taproot) với **chữ ký Schnorr trên `secp256k1`** (Bitcoin Taproot BIP-340): vì sao Taproot chuyển sang Schnorr?

<details markdown="1">
<summary>Đáp án</summary>

Chữ ký Schnorr tuyến tính ($s = r + e \cdot d$), cho phép **gộp khoá và gộp chữ ký nhiều bên (MuSig2)** khiến giao dịch multisig trông hệt như một giao dịch đơn thông thường trên blockchain (tăng tính riêng tư và tiết kiệm phí), đồng thời không bị malleability như ECDSA.

</details>

### Bậc 5: Khám phá mở rộng

Kiểm tra kết nối HTTPS trên trình duyệt của bạn (mục Security / Certificate trong DevTools): xem trang web bạn đang truy cập dùng nhóm trao đổi khoá nào (`X25519`, `P-256`, hay `X25519MLKEM768`) và loại chữ ký chứng chỉ nào (`ECDSA` hay `RSA-PSS`).

**Luyện tập thêm.** Hoàn thành toàn bộ kiểm thử Chương 11 bằng lệnh `python3 labs/chapter11/test_lab11.py`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hạ tầng hiện đại phân vai rõ ràng: **X25519** (trao đổi khoá), **Ed25519** (chữ ký phần mềm), **P-256** (phần cứng/WebAuthn), **secp256k1** (Bitcoin/Ethereum) và **BLS12-381** (gộp chữ ký/zk-SNARKs).
- Trao đổi khoá lai (`X25519 + ML-KEM-768`) bảo vệ kết nối hôm nay trước cả tấn công cổ điển lẫn máy tính lượng tử tương lai.

</div>

## Tài liệu tham khảo

- RFC 8446 (TLS 1.3), RFC 9180 (HPKE), BIP-340 (Schnorr Signatures for `secp256k1`).
- NIST SP 800-186, *Recommendations for Discrete Logarithm-based Cryptography: Elliptic Curve Domain Parameters*.

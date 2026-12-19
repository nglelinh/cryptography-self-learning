---
layout: post
title: "Di trú lai X25519MLKEM768 và so sánh với QKD/BB84"
chapter: '15'
order: 7
lang: vi
categories:
- chapter15
excerpt: "Cơ chế trao đổi khoá lai X25519MLKEM768 trong TLS 1.3, nguyên tắc 'an toàn miễn một nửa an toàn', và so sánh PQC với phân phối khoá lượng tử QKD/BB84."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích cấu trúc **trao đổi khoá lai (hybrid KEM)** `X25519MLKEM768` trong TLS 1.3;
- mô tả cách giao thức **BB84** phát hiện kẻ nghe lén (Eve) qua tỉ lệ lỗi bit lượng tử **QBER $\approx 25\%$**;
- phân tích vì sao **PQC** phù hợp hơn **QKD** cho hầu hết hạ tầng Internet thương mại.

</div>

## Bài toán mở đầu

Trong giai đoạn chuyển giao sang hậu lượng tử, ta đối mặt hai rủi ro ngược nhau: nếu vẫn chỉ dùng `X25519`, máy tính lượng tử sẽ phá vỡ sau này (HNDL); nhưng nếu cắt bỏ hoàn toàn `X25519` để chuyển ngay sang một chuẩn mới như `ML-KEM`, nhỡ có lỗi triển khai hay tấn công bất ngờ lên lưới thì sao? Câu trả lời của ngành bảo mật là **chạy song song cả hai (hybrid)**!

## Trực giác và Khám phá

Trong **X25519MLKEM768** (triển khai rộng rãi trên Chrome, Firefox và Cloudflare trong TLS 1.3):

1. Máy khách và máy chủ đồng thời chạy một phiên **X25519** (cho khoá bí mật $K_{\mathrm{cl}}$ dài $32$ B) **và** một phiên **ML-KEM-768** (cho khoá bí mật $K_{\mathrm{pq}}$ dài $32$ B).
2. Ghép cả hai vào hàm dẫn xuất khoá:

$$K = \mathrm{KDF}(K_{\mathrm{cl}} \| K_{\mathrm{pq}} \| \text{context}).$$

Kết quả **an toàn chừng nào ÍT NHẤT MỘT trong hai thuật toán còn an toàn**: chống được máy tính lượng tử (nhờ ML-KEM-768) và vẫn chống được lỗi lý thuyết mới trên lưới (nhờ X25519).

## Định nghĩa và Kết quả chính

**So sánh PQC với QKD (Phân phối khoá lượng tử — giao thức BB84):**

Trong **BB84 (1984)**, Alice gửi các photon phân cực theo $2$ hệ cơ sở ngẫu nhiên: thẳng góc ($+$) hoặc chéo ($\times$). Bob cũng đo theo cơ sở ngẫu nhiên. Sau khi giữ lại những bit trùng cơ sở (*sifting*), nếu **không có** kẻ nghe lén Eve thì tỉ lệ lỗi bit (**QBER**) gần bằng **$0\%$**. Nếu Eve thực hiện **chặn-đo-gửi lại** (*intercept-resend*), cô ta đoán sai cơ sở với xác suất $50\%$; khi đó kết quả Bob bị lật bit với xác suất $50\%$, tạo ra:

$$\mathrm{QBER}_{\mathrm{Eve}} = 0{,}5 \times 0{,}5 = 25\%!$$

| Tiêu chí | PQC (ML-KEM / ML-DSA) | QKD (BB84) |
| :--- | :--- | :--- |
| **Nền tảng bảo mật** | Giả thiết toán học (Module-LWE, Hash) | Định luật vật lý lượng tử |
| **Hạ tầng phần cứng** | Chạy bằng **phần mềm** trên mạng IP hiện có | Cần cáp quang riêng, đầu dò photon đắt tiền |
| **Xác thực hai đầu** | Tích hợp sẵn (ML-DSA / PKI) | **Vẫn cần** chữ ký số cổ điển/PQC để chống MITM |
| **Khoảng cách / Định tuyến** | Toàn cầu qua router Internet | Giới hạn $\sim 100$ km nếu không có node tin cậy |

## Ví dụ minh hoạ và Tính toán

Trong mô phỏng BB84 với $400$ qubit gửi đi:
- Khoảng $50\%$ số qubit ($\approx 200$ bit) có hai cơ sở Alice và Bob trùng nhau (được giữ lại).
- Không có Eve: $\mathrm{QBER} = 0{,}0\%$.
- Có Eve chặn-đo-gửi lại: $\mathrm{QBER} \approx 25\%$ (thường nằm gọn trong khoảng $18\%$–$32\%$). Alice và Bob lập tức phát hiện và huỷ khoá.

## Ứng dụng

Vì QKD không thể thay thế xác thực danh tính, không đi qua router Internet thông thường và đòi hỏi phần cứng chuyên dụng, các cơ quan như NSA (Hoa Kỳ), NCSC (Anh) và BSI (Đức) đều khuyến nghị **PQC** (và **hybrid PQC** trong giai đoạn chuyển tiếp) là giải pháp chính cho Internet toàn cầu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong BB84, nếu Eve chỉ nghe lén **$40\%$** số photon (để nguyên $60\%$ còn lại), tỉ lệ lỗi **QBER** kỳ vọng trên tập khoá sàng lọc là bao nhiêu?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Mỗi photon bị Eve chặn gây lỗi trung bình $25\%$, nên $\mathrm{QBER} = 0{,}40 \times 25\% = \mathbf{10\%}$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Chứng minh vì sao trong `X25519MLKEM768`, ta ghép nối $K_{\mathrm{cl}} \| K_{\mathrm{pq}}$ vào KDF thay vì chỉ dùng riêng $K_{\mathrm{pq}}$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Với KDF mạnh (như HKDF-Extract/PRF), đầu ra không thể phân biệt với ngẫu nhiên chừng nào **ít nhất một** trong hai đầu vào còn entropy cao — bảo đảm an toàn trước cả trường hợp phá lưới lẫn trường hợp lượng tử.
</details>

### Bậc 3: Phân tích

Vì sao một kênh **QKD/BB84** không thể tự hoạt động độc lập mà vẫn bắt buộc phải có một kênh cổ điển **đã được xác thực** (authenticated classical channel)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Nếu kênh cổ điển trao đổi thông tin cơ sở bị kẻ tấn công xen giữa (MITM), Eve có thể thiết lập một khoá BB84 với Alice và một khoá BB84 khác với Bob, đọc và sửa toàn bộ tin nhắn với QBER $= 0\%$.
</details>

### Bậc 4: Lập trình / Thực hành

Chạy hàm `simulate_bb84` trong `labs/chapter15/lab15_pqc_bb84.py` (và kiểm thử `test_bb84_qber` trong `test_lab15.py`) để đối chiếu QBER khi có và không có Eve.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Khi `with_eve=False`, `qber == 0.0`; khi `with_eve=True`, `qber` xấp xỉ $0{,}25$.
</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu thiết kế **hybrid KEM combiner** chuẩn RFC 9180 / IETF: cần đưa những thông tin nào (hai shared secret, hai bản mã, định danh thuật toán) vào KDF để tránh tấn công lẫn phiên?

**Luyện tập thêm.**

1. Nêu một trường hợp thực tế hiếm hoi mà **QKD** phát huy giá trị cao (ví dụ đường trục quang điểm-tới-điểm cự ly ngắn giữa hai trung tâm dữ liệu tài chính).
2. Vì sao các gói `ClientHello` TLS 1.3 khi bật `X25519MLKEM768` có thể vượt quá $1500$ byte và gây lỗi ở một số firewall cũ?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **X25519MLKEM768** kết hợp ECDH cổ điển và ML-KEM-768 hậu lượng tử — an toàn chừng nào còn ít nhất một bên đứng vững.
- **BB84** phát hiện nghe lén nhờ **QBER $\approx 25\%$** nhưng vẫn cần xác thực PQC và hạ tầng quang chuyên biệt.
- **PQC** là lộ trình chuẩn hoá và triển khai khả thi nhất cho Internet toàn cầu.

</div>

## Tài liệu tham khảo

- Bennett, C. H., & Brassard, G. (1984). *Quantum Cryptography: Public Key Distribution and Coin Tossing*. IEEE ICCSSP.
- Stebila, D., Fluhrer, S., & Gueron, S. (2024). *Hybrid key exchange in TLS 1.3*. IETF Draft.

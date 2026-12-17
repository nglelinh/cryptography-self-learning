---
layout: post
title: "Thuật toán Shor, Grover và mối đe doạ lượng tử"
chapter: '15'
order: 1
lang: vi
categories:
- chapter15
excerpt: "Phân biệt tác động của thuật toán Shor (phá vỡ hoàn toàn RSA, DH, ECC) và Grover (giảm nửa số bit an toàn AES/SHA) cùng mối nguy Harvest Now, Decrypt Later."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao **thuật toán Shor (1994)** phá vỡ hoàn toàn RSA, Diffie–Hellman và ECC;
- lượng hoá tác động căn bậc hai của **thuật toán Grover (1996)** lên AES và hàm băm SHA;
- đánh giá rủi ro **"Thu thập ngay, giải mã sau" (Harvest Now, Decrypt Later — HNDL)**.

</div>

## Bài toán mở đầu

Mọi kết nối HTTPS, chữ ký phần mềm và giao dịch ngân hàng hiện nay đều dựa vào độ khó của phân tích thừa số nguyên (RSA) hoặc logarit rời rạc (DH/ECC). Khi một máy tính lượng tử đủ lớn ra đời, bức tường phòng thủ đó không chỉ bị nứt — nó sụp đổ hoàn toàn trong vài giờ. Ngược lại, các thuật toán đối xứng như AES-256 lại vẫn đứng vững. Tại sao có sự khác biệt lớn đến vậy?

## Trực giác và Khám phá

Máy tính lượng tử không "thử mọi khoá cùng lúc" một cách thần kỳ như truyền thuyết đại chúng. Sức mạnh thực sự của nó nằm ở **giao thoa lượng tử (quantum interference)**: khuếch đại biên độ xác suất của đáp án đúng và triệt tiêu các đáp án sai.

- Với **bài toán có cấu trúc chu kỳ** (như phân tích thừa số $n = pq$ hay logarit rời rạc $g^x \equiv y$), **Biến đổi Fourier lượng tử (QFT)** trong thuật toán **Shor** tìm chu kỳ trong thời gian **đa thức** $O((\log n)^3)$.
- Với **tìm kiếm không cấu trúc** (như dò khoá AES hay tìm tiền ảnh hàm băm), **thuật toán Grover** chỉ tăng tốc **căn bậc hai**: từ $O(N)$ xuống $O(\sqrt{N})$.

## Định nghĩa và Kết quả chính

Bảng tác động của máy tính lượng tử có sửa lỗi quy mô lớn (CRQC) lên các nguyên thuỷ phổ biến:

| Nguyên thuỷ | Bài toán nền | An toàn cổ điển | Thuật toán lượng tử | An toàn hậu lượng tử |
| :--- | :--- | :--- | :--- | :--- |
| **RSA-2048 / 3072** | Phân tích thừa số | $112$–$128$ bit | **Shor** (đa thức) | **Bị phá vỡ ($0$ bit)** |
| **DH / ECDH / ECDSA** | Logarit rời rạc (ECDLP) | $128$ bit | **Shor** (đa thức) | **Bị phá vỡ ($0$ bit)** |
| **AES-128** | Tìm khoá đối xứng | $128$ bit | **Grover** ($\sqrt{N}$) | $\sim 64$ bit (yếu) |
| **AES-256** | Tìm khoá đối xứng | $256$ bit | **Grover** ($\sqrt{N}$) | $\sim 128$ bit (an toàn) |
| **SHA-256** | Tiền ảnh / Va chạm | $256$ / $128$ bit | Grover / BHT | $\sim 128$ bit tiền ảnh |

**Mối đe doạ HNDL (Harvest Now, Decrypt Later):** kẻ tấn công không cần chờ máy tính lượng tử ra đời ngay hôm nay. Họ có thể ghi lại lưu lượng TLS mã hoá RSA/ECDH **ngay bây giờ**, lưu trữ $10$–$15$ năm, rồi đợi máy tính lượng tử giải mã trong tương lai. Vì vậy, nâng cấp **trao đổi khoá (KEM)** luôn cấp bách hơn chữ ký số.

## Ví dụ minh hoạ và Tính toán

Một phép tấn công vét cạn AES-128 cần $2^{128}$ lần chạy. Với Grover, số truy vấn lý tưởng giảm còn $\sqrt{2^{128}} = 2^{64}$ (thực tế còn cao hơn do chi phí sửa lỗi lượng tử và không song song hoá hiệu quả). Chuyển sang **AES-256** đẩy chi phí Grover lên $2^{128}$, hoàn toàn ngoài tầm với.

Trong khi đó, phá **RSA-2048** bằng Shor chỉ cần khoảng vài nghìn qubit logic (tương đương hàng triệu qubit vật lý với sửa lỗi bề mặt — surface code) và chạy trong vài giờ thay vì hàng tỷ năm cổ điển.

## Ứng dụng

Đánh giá Shor–Grover là cơ sở định hướng chiến lược di trú mật mã quốc gia (như lộ trình CNSA 2.0 của Hoa Kỳ và khuyến nghị ENISA của châu Âu): giữ nguyên **AES-256 / SHA-384 / SHA-3**, đồng thời thay thế toàn bộ **RSA, DH, ECDH, ECDSA, EdDSA** bằng mật mã hậu lượng tử (PQC).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Theo giới hạn Grover lý tưởng, một hệ mã đối xứng cần tối thiểu bao nhiêu bit khoá để đạt mức an toàn $96$ bit trước máy tính lượng tử?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Vì Grover giảm nửa số bit an toàn ($k \mapsto k/2$), cần $k \ge 2 \times 96 = 192$ bit (ví dụ **AES-192** hoặc khuyến nghị **AES-256**).
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích ngắn gọn vì sao **chữ ký số** không chịu rủi ro HNDL giống như **trao đổi khoá (key exchange)**.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Chữ ký dùng để xác thực tại thời điểm hiện tại. Nếu 15 năm sau kẻ xấu mới phá được chữ ký của một gói tin TLS hôm nay, họ không thể quay ngược thời gian để giả mạo phiên kết nối cũ — trừ các chữ ký có hiệu lực rất dài như chứng thư gốc (root CA) hoặc firmware thiết bị nhúng.
</details>

### Bậc 3: Phân tích

Thuật toán Grover có song song hoá hoàn hảo như tìm kiếm cổ điển không? Nếu chia $N$ không gian khoá cho $P$ máy tính lượng tử chạy song song, số bước giảm theo $P$ hay $\sqrt{P}$?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Grover chỉ giảm theo **$\sqrt{P}$**: mỗi máy tìm một miền kích thước $N/P$ mất $\sqrt{N/P} = \sqrt{N}/\sqrt{P}$ bước. Đó là lý do các chuyên gia NIST đánh giá AES-128 thực tế khó bị phá hơn con số $2^{64}$ thuần tuý.
</details>

### Bậc 4: Lập trình / Thực hành

Thử công cụ ước lượng Grover ở Tab 2 của `interactives/chapter15/pqc_lab.html` cho cả AES-128, AES-192 và AES-256.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
AES-128 giảm xuống $64$ bit (cảnh báo nâng cấp); AES-192 đạt $96$ bit; AES-256 đạt $128$ bit an toàn hậu lượng tử.
</details>

### Bậc 5: Khám phá mở rộng

So sánh chi phí phá **ECC-256** và **RSA-2048** bằng thuật toán Shor về số qubit logic: vì sao trong thế giới lượng tử, ECC lại còn dễ bị phá hơn RSA cùng mức an toàn cổ điển?

**Luyện tập thêm.**

1. Thuật toán tìm va chạm hàm băm **BHT** có độ phức tạp bao nhiêu? Vì sao bộ nhớ lượng tử lớn khiến nó khó khả thi hơn tấn công cổ điển?
2. Kể tên 2 hệ thống dữ liệu có vòng đời bảo mật $> 15$ năm nên ưu tiên phòng chống HNDL ngay hôm nay.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Shor (1994)** giải phân tích thừa số và logarit rời rạc trong thời gian đa thức, phá vỡ hoàn toàn RSA, DH và ECC.
- **Grover (1996)** chỉ giảm nửa số bit an toàn hiệu dụng của mã đối xứng và hàm băm $\implies$ chỉ cần dùng **AES-256** và **SHA-256/384**.
- Nguy cơ **HNDL** khiến di trú **KEM hậu lượng tử** trở thành ưu tiên cấp bách số một.

</div>

## Tài liệu tham khảo

- Shor, P. W. (1994). *Algorithms for Quantum Computation: Discrete Logarithms and Factoring*. FOCS.
- Grover, L. K. (1996). *A Fast Quantum Mechanical Algorithm for Database Search*. STOC.
- NIST IR 8413 (2022). *Status Report on the Third Round of the NIST Post-Quantum Cryptography Standardization Process*.

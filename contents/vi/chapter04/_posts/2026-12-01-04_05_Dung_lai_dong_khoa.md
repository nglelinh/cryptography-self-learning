---
layout: post
title: "Dùng lại dòng khoá (two-time pad) và tấn công"
chapter: '04'
order: 5
lang: vi
categories:
- chapter04
excerpt: "Dùng lại cùng một cặp (khoá, nonce) trên bất kỳ mã dòng nào — kể cả ChaCha20 — đều triệt tiêu dòng khoá khi XOR hai bản mã, mở cửa cho tấn công trượt crib và phá hỏng cả lớp xác thực Poly1305."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao dùng lại cặp $(K, N)$ trong mọi mã dòng đồng bộ (kể cả ChaCha20 hay AES-CTR) quy về tấn công two-time pad $c_1 \oplus c_2 = m_1 \oplus m_2$;
- thực hiện kỹ thuật **trượt crib** (crib dragging) trên Python để tách hai thông điệp tiếng Anh từ $c_1 \oplus c_2$;
- liệt kê bốn nguyên nhân phổ biến gây trùng nonce trong phần mềm thực tế (khởi động lại bộ đếm, sao chép ảnh máy ảo, sinh ngẫu nhiên nonce quá ngắn, trùng khoá hai chiều);
- áp dụng các biện pháp phòng thủ chuẩn: tách khoá theo chiều truyền, nonce mở rộng (XChaCha20), AEAD kháng trùng nonce (AES-GCM-SIV) và xoay khoá định kỳ.

</div>

## Bài toán mở đầu

ChaCha20 có 20 vòng trộn mạnh mẽ, chưa từng bị phá vỡ về mặt thuật toán. Thế nhưng, chỉ một dòng mã lập trình sơ suất — đặt cố định `nonce = 0` hoặc để bộ đếm quay về 0 sau khi máy chủ khởi động lại — có thể khiến toàn bộ lớp mã hoá sụp đổ trong vài mili giây.

**Câu hỏi:** Nếu hai thông điệp khác nhau $m_1$ và $m_2$ được mã hoá bằng **ChaCha20** với cùng khoá $K$ và cùng nonce $N$, liệu sức mạnh 256 bit của ChaCha20 có giúp bảo vệ được chút nào không?

## Trực giác và Khám phá

Câu trả lời là **không một chút nào**. Dù dòng khoá $z = \mathsf{KS}(K, N)$ được sinh bởi ChaCha20, AES-CTR hay thậm chí một băng ngẫu nhiên hoàn hảo thật sự, phép XOR vẫn triệt tiêu nó hoàn toàn:

$$c_1 \oplus c_2 = (m_1 \oplus z) \oplus (m_2 \oplus z) = m_1 \oplus m_2.$$

Từ hiệu $d = c_1 \oplus c_2$, kẻ tấn công không cần biết $K$ hay $N$. Chỉ cần đoán một từ phổ biến $w$ (gọi là **crib**, chẳng hạn `" the "`, `"HTTP/1.1"`, `"meeting"`) xuất hiện đâu đó trong $m_1$ hoặc $m_2$, rồi trượt $w$ qua từng vị trí $p$ và tính $d[p..p+\lvert w \rvert - 1] \oplus w$. Tại đúng vị trí chứa $w$, kết quả sẽ hiện ra một đoạn văn bản có nghĩa của thông điệp kia — từ đó mở rộng dần hai bên cho tới khi đọc trọn cả hai bản rõ.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tấn công trượt crib — Crib Dragging).** Cho hai bản mã $c_1 = m_1 \oplus z$ và $c_2 = m_2 \oplus z$ dùng chung dòng khoá $z$. Đặt $d = c_1 \oplus c_2 = m_1 \oplus m_2$. Với một chuỗi đoán (crib) $w$ độ dài $r$, phép **trượt crib** tính với mọi vị trí $0 \le p \le \lvert d \rvert - r$:

$$u_p = d[p..p + r - 1] \oplus w.$$

Nếu $m_2[p..p + r - 1] = w$ thì $u_p = m_1[p..p + r - 1]$ (và ngược lại).
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Phá huỷ hoàn toàn bảo mật và toàn vẹn khi trùng nonce).** Trong mã dòng dùng nonce:

1. **Bảo mật sụp đổ:** nếu một bản rõ $m_1$ đã biết (tấn công KPA), dòng khoá lộ ngay lập tức $z = c_1 \oplus m_1$, giải mã tức thì mọi $c_2$ cùng $(K, N)$: $m_2 = c_2 \oplus c_1 \oplus m_1$.
2. **Toàn vẹn sụp đổ (với Poly1305 / GHASH):** trong ChaCha20-Poly1305 hoặc AES-GCM, trùng nonce còn làm lộ khoá xác thực một lần (thông qua phương trình đa thức trên trường hữu hạn, Chương 06), cho phép kẻ tấn công **giả mạo thẻ xác thực** cho mọi thông điệp tuỳ ý sau đó.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc vàng về Nonce.** Không bao giờ tái sử dụng cặp $(K, N)$ trong bất kỳ mã dòng hay chế độ đếm nào. Trong giao thức hai chiều (Client $\leftrightarrow$ Server), phải dùng **hai khoá riêng biệt** cho hai chiều (như TLS 1.3 và WireGuard), hoặc tách biệt tập nonce (ví dụ chẵn/lẻ) để hai bên không bao giờ sinh trùng nonce.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Trượt crib trên hai bản mã ChaCha20 trùng nonce — kiểm chứng bằng lab).** Giả sử hai thông điệp bị mã hoá bằng ChaCha20 với cùng khoá `00..1f`, `counter = 1`, `nonce = 000000000000004a00000000`:

- $m_1 = \texttt{"Attack at dawn near the bridge!"}$
- $m_2 = \texttt{"Secret meeting at nine tonight."}$

Kẻ nghe lén chỉ có $c_1, c_2$. Thử trượt crib $w = \texttt{"meeting"}$ bằng hàm `crib_drag(c1, c2, b"meeting")` trong `labs/chapter04/lab04_chacha20.py`: tại vị trí `pos = 7`, kết quả trả về đúng đoạn ASCII đọc được `b"at dawn"`! Kẻ tấn công lập tức biết ở vị trí 7, một thông điệp chứa `"meeting"` và thông điệp kia chứa `"at dawn"`, rồi mở rộng sang trái và phải (thử `"Attack at dawn "` $\to$ lộ `"Secret meeting "`...).
</div>

~~~python
from lab04_chacha20 import chacha20_encrypt, crib_drag

key = bytes(range(32))
nonce = bytes.fromhex("000000000000004a00000000")
c1 = chacha20_encrypt(key, 1, nonce, b"Attack at dawn near the bridge!")
c2 = chacha20_encrypt(key, 1, nonce, b"Secret meeting at nine tonight.")

hits = dict(crib_drag(c1, c2, b"meeting"))
assert hits[7] == b"at dawn"
~~~

## Ứng dụng

Trong kỹ nghệ phần mềm thực tế, bốn bẫy kỹ thuật thường dẫn tới trùng nonce:

- **Khởi động lại bộ đếm:** lưu bộ đếm nonce trong RAM thay vì bộ nhớ bền vững; khi thiết bị khởi động lại, bộ đếm về 0 trong khi khoá tĩnh vẫn giữ nguyên.
- **Nhân bản máy ảo (VM snapshot / clone):** hai bản sao cùng trạng thái tiếp tục sinh cùng chuỗi nonce từ cùng khoá phiên.
- **Nonce ngẫu nhiên quá ngắn:** chọn ngẫu nhiên 64 bit hoặc 96 bit ở tốc độ cao (trên $2^{32}$ gói cho 96 bit sẽ chạm ngưỡng sinh nhật). Khi cần chọn nonce ngẫu nhiên mà không quản lý trạng thái, hãy dùng **XChaCha20** (nonce 192 bit) hoặc **AES-GCM-SIV** (RFC 8452, an toàn ngay cả khi lỡ trùng nonce).
- **Dùng chung một khoá cho cả chiều gửi và chiều nhận** với cùng bộ đếm bắt đầu từ 0.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Biết $c_1 = \texttt{12 34 56}$, $c_2 = \texttt{78 9a bc}$ dùng chung dòng khoá, và biết $m_1 = \texttt{41 42 43}$ (`"ABC"`). Tính $m_2$ (dạng hex).

<details markdown="1">
<summary>Đáp án</summary>

$d = c_1 \oplus c_2 = \texttt{6a ae ea}$. Suy ra $m_2 = d \oplus m_1 = (\texttt{6a}\oplus\texttt{41}, \texttt{ae}\oplus\texttt{42}, \texttt{ea}\oplus\texttt{43}) = \texttt{2b ec a9}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao việc thay thế RC4 bằng ChaCha20 **không** giải quyết được lỗi tái sử dụng nonce?

<details markdown="1">
<summary>Đáp án</summary>

Mọi mã dòng đồng bộ đều tính $c = m \oplus \mathsf{KS}(K, N)$. Khi $(K, N)$ lặp lại, $\mathsf{KS}(K, N)$ giống hệt nhau nên $c_1 \oplus c_2 = m_1 \oplus m_2$ bất kể bộ sinh $\mathsf{KS}$ mạnh tới đâu.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử một hệ thống chọn nonce 96 bit hoàn toàn ngẫu nhiên dưới cùng một khoá tĩnh $K$. Dùng xấp xỉ nghịch lý sinh nhật $p \approx \frac{q^2}{2 \cdot 2^{96}}$, hãy tìm số lượng thông điệp $q$ sao cho xác suất trùng nonce vẫn nhỏ hơn $2^{-32}$.

<details markdown="1">
<summary>Đáp án</summary>

$\frac{q^2}{2^{97}} \le 2^{-32} \iff q^2 \le 2^{65} \iff q \le 2^{32{,}5} \approx 6 \times 10^9$ thông điệp (nên NIST khuyến nghị giới hạn $q \le 2^{32}$ cho nonce ngẫu nhiên 96 bit).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Một nhóm phát triển đề xuất: "Thay vì lưu bộ đếm nonce trên đĩa, ta cứ băm `SHA-256(key || plaintext)` làm nonce!" Hãy chỉ ra hai hệ quả an toàn của ý tưởng này (một điểm tốt và một điểm yếu về tính ngẫu nhiên ngữ nghĩa IND-CPA).

<details markdown="1">
<summary>Đáp án</summary>

Điểm tốt: nếu hai thông điệp khác nhau, gần như chắc chắn nonce khác nhau nên tránh được two-time pad (đây là ý tưởng cơ sở của chế độ SIV — Synthetic IV). Điểm yếu: mã hoá trở nên **tất định** — hai thông điệp giống hệt nhau sẽ cho ra cùng một bản mã, làm lộ sự lặp lại của bản rõ (phá IND-CPA).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vụ lộ khoá mật mã trong **Dự án Venona** (giải mã điện tín dùng lại băng one-time pad trong Thế chiến II) và so sánh với sự cố trùng nonce của giao thức Wi-Fi **KRACK** (Key Reinstallation Attack, 2017) trên WPA2.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Dùng lại $(K, N)$ trong bất kỳ mã dòng nào đều tạo ra $c_1 \oplus c_2 = m_1 \oplus m_2$, dễ dàng bị phá bằng trượt crib và phá luôn lớp xác thực Poly1305/GCM.
- Tránh trùng nonce bằng bộ đếm bền vững kết hợp tách khoá hai chiều, hoặc chuyển sang nonce 192 bit (XChaCha20) và chế độ kháng trùng nonce (AES-GCM-SIV).

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 3.
- M. Vanhoef, F. Piessens. "Key Reinstallation Attacks: Forcing Nonce Reuse in WPA2". *ACM CCS 2017*.
- S. Gueron, A. Langley, Y. Lindell. RFC 8452, *AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption*, 2019.

---
layout: post
title: "Chế độ CTR và song song hoá"
chapter: '06'
order: 3
lang: vi
categories:
- chapter06
excerpt: "Chế độ bộ đếm (Counter mode) biến mã khối thành mã dòng song song toàn phần, truy cập ngẫu nhiên được, không cần đệm và chỉ cần nonce duy nhất."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết công thức chế độ CTR chuẩn (nonce 96 bit + bộ đếm 32 bit) và giải thích bốn lợi thế kỹ thuật so với CBC;
- chứng minh an toàn IND-CPA của chế độ CTR bằng bổ đề chuyển đổi PRP/PRF;
- phân tích vì sao CTR không cần IV ngẫu nhiên khó đoán mà chỉ cần **nonce không bao giờ lặp lại**, và hậu quả khi trùng nonce.

</div>

## Bài toán mở đầu

Chế độ CBC tuy an toàn IND-CPA nhưng lại mắc ba nhược điểm lớn khi chạy ở tốc độ gigabit mỗi giây: không thể mã hoá song song nhiều khối cùng lúc (bị nút cổ chai tuần tự), bắt buộc phải đệm PKCS#7, và không thể giải mã ngay khối thứ 1.000.000 của một tệp lớn mà không đọc các khối đứng trước.

**Câu hỏi:** Làm thế nào biến một mã khối như AES thành một **mã dòng song song hoàn toàn**, giải mã truy cập ngẫu nhiên tại bất kỳ byte nào, không cần cài hàm ngược $D_k$, mà vẫn chứng minh được an toàn IND-CPA chặt chẽ?

## Trực giác và Khám phá

Thay vì nối đuôi bản mã như CBC, **chế độ CTR (Counter mode)** chỉ việc đánh số thứ tự từng khối $0, 1, 2, \dots$, ghép vào sau một giá trị không lặp lại gọi là **nonce** $N$, rồi đưa từng khối bộ đếm $(N \parallel \mathrm{ctr}_i)$ vào mã khối $E_k$ để sinh dòng khoá $z_i = E_k(N \parallel i)$, sau đó XOR với bản rõ: $c_i = m_i \oplus z_i$.

Vì các khối bộ đếm $(N \parallel 0), (N \parallel 1), \dots$ hoàn toàn độc lập với bản rõ và với nhau, CPU có thể chạy **tất cả các khối song song** bằng tập lệnh AES-NI/AVX-512, chỉ cắt đúng số byte cần dùng ở khối cuối (không cần đệm PKCS#7), và đọc/giải mã tức thì ở bất kỳ vị trí offset nào trong tệp.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chế độ CTR chuẩn 96/32 bit).** Cho $E_k : \{0,1\}^{128} \to \{0,1\}^{128}$ là mã khối (như AES) và bản rõ $m$ chia thành $\ell$ khối $m_0, \dots, m_{\ell-1}$ (khối cuối có thể ngắn hơn 16 byte). Chọn một **nonce** $N \in \{0,1\}^{96}$ duy nhất cho thông điệp, với mỗi $i = 0, \dots, \ell - 1$:

$$
z_i = E_k(N \parallel \langle i \rangle_{32}), \qquad c_i = m_i \oplus z_i\big[0 : \lvert m_i \rvert\big] .
$$

Bản mã là $(N, c_0, \dots, c_{\ell-1})$. Giải mã dùng **đúng cùng phép tính** $m_i = c_i \oplus z_i[0 : \lvert c_i \rvert]$, không cần $D_k$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (An toàn IND-CPA của CTR).** Nếu $E_k$ là một PRP $(t, \varepsilon)$-an toàn trên $\{0,1\}^n$ và không bao giờ dùng trùng khối bộ đếm $(N \parallel i)$ giữa hai khối bất kỳ trong suốt $q$ truy vấn (tổng cộng $Q \le q\ell$ khối), thì chế độ CTR đạt an toàn IND-CPA với lợi thế bị chặn bởi:

$$
\mathsf{Adv}^{\mathrm{CPA}}_{\mathrm{CTR}}(\mathcal{A}) \le \varepsilon + \frac{Q^2}{2^{n+1}} .
$$
</div>

<div class="textbook-proof" markdown="1">
**Ý tưởng chứng minh.** Thay PRP $E_k$ bằng một hàm ngẫu nhiên thật $f : \{0,1\}^n \to \{0,1\}^n$ nhờ Bổ đề chuyển đổi PRP/PRF (Bài 03.03), tốn sai số tối đa $\varepsilon + Q^2 / 2^{n+1}$. Vì mọi bộ đếm $(N \parallel i)$ đều phân biệt, các giá trị $f(N \parallel i)$ là các chuỗi bit ngẫu nhiên thật hoàn toàn độc lập — tức bản mã lúc này tương đương với **One-Time Pad** có lợi thế của kẻ tấn công bằng đúng $0$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Truy cập ngẫu nhiên & giới hạn 64 GiB của bộ đếm 32 bit).**
1. Với nonce 96 bit và bộ đếm 32 bit (như trong AES-GCM), số khối tối đa dưới cùng một nonce là $2^{32}$ khối (bỏ qua 1–2 khối dự phòng), tức $2^{32} \times 16\text{ byte} = 64\,\mathrm{GiB}$. Vượt quá ngưỡng này, bộ đếm quay vòng về $0$ và **trùng dòng khoá**!
2. Muốn đọc ngay byte thứ $10{,}000$ của một video mã hoá bằng AES-CTR: vì $10{,}000 = 625 \times 16$, ta chỉ cần đặt bộ đếm bằng $625$, gọi **1 lần** AES trên khối $(N \parallel 625)$ và XOR ngay lập tức mà không cần đọc 625 khối trước đó.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Vì sao CTR không cho trùng nonce).** Nếu cùng một cặp $(k, N)$ mã hoá hai bản rõ $m^{(1)}$ và $m^{(2)}$, kẻ nghe lén tính ngay:

$$
c^{(1)} \oplus c^{(2)} = (m^{(1)} \oplus z) \oplus (m^{(2)} \oplus z) = m^{(1)} \oplus m^{(2)},
$$

lặp lại thảm hoạ *two-time pad* của Bài 02.03 và Bài 04.05.
</div>

## Ứng dụng

- **Lõi bảo mật của AEAD hiện đại:** Chế độ CTR là thành phần mã hoá bên trong **AES-GCM** (dùng trong TLS 1.3, QUIC, IPsec) và **AES-CCM** (dùng trong Wi-Fi WPA2/WPA3, Bluetooth LE).
- **Khả năng tăng tốc phần cứng:** Trên CPU x86-64 hiện đại hỗ trợ tập lệnh **AES-NI** với pipeline 4–8 khối song song, AES-CTR đạt thông lượng vượt mức **10–20 GB/s** trên một nhân CPU — nhanh hơn nhiều lần so với CBC tuần tự.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Một tệp dài $1{,}000$ byte được mã hoá bằng AES-128-CTR với nonce 12 byte ở đầu. Hỏi: (a) cần gọi `AES_Encrypt` bao nhiêu lần; (b) tổng độ dài bản mã (gồm cả nonce) là bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

(a) $\lceil 1000 / 16 \rceil = 63$ khối, gọi `AES_Encrypt` đúng $63$ lần (khối cuối chỉ dùng $1000 - 62\times 16 = 8$ byte dòng khoá). (b) Vì CTR không đệm, tổng độ dài là $12 + 1000 = 1{,}012$ byte.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao trong CBC ta bắt buộc IV phải **không đoán trước được** (ngẫu nhiên đều), còn trong CTR bộ đếm/nonce hoàn toàn có thể là một **số đếm tăng dần công khai** $0, 1, 2, \dots$?

<details markdown="1">
<summary>Đáp án</summary>

Trong CBC, kẻ tấn công có thể cộng XOR bản rõ $m$ với $\mathrm{IV}$ trước khi đi qua $E_k$; nếu biết trước $\mathrm{IV}$, hắn triệt tiêu được mặt nạ trước $E_k$. Trong CTR, bản rõ được XOR **sau** $E_k$ ($c = m \oplus E_k(\text{ctr})$), kẻ tấn công không bao giờ thay đổi được đầu vào của $E_k$; miễn là đầu vào $(N \parallel i)$ chưa từng lặp lại thì đầu ra của PRP vẫn hoàn toàn giả ngẫu nhiên ngay cả khi $(N \parallel i)$ hoàn toàn đoán trước được.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giả sử một hệ thống dùng AES-CTR với **cùng một nonce ngẫu nhiên 96 bit** được chọn ngẫu nhiên lại cho mỗi gói tin dưới cùng một khoá. Tính theo nghịch lý sinh nhật số gói tin $q$ xấp xỉ để xác suất xảy ra ít nhất một cặp gói tin trùng nonce vượt ngưỡng $2^{-32}$.

<details markdown="1">
<summary>Đáp án</summary>

Theo xấp xỉ sinh nhật trên không gian $2^{96}$, xác suất trùng là $\approx \frac{q^2}{2 \cdot 2^{96}} = \frac{q^2}{2^{97}}$. Đặt $\frac{q^2}{2^{97}} \le 2^{-32} \Rightarrow q^2 \le 2^{65} \Rightarrow q \approx 2^{32{,}5} \approx 6 \times 10^9$ gói tin. Đây là lý do chuẩn NIST SP 800-38D giới hạn tối đa $2^{32}$ lần gọi với IV ngẫu nhiên 96 bit, hoặc khuyến nghị dùng bộ đếm tuần tự (deterministic counter) để không bao giờ trùng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh chế độ CTR với chế độ CBC trên 4 tiêu chí: (a) khả năng song song hoá khi mã hoá; (b) yêu cầu đệm dữ liệu; (c) yêu cầu giải mã ngược $D_k$; (d) khả năng chống kẻ tấn công sửa bit có kiểm soát khi không có MAC.

<details markdown="1">
<summary>Đáp án</summary>

(a) CTR song song hoàn toàn cả hai chiều; CBC chỉ song song chiều giải mã. (b) CTR không cần đệm; CBC cần đệm PKCS#7. (c) CTR chỉ cần $E_k$; CBC cần cả $E_k$ và $D_k$. (d) **Cả hai đều không có toàn vẹn**: CTR còn dễ lật từng bit chính xác hơn ($c_i \oplus \Delta \Rightarrow m_i \oplus \Delta$), vì vậy bắt buộc phải gắn MAC / dùng AEAD.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao trong chuẩn **XChaCha20** (dùng nonce 192 bit) và **AES-GCM-SIV**, người ta mở rộng không gian nonce hoặc chuyển sang sinh nonce tổng hợp từ bản rõ để loại bỏ hoàn toàn rủi ro sinh nhật khi chọn nonce ngẫu nhiên trong hệ thống phân tán nhiều máy chủ.

**Luyện tập thêm.**

**Bài tập 6.** Dùng hàm `aes128_ctr_crypt` trong `labs/chapter06/lab06_modes_ecb_cbc_ctr.py` để kiểm chứng rằng giải mã trực tiếp khối thứ 3 (dùng `init_counter=2`) cho ra đúng byte từ vị trí $32$ trở đi của bản rõ mà không cần giải mã 32 byte đầu.

<details markdown="1">
<summary>Đáp án</summary>

`aes128_ctr_crypt(key, nonce, ct[32:48], init_counter=2)` trả về chính xác `msg[32:48]`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chế độ CTR mã hoá các khối bộ đếm $(N \parallel i)$ để tạo dòng khoá, mang lại song song hoá toàn phần, truy cập ngẫu nhiên và không cần đệm hay $D_k$.
- CTR đạt an toàn IND-CPA miễn là mỗi cặp $(N \parallel i)$ là duy nhất — bộ đếm hoàn toàn có thể công khai và tuần tự.
- Tuyệt đối không được dùng lại cùng nonce cho hai thông điệp khác nhau, và luôn ghép thêm MAC (AEAD) vì CTR cho phép lật bit bản mã dễ dàng.

</div>

## Tài liệu tham khảo

- NIST SP 800-38A. *Recommendation for Block Cipher Modes of Operation*, 2001.
- M. Bellare, A. Desai, E. Jokipii, P. Rogaway. "A Concrete Security Treatment of Symmetric Encryption", *FOCS 1997*.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 3.

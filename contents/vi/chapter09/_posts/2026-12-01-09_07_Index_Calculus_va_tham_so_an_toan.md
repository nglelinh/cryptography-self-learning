---
layout: post
title: "Index Calculus và Lựa chọn Tham số Nhóm An toàn"
chapter: '09'
order: 7
lang: vi
categories:
- chapter09
excerpt: "Thuật toán Index Calculus và Sàng trường số (NFS) phá DLP trên Z_p* trong thời gian dưới hàm mũ L_p[1/3], giải thích vì sao phải dùng FFDHE 2048+ bit hoặc chuyển sang ECC."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả hai pha của thuật toán **Index Calculus** (tìm quan hệ trên cơ sở nhân tử $B$-smooth và giải hệ tuyến tính modulo $p-1$);
- phân biệt độ phức tạp hàm mũ $\sqrt{q}$ (trên Đường cong Elliptic) với độ phức tạp **dưới hàm mũ $L_p[1/3]$** (trên $(\mathbb{Z}/p\mathbb{Z})^\times$);
- tra cứu bảng kích thước tham số an toàn chuẩn NIST / RFC 7919 (FFDHE-2048, FFDHE-3072 so với P-256 / Curve25519).

</div>

## Bài toán mở đầu

Với nhóm bậc $q = 2^{256}$, cả BSGS lẫn Pollard's Rho đều cần $2^{128}$ bước — an toàn tuyệt đối. Nhưng nếu ta lấy $p$ là số nguyên tố $512$ bit và $q$ là ước nguyên tố $256$ bit của $p - 1$, liệu $(\mathbb{Z}/p\mathbb{Z})^\times$ có đạt $128$ bit an toàn không? Thực tế: **Logjam (2015)** đã phá gọn các nhóm Diffie–Hellman $512$ bit chỉ trong vài phút trên cụm máy tính thông thường!

**Câu hỏi:** Tại sao thuật toán **Index Calculus** và **Sàng trường số (NFS)** lại biến số nguyên tố $512$ bit thành "giấy mỏng", và làm thế nào chọn kích thước tham số $(p, q)$ an toàn cho từng mức bảo mật?

## Trực giác và Khám phá

Khác với đường cong Elliptic (nơi các điểm không có khái niệm "phân tích thành thừa số nguyên tố nhỏ"), trong $(\mathbb{Z}/p\mathbb{Z})^\times$ ta có khái niệm **số mượt ($B$-smooth)**: một số nguyên phân tích được hoàn toàn thành các số nguyên tố nhỏ $\le B$ (cơ sở nhân tử $\mathcal{B} = \{2, 3, 5, \dots, p_k\}$).
1. **Pha 1 (Thu thập quan hệ — Tiền tính toán):** Chọn ngẫu nhiên $r_j$, tính $g^{r_j} \bmod p$. Nếu kết quả là số $B$-smooth $\prod p_i^{e_{j,i}}$, lấy logarit hai vế:
   $$r_j \equiv \sum_{i=1}^k e_{j,i} \log_g(p_i) \pmod{p-1}.$$
   Thu thập hơn $k$ phương trình tuyến tính như vậy rồi giải hệ tìm $\log_g(p_i)$ cho **mọi** số nguyên tố nhỏ trong $\mathcal{B}$! (Lưu ý: Pha 1 **chỉ phụ thuộc vào $(p, g)$**, có thể làm trước cho hàng triệu kết nối!)
2. **Pha 2 (Giải DLP cho $h$ bất kỳ):** Thử $s$ ngẫu nhiên cho tới khi $h \cdot g^s \bmod p$ là số $B$-smooth $\prod p_i^{c_i}$, khi đó $\log_g(h) \equiv \sum c_i \log_g(p_i) - s \pmod{p-1}$ ngay lập tức!

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Độ phức tạp dưới hàm mũ $L_p[\alpha, c]$.** Ký hiệu:
$$L_p[\alpha, c] = \exp\!\Big((c + o(1)) (\ln p)^\alpha (\ln \ln p)^{1 - \alpha}\Big).$$
- **Index Calculus cơ bản:** $\alpha = 1/2$, tương đương $L_p[1/2, \sqrt{2}]$.
- **Sàng trường số (Number Field Sieve — NFS):** $\alpha = 1/3$, $L_p[1/3, (64/9)^{1/3}]$ — nhanh hơn hàm mũ một cách áp đảo!
</div>

<div class="textbook-statement" markdown="1">
**Bảng đối chiếu kích thước tham số chuẩn (NIST SP 800-57 / RFC 7919):**

| Mức an toàn | $(\mathbb{Z}/p\mathbb{Z})^\times$ (`FFDHE`, $p$) | Bậc nhóm con $q$ | Đường cong Elliptic (ECC) |
|---|---|---|---|
| **80 bit** (đã lỗi thời) | 1024 bit | 160 bit | 160 bit |
| **112 bit** | 2048 bit | 224 bit | 224 bit |
| **128 bit** (Chuẩn hiện đại) | **3072 bit** | **256 bit** | **256 bit** (Curve25519 / P-256) |
| **192 bit** | 7680 bit | 384 bit | 384 bit (P-384) |
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Minh hoạ Index Calculus với cơ sở $\mathcal{B} = \{2, 3, 5\}$ trên $p = 101, g = 2$).**
Giả sử từ Pha 1 ta tìm được ba quan hệ mượt:
- $2^{10} \bmod 101 = 14 = 2 \cdot 7$ (không mượt vì có $7$) $\to$ bỏ.
- $2^{29} \bmod 101 = 15 = 3 \cdot 5 \implies \log_2(3) + \log_2(5) \equiv 29 \pmod{100}$.
- Kết hợp thêm các quan hệ khác cho $\mathcal{B} = \{2, 3, 5\}$ giải được $\log_2(2)=1$, $\log_2(3)=69$, $\log_2(5)=60 \pmod{100}$ (kiểm tra: $69+60 = 129 \equiv 29 \pmod{100}$!).
Bây giờ ở Pha 2 muốn tìm $\log_2(17)$: thử $s = 1 \implies 17 \cdot 2^1 = 34$; thử $s = 2 \implies 17 \cdot 4 = 68$; thử $s = 3 \implies 17 \cdot 8 = 136 \equiv 35$ (có 7); thử $s = 4 \implies 17 \cdot 16 = 272 \equiv 70$; thử $s = 5 \implies 17 \cdot 32 = 544 \equiv 39$; thử $s = 7 \implies 17 \cdot 128 \equiv 17 \cdot 27 = 459 \equiv 55$... Khi gặp một giá trị phân tích được qua $\{2, 3, 5\}$ (chẳng hạn $17 \cdot 2^{14} \bmod 101 = 75 = 3 \cdot 5^2$), ta suy ngay ra $\log_2(17) \equiv 69 + 2(60) - 14 = 175 \equiv 75 \pmod{100}$!
</div>

## Ứng dụng

- **RFC 7919 (`ffdhe2048`, `ffdhe3072`, `ffdhe4096`):** Chuẩn TLS 1.3 không cho phép máy chủ tự sinh tham số DH tuỳ tiện mà chỉ cho dùng các nhóm Safe Prime đã kiểm toán công khai (tránh cửa hậu tham số và nhóm trơn).
- **Chuyển dịch sang ECC (X25519):** Vì FFDHE-3072 có gói tin bắt tay lớn và tính toán chậm hơn X25519 gần $10\times$, hơn $90\%$ lưu lượng HTTPS hiện đại ưu tiên ECDHE trên đường cong Elliptic.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Dùng kết quả $\log_2(2)=1, \log_2(3)=69, \log_2(5)=60 \pmod{100}$ trong Ví dụ 1 ($p = 101$), tính $\log_2(75) \pmod{100}$ và $\log_2(45) \pmod{100}$.

<details markdown="1">
<summary>Đáp án</summary>

- $75 = 3 \cdot 5^2 \implies \log_2(75) \equiv 69 + 2(60) = 189 \equiv 89 \pmod{100}$ (kiểm tra: $2^{89} \bmod 101 = 75$).
- $45 = 3^2 \cdot 5 \implies \log_2(45) \equiv 2(69) + 60 = 198 \equiv 98 \pmod{100}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao **tiền tính toán Pha 1 của Index Calculus** lại cực kỳ nguy hiểm khi hàng triệu máy chủ HTTPS trên thế giới dùng **chung một nhóm DH 1024-bit** (như nhóm Oakley Group 2 mặc định trước năm 2015)?

<details markdown="1">
<summary>Đáp án</summary>

Vì Pha 1 (chiếm $99\%$ tổng thời gian của NFS) chỉ phụ thuộc vào $(p, g)$, hoàn toàn độc lập với khoá công khai $A = g^a$ của từng kết nối! Một cơ quan tình báo hoặc cụm máy tính lớn chỉ cần chạy Pha 1 **một lần duy nhất** cho nhóm 1024-bit phổ biến nhất, rồi sau đó giải mã mọi kết nối TLS dùng nhóm đó trong Pha 2 chỉ trong vài giây đến vài phút!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Giải thích sự đánh đổi khi chọn cận mượt $B$ trong Index Calculus: nếu chọn $B$ **quá nhỏ** hoặc **quá lớn**, điều gì xảy ra với Pha 1 và Pha 2?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $B$ quá nhỏ, cơ sở nhân tử $\mathcal{B}$ ít phần tử (hệ tuyến tính nhỏ) nhưng xác suất một số ngẫu nhiên là $B$-smooth giảm cực mạnh khiến việc thu thập đủ quan hệ bất khả thi. Nếu $B$ quá lớn, dễ tìm số $B$-smooth nhưng kích thước $\lvert \mathcal{B} \rvert$ phình to làm bước giải hệ đại số tuyến tính $O(\lvert \mathcal{B} \rvert^2)$ quá chậm. Điểm cân bằng tối ưu giữa hai pha cho ra độ phức tạp $L_p[1/2]$ (hoặc $L_p[1/3]$ cho NFS).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Theo bảng chuẩn NIST, để nâng cấp mức an toàn từ **128 bit** lên **192 bit**, kích thước khoá ECC chỉ tăng thêm $128$ bit ($256 \to 384$), trong khi $(\mathbb{Z}/p\mathbb{Z})^\times$ phải tăng hơn gấp đôi ($3072 \to 7680$ bit!). Hãy giải thích sự chênh lệch tăng trưởng này bằng công thức độ phức tạp.

<details markdown="1">
<summary>Đáp án</summary>

Trên ECC, thuật toán tốt nhất là Pollard's Rho có độ phức tạp hàm mũ $\approx 2^{n/2}$, nên tăng $k$ từ $128 \to 192$ chỉ cần tăng $n = 2k$ từ $256 \to 384$ (tăng tuyến tính!). Trái lại trên $(\mathbb{Z}/p\mathbb{Z})^\times$, NFS có độ phức tạp dưới hàm mũ $L_p[1/3]$ theo $(\ln p)^{1/3}$, nên muốn tăng độ khó từ $2^{128}$ lên $2^{192}$ phải tăng $\ln p$ lên khoảng $(192/128)^3 \approx 3.375$ lần (thực tế $3072 \to 7680$ bit)!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu chiến dịch **Logjam (Adrian et al., CCS 2015)** chỉ ra lỗ hổng hạ cấp TLS xuống `DHE_EXPORT` 512-bit và ước lượng chi phí tiền tính toán NFS để phá các nhóm DH 1024-bit phổ biến nhất Internet.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Python kiểm chứng phương trình $\log_2(75) \equiv 89 \pmod{100}$ và $\log_2(45) \equiv 98 \pmod{100}$ trên $\mathbb{Z}_{101}^\times$ từ Bài tập 1.

<details markdown="1">
<summary>Đáp án</summary>

`pow(2, 89, 101) == 75` và `pow(2, 98, 101) == 45`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Index Calculus** và **NFS** khai thác số mượt ($B$-smooth) để giải DLP trên $(\mathbb{Z}/p\mathbb{Z})^\times$ trong thời gian dưới hàm mũ $L_p[1/3]$.
- Pha tiền tính toán chỉ phụ thuộc vào $(p, g)$, khiến các nhóm DH 512–1024 bit dùng chung trở nên nguy hiểm.
- Chuẩn hiện đại yêu cầu **FFDHE $\ge 2048$–$3072$ bit** hoặc chuyển hẳn sang **ECC 256 bit** (Curve25519 / P-256).

</div>

## Tài liệu tham khảo

- D. Adrian et al. "Imperfect Forward Secrecy: How Diffie–Hellman Fails in Practice (Logjam)", *ACM CCS 2015*.
- RFC 7919. *Negotiated Finite Field Diffie–Hellman Ephemeral Parameters for TLS*, 2016.

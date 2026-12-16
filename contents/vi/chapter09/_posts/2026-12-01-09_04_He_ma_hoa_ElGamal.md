---
layout: post
title: "Hệ mã hoá ElGamal và An toàn IND-CPA dưới Giả thiết DDH"
chapter: '09'
order: 4
lang: vi
categories:
- chapter09
excerpt: "Cấu trúc hệ mã hoá khoá công khai ElGamal (1985), chứng minh quy dẫn an toàn IND-CPA về DDH, tính chất đồng cấu nhân và cảnh báo không dùng ElGamal thô trước CCA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả đầy đủ 3 thuật toán $(\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ của hệ mã hoá khoá công khai **ElGamal** trên nhóm cyclic $G$;
- chứng minh hệ ElGamal đạt an toàn **IND-CPA** khi và chỉ khi giả thiết **DDH** đúng trên $G$;
- phân tích tính chất **đồng cấu nhân** của ElGamal và lý do ElGamal thô không đạt an toàn IND-CCA (cần biến thể lai KEM-DEM như ECIES).

</div>

## Bài toán mở đầu

Diffie–Hellman cần hai bên cùng trực tuyến trao đổi qua lại $A = g^a$ và $B = g^b$. Nhưng nếu Bob đang tắt máy ngoại tuyến, chỉ để lại khoá công khai $h = g^x$ trên máy chủ, làm sao Alice có thể **mã hoá ngay một thông điệp $m$ gửi cho Bob** chỉ trong một chiều? Năm 1985, Taher Elgamal đã biến chính Diffie–Hellman thành một hệ mã hoá khoá công khai hoàn chỉnh!

**Câu hỏi:** ElGamal biến Diffie–Hellman thành mã hoá bất đối xứng một chiều như thế nào, tại sao nó đạt an toàn **IND-CPA** dưới giả thiết DDH, và nhược điểm dẻo (malleability) của nó là gì?

## Trực giác và Khám phá

Ý tưởng cực kỳ tự nhiên: Bob công bố trước phần nửa Diffie–Hellman của mình là $h = g^x$ (khoá công khai), giữ bí mật $x$. Khi Alice muốn gửi thông điệp $m \in G$:
1. Alice tự sinh một bí mật tạm thời (ephemeral) $r \leftarrow \mathbb{Z}_q$ và tính $c_1 = g^r$ (phần nửa DH của Alice!).
2. Alice tính khoá chung DH $s = h^r = g^{xr}$, rồi dùng $s$ "che mặt nạ" thông điệp $m$ bằng phép nhân trong nhóm: $c_2 = m \cdot h^r$.
3. Alice gửi cặp $(c_1, c_2)$ đi. Khi Bob mở máy, Bob lấy $c_1^x = (g^r)^x = g^{xr} = s$, rồi nhân nghịch đảo để gỡ mặt nạ: $m = c_2 \cdot s^{-1}$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ mã hoá ElGamal).** Trên nhóm cyclic $G = \langle g \rangle$ bậc nguyên tố $q$:
- $\mathsf{Gen}(1^\lambda)$: chọn $x \leftarrow \mathbb{Z}_q$, đặt $pk = (G, q, g, h = g^x)$ và $sk = x$.
- $\mathsf{Enc}_{pk}(m)$ (với $m \in G$): chọn $r \leftarrow \mathbb{Z}_q$, xuất bản mã $c = (c_1, c_2) = (g^r,\ m \cdot h^r)$.
- $\mathsf{Dec}_{sk}(c_1, c_2)$: xuất $m = c_2 \cdot (c_1^x)^{-1}$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 1 (An toàn IND-CPA của ElGamal).** Nếu bài toán **DDH là khó** trên nhóm $G$, thì hệ mã hoá ElGamal đạt an toàn **IND-CPA** (không phân biệt được bản mã của hai bản rõ chọn trước $m_0, m_1$).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (Quy dẫn về DDH).** Giả sử $\mathcal{A}$ phá được IND-CPA của ElGamal với lợi thế $\varepsilon$. Ta dựng thuật toán $\mathcal{D}$ phá DDH nhận đầu vào $(g, h = g^x, c_1 = g^r, z)$ (trong đó $z$ hoặc là $g^{xr}$, hoặc là $g^u$ ngẫu nhiên):
1. $\mathcal{D}$ trao $pk = (G, q, g, h)$ cho $\mathcal{A}$ và nhận hai bản rõ $m_0, m_1 \in G$.
2. $\mathcal{D}$ chọn ngẫu nhiên $b \leftarrow \{0, 1\}$ và trả bản mã thử thách $(c_1, m_b \cdot z)$ cho $\mathcal{A}$.
- Nếu $z = g^{xr}$ (bộ DDH thật): bản mã hợp lệ $100\%$ cho $m_b$, nên $\Pr[\mathcal{A} \text{ đoán đúng } b] = 1/2 + \varepsilon$.
- Nếu $z = g^u$ (bộ ngẫu nhiên): vì $u$ độc lập ngẫu nhiên, $m_b \cdot g^u$ là phần tử **ngẫu nhiên đồng đều trên $G$** bất kể $m_b$ là gì (mặt nạ một lần hoàn hảo!), nên $\Pr[\mathcal{A} \text{ đoán đúng } b] = 1/2$.
Vậy lợi thế phân biệt DDH của $\mathcal{D}$ đúng bằng $\varepsilon$!
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mã hoá và giải mã ElGamal trong Python).**
Trong `labs/chapter09/lab09_dh_elgamal.py`, với $p = 2000000011, g = 2$, $sk = x$, $pk = 2^x \bmod p$:
- Để mã hoá $m = 123456789$ với số ngẫu nhiên $r = 987654321$: `elgamal_encrypt(p, g, pk, m, r)` tính $c_1 = g^r \bmod p$ và $c_2 = m \cdot pk^r \bmod p$.
- Khi giải mã, `elgamal_decrypt(p, sk, (c1, c2))` tính $s = c_1^{sk} \bmod p$, lấy nghịch đảo $s^{-1} = s^{p-2} \bmod p$ và trả về $(c_2 \cdot s^{-1}) \bmod p = 123456789$.
</div>

## Ứng dụng

- **Mã hoá lai KEM-DEM (ECIES & PGP):** Trong thực tế không ai nhét trực tiếp tệp dài vào phần tử nhóm $G$; thay vào đó chỉ dùng ElGamal trên $g^r$ để dẫn xuất khoá $K = \mathsf{HKDF}(h^r \parallel g^r)$ rồi mã hoá thông điệp bằng AES-GCM hoặc ChaCha20-Poly1305 (**ECIES** đạt chuẩn IND-CCA2!).
- **Bỏ phiếu điện tử & Mật mã đồng cấu:** Nhờ tính chất đồng cấu nhân $\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) = (g^{r_1+r_2}, (m_1 m_2) h^{r_1+r_2}) = \mathsf{Enc}(m_1 m_2)$ (hoặc **Exponential ElGamal** đặt $g^m$ ở số mũ để thành đồng cấu cộng!), ElGamal là nền tảng của nhiều hệ thống bỏ phiếu điện tử (Helios).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trên nhóm $\mathbb{Z}_{23}^\times$ với $g = 5$, Bob có khoá bí mật $x = 6$ và khoá công khai $h = 5^6 \bmod 23 = 8$. Alice mã hoá $m = 10$ với số ngẫu nhiên $r = 3$. Tính bản mã $(c_1, c_2)$ và kiểm tra phép giải mã của Bob.

<details markdown="1">
<summary>Đáp án</summary>

$c_1 = 5^3 \bmod 23 = 125 \bmod 23 = 10$. $h^r = 8^3 \bmod 23 = 512 \bmod 23 = 6$. $c_2 = 10 \times 6 \bmod 23 = 14$. Giải mã: $s = c_1^6 = 10^6 \bmod 23 = 6$, $6^{-1} \bmod 23 = 4$ (vì $6 \times 4 = 24 \equiv 1$), nên $m = 14 \times 4 \bmod 23 = 56 \bmod 23 = 10$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Chuyện gì xảy ra nếu Alice sơ ý **dùng lại cùng một số ngẫu nhiên $r$** để mã hoá hai thông điệp khác nhau $m_1, m_2$ gửi cho Bob?

<details markdown="1">
<summary>Đáp án</summary>

Kẻ nghe lén thấy hai bản mã có cùng $c_1 = g^r$ và $c_{2,1} = m_1 h^r$, $c_{2,2} = m_2 h^r$. Chỉ cần chia hai vế: $c_{2,1} \cdot c_{2,2}^{-1} = m_1 \cdot m_2^{-1} \pmod p$ — làm lộ ngay tỷ lệ (hoặc toàn bộ $m_2$ nếu biết trước $m_1$)! Tương tự hoàn toàn với việc dùng lại nonce trong OTP/CTR.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng ElGamal thô **không đạt an toàn IND-CCA** (tấn công bản mã chọn trước) bằng cách chỉ ra cách biến đổi bản mã thử thách $(c_1, c_2)$ của $m_b$ thành một bản mã khác $(c'_1, c'_2)$ hợp lệ của $2 m_b$ để hỏi hộp đen giải mã.

<details markdown="1">
<summary>Đáp án</summary>

Nhận bản mã thử thách $(c_1, c_2) = (g^r, m_b h^r)$. Kẻ tấn công chọn hằng số $\alpha = 2 \in G$, gửi bản mã mới $(c'_1, c'_2) = (c_1, 2 c_2) \ne (c_1, c_2)$ cho hộp đen giải mã. Hộp đen trả về $m' = 2 m_b$, từ đó kẻ tấn công lấy $m_b = m' \cdot 2^{-1}$ dễ dàng!

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** So sánh **ElGamal thô** (nhân $m \cdot h^r$) với **Hashed ElGamal / ECIES** (dùng $K = H(g^r \parallel h^r)$ để mã hoá AEAD cho $m$): tại sao ECIES không cần nhúng $m$ thành phần tử nhóm $G$ và lại đạt an toàn IND-CCA2 trong mô hình Random Oracle?

<details markdown="1">
<summary>Đáp án</summary>

Nhúng chuỗi bit bất kỳ thành phần tử của một nhóm con bậc $q$ (nhất là trên đường cong Elliptic) rất phiền phức và dễ lộ thông tin nếu không cẩn thận. Hashed ElGamal chỉ cần sinh $g^r$, băm $K = H(g^r \parallel h^r)$ qua Random Oracle thành khoá đối xứng chuẩn cho AEAD (như AES-GCM): mọi thay đổi trên bản mã đều bị thẻ AEAD bác bỏ ngay, đạt an toàn IND-CCA2!

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu **Exponential ElGamal** ($c_2 = g^m \cdot h^r$): tại sao biến thể này biến phép nhân bản mã thành **phép cộng bản rõ** $\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) = \mathsf{Enc}(m_1 + m_2)$, và tại sao khi giải mã người ta chỉ dùng được khi $m$ nhỏ (như tổng số phiếu bầu)?

**Luyện tập thêm.**

**Bài tập 6.** Chạy `test_dh_and_elgamal()` trong `labs/chapter09/test_lab09.py` và thử tự tay nhân $c_2$ của bản mã với `2` để quan sát kết quả giải mã tăng gấp đôi đúng như tính chất đồng cấu nhân.

<details markdown="1">
<summary>Đáp án</summary>

`elgamal_decrypt(p, a_sk, (ct[0], (ct[1] * 2) % p))` trả về `(2 * msg) % p`.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **ElGamal** là phiên bản bất đối xứng một chiều của Diffie–Hellman: $(c_1, c_2) = (g^r, m \cdot h^r)$.
- ElGamal đạt an toàn **IND-CPA** dưới giả thiết **DDH** (nhưng không đạt IND-CCA vì tính đồng cấu nhân).
- Thực tế dùng **Hashed ElGamal / ECIES** kết hợp AEAD để đạt an toàn IND-CCA2.

</div>

## Tài liệu tham khảo

- T. Elgamal. "A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms", *IEEE Trans. Information Theory*, 1985.
- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 11.

---
layout: post
title: "Mô hình kẻ tấn công: COA, KPA, CPA, CCA"
chapter: '00'
order: 3
lang: vi
categories:
- chapter00
excerpt: "Bốn mức hiểu biết và quyền hạn của kẻ tấn công, từ chỉ biết bản mã đến được hỏi oracle giải mã; ví dụ phá mã ở từng mức và vì sao mã hoá tất định không an toàn trước CPA."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa bốn mô hình tấn công COA, KPA, CPA, CCA và sắp xếp chúng theo sức mạnh;
- phá mã dịch chuyển khi chỉ có bản mã, phá mã affine khi biết hai cặp chữ cái;
- chứng minh rằng mọi hệ mã tất định đều thua trong mô hình CPA;
- chỉ ra vì sao one-time pad thua trong mô hình CCA;
- nhận ra các mô hình này trong tình huống thực tế.

</div>

## Kẻ tấn công biết gì và làm được gì

Nguyên lý Kerckhoffs (Bài 00.02) cho kẻ tấn công biết thuật toán. Câu hỏi tiếp theo là kẻ tấn công được tiếp cận những dữ liệu nào. Một hệ mã có thể an toàn khi kẻ tấn công chỉ thấy bản mã nhưng sụp đổ khi kẻ tấn công biết một đoạn bản rõ. Vì vậy mọi tuyên bố "hệ mã này an toàn" phải nói kèm **trong mô hình tấn công nào**.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bốn mô hình tấn công).** Khoá $k$ bí mật, cố định trong suốt cuộc tấn công.

- **COA (ciphertext-only attack, chỉ biết bản mã):** kẻ tấn công quan sát một hay nhiều bản mã $c_1, c_2, \dots$ được mã hoá bằng $k$.
- **KPA (known-plaintext attack, biết bản rõ):** kẻ tấn công biết thêm một số cặp $(m_i, c_i)$ với $c_i = \mathsf{Enc}_k(m_i)$, nhưng không chọn được $m_i$.
- **CPA (chosen-plaintext attack, chọn bản rõ):** kẻ tấn công được hỏi một **oracle mã hoá**: gửi $m$ bất kỳ do mình chọn, nhận về $\mathsf{Enc}_k(m)$, lặp lại tuỳ ý (kể cả tuỳ theo các câu trả lời trước).
- **CCA (chosen-ciphertext attack, chọn bản mã):** ngoài oracle mã hoá, kẻ tấn công được hỏi một **oracle giải mã**: gửi $c$ bất kỳ, nhận về $\mathsf{Dec}_k(c)$. Ràng buộc duy nhất: không được hỏi giải mã chính bản mã đang bị tấn công.
</div>

Mục tiêu của kẻ tấn công có thể là tìm khoá, khôi phục một bản rõ, hay chỉ học được *một thông tin bất kỳ* về bản rõ. Bài 00.04 sẽ chọn mục tiêu yếu nhất (phân biệt hai bản rõ) để định nghĩa an toàn mạnh nhất.

<div class="textbook-statement" markdown="1">
**Thứ bậc các mô hình.** COA $\subseteq$ KPA $\subseteq$ CPA $\subseteq$ CCA theo nghĩa: kẻ tấn công ở mức sau làm được mọi việc của kẻ tấn công ở mức trước. Do đó an toàn trước CCA kéo theo an toàn trước CPA, KPA, COA; ngược lại thì không.
</div>

## COA: phá mã dịch chuyển bằng vét cạn

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Kẻ tấn công chặn được bản mã "WKLV LV D VHFUHW" của mã dịch chuyển. Chỉ có 26 khoá; thử từng khoá:

- $k = 1$: VJKU KU C UGETGV
- $k = 2$: UIJT JT B TFDSFU
- $k = 3$: THIS IS A SECRET

Chỉ $k = 3$ cho văn bản tiếng Anh có nghĩa. Điều kiện để COA thành công ở đây là kẻ tấn công *nhận ra* được bản rõ đúng, nhờ ngôn ngữ tự nhiên có nhiều dư thừa. Bài 02.05 sẽ đo lượng dư thừa này và cho biết cần bao nhiêu chữ cái bản mã thì bản rõ đúng là duy nhất.
</div>

## KPA: phá mã affine bằng hai cặp chữ cái

Mã affine dùng khoá $(a, b)$ với $\gcd(a, 26) = 1$ và $c = (a m + b) \bmod 26$. Có 312 khoá nên vét cạn cũng dễ, nhưng KPA còn nhanh hơn: chỉ cần giải một hệ hai phương trình.

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Kẻ tấn công biết bản rõ "IF" ứng với bản mã "WH". Đổi sang số: I = 8, F = 5, W = 22, H = 7. Ta có hai đồng dư $8a + b \equiv 22 \pmod{26}$ và $5a + b \equiv 7 \pmod{26}$.

Trừ hai đồng dư: $3a \equiv 15 \pmod{26}$. Vì $3 \cdot 9 = 27 \equiv 1$, nghịch đảo của 3 là 9, nên $a \equiv 15 \cdot 9 = 135 \equiv 5$. Thay lại: $b \equiv 7 - 25 = -18 \equiv 8$. Khoá là $(a, b) = (5, 8)$. Kiểm tra: $5 \cdot 8 + 8 = 48 \equiv 22$ (W) và $5 \cdot 5 + 8 = 33 \equiv 7$ (H).
</div>

Nếu hiệu hai chữ cái bản rõ không khả nghịch modulo 26 (ví dụ hiệu bằng 2 hoặc 13), hệ có thể có nhiều nghiệm và cần thêm một cặp. Mã Hill (Bài 01.04) là phiên bản ma trận của ví dụ này.

KPA trong thực tế rất phổ biến: thư thường mở đầu bằng lời chào cố định, gói tin mạng có tiêu đề đoán trước, tệp có phần đầu theo định dạng (PDF bắt đầu bằng "%PDF"). Ở Bletchley Park, những đoạn bản rõ đoán trước như vậy được gọi là *crib* và là đầu vào của máy Bombe phá Enigma (Bài 01.05).

## CPA: mọi hệ mã tất định đều thua

Thoạt nghe, CPA có vẻ quá mạnh: làm sao kẻ tấn công bắt nạn nhân mã hoá thông điệp do mình chọn? Thực tế việc này xảy ra thường xuyên: kẻ tấn công gửi email cho nạn nhân rồi nạn nhân lưu email đó vào hộp thư mã hoá; mã JavaScript trên một trang web độc hại khiến trình duyệt gửi các yêu cầu do kẻ tấn công chọn qua kết nối TLS (đây là cách tấn công BEAST năm 2011 làm việc, Bài 06.08).

Một ví dụ lịch sử: năm 1942, phía Mỹ nghi rằng ký hiệu "AF" trong điện báo Nhật chỉ đảo Midway. Họ cho căn cứ ở Midway gửi một điện báo không mã hoá, giả rằng máy lọc nước bị hỏng. Ít lâu sau, phía Mỹ chặn được điện báo Nhật báo rằng "AF" đang thiếu nước. Phía Mỹ đã chọn nội dung mà đối phương sẽ mã hoá.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Mã hoá tất định không an toàn trước CPA).** Nếu $\mathsf{Enc}$ là tất định (cùng khoá và cùng bản rõ luôn cho cùng bản mã), thì có kẻ tấn công CPA, chỉ dùng một câu hỏi oracle, phân biệt được bản mã của hai bản rõ $m_0 \ne m_1$ với xác suất đúng bằng 1.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Kẻ tấn công chọn hai bản rõ khác nhau, cùng độ dài, $m_0 \ne m_1$. Người thách đấu chọn bí mật $b \in \{0, 1\}$ và đưa cho kẻ tấn công $c = \mathsf{Enc}_k(m_b)$. Kẻ tấn công hỏi oracle mã hoá với $m_0$ và nhận $c_0 = \mathsf{Enc}_k(m_0)$. Nếu $c = c_0$ thì đoán $b = 0$, ngược lại đoán $b = 1$.

Khi $b = 0$: vì $\mathsf{Enc}$ tất định, $c = c_0$, kẻ tấn công đoán đúng. Khi $b = 1$: $c = \mathsf{Enc}_k(m_1)$; theo Bài tập 4 của Bài 00.02, $\mathsf{Enc}_k$ là đơn ánh nên $\mathsf{Enc}_k(m_1) \ne \mathsf{Enc}_k(m_0)$, kẻ tấn công cũng đoán đúng.
</div>

<div class="textbook-statement" markdown="1">
**Hệ quả thực hành.** Muốn an toàn khi một khoá mã hoá nhiều thông điệp, mã hoá phải có ngẫu nhiên (hoặc có trạng thái, như bộ đếm hay nonce không lặp lại): cùng một bản rõ mã hoá hai lần phải cho hai bản mã khác nhau.
</div>

Đây là lý do chế độ ECB của mã khối bị cấm dùng (Bài 06.01) và lý do mọi hệ AEAD hiện đại nhận thêm một nonce.

## CCA: one-time pad thua ngay

One-time pad (Chương 02) đạt bí mật hoàn hảo trước COA. Trước CCA nó không còn an toàn chút nào.

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Bản mã cần tấn công là $c^* = m \oplus k$, với $m$ dài 8 bit. Kẻ tấn công không được hỏi giải mã $c^*$, nhưng được hỏi giải mã $c' = c^* \oplus 00000001$ (khác $c^*$). Oracle trả về $\mathsf{Dec}_k(c') = c' \oplus k = m \oplus 00000001$. Kẻ tấn công XOR lại với $00000001$ và được $m$.

Với số cụ thể: $m = 01001000$ (chữ "H"), $k = 10110110$. Khi đó $c^* = 11111110$, $c' = 11111111$, oracle trả $c' \oplus k = 01001001$, XOR với $00000001$ được $01001000 = m$.
</div>

Điểm yếu ở đây là tính **dễ uốn** (malleability): sửa bản mã theo một cách có kiểm soát làm bản rõ thay đổi theo cách đoán trước. Trong thực tế, "oracle giải mã" thường chỉ là một mẩu thông tin nhỏ: máy chủ trả lỗi khác nhau khi phần đệm sai hay khi MAC sai. Tấn công padding oracle (Vaudenay 2002, Bài 06.03) và tấn công Bleichenbacher lên RSA PKCS#1 v1.5 (1998, Chương 10) đều dùng đúng mẩu thông tin như vậy để giải mã toàn bộ bản mã.

<div class="textbook-statement" markdown="1">
**Ghi nhớ.** Muốn chống CCA, bên nhận phải từ chối mọi bản mã không do người gửi hợp lệ tạo ra, trước khi để lộ bất cứ điều gì về bản rõ. Cách chuẩn là mã hoá có xác thực (Chương 06).
</div>

## Thử bằng lab

Lab `labs/chapter00/lab00_games.py` có kẻ tấn công `cpa_replay_adversary` làm đúng chứng minh của Định lý 1:

~~~python
from lab00_games import otp_letters_scheme, cpa_replay_adversary, estimate_advantage
# one-time pad nhưng dùng một khoá cho mọi lần mã hoá: hệ tất định
print(estimate_advantage(otp_letters_scheme(5), cpa_replay_adversary(), cpa=True))
# (0.0, 1.0, 1.0): kẻ tấn công luôn đúng
~~~

## Bài tập

**Bài tập 1.** Gán mô hình tấn công phù hợp nhất: (a) chặn sóng vô tuyến của đối phương; (b) biết mọi email công ty đều kết thúc bằng cùng một chữ ký; (c) gửi tệp cho nạn nhân, biết nạn nhân sẽ lưu nó vào ổ đĩa mã hoá rồi đọc được ảnh ổ đĩa; (d) máy chủ trả lỗi "padding sai" khác với lỗi "MAC sai".

<details>
<summary>Đáp án</summary>

(a) COA; (b) KPA; (c) CPA; (d) CCA (một oracle giải mã một phần).

</details>

**Bài tập 2.** Mã affine, biết bản rõ "HE" ứng với bản mã "XC" (đánh số A = 0). Tìm khoá.

<details>
<summary>Đáp án</summary>

H = 7, E = 4, X = 23, C = 2. $7a + b \equiv 23$, $4a + b \equiv 2$, trừ: $3a \equiv 21$, $a \equiv 21 \cdot 9 = 189 \equiv 7$. $b \equiv 2 - 28 = -26 \equiv 0$. Khoá $(7, 0)$; $\gcd(7, 26) = 1$ nên hợp lệ.

</details>

**Bài tập 3.** Giả sử kẻ tấn công CPA không được hỏi oracle với chính $m_0$ hay $m_1$, chỉ được hỏi các bản rõ khác. Với mã dịch chuyển (mã hoá từng chữ cái độc lập), kẻ tấn công còn thắng chắc chắn không?

<details>
<summary>Đáp án</summary>

Còn. Chọn $m_0 = $ "AA", $m_1 = $ "BB", hỏi oracle "AB" và nhận về $c_A c_B$. Nếu bản mã thách đấu là $c_A c_A$ thì $b = 0$, nếu là $c_B c_B$ thì $b = 1$. Cấu trúc "từng chữ cái độc lập" cho phép lách ràng buộc này.

</details>

**Bài tập 4.** Trong Ví dụ 3, nếu oracle giải mã chỉ trả "hợp lệ" khi bit cuối của bản rõ là 0 và "lỗi" khi bit cuối là 1, kẻ tấn công vẫn học được bit cuối của $m$ không? Học được các bit khác không?

<details>
<summary>Đáp án</summary>

Bit cuối thì được: hỏi với $c' = c^* \oplus 00000010$ (khác $c^*$); bit cuối của bản rõ không đổi, nên câu trả lời cho biết bit cuối của $m$. Các bit khác thì không: oracle chỉ nói về bit cuối, và lật bit khác của bản mã không làm đổi bit cuối. Kẻ tấn công cần một oracle phụ thuộc vào nhiều vị trí hơn, như padding oracle ở Bài 06.03.

</details>

## Tóm tắt

- Bốn mô hình: COA, KPA, CPA, CCA, xếp theo sức mạnh tăng dần của kẻ tấn công.
- Mã dịch chuyển thua trước COA, mã affine thua trước KPA với hai cặp chữ cái.
- Mọi hệ mã tất định thua trước CPA; mã hoá phải có ngẫu nhiên hoặc nonce.
- One-time pad thua trước CCA vì dễ uốn; chống CCA cần mã hoá có xác thực.

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Mục 1.4 và Chương 3, 5.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, Chương 2, 5, 9.
- S. Vaudenay. "Security Flaws Induced by CBC Padding". EUROCRYPT 2002.
- D. Bleichenbacher. "Chosen Ciphertext Attacks Against Protocols Based on the RSA Encryption Standard PKCS #1". CRYPTO 1998.
- D. Kahn. *The Codebreakers*, revised ed., Scribner, 1996 (Midway, 1942).

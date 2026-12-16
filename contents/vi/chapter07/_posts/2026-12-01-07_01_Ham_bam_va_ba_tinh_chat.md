---
layout: post
title: "Hàm băm mật mã và ba tính chất cốt lõi"
chapter: '07'
order: 1
lang: vi
categories:
- chapter07
excerpt: "Ba tính chất kháng tiền ảnh, kháng tiền ảnh thứ hai và kháng đụng độ; quan hệ kéo theo giữa chúng; và vì sao độ dài đầu ra phải ít nhất 256 bit trước tấn công sinh nhật."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu chính xác ba định nghĩa an toàn của hàm băm mật mã: kháng tiền ảnh (preimage), kháng tiền ảnh thứ hai (2nd-preimage) và kháng đụng độ (collision);
- chứng minh kháng đụng độ kéo theo kháng tiền ảnh thứ hai, và chỉ ra phản ví dụ cho chiều ngược lại cũng như việc kháng đụng độ không nhất thiết kéo theo kháng tiền ảnh;
- tính biên tấn công sinh nhật $O(2^{n/2})$ cho bài toán tìm đụng độ và giải thích vì sao hàm băm chuẩn cần $n \ge 256$ bit.

</div>

## Bài toán mở đầu

Mỗi khi tải một bản cài đặt phần mềm, hệ thống chỉ công bố một chuỗi hex ngắn 64 ký tự (256 bit) gọi là mã băm SHA-256 thay cho cả tệp nặng 4 GB. Một hàm không dùng khoá bí mật như SHA-256 nén mọi tệp có độ dài tuỳ ý xuống đúng 256 bit — chắc chắn có vô số tệp khác nhau cho cùng một mã băm.

**Câu hỏi:** Nếu hàm băm chắc chắn tồn tại vô hạn đụng độ theo nguyên lý Dirichlet, thế nào gọi là hàm băm "an toàn mật mã", ba tính chất an toàn của nó liên hệ với nhau ra sao, và vì sao hàm băm 128 bit (như MD5) lại bị phá đụng độ dễ dàng hơn rất nhiều so với dự đoán ngây thơ $2^{128}$?

## Trực giác và Khám phá

Dù đụng độ chắc chắn *tồn tại*, một hàm băm mật mã khiến kẻ tấn công **không thể tìm ra** chúng trong thời gian tính toán thực tế:
- **Kháng tiền ảnh (một chiều):** cho trước $y$, khó tìm được bất kỳ $x$ nào sao cho $H(x) = y$ (chi phí vét cạn $\approx 2^n$).
- **Kháng tiền ảnh thứ hai:** cho trước $x_1$, khó tìm được $x_2 \ne x_1$ sao cho $H(x_2) = H(x_1)$ (chi phí vét cạn $\approx 2^n$).
- **Kháng đụng độ:** khó tìm được **bất kỳ** cặp $x_1 \ne x_2$ nào sao cho $H(x_1) = H(x_2)$. Vì kẻ tấn công được tự do chọn cả $x_1$ lẫn $x_2$, **nghịch lý ngày sinh** cho phép tìm đụng độ chỉ với khoảng $\sqrt{\pi/2} \cdot 2^{n/2} \approx 2^{n/2}$ lần băm!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ba tính chất an toàn của hàm băm $H : \{0,1\}^* \to \{0,1\}^n$).**
1. **Kháng tiền ảnh (Preimage Resistance):** với $x \leftarrow \{0,1\}^m$ ngẫu nhiên ($m \ge n$) và $y = H(x)$, xác suất kẻ tấn công PPT tìm được $x'$ thoả $H(x') = y$ là không đáng kể.
2. **Kháng tiền ảnh thứ hai (2nd-Preimage Resistance):** với $x_1 \leftarrow \{0,1\}^m$ ngẫu nhiên, xác suất kẻ tấn công PPT tìm được $x_2 \ne x_1$ thoả $H(x_2) = H(x_1)$ là không đáng kể.
3. **Kháng đụng độ (Collision Resistance):** xác suất kẻ tấn công PPT tìm được bất kỳ cặp $(x_1, x_2)$ nào với $x_1 \ne x_2$ và $H(x_1) = H(x_2)$ là không đáng kể.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Quan hệ kéo theo).** Mọi hàm băm **kháng đụng độ** thì tự động **kháng tiền ảnh thứ hai** (với phân phối đầu vào có không gian lớn hơn đầu ra). Tuy nhiên, kháng đụng độ *không* bắt buộc kéo theo kháng tiền ảnh.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $\mathcal{A}$ phá được tính kháng tiền ảnh thứ hai trên $x_1$: khi nhận $x_1 \leftarrow \{0,1\}^{n+1}$, $\mathcal{A}$ xuất $x_2 \ne x_1$ sao cho $H(x_2) = H(x_1)$. Khi đó $(x_1, x_2)$ chính là một cặp đụng độ hợp lệ phá tính kháng đụng độ! Ngược lại, xét hàm $H^*(x)$ trả về $(0 \parallel x)$ nếu $\lvert x \rvert = n$, và trả về $(1 \parallel H(x))$ nếu $\lvert x \rvert \ne n$ (với $H$ kháng đụng độ): $H^*$ vẫn kháng đụng độ hoàn toàn nhưng cực kỳ dễ đảo ngược tiền ảnh trên mọi đầu ra bắt đầu bằng bit $0$.
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Ngưỡng sinh nhật giữa MD5, SHA-1 và SHA-256).**
- **MD5 ($n = 128$ bit):** ngưỡng sinh nhật lý thuyết chỉ là $2^{64}$ phép thử (chưa kể điểm yếu cấu trúc hạ xuống $2^{18}$!).
- **SHA-1 ($n = 160$ bit):** ngưỡng sinh nhật là $2^{80}$ (và tấn công SHAttered năm 2017 hạ xuống $\approx 2^{63{,}1}$).
- **SHA-256 ($n = 256$ bit):** ngưỡng sinh nhật là $2^{128}$ phép thử — đạt trọn mức an toàn 128 bit chống đụng độ và 256 bit chống tiền ảnh.
</div>

## Ứng dụng

- **Chữ ký số (Hash-then-Sign):** Thay vì ký trực tiếp thông điệp dài 100 MB bằng RSA/ECDSA, ta băm $h = H(m)$ rồi ký $h$. Nếu $H$ không kháng đụng độ, kẻ tấn công tìm ra hai hợp đồng $m_{\text{tốt}} \ne m_{\text{xấu}}$ cùng mã băm rồi lừa nạn nhân ký lên $m_{\text{tốt}}$, sau đó đem chữ ký gắn sang $m_{\text{xấu}}$!
- **Kiểm tra toàn vẹn tệp và cam kết dữ liệu (commitments):** Mã SHA-256 đóng vai trò "vân tay số" nhỏ gọn bất biến cho gói phần mềm, ảnh Docker và giao dịch blockchain.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một hàm băm có đầu ra dài $n = 96$ bit, hãy ước lượng số lần gọi hàm băm xấp xỉ để đạt xác suất đụng độ $50\%$ bằng tấn công sinh nhật, so với số lần gọi trung bình để tìm một tiền ảnh.

<details markdown="1">
<summary>Đáp án</summary>

Tìm đụng độ theo nghịch lý ngày sinh cần khoảng $\approx 2^{96/2} = 2^{48} \approx 2{,}8 \times 10^{14}$ phép băm. Tìm tiền ảnh cần khoảng $2^{96} \approx 7{,}9 \times 10^{28}$ phép băm.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong chữ ký số "Hash-then-Sign", giả sử hàm băm $H$ vẫn *kháng tiền ảnh* tuyệt đối nhưng **bị phá tính kháng đụng độ**. Kẻ tấn công có thể khai thác điểm yếu này để giả mạo chữ ký của nạn nhân như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Kẻ tấn công tự tạo hai tài liệu có cùng mã băm $H(m_1) = H(m_2)$ (ví dụ một hợp đồng thuê nhà bình thường $m_1$ và một giấy chuyển nhượng tài sản $m_2$). Kẻ tấn công xin nạn nhân ký vào $m_1$; vì chữ ký chỉ ký trên $H(m_1) = H(m_2)$, chữ ký đó tự động hợp lệ cho cả $m_2$!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Cho $H : \{0,1\}^* \to \{0,1\}^{256}$ là hàm băm an toàn. Chứng minh rằng nếu ta định nghĩa $H'(m) = H(m)[0:128]$ (chỉ cắt lấy 128 bit đầu), thì có thể tìm đụng độ cho $H'$ trong thời gian $\approx 2^{64}$ (theo sinh nhật), và chỉ ra vì sao trong mô hình lý thuyết $H(x) = x \bmod 2^n$ (khi đầu vào ngắn) không kháng đụng độ dù phân bố đều.

<details markdown="1">
<summary>Đáp án</summary>

Cắt còn 128 bit làm không gian đầu ra thu hẹp về $2^{128}$, nên theo nghịch lý ngày sinh chỉ cần $\approx 1{,}18 \cdot 2^{64}$ mẫu ngẫu nhiên là xác suất trùng 128 bit đầu đạt $50\%$. Còn với $x \bmod 2^n$, chỉ cần chọn $x_1 = 0$ và $x_2 = 2^n$ là thu được đụng độ tức thì trong $O(1)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao trong ứng dụng kiểm tra toàn vẹn mật khẩu (không lưu mật khẩu gốc mà lưu `SHA-256(password)`), tính chất **kháng tiền ảnh** lại quan trọng hơn tính chất kháng đụng độ — nhưng ngay cả SHA-256 nhanh vẫn *không* an toàn để lưu mật khẩu?

<details markdown="1">
<summary>Đáp án</summary>

Kẻ đánh cắp cơ sở dữ liệu đã có giá trị băm $y$ và muốn tìm lại mật khẩu gốc $x$ (phá tiền ảnh). Tuy nhiên mật khẩu con người có entropy thấp, nên một GPU thử hàng tỷ phép tính SHA-256 mỗi giây sẽ vét cạn từ điển rất nhanh — vì vậy lưu mật khẩu bắt buộc phải dùng **salt + hàm băm tốn bộ nhớ chậm như Argon2id** (Bài 07.05).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu khái niệm **Chosen-Prefix Collision Attack** (tấn công đụng độ tiền tố chọn trước — mạnh hơn đụng độ thường ở chỗ kẻ tấn công cố định trước hai phần đầu khác nhau $P_1 \ne P_2$ rồi tìm hậu tố $S_1, S_2$ sao cho $H(P_1 \parallel S_1) = H(P_2 \parallel S_2)$) và cách nó từng phá chứng chỉ CA dùng MD5 và SHA-1.

**Luyện tập thêm.**

**Bài tập 6.** Dùng Thẻ 1 trong công cụ tương tác `hash_mac_merkle_lab.html` (Bài 07.07) để kiểm tra hiệu ứng tuyết lở (avalanche effect) của SHA-256 khi đổi đúng 1 ký tự trong thông điệp: bao nhiêu bit đầu ra thay đổi?

<details markdown="1">
<summary>Đáp án</summary>

Trung bình khoảng $128 / 256$ bit ($50\%$) thay đổi hoàn toàn không đoán trước được mỗi khi đổi 1 bit hay 1 ký tự ở đầu vào.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hàm băm mật mã cần ba tính chất: **kháng tiền ảnh**, **kháng tiền ảnh thứ hai** và **kháng đụng độ**.
- Kháng đụng độ kéo theo kháng tiền ảnh thứ hai, nhưng không tự động kéo theo kháng tiền ảnh trong mọi trường hợp nhân tạo.
- Do nghịch lý ngày sinh ($O(2^{n/2})$), hàm băm hiện đại phải dài tối thiểu **256 bit** (như SHA-256, SHA-3-256) để đạt mức an toàn 128 bit.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, Chương 6.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản thảo v0.6, Chương 8.
- NIST FIPS 180-4. *Secure Hash Standard (SHS)*, 2015.

---
layout: post
title: "3DES, tìm khoá vét cạn và meet-in-the-middle"
chapter: '05'
order: 3
lang: vi
categories:
- chapter05
excerpt: "Vì sao mã hoá hai lần (Double-DES) chỉ nâng độ an toàn từ 56 lên 57 bit trước tấn công gặp nhau ở giữa (meet-in-the-middle), cách 3DES-EDE đạt 112 bit an toàn, và vì sao 3DES vẫn phải nhường chỗ cho AES."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- trình bày tấn công **gặp nhau ở giữa** (meet-in-the-middle) phá Double-DES trong thời gian $O(2^{57})$ thay vì $2^{112}$;
- giải thích cấu trúc **3DES** dạng EDE ($E_{K_3}(D_{K_2}(E_{K_1}(x)))$) và lý do chọn E-D-E thay vì E-E-E để tương thích ngược với DES;
- phân tích độ an toàn hiệu dụng 112 bit của 3DES-3-khoá (và vì sao không đạt 168 bit);
- giải thích hai lý do khiến 3DES bị loại dần khỏi tiêu chuẩn hiện đại (tốc độ chậm và khối 64 bit dính Sweet32).

</div>

## Bài toán mở đầu

Khi khoá 56 bit của DES bắt đầu tỏ ra mong manh vào thập niên 1980, giải pháp hiển nhiên nhất trong đầu mọi kỹ sư là: *"Cứ mã hoá hai lần với hai khoá độc lập $K_1, K_2$ — tổng cộng $56 + 56 = 112$ bit khoá!"*

**Câu hỏi:** Tại sao **Double-DES** ($y = E_{K_2}(E_{K_1}(x))$) chỉ đạt độ an toàn xấp xỉ **57 bit** chứ không phải 112 bit, và ta cần mã hoá bao nhiêu lần để thật sự đạt 112 bit an toàn?

## Trực giác và Khám phá

Điểm yếu của mã hoá hai lần nằm ở **trạng thái trung gian** $z = E_{K_1}(x) = D_{K_2}(y)$. Thay vì thử mọi cặp $(K_1, K_2)$ (tốn $2^{56} \times 2^{56} = 2^{112}$ phép tính), kẻ tấn công đứng ở **hai đầu** $(x, y)$ và đi vào giữa:

1. Từ $x$, tính $z = E_{K_1}(x)$ cho tất cả $2^{56}$ giá trị $K_1$ và lưu cặp $(z, K_1)$ vào bảng băm (hash table).
2. Từ $y$, tính $z' = D_{K_2}(y)$ cho từng $K_2$ và tra cứu xem $z'$ có nằm trong bảng không.

Mỗi lần khớp $z = z'$ cho ra một cặp ứng viên $(K_1, K_2)$, sau đó lọc lại trên cặp bản rõ – bản mã thứ hai $(x_2, y_2)$ để loại ứng viên giả. Tổng thời gian chỉ khoảng $2 \cdot 2^{56} = 2^{57}$ phép tính!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Tấn công Meet-in-the-Middle trên mã hoá hai lần — Diffie–Hellman 1977).** Với mã khối $E$ có khoá $k$ bit và khối $n$ bit, mã hoá hai lần $E^{(2)}_{K_1, K_2}(x) = E_{K_2}(E_{K_1}(x))$ bị khôi phục khoá từ $t$ cặp bản rõ – bản mã đã biết trong thời gian $O(2^k)$ và bộ nhớ $O(2^k)$. Số ứng viên giả còn sót sau $t$ cặp xấp xỉ $2^{2k - tn}$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Bảng tra cho $x_1$ có $2^k$ phần tử (tốn $2^k$ lần gọi $E$ và $O(2^k)$ bộ nhớ). Vòng lặp giải mã $y_1$ tốn tối đa $2^k$ lần gọi $D$. Với mỗi cặp $(K_1, K_2)$ trong $2^{2k}$ cặp, xác suất khớp ngẫu nhiên trên 1 cặp $(x_1, y_1)$ là $2^{-n}$, nên có khoảng $2^{2k - n}$ cặp ứng viên giả. Kiểm tra trên $t$ cặp độc lập giảm số ứng viên giả xuống $2^{2k - tn}$; với DES ($k = 56, n = 64$), chỉ cần $t = 2$ cặp là $2^{112 - 128} = 2^{-16} \ll 1$, xác định duy nhất cặp khoá thật.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Triple-DES — 3DES-EDE).** Cho ba khoá DES $(K_1, K_2, K_3)$ (tổng 168 bit hiệu dụng). **3DES** định nghĩa:

$$E^{\text{3DES}}_{K_1, K_2, K_3}(x) = E_{K_3}\!\Big(D_{K_2}\!\big(E_{K_1}(x)\big)\Big).$$

Khi đặt $K_1 = K_2 = K_3 = K$, 3DES rút gọn thành đúng DES đơn $E_K(x)$ (tương thích ngược với phần cứng cũ).
</div>

<div class="textbook-statement" markdown="1">
**Độ an toàn thực tế của 3DES.** Tấn công meet-in-the-middle tách 3DES thành một nửa $E_{K_1}$ ($2^{56}$ bộ nhớ) và một nửa $D_{K_3} \circ E_{K_2}$ ($2^{112}$ thời gian), nên 3DES-3-khoá chỉ đạt **112 bit an toàn** (không phải 168 bit), đồng thời chạy chậm gấp 3 lần DES và vẫn giữ khối 64 bit (dễ dính Sweet32). NIST đã ngừng khuyến nghị 3DES cho mọi ứng dụng mới (SP 800-131A).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đếm số ứng viên giả của Double-DES).** Với $k = 56$ bit, $n = 64$ bit:

| Số cặp $$(x_i, y_i)$$ đã biết | Số cặp khoá ứng viên giả kỳ vọng $$2^{112 - 64t}$$ |
|---|---|
| $$t = 1$$ | $$2^{48} \approx 2{,}8 \times 10^{14}$$ ứng viên |
| $$t = 2$$ | $$2^{-16} \approx 0{,}000015$$ (duy nhất khoá thật) |

Chỉ cần **2 cặp** bản rõ – bản mã (16 byte) là đủ loại sạch mọi ứng viên giả trong tấn công meet-in-the-middle.
</div>

## Ứng dụng

Ý tưởng **đánh đổi thời gian – bộ nhớ** và **meet-in-the-middle** vượt xa phạm vi DES: nó xuất hiện trong thuật toán bước nhỏ – bước lớn (Baby-step Giant-step cho logarit rời rạc, Chương 09), bài toán tổng tập con (subset sum) và phân tích an toàn của mọi cấu trúc mã hoá nhiều lớp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một mã khối đồ chơi có khoá $k = 16$ bit và khối $n = 16$ bit được dùng ở dạng mã hoá hai lần, tấn công meet-in-the-middle cần cỡ bao nhiêu phép mã hoá và tối thiểu bao nhiêu cặp $(x_i, y_i)$ để kỳ vọng còn dưới 1 ứng viên giả?

<details markdown="1">
<summary>Đáp án</summary>

Thời gian $2 \cdot 2^{16} = 2^{17} = 131\,072$ phép tính. Số ứng viên giả sau $t$ cặp là $2^{32 - 16t}$: với $t = 2$ còn $1$ ứng viên giả trung bình; cần $t = 3$ cặp ($2^{-16} \ll 1$) để xác định duy nhất khoá thật.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao 3DES lại dùng thứ tự **Encrypt–Decrypt–Encrypt** (EDE) thay vì **Encrypt–Encrypt–Encrypt** (EEE)? Thứ tự EDE có làm yếu bảo mật so với EEE không?

<details markdown="1">
<summary>Đáp án</summary>

Dùng EDE để khi chọn $K_1 = K_2 = K_3 = K$ thì $E_K(D_K(E_K(x))) = E_K(x)$, giúp phần cứng 3DES tương thích ngược hoàn toàn với DES cũ. Vì $D_{K_2}$ cũng là một hoán vị giả ngẫu nhiên mạnh như $E_{K_2}$, EDE hoàn toàn tương đương EEE về mặt bảo mật khi các khoá độc lập.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Chứng minh rằng nếu DES tạo thành một **nhóm** dưới phép hợp hàm (tức với mọi $K_1, K_2$ tồn tại $K_3$ sao cho $E_{K_2}(E_{K_1}(x)) = E_{K_3}(x)$), thì cả Double-DES lẫn 3DES đều vô tác dụng. (Thực tế, Campbell & Wiener 1992 đã chứng minh DES **không** phải là nhóm.)

<details markdown="1">
<summary>Đáp án</summary>

Nếu $\{E_K\}$ đóng kín dưới phép hợp, mọi chuỗi mã hoá nhiều lần $E_{K_m} \circ \dots \circ E_{K_1}$ đều trùng với đúng một khoá DES đơn $E_{K^*}$, nên kẻ tấn công chỉ cần vét cạn $2^{56}$ khoá đơn là phá được ngay.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Tại sao dù 3DES-3-khoá có độ an toàn khoá 112 bit (đủ lớn trước vét cạn khoá), NIST vẫn buộc các hệ thống ngân hàng và TLS chuyển sang AES-128?

<details markdown="1">
<summary>Đáp án</summary>

Vì hai lý do: (1) kích thước khối 64 bit khiến 3DES gặp va chạm sinh nhật sau $2^{32}$ khối ($\approx 32\text{ GiB}$, tấn công Sweet32); (2) chạy 3 lần DES rất chậm trên phần mềm so với AES (nhất là khi có AES-NI).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu biến thể **DESX** của Ron Rivest ($E_{K, K_1, K_2}(x) = K_2 \oplus \mathrm{DES}_K(x \oplus K_1)$) và xem kỹ thuật key whitening này tăng chi phí vét cạn lên bao nhiêu mà không phải chạy DES ba lần.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tấn công meet-in-the-middle phá mã hoá hai lần trong thời gian và bộ nhớ $O(2^k)$, nên Double-DES chỉ có ~57 bit an toàn.
- 3DES-EDE đạt 112 bit an toàn khoá và tương thích ngược với DES, nhưng vẫn bị giới hạn bởi khối 64 bit (Sweet32) và tốc độ chậm.

</div>

## Tài liệu tham khảo

- W. Diffie, M. E. Hellman. "Exhaustive Cryptanalysis of the NBS Data Encryption Standard". *Computer* 10(6), 1977.
- K. W. Campbell, M. J. Wiener. "DES is Not a Group". *CRYPTO 1992*, LNCS 740, Springer, 1993.
- NIST. SP 800-131A Rev. 2, *Transitioning the Use of Cryptographic Algorithms and Key Lengths*, 2019.

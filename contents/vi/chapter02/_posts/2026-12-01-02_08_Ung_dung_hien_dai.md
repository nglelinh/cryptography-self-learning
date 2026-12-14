---
layout: post
title: "Ứng dụng hiện đại: Nguồn entropy thật và sinh khoá"
chapter: '02'
order: 8
lang: vi
categories:
- chapter02
excerpt: "Khoá chỉ an toàn bằng entropy sinh ra nó: nguồn nhiễu vật lý, bộ trích von Neumann, ước lượng min-entropy và kiểm tra sức khoẻ theo NIST SP 800-90B, và các sự cố Debian OpenSSL 2008, khoá RSA chung thừa số 2012."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả đường đi từ nguồn nhiễu vật lý tới khoá: nguồn thô, xử lý, bộ sinh bit ngẫu nhiên tất định;
- chứng minh bộ trích von Neumann cho bit đều và tính hiệu suất của nó;
- ước lượng min-entropy bằng giá trị phổ biến nhất và tính ngưỡng của hai kiểm tra sức khoẻ trong NIST SP 800-90B;
- giải thích các sự cố thực tế do thiếu entropy.

</div>

## Từ nhiễu vật lý đến khoá

Bài 02.01 cho thấy khoá 128 bit chỉ có 128 bit an toàn nếu được chọn đều. Máy tính là thiết bị tất định, nên phải lấy độ ngẫu nhiên từ thế giới vật lý:

- **nhiễu nhiệt** trên điện trở, **nhiễu lượng tử** trên diode;
- **jitter** của bộ dao động vòng (ring oscillator): hai bộ dao động chạy tự do lệch pha ngẫu nhiên theo thời gian;
- **thời điểm sự kiện**: ngắt phần cứng, chuyển động chuột, độ trễ ổ đĩa;
- lệnh phần cứng như RDSEED, RDRAND trên CPU Intel và AMD.

Nguồn thô thường **lệch** và **tương quan**. Kiến trúc chuẩn (NIST SP 800-90A/B/C) gồm ba tầng: nguồn entropy (có kiểm tra sức khoẻ) cho ra vài trăm bit có min-entropy đã ước lượng; hàm điều hoà (conditioning) nén chúng; rồi bộ sinh bit ngẫu nhiên tất định (DRBG, Chương 03) giãn hạt giống thành dòng bit dài.

## Bộ trích von Neumann

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (von Neumann 1951).** Cho dãy bit độc lập, mỗi bit bằng 1 với xác suất $p \in (0, 1)$ chưa biết. Chia thành từng cặp; cặp 01 cho ra 0, cặp 10 cho ra 1, bỏ cặp 00 và 11. Khi đó các bit ra độc lập và đều, và trung bình mỗi cặp cho ra $2p(1-p)$ bit.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\Pr[01] = (1-p)p = p(1-p) = \Pr[10]$, nên với điều kiện cặp được giữ lại, bit ra bằng 0 hay 1 với xác suất $1/2$. Các cặp khác nhau dùng các bit vào khác nhau nên độc lập. Một cặp được giữ với xác suất $2p(1-p)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lab).** $100\,000$ bit vào với $p = 0{,}7$. Ước lượng min-entropy mỗi bit vào là $0{,}507$ (giá trị thật $-\log_2 0{,}7 \approx 0{,}515$). Bộ trích cho ra $21\,058$ bit (lý thuyết $50\,000 \cdot 0{,}42 = 21\,000$), tỷ lệ bit 1 là $0{,}498$, ước lượng min-entropy $0{,}969$ mỗi bit.
</div>

Bộ trích von Neumann cần giả thiết độc lập, điều mà nguồn thực tế ít khi thoả. Thực tế dùng hàm điều hoà mật mã (hàm băm, CBC-MAC theo SP 800-90B) với lượng entropy vào lớn hơn lượng bit ra.

## Ước lượng min-entropy

Kẻ tấn công đoán kết quả của nguồn, nên đại lượng cần ước lượng là min-entropy (Bài 02.01). Ước lượng đơn giản nhất trong SP 800-90B dùng giá trị phổ biến nhất: với $L$ mẫu và tỷ lệ $\hat p$ của giá trị phổ biến nhất,

$$
p_u = \min\Big(1,\ \hat p + 2{,}576\sqrt{\frac{\hat p(1-\hat p)}{L - 1}}\Big), \qquad \hat H_\infty = -\log_2 p_u .
$$

Hệ số $2{,}576$ là cận trên tin cậy 99%: thà đánh giá thấp entropy còn hơn đánh giá cao. Tiêu chuẩn còn có nhiều ước lượng khác (dựa trên va chạm, Markov, nén, dự đoán) và lấy giá trị nhỏ nhất.

## Kiểm tra sức khoẻ

Nguồn đã được đánh giá tốt vẫn có thể hỏng khi chạy: linh kiện chết, nhiệt độ thay đổi, bị tác động từ bên ngoài. SP 800-90B yêu cầu hai kiểm tra liên tục, với xác suất báo nhầm $\alpha = 2^{-20}$ và $H$ là min-entropy mỗi mẫu đã khai báo:

<div class="textbook-definition" markdown="1">
**Định nghĩa 1.**

- **Repetition Count Test (RCT):** báo lỗi nếu một giá trị lặp liên tiếp $C$ lần, với $C = 1 + \lceil 20 / H \rceil$. Lý do: một giá trị lặp $C - 1$ lần sau đó có xác suất không quá $2^{-H(C-1)} \le 2^{-20}$.
- **Adaptive Proportion Test (APT):** trong mỗi cửa sổ $W$ mẫu (1024 với nguồn nhị phân), đếm số lần mẫu đầu tiên xuất hiện; báo lỗi nếu số đó đạt $C = 1 + \mathrm{CRITBINOM}(W - 1, 2^{-H}, 1 - \alpha)$, tức điểm mà phân phối nhị thức chỉ vượt với xác suất không quá $\alpha$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab).**

| Min-entropy khai báo $$H$$ | Ngưỡng RCT | Ngưỡng APT ($$W = 1024$$) |
|---|---|---|
| 1 | 21 | 589 |
| 0,5 | 41 | 792 |

Với $H = 0{,}5$: nguồn $p = 0{,}7$ đạt cả hai kiểm tra (chuỗi bit 1 dài nhất trong $100\,000$ bit là 27). Chèn 60 bit 1 liên tiếp (nguồn bị kẹt) thì RCT báo lỗi. Nguồn trôi về $p = 0{,}95$ thì APT báo lỗi.
</div>

~~~python
from lab02_entropy_source import (biased_bits, von_neumann, mcv_min_entropy,
                                  rct_cutoff, apt_cutoff, repetition_count_test)

raw = biased_bits(100_000, 0.7, seed=1)
out = von_neumann(raw)
print(len(out), round(mcv_min_entropy(raw), 3), round(mcv_min_entropy(out), 3))  # 21058 0.507 0.969
print(rct_cutoff(0.5), apt_cutoff(0.5))                                         # 41 792
~~~

## Khi entropy thiếu: các sự cố thực tế

- **Debian OpenSSL (2006–2008).** Một bản vá để làm im cảnh báo của công cụ kiểm tra bộ nhớ đã xoá dòng lệnh đưa entropy vào bộ sinh số ngẫu nhiên của OpenSSL trên Debian và Ubuntu. Hạt giống chỉ còn mã tiến trình (PID), nhiều nhất 32 768 giá trị, nên mỗi loại và kích thước khoá chỉ có khoảng 32 768 khoá SSH và SSL có thể sinh ra. Lỗi tồn tại gần hai năm trước khi được công bố tháng 5 năm 2008 (DSA-1571).
- **Khoá RSA chung thừa số (2012).** Heninger, Durumeric, Wustrow và Halderman quét Internet và thấy khoảng 0,5% khoá RSA của máy chủ TLS có thể phân tích được, vì hai khoá khác nhau có chung một số nguyên tố. Phần lớn đến từ thiết bị nhúng sinh khoá ngay khi khởi động lần đầu, lúc bộ sinh số ngẫu nhiên chưa có đủ entropy. Chỉ cần tính ước chung lớn nhất (Chương 08) giữa các khoá là tìm ra thừa số.
- **Bitcoin trên Android (2013).** Một lỗi trong bộ sinh số ngẫu nhiên của Java trên Android làm một số ví ký giao dịch ECDSA với nonce lặp lại, để lộ khoá bí mật (cơ chế sẽ học ở Chương 11).

<div class="textbook-statement" markdown="1">
**Bài học.** Thuật toán mã hoá tốt đến đâu cũng không cứu được khoá có ít entropy. Trong mã nguồn, luôn lấy khoá từ bộ sinh số ngẫu nhiên an toàn của hệ điều hành (getrandom trên Linux, module secrets trong Python), không dùng random, thời gian hay PID làm hạt giống. Bài 03.08 trình bày cách nhân Linux quản lý entropy.
</div>

## Bài tập

**Bài tập 1.** Với $p = 0{,}9$, bộ trích von Neumann giữ lại bao nhiêu bit ra trên 1000 bit vào? So với min-entropy của 1000 bit vào.

<details>
<summary>Đáp án</summary>

500 cặp, mỗi cặp giữ với xác suất $2 \cdot 0{,}9 \cdot 0{,}1 = 0{,}18$: khoảng 90 bit ra. Min-entropy của 1000 bit vào là $1000 \cdot (-\log_2 0{,}9) \approx 152$ bit, nên bộ trích dùng lãng phí khoảng 40% entropy.

</details>

**Bài tập 2.** Tính ngưỡng RCT cho nguồn 8 bit mỗi mẫu với min-entropy khai báo $H = 4$ bit mỗi mẫu.

<details>
<summary>Đáp án</summary>

$C = 1 + \lceil 20/4 \rceil = 6$: báo lỗi khi một byte lặp 6 lần liên tiếp.

</details>

**Bài tập 3.** Với lỗi Debian, kẻ tấn công cần bao nhiêu phép thử để tìm khoá SSH 2048 bit của một máy bị ảnh hưởng, biết kiến trúc máy? So với vét cạn khoá AES-128.

<details>
<summary>Đáp án</summary>

Nhiều nhất khoảng 32 768 khoá (có thể sinh sẵn danh sách và tra cứu), tức khoảng $2^{15}$, so với $2^{128}$ của AES-128. Độ an toàn thực tế bằng entropy của hạt giống, không bằng độ dài khoá.

</details>

**Bài tập 4.** Hai khoá RSA $n_1 = p q_1$ và $n_2 = p q_2$ có chung $p$. Vì sao tính $\gcd(n_1, n_2)$ đủ để phá cả hai? Thuật toán Euclid tốn bao nhiêu bước cỡ nào với số 2048 bit?

<details>
<summary>Đáp án</summary>

$\gcd(n_1, n_2) = p$ (khi $q_1 \ne q_2$), rồi $q_i = n_i / p$. Số bước của Euclid tỷ lệ với số chữ số, cỡ vài nghìn phép chia với số 2048 bit, chạy trong mili giây. Heninger và cộng sự dùng thuật toán cây tích để tính GCD cho hàng triệu khoá cùng lúc.

</details>

## Tài liệu tham khảo

- NIST SP 800-90B. *Recommendation for the Entropy Sources Used for Random Bit Generation*, 2018.
- NIST SP 800-90A Rev. 1. *Recommendation for Random Number Generation Using Deterministic Random Bit Generators*, 2015.
- J. von Neumann. "Various Techniques Used in Connection with Random Digits". *National Bureau of Standards Applied Mathematics Series* 12, 1951.
- N. Heninger, Z. Durumeric, E. Wustrow, J. A. Halderman. "Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices". USENIX Security 2012.
- Debian Security Advisory DSA-1571-1, "openssl: predictable random number generator", 2008.

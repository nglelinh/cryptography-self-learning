---
layout: post
title: "Tấn công kênh kề: thời gian và bộ nhớ đệm"
chapter: '05'
order: 7
lang: vi
categories:
- chapter05
excerpt: "Ngay cả một mã khối bất khả xâm phạm về mặt toán học như AES vẫn có thể bị đánh cắp khoá qua độ trễ thời gian và bộ nhớ đệm CPU (T-table cache timing); nguyên lý lập trình thời gian hằng và bit-slicing."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân biệt thám mã toán học (hộp đen) với **tấn công kênh kề** (side-channel attack) đo thời gian, bộ nhớ đệm, điện năng và bức xạ;
- giải thích cơ chế tấn công **kênh kề bộ nhớ đệm** (Bernstein 2005, Osvik–Shamir–Tromer 2006) lên cài đặt AES dùng bảng tra cứu T-table;
- liệt kê ba quy tắc lập trình **thời gian hằng** (constant-time): không rẽ nhánh theo bí mật, không đánh chỉ số mảng theo bí mật, không dùng lệnh có độ trễ biến thiên theo dữ liệu;
- giải thích hai giải pháp phòng thủ thực tế cho AES: kỹ thuật **bit-slicing** và tập lệnh phần cứng **AES-NI**.

</div>

## Bài toán mở đầu

Giả sử AES-128 an toàn tuyệt đối về mặt toán học: không có vết vi sai hay tuyến tính nào phá được 10 vòng. Thế nhưng năm 2005, Daniel J. Bernstein khôi phục hoàn toàn khoá AES-128 của một máy chủ mạng OpenSSL chỉ bằng cách đo **thời gian phản hồi** của máy chủ mà không cần chạm vào bộ nhớ của nó!

**Câu hỏi:** Tại sao một phép tra bảng mảng tưởng như vô hại `T0[p_0 ^ k_0]` lại có thể làm lộ từng byte của khoá bí mật AES qua bộ nhớ đệm CPU?

## Trực giác và Khám phá

Để tăng tốc AES trên phần mềm thuần, các cài đặt cổ điển gộp `SubBytes`, `ShiftRows` và `MixColumns` thành 4 bảng tra cứu lớn **T-table** (mỗi bảng 256 phần tử $\times$ 4 byte = 1 KiB). Ở vòng đầu tiên, máy tính thực hiện lệnh truy cập mảng:

$$T_0\big[p_0 \oplus k_0\big], \quad T_1\big[p_1 \oplus k_1\big], \dots$$

Bộ nhớ đệm L1 của CPU chia thành các **dòng cache** (cache line, thường 64 byte = 16 phần tử của bảng $T_0$). Khi truy cập `T0[idx]`, dòng cache chứa `idx >> 4` (4 bit cao của $p_0 \oplus k_0$) được nạp vào L1 (mất ~4 chu kỳ cho lần trúng cache, nhưng mất ~40–200 chu kỳ nếu hụt cache). Kẻ tấn công chạy trên cùng CPU (Prime+Probe, Flush+Reload) hoặc đo thống kê độ trễ trung bình theo giá trị $p_0$ sẽ thấy ngay những giá trị $p_0$ nào làm $p_0 \oplus k_0$ rơi vào cùng một dòng cache — để lộ dần các bit cao của $k_0$, rồi qua vòng 2 lộ nốt toàn bộ khoá!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tấn công kênh kề — Side-Channel Attack).** Tấn công kênh kề khai thác các tín hiệu vật lý hoặc vi kiến trúc phát sinh trong quá trình thực thi thuật toán mật mã (thời gian chạy, trạng thái bộ nhớ đệm CPU, công suất tiêu thụ DPA, âm thanh, bức xạ điện từ) thay vì phá vỡ cấu trúc toán học của thuật toán.
</div>

<div class="textbook-statement" markdown="1">
**Ba quy tắc vàng của lập trình thời gian hằng (Constant-Time Cryptography):**

1. **Không rẽ nhánh điều kiện (`if`, `while`) theo dữ liệu bí mật.**
2. **Không truy cập mảng/bảng tra (`T[secret]`) theo chỉ số phụ thuộc dữ liệu bí mật.**
3. **Không dùng lệnh CPU có thời gian thực thi phụ thuộc toán hạng** (như phép chia số nguyên trên một số kiến trúc) và luôn so sánh thẻ MAC bằng hàm so sánh thời gian hằng (tính OR của các hiệu XOR thay vì `return false` sớm).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (So sánh chuỗi thời gian hằng so với so sánh dừng sớm).** Nếu máy chủ kiểm tra thẻ xác thực 16 byte bằng vòng lặp dừng ngay ở byte sai đầu tiên (`a[i] != b[i]`), thời gian phản hồi tỷ lệ thuận với số byte đầu khớp đúng. Thay vì thử $256^{16} = 2^{128}$ thẻ, kẻ tấn công chỉ cần thử lần lượt từng byte ($256$ giá trị $\times 16$ vị trí $= 4096$ phép thử)!

Cách viết thời gian hằng đúng chuẩn (như `hmac.compare_digest` trong Python):

```python
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if len(a) != len(b):
        return False
    diff = 0
    for x, y in zip(a, b):
        diff |= (x ^ y)
    return diff == 0
```

Mọi cặp chuỗi cùng độ dài luôn đi qua đủ cả 16 phép XOR và OR với cùng một luồng lệnh.
</div>

## Ứng dụng

- **Bit-slicing (Käsper–Schwabe 2009):** biểu diễn S-box AES bằng một mạch thuần cổng logic AND/XOR/NOT chạy song song trên thanh ghi vector 128/256 bit — **không hề tra bảng bộ nhớ**, miễn nhiễm hoàn toàn với tấn công cache-timing.
- **Tập lệnh phần cứng AES-NI (Intel/AMD) và ARMv8 Crypto:** thực thi mỗi vòng AES trong một lệnh silicon thời gian hằng duy nhất (`AESENC`), loại bỏ hoàn toàn bảng T-table trong RAM/cache.
- **Môi trường đa thuê bao đám mây (Cloud VM / Container):** tấn công Prime+Probe và Flush+Reload giữa các máy ảo cùng chia sẻ bộ nhớ đệm L3 là lý do các thư viện hiện đại (OpenSSL, BoringSSL, libsodium) cấm cài đặt AES dùng T-table làm mặc định.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một bảng S-box 256 byte nằm trên các dòng cache 64 byte, bảng này chiếm bao nhiêu dòng cache, và mỗi lần biết dòng cache nào được truy cập ở `SBOX[p ^ k]` thì kẻ tấn công thu được bao nhiêu bit thông tin về byte khoá $k$?

<details markdown="1">
<summary>Đáp án</summary>

$256 / 64 = 4$ dòng cache. Biết 1 trong 4 dòng cache tương ứng lộ chính xác $\log_2 4 = 2$ bit cao nhất của $p \oplus k$ (và do đó lộ 2 bit cao nhất của $k$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao **ChaCha20** (Chương 04) miễn nhiễm tự nhiên với tấn công cache-timing mà không cần tập lệnh phần cứng chuyên dụng như AES-NI?

<details markdown="1">
<summary>Đáp án</summary>

ChaCha20 chỉ dùng các phép toán ARX (cộng 32 bit, XOR, xoay bit theo hằng số) trên thanh ghi CPU; hoàn toàn không có bảng tra cứu bộ nhớ phụ thuộc dữ liệu bí mật.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong Ví dụ 1, giải thích vì sao ngay cả khi độ chênh lệch thời gian mỗi byte khớp chỉ là $5$ nano-giây và nhiễu mạng lên tới $500$ nano-giây, kẻ tấn công vẫn khôi phục được thẻ MAC nếu được gửi nhiều yêu cầu lặp lại.

<details markdown="1">
<summary>Đáp án</summary>

Nhiễu mạng có trung bình bằng 0 (hoặc ổn định) và độc lập giữa các lần thử; lấy trung bình trên $N$ mẫu giảm độ lệch chuẩn nhiễu theo hệ số $1/\sqrt{N}$. Với $N \approx 10^5$ mẫu, độ lệch chuẩn nhiễu giảm xuống $\approx 1{,}6$ ns $< 5$ ns, làm lộ rõ byte đúng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Trình biên dịch C/C++ hiện đại (như GCC/Clang ở mức `-O2`) đôi khi tự động biến phép toán bit thành nhánh `if` để tối ưu tốc độ, vô tình phá vỡ mã thời gian hằng. Hãy nêu một biện pháp kiểm chứng mã biên dịch (assembly) hoặc dùng công cụ chuyên dụng để phòng ngừa lỗi này.

<details markdown="1">
<summary>Đáp án</summary>

Kiểm tra trực tiếp mã hợp ngữ đầu ra (xem có lệnh nhảy có điều kiện `jz/jnz` theo bí mật không), dùng `volatile` barrier hoặc các hàm nội tại chuẩn của thư viện đã kiểm định (như `CRYPTO_memcmp`, `sodium_memcmp`), và kiểm thử thống kê tự động bằng công cụ kiểu `dudect` (Welch's $t$-test trên thời gian chạy).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu tấn công **phân tích công suất vi sai (DPA — Kocher, Jaffe, Jun 1999)** trên thẻ thông minh và cách kỹ thuật **che mặt nạ (masking)** chia mỗi byte trạng thái $x$ thành $x = x_1 \oplus x_2$ bảo vệ mạch phần cứng khỏi DPA.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- An toàn toán học chưa đủ: cài đặt AES dùng bảng tra T-table lộ khoá qua bộ nhớ đệm CPU (cache-timing).
- Mã mật mã phải chạy **thời gian hằng**: không rẽ nhánh và không đánh chỉ số bộ nhớ theo dữ liệu bí mật.
- Phòng thủ thực tế cho AES là tập lệnh phần cứng **AES-NI** hoặc cài đặt **bit-sliced**.

</div>

## Tài liệu tham khảo

- D. J. Bernstein. "Cache-timing attacks on AES", 2005.
- D. A. Osvik, A. Shamir, E. Tromer. "Cache Attacks and Countermeasures: The Case of AES". *CT-RSA 2006*, LNCS 3860, Springer, 2006.
- P. Kocher, J. Jaffe, B. Jun. "Differential Power Analysis". *CRYPTO 1999*, LNCS 1666, Springer, 1999.

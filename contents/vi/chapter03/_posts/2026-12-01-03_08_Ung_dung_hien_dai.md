---
layout: post
title: "Ứng dụng hiện đại: getrandom, /dev/urandom và hạt giống an toàn"
chapter: '03'
order: 8
lang: vi
categories:
- chapter03
excerpt: "Bộ sinh số ngẫu nhiên của nhân Linux từ nguồn entropy đến ChaCha20, khác biệt giữa /dev/random, /dev/urandom và getrandom, các thay đổi năm 2020 và 2022, cách lấy số ngẫu nhiên đúng trong Python và các ngôn ngữ khác, và các tình huống nguy hiểm: khởi động sớm, fork, máy ảo."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả kiến trúc bộ sinh số ngẫu nhiên của nhân Linux;
- giải thích khác biệt giữa /dev/random, /dev/urandom và lời gọi hệ thống getrandom, và vì sao lời khuyên cũ "dùng /dev/random cho khoá" không còn đúng;
- lấy số ngẫu nhiên an toàn trong Python, Java, JavaScript, Go;
- nhận ra các tình huống làm hỏng tính ngẫu nhiên: khởi động sớm, fork, khôi phục ảnh chụp máy ảo.

</div>

## Kiến trúc trong nhân Linux

Bộ sinh của nhân Linux là một ví dụ cụ thể của mô hình ở Bài 02.08 và 03.05:

1. **Thu entropy** từ thời điểm ngắt phần cứng, thiết bị đầu vào, ổ đĩa, lệnh RDSEED/RDRAND nếu có, và hạt giống lưu từ lần khởi động trước.
2. **Trộn** vào một bể entropy bằng hàm băm. Từ Linux 5.17 (2022), hàm băm này là BLAKE2s thay cho SHA-1.
3. **Sinh đầu ra** bằng một CRNG dựa trên ChaCha20 (từ Linux 4.8, năm 2016): khoá ChaCha20 được lấy từ bể entropy, nạp lại định kỳ, và mỗi lần sinh xong thì khoá được thay để chống truy ngược (Định nghĩa 2 của Bài 03.05).

## /dev/random, /dev/urandom và getrandom

Lời khuyên cũ phân biệt hai thiết bị: /dev/random "chặn khi hết entropy" và được coi là an toàn hơn, /dev/urandom "không bao giờ chặn". Lý thuyết của Chương 03 cho thấy lời khuyên này dựa trên một hiểu nhầm: một CRNG đã được nạp đủ entropy một lần (chẳng hạn 256 bit) có thể sinh lượng đầu ra lớn mà vẫn không phân biệt được với ngẫu nhiên (Bài 03.02, 03.04). Entropy không "cạn" theo nghĩa đó.

Vấn đề thật chỉ xảy ra **trước** khi CRNG được nạp đủ lần đầu, ví dụ ngay sau khi khởi động thiết bị nhúng (Bài 02.08, sự cố khoá RSA chung thừa số).

| Giao diện | Trước khi CRNG khởi tạo | Sau khi khởi tạo |
|---|---|---|
| /dev/urandom | trả dữ liệu ngay (có thể yếu) | an toàn |
| /dev/random (từ Linux 5.6) | chặn | an toàn, không chặn nữa |
| getrandom(buf, len, 0) | chặn | an toàn |

- **getrandom** được thêm vào Linux 3.17 (2014): không cần mở tệp (nên vẫn chạy khi hết bộ mô tả tệp hay trong chroot), và chặn đúng khi cần, tức là cho tới khi CRNG được khởi tạo.
- **Linux 5.6 (2020)**: /dev/random không chặn nữa sau khi CRNG đã khởi tạo.
- **Linux 5.17–5.18 (2022)**: bể entropy viết lại với BLAKE2s, /dev/random và /dev/urandom hoạt động như nhau sau khởi tạo. Trên máy sg1 dùng cho khoá học (nhân 7.0), tệp /proc/sys/kernel/random/entropy_avail luôn báo 256: con số này không còn là "lượng entropy còn lại" như ở các nhân cũ.

## Lấy số ngẫu nhiên đúng cách

~~~python
import os, secrets

key = secrets.token_bytes(32)          # khoá 256 bit
token = secrets.token_urlsafe(32)      # mã thông báo cho URL đặt lại mật khẩu
otp = secrets.randbelow(10**6)         # mã 6 chữ số, phân phối đều
raw = os.getrandom(16)                 # gọi thẳng getrandom trên Linux
~~~

- **Python**: module secrets (từ 3.6) và os.urandom, os.getrandom. Không dùng random.
- **Java**: java.security.SecureRandom. Không dùng java.util.Random hay Math.random.
- **JavaScript**: crypto.getRandomValues trong trình duyệt; crypto.randomBytes trong Node.js. Không dùng Math.random.
- **Go**: gói crypto/rand. Không dùng math/rand.
- **C trên Linux**: getrandom; trên OpenBSD và macOS: arc4random (OpenBSD dùng ChaCha20 cho arc4random từ năm 2014).

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lấy số đều trong một khoảng).** Muốn mã 6 chữ số đều trên $\{0, \dots, 999\,999\}$, cách "lấy 4 byte rồi chia lấy dư cho $10^6$" bị lệch: $2^{32} = 4\,294\,967\,296$ không chia hết cho $10^6$, nên các số dư từ 0 đến $967\,295$ xuất hiện $4295$ lần, các số còn lại $4294$ lần. Độ lệch nhỏ (khoảng $2{,}3 \cdot 10^{-4}$ tương đối) nhưng không cần thiết: secrets.randbelow dùng phương pháp loại bỏ (lấy lại khi rơi vào phần dư thừa) nên cho phân phối đều chính xác.
</div>

## Tình huống nguy hiểm

- **Khởi động sớm.** Dịch vụ sinh khoá SSH của máy chủ ngay lần khởi động đầu tiên, trước khi CRNG được khởi tạo, nếu đọc /dev/urandom thì có thể nhận dữ liệu yếu. getrandom chặn trong trường hợp này. Các bản phân phối hiện nay lưu hạt giống giữa các lần khởi động và dùng RDRAND hoặc thiết bị virtio-rng để khởi tạo sớm.
- **Fork.** Một CSPRNG ở tầng người dùng (không phải của nhân) được sao chép nguyên trạng thái khi tiến trình fork; tiến trình cha và con sinh ra cùng một dãy. Thư viện phải phát hiện fork và nạp lại; gọi thẳng getrandom thì tránh được vấn đề.
- **Khôi phục ảnh chụp máy ảo.** Khôi phục cùng một ảnh chụp nhiều lần cho nhiều máy có cùng trạng thái CRNG. Trình ảo hoá báo hiệu bằng VM Generation ID để nhân nạp lại ngay.
- **Container và thiết bị nhúng.** Thiết bị không có bàn phím, ổ đĩa quay hay mạng hoạt động thu entropy rất chậm; cần nguồn phần cứng hoặc hạt giống được cấp lúc sản xuất.

<div class="textbook-statement" markdown="1">
**Tóm lại cho lập trình viên.** Dùng getrandom (hoặc API an toàn của ngôn ngữ, vốn gọi tới nó). Không tự viết CSPRNG, không tự trộn thời gian hay PID làm hạt giống, không dùng bộ sinh của thư viện thống kê. Khi chạy trong máy ảo, container hay thiết bị nhúng, kiểm tra cách hệ thống được nạp hạt giống lúc khởi động.
</div>

## Bài tập

**Bài tập 1.** Một chương trình đọc 32 byte từ /dev/random trên nhân 4.x để sinh khoá và thỉnh thoảng bị treo vài phút. Giải thích và đề xuất sửa.

<details>
<summary>Đáp án</summary>

Trên nhân trước 5.6, /dev/random chặn khi bộ đếm entropy ước lượng xuống thấp, kể cả khi CRNG đã khởi tạo từ lâu. Dùng getrandom (cờ 0): chỉ chặn trước khi CRNG khởi tạo, sau đó không bao giờ chặn, và an toàn như nhau.

</details>

**Bài tập 2.** Tính độ lệch khi sinh số trong $\{0, \dots, 5\}$ (xúc xắc) bằng một byte ngẫu nhiên chia lấy dư cho 6.

<details>
<summary>Đáp án</summary>

$256 = 6 \cdot 42 + 4$: các mặt 0 đến 3 xuất hiện với xác suất $43/256 \approx 0{,}168$, các mặt 4 và 5 với $42/256 \approx 0{,}164$. Sửa: bỏ byte $\ge 252$ và lấy lại.

</details>

**Bài tập 3.** Hai máy ảo được khôi phục từ cùng một ảnh chụp, mỗi máy ngay lập tức sinh một nonce 96 bit cho AES-GCM bằng CSPRNG ở tầng người dùng chưa nạp lại. Hậu quả là gì?

<details>
<summary>Đáp án</summary>

Hai máy sinh cùng nonce. Nếu dùng chung khoá, đó là lặp nonce trong GCM: lộ XOR của hai bản rõ (như two-time pad, Bài 02.03) và cho phép giả mạo thẻ xác thực (Chương 06).

</details>

## Tài liệu tham khảo

- Linux man-pages: getrandom(2), random(4), random(7).
- J. A. Donenfeld. "Random number generator enhancements for Linux 5.17 and 5.18", 2022.
- NIST SP 800-90A Rev. 1, SP 800-90B, SP 800-90C (bộ khuyến nghị về sinh bit ngẫu nhiên).
- Python documentation: module secrets.
- N. Heninger et al. "Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices". USENIX Security 2012.

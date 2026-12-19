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

## Bài toán mở đầu

Mọi ứng dụng bảo mật trên máy chủ Linux — từ OpenSSL, WireGuard đến `secrets` của Python — đều dựa vào một bộ sinh số ngẫu nhiên duy nhất nằm trong nhân hệ điều hành. Hiểu sai sự khác nhau giữa `/dev/random`, `/dev/urandom` và lời gọi hệ thống `getrandom()`, hoặc quên xử lý trạng thái sau khi nhân bản máy ảo (VM snapshot/clone), có thể làm hai máy chủ độc lập sinh ra *cùng một khoá phiên*.

**Câu hỏi:** Kiến trúc CSPRNG trong nhân Linux hiện đại (dùng ChaCha20 và BLAKE2s) thu thập entropy và phục vụ lời gọi `getrandom()` như thế nào, và những tình huống nguy hiểm nào (lúc khởi động, fork tiến trình, VM snapshot) vẫn có thể làm rò rỉ hoặc trùng lặp số ngẫu nhiên?

## Trực giác và Khám phá

Nhân Linux hiện đại đã thống nhất `/dev/random` và `/dev/urandom` chung một lõi CSPRNG dựa trên **ChaCha20** (cùng bộ trộn entropy BLAKE2s và tự động chống truy ngược). Điểm khác biệt cốt lõi không còn là \"cạn bể entropy\" như quan niệm cũ, mà là liệu CSPRNG đã được **khởi tạo đủ entropy lúc boot** hay chưa — và `getrandom()` giải quyết triệt để điều đó bằng cách chỉ chặn đúng một lần duy nhất cho đến khi hạt giống ban đầu sẵn sàng.

### Kiến trúc trong nhân Linux

Bộ sinh của nhân Linux là một ví dụ cụ thể của mô hình ở Bài 02.08 và 03.05:

1. **Thu entropy** từ thời điểm ngắt phần cứng, thiết bị đầu vào, ổ đĩa, lệnh RDSEED/RDRAND nếu có, và hạt giống lưu từ lần khởi động trước.
2. **Trộn** vào một bể entropy bằng hàm băm. Từ Linux 5.17 (2022), hàm băm này là BLAKE2s thay cho SHA-1.
3. **Sinh đầu ra** bằng một CRNG dựa trên ChaCha20 (từ Linux 4.8, năm 2016): khoá ChaCha20 được lấy từ bể entropy, nạp lại định kỳ, và mỗi lần sinh xong thì khoá được thay để chống truy ngược (Định nghĩa 2 của Bài 03.05).

## Định nghĩa và Kết quả chính

### /dev/random, /dev/urandom và getrandom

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

## Ví dụ minh hoạ và Tính toán

### Lấy số ngẫu nhiên đúng cách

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

## Ứng dụng

### Tình huống nguy hiểm

- **Khởi động sớm.** Dịch vụ sinh khoá SSH của máy chủ ngay lần khởi động đầu tiên, trước khi CRNG được khởi tạo, nếu đọc /dev/urandom thì có thể nhận dữ liệu yếu. getrandom chặn trong trường hợp này. Các bản phân phối hiện nay lưu hạt giống giữa các lần khởi động và dùng RDRAND hoặc thiết bị virtio-rng để khởi tạo sớm.
- **Fork.** Một CSPRNG ở tầng người dùng (không phải của nhân) được sao chép nguyên trạng thái khi tiến trình fork; tiến trình cha và con sinh ra cùng một dãy. Thư viện phải phát hiện fork và nạp lại; gọi thẳng getrandom thì tránh được vấn đề.
- **Khôi phục ảnh chụp máy ảo.** Khôi phục cùng một ảnh chụp nhiều lần cho nhiều máy có cùng trạng thái CRNG. Trình ảo hoá báo hiệu bằng VM Generation ID để nhân nạp lại ngay.
- **Container và thiết bị nhúng.** Thiết bị không có bàn phím, ổ đĩa quay hay mạng hoạt động thu entropy rất chậm; cần nguồn phần cứng hoặc hạt giống được cấp lúc sản xuất.

<div class="textbook-statement" markdown="1">
**Tóm lại cho lập trình viên.** Dùng getrandom (hoặc API an toàn của ngôn ngữ, vốn gọi tới nó). Không tự viết CSPRNG, không tự trộn thời gian hay PID làm hạt giống, không dùng bộ sinh của thư viện thống kê. Khi chạy trong máy ảo, container hay thiết bị nhúng, kiểm tra cách hệ thống được nạp hạt giống lúc khởi động.
</div>

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Nếu một chương trình Python chạy trên Linux cần sinh khoá AES-256 (32 byte), hãy viết đúng một dòng mã chuẩn sử dụng thư viện chuẩn của Python và cho biết nó gọi giao diện hệ điều hành nào bên dưới.

<details markdown="1">
<summary>Đáp án</summary>

`import secrets; key = secrets.token_bytes(32)` (hoặc `os.urandom(32)`). Trên Linux hiện đại, Python gọi trực tiếp lời gọi hệ thống `getrandom(2)` (chỉ chờ lúc khởi động nếu CSPRNG chưa khởi tạo xong, sau đó không bao giờ bị chặn).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao quan niệm cũ \"`/dev/urandom` không an toàn cho khoá dài hạn vì nó không chặn khi bể entropy cạn\" là **sai** đối với nhân Linux hiện đại?

<details markdown="1">
<summary>Đáp án</summary>

Một CSPRNG an toàn mật mã (ChaCha20) sau khi đã được gieo hạt giống 256 bit thực sự có thể sinh ra hàng tỷ gigabyte đầu ra mà không hề \"cạn\" độ an toàn trước kẻ tấn công tính toán bị chặn. Rủi ro thật duy nhất của `/dev/urandom` là bị đọc **trước khi** nhân thu thập đủ entropy lúc mới khởi động — lỗi đã được khắc phục triệt để bằng `getrandom()`.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Phân tích trường hợp nguy hiểm khi khôi phục một ảnh chụp máy ảo (VM snapshot) hoặc nhân bản (clone) một máy ảo đang chạy sang hai máy chủ A và B: điều gì xảy ra với trạng thái CSPRNG trong RAM của hai máy nếu không có cơ chế `VMGENID`?

<details markdown="1">
<summary>Đáp án</summary>

Vì toàn bộ RAM (bao gồm cả trạng thái nội bộ của CSPRNG trong nhân và mọi bộ sinh ở user-space) bị sao chép y hệt nhau tại thời điểm snapshot, hai máy A và B sẽ sinh ra **chuỗi số ngẫu nhiên giống hệt nhau** cho đến khi có sự kiện nhiễu vật lý/ngắt khác nhau nạp vào và kích hoạt reseed — dẫn đến trùng nonce AES-GCM hoặc trùng khoá TLS. Cơ chế `VMGENID` thông báo sự kiện clone để nhân lập tức trộn thêm entropy mới.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Khi một tiến trình ứng dụng tự duy trì một CSPRNG ở không gian người dùng (user-space, ví dụ trong thư viện OpenSSL cũ) rồi gọi `fork()` tạo tiến trình con, lỗ hổng nào có thể xảy ra nếu không xử lý sự kiện `fork`?

<details markdown="1">
<summary>Đáp án</summary>

Tiến trình cha và tiến trình con kế thừa đúng cùng một trạng thái CSPRNG trong bộ nhớ user-space, nên cả hai sẽ sinh ra **cùng một dãy số ngẫu nhiên** (trùng khoá phiên hoặc trùng nonce). Giải pháp là dùng trực tiếp `getrandom()` của nhân hoặc đăng ký cơ chế phát hiện `fork` / cờ `MADV_WIPEONFORK` để buộc reseed ngay trong tiến trình con.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cải tiến của nhân Linux 5.17+ (do Jason A. Donenfeld chủ trì) thay thế hàm băm SHA-1 cũ bằng **BLAKE2s** trong bộ trộn entropy của `drivers/char/random.c` và bổ sung `vgetrandom` trong vDSO để tăng tốc sinh số ngẫu nhiên an toàn.

**Luyện tập thêm.**

**Bài tập 1.** Một chương trình đọc 32 byte từ /dev/random trên nhân 4.x để sinh khoá và thỉnh thoảng bị treo vài phút. Giải thích và đề xuất sửa.

<details markdown="1">
<summary>Đáp án</summary>

Trên nhân trước 5.6, /dev/random chặn khi bộ đếm entropy ước lượng xuống thấp, kể cả khi CRNG đã khởi tạo từ lâu. Dùng getrandom (cờ 0): chỉ chặn trước khi CRNG khởi tạo, sau đó không bao giờ chặn, và an toàn như nhau.

</details>

**Bài tập 2.** Tính độ lệch khi sinh số trong $\{0, \dots, 5\}$ (xúc xắc) bằng một byte ngẫu nhiên chia lấy dư cho 6.

<details markdown="1">
<summary>Đáp án</summary>

$256 = 6 \cdot 42 + 4$: các mặt 0 đến 3 xuất hiện với xác suất $43/256 \approx 0{,}168$, các mặt 4 và 5 với $42/256 \approx 0{,}164$. Sửa: bỏ byte $\ge 252$ và lấy lại.

</details>

**Bài tập 3.** Hai máy ảo được khôi phục từ cùng một ảnh chụp, mỗi máy ngay lập tức sinh một nonce 96 bit cho AES-GCM bằng CSPRNG ở tầng người dùng chưa nạp lại. Hậu quả là gì?

<details markdown="1">
<summary>Đáp án</summary>

Hai máy sinh cùng nonce. Nếu dùng chung khoá, đó là lặp nonce trong GCM: lộ XOR của hai bản rõ (như two-time pad, Bài 02.03) và cho phép giả mạo thẻ xác thực (Chương 06).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Nhân Linux hiện đại hợp nhất `/dev/random` và `/dev/urandom` trên cùng lõi CSPRNG ChaCha20 kèm bộ trộn entropy BLAKE2s và tự động chống truy ngược.
- Ứng dụng nên gọi `getrandom()` (qua `secrets` / `os.urandom` trong Python) để đảm bảo không đọc trước khi nhân hoàn tất khởi tạo entropy lúc khởi động.
- Cần đặc biệt cảnh giác với nhân bản máy ảo (VM snapshot/clone) và `fork()` tiến trình có bộ sinh user-space, tránh sinh trùng khoá phiên hay nonce.

</div>

## Tài liệu tham khảo

- Linux man-pages: getrandom(2), random(4), random(7).
- J. A. Donenfeld. "Random number generator enhancements for Linux 5.17 and 5.18", 2022.
- NIST SP 800-90A Rev. 1, SP 800-90B, SP 800-90C (bộ khuyến nghị về sinh bit ngẫu nhiên).
- Python documentation: module secrets.
- N. Heninger et al. "Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices". USENIX Security 2012.

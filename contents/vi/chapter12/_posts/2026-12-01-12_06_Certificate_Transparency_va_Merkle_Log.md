---
layout: post
title: "Certificate Transparency (CT) và Nhật ký Merkle"
chapter: '12'
order: 6
lang: vi
categories:
- chapter12
excerpt: "Cách Certificate Transparency (RFC 6962 / RFC 9162) ngăn chặn CA bị xâm nhập cấp chứng chỉ giả ngầm bằng nhật ký cây Merkle chỉ thêm (append-only) và biên lai SCT."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích lỗ hổng "niềm tin mù quáng vào hàng trăm CA" của Web PKI truyền thống (sự cố DigiNotar 2011);
- mô tả kiến trúc **Certificate Transparency (CT)**: nhật ký Merkle chỉ thêm (append-only), **STH** (Signed Tree Head), **SCT** (Signed Certificate Timestamp) và bằng chứng kiểm toán $O(\log N)$;
- hiểu cách trình duyệt cưỡng chế CT và lý do **HPKP** (ghim chứng chỉ trên HTTP) đã bị khai tử nhường chỗ cho CT.

</div>

## Bài toán mở đầu

Trong Trust Store của Windows hay Chrome có hàng trăm tổ chức CA được tin cậy ngang nhau. Điều đó có nghĩa là **bất kỳ một CA nhỏ nào bị tin tặc xâm nhập (hoặc bị ép buộc) đều có thể âm thầm ký một chứng chỉ hợp lệ cho `google.com` hoặc `vietcombank.com.vn`** mà chính chủ sở hữu tên miền không hề hay biết! Năm 2011, sự cố CA DigiNotar bị hack phát hành hơn $500$ chứng chỉ giả (bao gồm `*.google.com`) đã chứng minh mối nguy này hoàn toàn có thật.

**Câu hỏi:** Làm thế nào buộc mọi CA phải công khai minh bạch mọi chứng chỉ vừa ký — sao cho không một chứng chỉ giả nào có thể hoạt động lén lút mà không bị phát hiện?

## Trực giác và Khám phá

**Certificate Transparency (CT)** giải quyết vấn đề bằng một nguyên tắc đơn giản nhưng cực mạnh: *"Không có chứng chỉ nào được trình duyệt chấp nhận nếu nó chưa được ghi vào sổ cái công khai không thể xoá sửa!"*

1. **Nhật ký cây Merkle chỉ thêm (Append-Only Merkle Log):** Các máy chủ CT Log lưu toàn bộ chứng chỉ từng được phát hành dưới dạng các lá của một **cây Merkle** (Chương 07). Để chứng minh một chứng chỉ có mặt trong nhật ký chứa $1$ tỷ chứng chỉ, chỉ cần $30$ nút băm ($O(\log N)$); để chứng minh nhật ký không bị sửa lịch sử cũ (**Consistency Proof**), kiểm toán viên kiểm tra giữa hai đầu cây `STH_cũ` và `STH_mới` trong $O(\log N)$ bước!
2. **Biên lai SCT (Signed Certificate Timestamp):** Khi CA ký chứng chỉ mới, CA gửi nó lên ít nhất $2$–$3$ CT Log độc lập. Mỗi Log trả về một biên lai có chữ ký gọi là **SCT** (hứa hẹn đưa chứng chỉ vào cây Merkle trong vòng `MMD` — Maximum Merge Delay, thường $24$ giờ). Chứng chỉ phải nhúng kèm các SCT này (hoặc gửi qua TLS extension / OCSP) thì Chrome và Safari mới cho phép kết nối HTTPS!
3. **Giám sát (Monitors):** Chủ tên miền (như Google, ngân hàng, Cloudflare) chạy dịch vụ theo dõi các CT Log theo thời gian thực. Ngay khi có chứng chỉ lạ mang tên miền của họ xuất hiện, hệ thống báo động ngay lập tức để thu hồi và loại bỏ CA vi phạm khỏi Trust Store.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Các thành phần của Certificate Transparency — RFC 6962 / 9162).**

- **CT Log:** Nhật ký công khai lưu chứng chỉ X.509 trong cấu trúc cây băm Merkle nhị phân chỉ cho phép thêm vào cuối.
- **STH (Signed Tree Head):** Gốc cây Merkle hiện tại kèm số lượng mục $N$ và chữ ký của Log.
- **SCT (Signed Certificate Timestamp):** Lời hứa có chữ ký của Log xác nhận đã tiếp nhận chứng chỉ tại thời điểm $t$.
- **Inclusion Proof & Consistency Proof:** Hai bằng chứng $O(\log N)$ cho phép xác minh một chứng chỉ nằm trong cây và xác minh cây mới thực sự là phần mở rộng của cây cũ.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kích thước bằng chứng Inclusion Proof trong CT Log $1$ tỷ chứng chỉ).** Giả sử một CT Log lưu $N = 2^{30} \approx 1.07 \times 10^9$ chứng chỉ dùng SHA-256 ($32$ byte/hash).

- Để chứng minh chứng chỉ $C$ nằm trong gốc STH, độ dài Inclusion Proof chỉ là $\log_2(2^{30}) = 30$ giá trị băm $= 30 \times 32 = 960$ byte (chưa tới $1$ KB!).
- Người kiểm tra băm chứng chỉ $C$ với $30$ nút anh em dọc đường đi lên gốc; nếu khớp đúng với chữ ký STH công khai, chứng chỉ chắc chắn đã tồn tại công khai trên nhật ký.

</div>

## Ứng dụng

Từ năm 2018, Google Chrome và Apple Safari **bắt buộc CT** cho mọi chứng chỉ TLS công khai: nếu thiếu đủ số lượng SCT từ các Log độc lập (ví dụ tối thiểu $2$ SCT từ $2$ đơn vị vận hành Log khác nhau), trình duyệt sẽ từ chối truy cập với lỗi `ERR_CERTIFICATE_TRANSPARENCY_REQUIRED`. Trong khi đó, **HPKP** (HTTP Public Key Pinning — cố định khoá bằng header HTTP) đã bị trình duyệt loại bỏ hoàn toàn vì rủi ro "tự khoá chết" website khi cấu hình sai hoặc mất khoá dự phòng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Một CT Log đang chứa $N = 2^{32} \approx 4.29$ tỷ chứng chỉ (dùng SHA-256). Một Inclusion Proof cho lá ở đáy cây cần tối đa bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

Cây sâu $32$ tầng nên cần tối đa $32$ nút băm $\times 32$ byte $= 1024$ byte ($1$ KB).

</details>

### Bậc 2: Hiểu khái niệm

Vì sao trình duyệt yêu cầu ít nhất $2$–$3$ biên lai **SCT** đến từ **các nhà vận hành CT Log khác nhau** (ví dụ $1$ Google Log và $1$ Cloudflare/DigiCert Log) thay vì chỉ $1$ SCT?

<details markdown="1">
<summary>Đáp án</summary>

Để phòng trường hợp một CT Log bị xâm nhập hoặc thông đồng với CA xấu nhằm ký SCT giả rồi âm thầm không đưa chứng chỉ vào cây công khai (split-world attack). Yêu cầu nhiều Log độc lập cùng ký làm việc thông đồng che giấu trở nên bất khả thi.

</details>

### Bậc 3: Phân tích và Chứng minh

Tại sao việc phát hành **Pre-certificate** (tiền chứng chỉ chứa extension đặc biệt `poison`) lại giải quyết được bài toán "con gà và quả trứng" khi nhúng SCT trực tiếp vào bên trong chứng chỉ X.509 cuối cùng?

<details markdown="1">
<summary>Đáp án</summary>

Chứng chỉ cuối cùng cần chứa SCT, nhưng CT Log lại cần nhận chứng chỉ để ký ra SCT! CA giải quyết bằng cách tạo **Pre-certificate** (cùng thông tin nhưng thêm extension `1.3.6.1.4.1.11129.2.4.3` đánh dấu không dùng cho TLS), gửi cho CT Log lấy SCT, rồi gắn các SCT đó vào chứng chỉ X.509 thật và ký phát hành.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **Certificate Transparency (CT)** và **HPKP (HTTP Public Key Pinning)** trong việc phát hiện/ngăn chặn CA bị xâm nhập: vì sao HPKP thất bại còn CT thành công?

<details markdown="1">
<summary>Đáp án</summary>

HPKP là chính sách cục bộ đặt trên HTTP header: nếu quản trị viên xoay vòng khoá sai hoặc bị hacker chiếm server đặt pin giả, website có thể tự khoá người dùng suốt nhiều tuần ("ransom-pinning"). Ngược lại, CT không cần cấu hình phức tạp ở từng website, không gây tự khoá dịch vụ, và tạo ra sổ cái giám sát toàn cầu minh bạch cho mọi tên miền.

</details>

### Bậc 5: Khám phá mở rộng

Truy cập công cụ tra cứu CT Log công khai như `crt.sh` cho một tên miền quen thuộc (vd. `example.com`) để xem toàn bộ lịch sử chứng chỉ từng được cấp phát cho tên miền đó.

**Luyện tập thêm.** Đối chiếu cấu trúc cây Merkle của CT với cài đặt Merkle Tree trong `labs/chapter07/` của khoá học này.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Web PKI truyền thống tin đồng đều hàng trăm CA; một CA bị hack có thể cấp chứng chỉ giả cho bất kỳ tên miền nào.
- **Certificate Transparency** buộc mọi chứng chỉ phải đăng lên nhật ký **Merkle chỉ thêm** công khai và mang theo biên lai **SCT**.
- Inclusion Proof và Consistency Proof chỉ tốn $O(\log N)$ ($\sim 1$ KB cho hàng tỷ chứng chỉ), giúp giám sát toàn cầu theo thời gian thực.

</div>

## Tài liệu tham khảo

- B. Laurie, A. Langley, E. Kasper, *Certificate Transparency* (RFC 6962 & RFC 9162).

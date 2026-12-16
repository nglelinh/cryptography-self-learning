---
layout: post
title: "Thu hồi chứng chỉ (CRL, OCSP) và Tự động hoá ACME"
chapter: '12'
order: 5
lang: vi
categories:
- chapter12
excerpt: "Xử lý khi khoá bí mật bị lộ: danh sách thu hồi CRL, giao thức OCSP, OCSP Stapling bảo vệ quyền riêng tư và độ tin cậy, cùng giao thức tự động hoá chứng chỉ ngắn hạn ACME (Let's Encrypt)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân tích ưu nhược điểm của **CRL (Certificate Revocation List)**, **OCSP** trực tuyến và **OCSP Stapling**;
- giải thích bài toán "soft-fail" của trình duyệt và giải pháp **OCSP Must-Staple** / danh sách thu hồi đẩy sẵn (**CRLite**);
- mô tả cách giao thức **ACME (RFC 8555)** và **Let's Encrypt** cấp chứng chỉ $90$-ngày tự động, giảm mạnh nhu cầu thu hồi thủ công.

</div>

## Bài toán mở đầu

Giả sử máy chủ của một ngân hàng vừa bị lỗ hổng đọc bộ nhớ (như Heartbleed năm 2014) làm lộ khoá bí mật $sk$, trong khi chứng chỉ X.509 vẫn còn hạn tới $1$ năm nữa. Vì chữ ký của CA trên chứng chỉ là bất biến, CA không thể "xoá" chứng chỉ đang nằm trên máy chủ kẻ trộm. Làm sao thông báo cho toàn bộ trình duyệt trên thế giới biết chứng chỉ đó đã **bị thu hồi (revoked)**?

**Câu hỏi:** Tại sao kiểm tra thu hồi chứng chỉ từng là "gót chân Achilles" của Web PKI, và ACME kết hợp chứng chỉ ngắn hạn giải quyết vấn đề đó như thế nào?

## Trực giác và Khám phá

Ba thế hệ cơ chế thu hồi và vòng đời chứng chỉ:

1. **CRL (Danh sách thu hồi chứng chỉ):** CA định kỳ công bố một tệp danh sách các số sê-ri chứng chỉ bị thu hồi. Nhược điểm: tệp CRL có thể phình to hàng chục MB khi có sự cố hàng loạt (như Heartbleed!), làm chậm trình duyệt.
2. **OCSP (Online Certificate Status Protocol):** Thay vì tải cả danh sách, trình duyệt hỏi trực tiếp máy chủ của CA: *"Số sê-ri X còn hợp lệ không?"*. Nhược điểm kép: (a) **lộ quyền riêng tư** (CA biết bạn đang vào trang web nào theo thời gian thực!); (b) nếu kẻ tấn công chặn gói tin OCSP, trình duyệt thường chọn **soft-fail** (vẫn cho kết nối vì sợ mạng lỗi làm sập web) — vô hiệu hoá hoàn toàn việc thu hồi!
3. **OCSP Stapling & Chứng chỉ ngắn hạn (ACME / Let's Encrypt):**
   - Với **OCSP Stapling**, chính web server tự tải phản hồi OCSP có chữ ký của CA (có hiệu lực vài ngày) rồi "ghim" thẳng vào gói tin bắt tay TLS $\implies$ không lộ IP người dùng cho CA và không tốn thêm vòng mạng!
   - Với **ACME (RFC 8555)**, chứng chỉ chỉ có hạn **$90$ ngày** (hướng tới $47$ ngày và $6$ ngày) và tự động gia hạn bằng bot (`certbot`, Caddy), giảm thiểu cửa sổ rủi ro ngay cả khi thu hồi không hoàn hảo.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">

**So sánh các cơ chế kiểm tra thu hồi:**

| Cơ chế | Độ trễ cập nhật | Quyền riêng tư người dùng | Kháng chặn mạng (MITM) |
| :--- | :--- | :--- | :--- |
| **CRL** | Hàng giờ – hàng ngày | Tốt (tải toàn danh sách) | Khá (dễ cache) |
| **OCSP trực tuyến** | Tức thời | Kém (CA thấy mọi lượt truy cập) | Kém (trình duyệt hay soft-fail) |
| **OCSP Stapling** | Vài ngày | Tốt (server tự lấy hộ) | Tốt nếu bật `Must-Staple` |
| **CRLite / OneCRL** | Hàng ngày (đồng bộ qua trình duyệt) | Rất tốt (lọc Bloom nén cực nhỏ) | Rất tốt (dữ liệu nằm sẵn cục bộ) |

</div>

<div class="textbook-statement" markdown="1">

**Quy trình tự động hoá ACME (RFC 8555 — Let's Encrypt):**

1. Agent tạo tài khoản ACME và yêu cầu cấp chứng chỉ cho `example.com`.
2. CA gửi thách thức chứng minh quyền kiểm soát tên miền: **HTTP-01** (đặt token tại `/.well-known/acme-challenge/<token>`) hoặc **DNS-01** (tạo bản ghi TXT `_acme-challenge.example.com`, bắt buộc cho wildcard `*.example.com`).
3. CA kiểm tra từ nhiều điểm mạng (multi-perspective validation) để chống tấn công BGP hijacking, rồi ký trả chứng chỉ X.509 tự động.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Nén danh sách thu hồi bằng CRLite).** Năm 2020, Mozilla triển khai **CRLite**: thay vì để mỗi trình duyệt tải hàng trăm MB CRL hoặc hỏi OCSP từng trang, hạ tầng Mozilla gom trạng thái của **hàng trăm triệu chứng chỉ đang hoạt động** trên Web PKI vào một cấu trúc **Cascade of Bloom Filters** chỉ nặng khoảng **$1$–$2$ MB** (nhờ biết cả tập hợp chứng chỉ *chưa bị thu hồi* lẫn *đã bị thu hồi* từ Certificate Transparency), đồng bộ thẳng về trình duyệt mỗi ngày với độ chính xác $100\%$ và độ trễ $0$ ms!

</div>

## Ứng dụng

Ngày nay **Let's Encrypt** cấp miễn phí hàng trăm triệu chứng chỉ TLS qua giao thức **ACME**, giúp tỷ lệ lưu lượng web dùng HTTPS tăng từ dưới $40\%$ (năm 2015) lên hơn $95\%$. Các bộ cân bằng tải hiện đại như Caddy, Traefik hay Kubernetes `cert-manager` tích hợp sẵn ACME để tự động xoay vòng khoá và gia hạn chứng chỉ hoàn toàn không cần con người can thiệp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Một máy chủ phát hành chứng chỉ mới qua ACME hạn $90$ ngày và cấu hình tự động gia hạn sau khi sử dụng $2/3$ thời hạn. Hỏi cứ bao nhiêu ngày hệ thống sẽ tự gia hạn một lần?

<details markdown="1">
<summary>Đáp án</summary>

$90 \times \frac{2}{3} = 60$ ngày (còn dư $30$ ngày dự phòng để xử lý nếu lần gia hạn đầu gặp sự cố mạng tạm thời).

</details>

### Bậc 2: Hiểu khái niệm

Giải thích hai lý do chính khiến hầu hết các trình duyệt lớn (Chrome, Firefox) từ bỏ việc gửi truy vấn OCSP trực tuyến theo thời gian thực tới CA cho chứng chỉ thông thường.

<details markdown="1">
<summary>Đáp án</summary>

Thứ nhất, truy vấn OCSP gửi thẳng tên miền/chứng chỉ người dùng đang mở tới CA bên thứ ba, vi phạm nghiêm trọng quyền riêng tư. Thứ hai, kết nối OCSP hay chậm hoặc bị tường lửa chặn, buộc trình duyệt phải *soft-fail* (bỏ qua lỗi), khiến kẻ tấn công MITM dễ dàng vô hiệu hoá bằng cách chặn gói tin OCSP.

</details>

### Bậc 3: Phân tích và Chứng minh

Tại sao thử thách **DNS-01** trong ACME cho phép cấp chứng chỉ wildcard (`*.example.com`), trong khi **HTTP-01** chỉ cấp được cho tên miền cụ thể (như `www.example.com`)?

<details markdown="1">
<summary>Đáp án</summary>

Một máy chủ web tại `a.example.com` có thể chỉ được cấp quyền phục vụ HTTP trên đúng subdomain `a` (ví dụ nền tảng hosting chia sẻ), không chứng minh được quyền kiểm soát toàn bộ vùng tên miền `example.com`. Ngược lại, ghi được bản ghi TXT vào `_acme-challenge.example.com` chứng minh quyền quản trị DNS gốc của cả tên miền `example.com`.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Ngành Web PKI (Apple, Google, CA/Browser Forum) đang thúc đẩy giảm thời hạn tối đa của chứng chỉ TLS công khai từ $398$ ngày xuống $200 \to 100 \to 47$ ngày vào năm 2029. Phân tích đánh đổi giữa chi phí vận hành và lợi ích bảo mật của xu hướng này.

<details markdown="1">
<summary>Đáp án</summary>

Lợi ích bảo mật: rút ngắn cửa sổ tổn thương khi lộ khoá bí mật, buộc hạ tầng tự động hoá xoay vòng khoá (giảm lỗi gia hạn thủ công gây sập web) và giảm phụ thuộc vào OCSP/CRL vốn kém tin cậy. Đánh đổi: những hệ thống cũ chưa hỗ trợ ACME (thiết bị mạng, hệ thống nhúng) bắt buộc phải nâng cấp quy trình tự động hoá.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu cấu trúc dữ liệu **CRLite** (tầng lọc Bloom nối tiếp): làm thế nào chỉ với $2$–$3$ MB dữ liệu, CRLite trả lời chính xác tuyệt đối ($0$ false positive, $0$ false negative) cho hàng trăm triệu chứng chỉ đã biết?

**Luyện tập thêm.** Kiểm tra xem một website bất kỳ có bật **OCSP Stapling** hay không bằng lệnh `openssl s_client -connect cloudflare.com:443 -status`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- CRL cồng kềnh, OCSP trực tuyến làm lộ quyền riêng tư và dễ bị vô hiệu hoá bởi soft-fail.
- **OCSP Stapling** và **CRLite** khắc phục vấn đề quyền riêng tư và độ trễ kiểm tra thu hồi.
- **ACME (Let's Encrypt)** tự động hoá cấp phát và gia hạn chứng chỉ ngắn hạn, biến HTTPS trở thành mặc định toàn cầu.

</div>

## Tài liệu tham khảo

- RFC 6960 (OCSP), RFC 6066 (OCSP Stapling), RFC 8555 (ACME).
- J. Larisch et al., *CRLite: A Scalable System for Pushing All TLS Revocations to All Browsers*, IEEE S&P 2017.

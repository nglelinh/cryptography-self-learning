---
layout: post
title: "RSA-OAEP và An toàn IND-CCA2"
chapter: '10'
order: 3
lang: vi
categories:
- chapter10
excerpt: "Cấu trúc mạng Feistel 2 vòng của RSA-OAEP với hai hàm băm G, H (MGF1), quy trình mã hoá/giải mã theo PKCS#1 v2.2 và chứng minh an toàn IND-CCA2 trong Mô hình Oracle Ngẫu nhiên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- vẽ và mô tả chính xác cấu trúc đệm **OAEP (Optimal Asymmetric Encryption Padding)** theo chuẩn PKCS#1 v2.2;
- giải thích vai trò của nhãn $L$, chuỗi đệm `PS`, muối ngẫu nhiên `seed` và hàm sinh mặt nạ `MGF1`;
- phân tích vì sao OAEP triệt tiêu tính đồng hình nhân của RSA và đạt an toàn **IND-CCA2** trong Mô hình Oracle Ngẫu nhiên (ROM).

</div>

## Bài toán mở đầu

Sau khi thấy RSA sách giáo khoa sụp đổ bởi tính tất định và tính đồng hình nhân, năm 1994 Mihir Bellare và Phillip Rogaway đặt ra câu hỏi: làm thế nào biến một hàm hoán vị cửa sập tất định như $x \mapsto x^e \bmod n$ thành một hệ mã hoá đạt chuẩn vàng **IND-CCA2** (an toàn ngay cả khi kẻ tấn công có quyền gửi bản mã giả mạo vào máy giải mã) mà không làm phình kích thước bản mã quá mức? Câu trả lời của họ là **OAEP** — thuật toán hiện diện trong hầu hết mọi thư viện mật mã suốt ba thập kỷ qua.

**Câu hỏi:** Hai vòng XOR với hàm băm $G$ và $H$ trong OAEP ngăn chặn việc giả mạo bản mã như thế nào?

## Trực giác và Khám phá

OAEP hoạt động như một phép biến đổi hai chiều (mạng Feistel $2$ vòng) biến thông điệp $M$ và chuỗi ngẫu nhiên $r$ thành khối $EM = \texttt{0x00} \parallel \text{maskedSeed} \parallel \text{maskedDB}$ có độ dài bằng đúng độ dài byte $k$ của modulus $n$:

1. **Làm ngẫu nhiên phần dữ liệu:** Khối dữ liệu $DB = \mathsf{Hash}(L) \parallel PS \parallel \texttt{0x01} \parallel M$ được XOR với mặt nạ sinh từ hạt giống ngẫu nhiên $r$: $\text{maskedDB} = DB \oplus G(r)$. Nhờ vậy bản rõ cùng nội dung nhưng khác $r$ sẽ cho ra $DB$ được che phủ hoàn toàn ngẫu nhiên.
2. **Ràng buộc ngược lại hạt giống:** Để kẻ tấn công không thể tự ý sửa $\text{maskedDB}$ mà vẫn giữ nguyên cấu trúc giải mã hợp lệ, OAEP tính $\text{maskedSeed} = r \oplus H(\text{maskedDB})$. Mọi thay đổi dù chỉ $1$ bit ở $\text{maskedDB}$ đều làm $r$ giải mã ra biến đổi hỗn loạn qua $H$, khiến $G(r)$ sụp đổ và phần kiểm tra `lHash' == Hash(L)` cùng byte phân tách `0x01` thất bại.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Hàm sinh mặt nạ MGF1).** Với hàm băm mật mã $\mathsf{Hash}$ (như SHA-256, đầu ra $hLen = 32$ byte), chuỗi hạt giống $Z$ và độ dài đích $\ell$ byte:

$$
\mathsf{MGF1}(Z, \ell) = \operatorname{Trunc}_\ell\Big(\mathsf{Hash}(Z \parallel C_0) \parallel \mathsf{Hash}(Z \parallel C_1) \parallel \dots\Big),
$$

trong đó $C_i$ là biểu diễn $4$-byte big-endian của số đếm $i = 0, 1, \dots, \lceil \ell / hLen \rceil - 1$.

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (Mã hoá RSA-OAEP — RFC 8017).** Cho $n$ dài $k$ byte, thông điệp $M$ dài $mLen \le k - 2hLen - 2$ byte, nhãn tuỳ chọn $L$ (mặc định rỗng):

1. Tính $lHash = \mathsf{Hash}(L)$ ($hLen$ byte). Tạo $PS$ gồm $k - mLen - 2hLen - 2$ byte `0x00`.
2. Ghép $DB = lHash \parallel PS \parallel \texttt{0x01} \parallel M$ (độ dài $k - hLen - 1$ byte).
3. Chọn ngẫu nhiên $seed \xleftarrow{\$} \{0,1\}^{8 \cdot hLen}$.
4. Tính $dbMask = \mathsf{MGF1}(seed, k - hLen - 1)$ và $maskedDB = DB \oplus dbMask$.
5. Tính $seedMask = \mathsf{MGF1}(maskedDB, hLen)$ và $maskedSeed = seed \oplus seedMask$.
6. Tạo $EM = \texttt{0x00} \parallel maskedSeed \parallel maskedDB$ ($k$ byte, đảm bảo $EM < n$).
7. Chuyển $EM$ thành số nguyên $m$ và tính $c = m^e \bmod n$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (An toàn IND-CCA2 của RSA-OAEP — Fujisaki, Okamoto, Pointcheval, Stern 2001).** Nếu Bài toán RSA là khó (RSA là hoán vị cửa sập một chiều) và $G, H$ được mô hình hoá như các oracle ngẫu nhiên độc lập, thì RSA-OAEP đạt an toàn **IND-CCA2**.

</div>

**Lưu ý bảo mật triển khai:** Khi giải mã, nếu bất kỳ điều kiện nào sai ($Y \neq \texttt{0x00}$, $lHash' \neq lHash$, hoặc không tìm thấy `0x01` sau các byte `0x00`), hàm giải mã phải trả về một thông báo lỗi **đồng nhất** và thực hiện các phép kiểm tra ở **thời gian hằng (constant-time)** để tránh tấn công kênh kề kiểu Manger (2001).

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kiểm tra kích thước thông điệp tối đa).** Với khoá RSA-$2048$ ($k = 256$ byte) dùng SHA-256 ($hLen = 32$ byte), độ dài thông điệp tối đa có thể mã hoá trực tiếp bằng RSA-OAEP là:

$$
mLen_{\max} = k - 2hLen - 2 = 256 - 2(32) - 2 = 190\text{ byte}.
$$

Nếu dùng SHA-512 ($hLen = 64$ byte), $mLen_{\max} = 256 - 128 - 2 = 126$ byte. Đó là lý do các ứng dụng cần mã hoá tệp lớn luôn dùng RSA-OAEP để bọc một **khoá AES $256$-bit ($32$ byte)** thay vì mã hoá trực tiếp dữ liệu.

</div>

## Ứng dụng

RSA-OAEP với SHA-256 là chuẩn mặc định bắt buộc cho mã hoá khoá công khai hiện đại: xuất hiện trong Web Crypto API (`RSA-OAEP`), chuẩn JSON Web Encryption (`RSA-OAEP-256`), OpenSSL (`RSA_PKCS1_OAEP_PADDING`), và mã hoá khoá đối xứng trong các hệ thống HSM đám mây (AWS KMS, GCP Cloud KMS). Ở Python, file `labs/chapter10/lab10_rsa_oaep.py` cài đặt đầy đủ `mgf1_sha256`, `oaep_encode`, `oaep_decode` và `rsa_oaep_encrypt/decrypt` để người học quan sát từng byte của $DB$, `maskedSeed` và `maskedDB`.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với khoá RSA-$3072$ ($k = 384$ byte) và hàm băm SHA-256 ($hLen = 32$ byte), độ dài thông điệp tối đa $mLen_{\max}$ của RSA-OAEP là bao nhiêu byte?

<details markdown="1">
<summary>Đáp án</summary>

$mLen_{\max} = 384 - 2 \cdot 32 - 2 = 318$ byte.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao byte đầu tiên của $EM$ luôn được cố định là `0x00`?

<details markdown="1">
<summary>Đáp án</summary>

Để đảm bảo giá trị số nguyên tương ứng của $EM$ luôn nhỏ hơn $2^{8(k-1)} < n$ (do $n$ là số $k$-byte có bit cao nhất bằng $1$), tránh tình trạng $EM \ge n$ làm phép lấy modulo $n$ mất thông tin.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao chứng minh ban đầu của Bellare–Rogaway (1994) cho OAEP tổng quát gặp lỗ hổng ở mô hình IND-CCA2 (như Shoup 2001 chỉ ra) và vì sao riêng **RSA-OAEP** vẫn được Fujisaki–Okamoto–Pointcheval–Stern (2001) chứng minh thành công.

<details markdown="1">
<summary>Đáp án</summary>

Shoup chỉ ra rằng với một hoán vị cửa sập một chiều *bất kỳ*, ta không thể quy giản IND-CCA2 cho OAEP chỉ bằng tính một chiều. Tuy nhiên, RSA có thêm tính chất **Partial-Domain One-Wayness** (khó tìm ngay cả nửa trên của $x$ từ $x^e \bmod n$) nhờ tính đồng hình nhân của RSA, cho phép phép quy giản của FOPS (2001) hoàn tất.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh RSA-OAEP với lược đồ mã hoá cũ PKCS#1 v1.5 (`0x00 || 0x02 || PS || 0x00 || M`). Tại sao PKCS#1 v1.5 không có hàm băm $G, H$ lại dễ bị tấn công oracle giải mã?

<details markdown="1">
<summary>Đáp án</summary>

PKCS#1 v1.5 chỉ kiểm tra hai byte đầu `0x00 0x02` và byte `0x00` ngăn cách mà không có ràng buộc toàn vẹn bằng hàm băm trên toàn khối. Kẻ tấn công có thể nhân bản mã $c$ với $s^e \bmod n$ và dựa vào phản hồi "padding hợp lệ / không hợp lệ" để thu hẹp khoảng giá trị của $m$ (tấn công Bleichenbacher). OAEP buộc mọi thay đổi của bản mã phải vượt qua kiểm tra `lHash` phụ thuộc phi tuyến vào toàn bộ `maskedDB` và `maskedSeed`.

</details>

### Bậc 5: Khám phá mở rộng

Mở `labs/chapter10/lab10_rsa_oaep.py`, thử lật $1$ bit bất kỳ trong bản mã $c$ trước khi gọi `rsa_oaep_decrypt` và quan sát xem hàm `oaep_decode` phát hiện lỗi ở bước nào.

**Luyện tập thêm.** Chạy `python3 labs/chapter10/test_lab10.py` để kiểm chứng mã hoá/giải mã RSA-OAEP và kiểm tra nhãn `label` không khớp.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- RSA-OAEP biến đổi thông điệp qua mạng Feistel $2$ vòng với `MGF1`, biến $EM$ thành dạng ngẫu nhiên và ràng buộc toàn bộ các bit với nhau.
- Nhờ tính chất Partial-Domain One-Wayness của RSA, RSA-OAEP đạt an toàn IND-CCA2 trong Mô hình Oracle Ngẫu nhiên.
- Cần giải mã và kiểm tra padding ở thời gian hằng, trả về lỗi đồng nhất để tránh tấn công kênh kề Manger.

</div>

## Tài liệu tham khảo

- M. Bellare, P. Rogaway, *Optimal Asymmetric Encryption*, EUROCRYPT 1994.
- E. Fujisaki, T. Okamoto, D. Pointcheval, J. Stern, *RSA-OAEP Is Secure under the RSA Assumption*, CRYPTO 2001.
- J. Manger, *A Chosen Ciphertext Attack on RSA Optimal Asymmetric Encryption Padding (OAEP)*, CRYPTO 2001.

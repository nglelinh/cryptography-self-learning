---
layout: post
title: "Ứng dụng hiện đại: AES-NI và mã hoá đĩa"
chapter: '05'
order: 10
lang: vi
categories:
- chapter05
excerpt: "Tập lệnh phần cứng AES-NI biến AES thành phép toán tốc độ hàng GB/s và miễn nhiễm kênh kề bộ nhớ đệm; chế độ XTS-AES (IEEE 1619 / NIST SP 800-38E) cho mã hoá toàn bộ ổ đĩa không tăng kích thước sector."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- mô tả các lệnh phần cứng **AES-NI** (`AESENC`, `AESENCLAST`, `AESKEYGENASSIST`) và giải thích vì sao chúng vừa tăng tốc hơn 10 lần vừa loại bỏ tấn công cache-timing;
- phân tích yêu cầu đặc thù của **mã hoá toàn bộ ổ đĩa** (Full-Disk Encryption — FDE): truy cập ngẫu nhiên theo sector 512/4096 byte và **không được tăng kích thước lưu trữ** (không có chỗ cho IV hay thẻ MAC riêng);
- viết công thức chế độ **XTS-AES** (tweakable block cipher với hai khoá $(K_1, K_2)$ và chỉ số sector $i$ nhân với $\alpha^j$ trong $\mathrm{GF}(2^{128})$);
- nêu giới hạn an toàn của XTS-AES (chống đọc trộm đĩa bị mất, không thay thế xác thực toàn vẹn trước kẻ tấn công sửa đĩa liên tục).

</div>

## Bài toán mở đầu

Khi bật mã hoá toàn bộ ổ đĩa (BitLocker trên Windows, FileVault trên macOS, LUKS/dm-crypt trên Linux), ổ SSD vẫn phải đọc/ghi ngẫu nhiên ở tốc độ nhiều gigabyte mỗi giây, và mỗi **sector 512 byte** sau khi mã hoá phải chiếm **đúng 512 byte** trên đĩa — không thừa ra nổi 16 byte để lưu nonce hay thẻ MAC!

**Câu hỏi:** Phần cứng CPU (**AES-NI**) và chế độ **XTS-AES** giải quyết đồng thời hai bài toán hóc búa — tốc độ cao không rò rỉ kênh kề và mã hoá giữ nguyên kích thước sector — bằng cách nào?

## Trực giác và Khám phá

- **AES-NI (Intel 2010, AMD, và ARMv8 Crypto Extensions):** thay vì chạy hàng chục lệnh tra bảng T-table trên RAM, CPU tích hợp sẵn mạch silicon cho đúng một vòng AES: lệnh `AESENC` thực hiện trọn vẹn `ShiftRows` + `SubBytes` + `MixColumns` + `AddRoundKey` trong **một lệnh thời gian hằng**. Kết quả là tốc độ mã hoá AES nhảy vọt lên **5–10+ GB/s mỗi nhân CPU** (nhanh hơn cả băng thông nhiều ổ SSD) đồng thời xoá sổ hoàn toàn tấn công cache-timing (Bài 05.07).
- **XTS-AES cho mã hoá đĩa:** vì không thể lưu IV riêng cho từng sector, ta dùng chính **số thứ tự sector $i$** làm giá trị điều chỉnh công khai gọi là **tweak**, kết hợp với vị trí khối $j$ bên trong sector đó. Nhờ vậy, hai sector khác nhau chứa cùng một dữ liệu (ví dụ toàn byte `0x00`) vẫn cho ra bản mã hoàn toàn khác nhau — khắc phục điểm yếu của ECB (Chương 06) mà không tốn thêm 1 byte lưu trữ nào!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chế độ XTS-AES — IEEE 1619 / NIST SP 800-38E).** Dùng cặp khoá độc lập $(K_1, K_2)$ (với AES-256-XTS, tổng độ dài khoá là $512$ bit). Với khối 16 byte thứ $j$ ($j = 0, 1, \dots$) bên trong sector có chỉ số $i$:

1. Tính giá trị tweak mã hoá cho sector $i$: $T_0 = E_{K_2}(i)$.
2. Nhân với lũy thừa phần tử sinh $\alpha = x$ trong trường $\mathrm{GF}(2^{128})$ (modulo $x^{128} + x^7 + x^2 + x + 1$): $T_j = T_0 \otimes \alpha^j$.
3. Mã hoá khối bản rõ $P_j$ thành bản mã $C_j$:

$$C_j = E_{K_1}(P_j \oplus T_j) \oplus T_j.$$
</div>

<div class="textbook-statement" markdown="1">
**Mô hình đe doạ và giới hạn của XTS-AES.** XTS-AES được thiết kế để chống kẻ trộm **đánh cắp laptop/ổ đĩa tắt máy** (ảnh chụp tĩnh một lần). Vì không có thẻ MAC, XTS-AES **không** phát hiện được kẻ tấn công có quyền ghi sửa trực tiếp lên đĩa giữa các lần khởi động, và nếu cùng một sector bị ghi đè nhiều lần, kẻ tấn công chụp ảnh đĩa nhiều thời điểm biết được khối 16 byte nào đã thay đổi (nhưng không đọc được nội dung).
</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Vì sao XTS-AES cần HAI khoá độc lập $K_1, K_2$ và kích thước khoá 512 bit cho AES-256-XTS).**

| Cấu hình ổ đĩa (LUKS / BitLocker / FileVault) | Độ dài khoá $K_1$ | Độ dài khoá $K_2$ | Tổng khoá lưu trong header |
|---|---|---|---|
| `aes-xts-plain64` (128 bit) | 128 bit | 128 bit | 256 bit |
| `aes-xts-plain64` (256 bit) | 256 bit | 256 bit | 512 bit |

Tách $K_2$ độc lập với $K_1$ ngăn chặn các tương quan đại số giữa việc tạo tweak $T_0 = E_{K_2}(i)$ và bước mã hoá dữ liệu $E_{K_1}(P_j \oplus T_j)$. (Khi cấu hình `cryptsetup --key-size 512` trên Linux LUKS với XTS, độ an toàn thực tế tương ứng **AES-256**, không phải 512 bit!)
</div>

## Ứng dụng

- **Mã hoá toàn bộ ổ đĩa:** **LUKS/dm-crypt** (Linux), **FileVault 2** (macOS), **BitLocker** (Windows) và mã hoá phân vùng người dùng trên Android/iOS đều dùng XTS-AES (hoặc Adiantum cho điện thoại giá rẻ không có AES-NI).
- **Hiệu năng đám mây và TLS:** nhờ AES-NI kết hợp lệnh nhân trường hữu hạn `PCLMULQDQ` (cho GHASH), các máy chủ web hiện đại phục vụ hàng trăm nghìn kết nối **AES-GCM** song song với mức tiêu thụ CPU dưới 1–2%.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Một sector ổ đĩa chuẩn hiện đại có kích thước $4096$ byte (4 KiB). Với kích thước khối AES là 16 byte, một sector chứa bao nhiêu khối $P_j$, và cần bao nhiêu lần gọi AES ($E_{K_2}$ cho tweak + $E_{K_1}$ cho dữ liệu) để mã hoá trọn 1 sector theo XTS-AES?

<details markdown="1">
<summary>Đáp án</summary>

$4096 / 16 = 256$ khối dữ liệu ($j = 0 \dots 255$). Cần $1$ lần gọi $E_{K_2}(i)$ để tính $T_0$ cộng $256$ lần gọi $E_{K_1}$ cho 256 khối: tổng cộng $257$ lần gọi AES (các $T_j$ tiếp theo chỉ cần dịch trái 1 bit + XOR có điều kiện trong $\mathrm{GF}(2^{128})$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Tại sao **không thể** dùng AES-GCM (AEAD) trực tiếp cho từng sector 512 byte trên một ổ đĩa truyền thống không có không gian siêu dữ liệu mở rộng?

<details markdown="1">
<summary>Đáp án</summary>

AES-GCM cần thêm ít nhất 12 byte nonce và 16 byte thẻ xác thực (28 byte phụ trội) cho mỗi sector — ổ đĩa truyền thống chỉ có đúng 512 byte mỗi sector nên không có chỗ lưu 28 byte này (trừ khi hệ thống tệp tự quản lý siêu dữ liệu riêng như dm-integrity hoặc ZFS).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Trong XTS-AES, hãy viết công thức giải mã $P_j$ từ bản mã $C_j$, khoá $(K_1, K_2)$ và tweak $T_j$, và chứng minh nó khôi phục đúng $P_j$.

<details markdown="1">
<summary>Đáp án</summary>

Tính $T_j = E_{K_2}(i) \otimes \alpha^j$ (chiều xuôi!), rồi $P_j = D_{K_1}(C_j \oplus T_j) \oplus T_j$. Kiểm tra: $D_{K_1}((E_{K_1}(P_j \oplus T_j) \oplus T_j) \oplus T_j) \oplus T_j = D_{K_1}(E_{K_1}(P_j \oplus T_j)) \oplus T_j = (P_j \oplus T_j) \oplus T_j = P_j$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Một người dùng thấy thiết lập LUKS ghi `--cipher aes-xts-plain64 --key-size 256` và tưởng rằng ổ đĩa đang dùng AES-256. Giải thích vì sao thực tế đó chỉ là **AES-128** và phải đặt `--key-size 512` mới dùng AES-256.

<details markdown="1">
<summary>Đáp án</summary>

XTS chia đôi tổng khoá thành hai khoá độc lập $K_1$ và $K_2$ cùng độ dài. Do đó tổng khoá 256 bit cho hai khoá 128 bit (AES-128-XTS); muốn dùng AES-256-XTS phải cấp tổng khoá 512 bit (hai khoá 256 bit).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu cơ chế **Adiantum** (Google, 2019 — kết hợp XChaCha12 + NH + Poly1305) được thiết kế riêng cho mã hoá đĩa trên điện thoại Android cấp thấp không có lệnh phần cứng ARMv8 AES, và so sánh ưu điểm của mã hoá toàn sector (wide-block) với XTS-AES (từng khối 16 byte).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tập lệnh phần cứng **AES-NI** thực thi từng vòng AES trong silicon với tốc độ nhiều GB/s và thời gian hằng, triệt tiêu kênh kề bộ nhớ đệm.
- **XTS-AES** dùng hai khoá $(K_1, K_2)$ và tweak theo chỉ số sector $i$ để mã hoá đĩa giữ nguyên kích thước sector; bảo vệ dữ liệu tĩnh nhưng không thay thế xác thực toàn vẹn.

</div>

## Tài liệu tham khảo

- Intel. *Intel Advanced Encryption Standard (AES) New Instructions Set*, White Paper, 2010.
- NIST. SP 800-38E, *Recommendation for Block Cipher Modes of Operation: The XTS-AES Mode for Confidentiality on Storage Devices*, 2010.
- IEEE Std 1619-2018, *Standard for Cryptographic Protection of Data on Block-Oriented Storage Devices*.
- P. Crowley, E. Biggers. "Adiantum: Length-Preserving Encryption for Entry-Level Processors". *IACR ToSC* 2018(4), 2018.

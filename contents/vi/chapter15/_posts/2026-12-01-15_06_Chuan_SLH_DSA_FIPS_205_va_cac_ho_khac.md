---
layout: post
title: "Chuẩn SLH-DSA (FIPS 205 / SPHINCS+) và các họ khác"
chapter: '15'
order: 6
lang: vi
categories:
- chapter15
excerpt: "Chữ ký dựa trên hàm băm không trạng thái SLH-DSA (FIPS 205), so sánh với chữ ký lưới và tổng quan các họ mã sửa sai, đồng cấu isogeny."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- giải thích vì sao **SLH-DSA (FIPS 205 / SPHINCS+)** có giả thiết bảo mật bảo thủ nhất (chỉ cần hàm băm);
- hiểu kiến trúc **hypertree + FORS + WOTS+** giúp loại bỏ trạng thái (stateless);
- phân biệt các họ PQC dự phòng ngoài lưới: **code-based**, **hash-based**, **isogeny** và **MPC-in-the-head**.

</div>

## Bài toán mở đầu

Cả ML-KEM lẫn ML-DSA đều dựa vào giả thiết **lưới (Module-LWE/SIS)**. Dù rất vững chắc hiện nay, giới mật mã luôn tuân theo nguyên tắc *"không bỏ hết trứng vào một giỏ"*. Nếu một ngày có đột phá toán học bất ngờ làm yếu mật mã lưới, **hệ chữ ký nào chỉ dựa trên giả thiết tối thiểu như SHA-256**?

## Trực giác và Khám phá

**SLH-DSA (FIPS 205, tiền thân là SPHINCS+)** hoàn toàn **không** dùng lưới, không dùng đường cong elliptic hay số học modulo. An toàn của nó chỉ dựa duy nhất vào tính kháng tiền ảnh của **hàm băm mật mã** (SHA-256 hoặc SHAKE256).

Khác với XMSS/LMS bắt buộc người ký phải nhớ biến đếm trạng thái (*stateful* — nếu quên/khôi phục backup là lộ khoá!), SLH-DSA xây dựng một **siêu cây (hypertree)** khổng lồ gồm nhiều tầng cây Merkle (kết hợp **WOTS+** và chữ ký vài lần **FORS** ở lá), chọn lá bằng hàm giả ngẫu nhiên theo thông điệp — hoàn toàn **không trạng thái (stateless)**.

## Định nghĩa và Kết quả chính

So sánh hai biến thể phổ biến của **SLH-DSA** (`-s` = nhỏ hơn nhưng chậm hơn; `-f` = nhanh hơn nhưng lớn hơn) tại cấp NIST 1 (128-bit):

| Bộ tham số | Khoá công khai | Chữ ký | Tốc độ ký | Phù hợp với |
| :--- | :--- | :--- | :--- | :--- |
| **SLH-DSA-128s** | $32$ B | $7856$ B | Chậm hơn | Firmware, Root CA (ký ít, cần chữ ký gọn hơn) |
| **SLH-DSA-128f** | $32$ B | $17\,088$ B | Nhanh hơn | Dịch vụ ký thường xuyên |
| **SLH-DSA-256s** | $64$ B | $29\,792$ B | Chậm | Lưu trữ dài hạn bảo mật cực đại |

**Các họ PQC khác để đa dạng hoá rủi ro:**

- **Code-based (Mã sửa sai):** *Classic McEliece*, *HQC* (vừa được NIST chọn làm chuẩn KEM dự phòng năm 2025).
- **Hash-based:** *SLH-DSA* (stateless), *XMSS/LMS* (stateful — chữ ký nhỏ hơn, dùng trong ký firmware).
- **Isogeny (Đẳng cấu đường cong):** sau khi **SIKE bị phá vỡ năm 2022**, các hướng mới như *SQIsign* vẫn tiếp tục nghiên cứu nhưng chưa được chuẩn hoá đại trà.

## Ví dụ minh hoạ và Tính toán

Một điểm cực kỳ đẹp của SLH-DSA là **khoá công khai siêu nhỏ**: `SLH-DSA-128s` chỉ nặng **$32$ byte** (ngang bằng Ed25519!), dù chữ ký lên tới $7{,}8$ KB. Trong cập nhật firmware thiết bị nhúng, bộ nhớ ROM chứa khoá công khai gốc rất chật chội — kích thước $32$ B của SLH-DSA là một lợi thế lớn.

## Ứng dụng

SLH-DSA được dùng làm **chứng thư gốc (root CA)**, **ký firmware an toàn** (Secure Boot) và phương án dự phòng bảo thủ tối đa cho các cơ quan chính phủ và hạ tầng trọng yếu (đặc biệt khi không muốn phụ thuộc hoàn toàn vào giả thiết lưới).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

So sánh dung lượng chữ ký của **SLH-DSA-128f** ($17\,088$ B) với **ML-DSA-44** ($2420$ B) và **ECDSA P-256** ($64$ B).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
SLH-DSA-128f lớn gấp khoảng $7{,}06$ lần ML-DSA-44 và $267$ lần ECDSA P-256.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích rủi ro chết người của chữ ký hàm băm **stateful** (XMSS/LMS) nếu quản trị viên khôi phục bản snapshot cũ của máy ảo (VM rollback).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Sau khi rollback, biến đếm lá quay lại giá trị cũ khiến máy ký **hai thông điệp khác nhau bằng cùng một lá WOTS+**, làm lộ phần lớn khoá bí mật một lần và cho phép giả mạo chữ ký.
</details>

### Bậc 3: Phân tích

Vì sao NIST chọn **HQC** (code-based) làm chuẩn KEM dự phòng bên cạnh **ML-KEM** (lattice-based)?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
HQC dựa trên bài toán giải mã mã sửa sai ngẫu nhiên — hoàn toàn độc lập với giả thiết Module-LWE của ML-KEM — bảo đảm nếu lưới gặp đột phá tấn công, hạ tầng Internet vẫn có phương án KEM hậu lượng tử đã sẵn sàng.
</details>

### Bậc 4: Lập trình / Thực hành

Lập bảng so sánh 3 chuẩn NIST FIPS 203, 204, 205 (giả thiết nền, loại nguyên thuỷ, kích thước khoá công khai và đầu ra đại diện).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
FIPS 203: ML-KEM (Module-LWE, `ek=1184` B, `c=1088` B); FIPS 204: ML-DSA (Module-LWE/SIS, `pk=1952` B, `sig=3309` B); FIPS 205: SLH-DSA (Hash, `pk=32` B, `sig=7856` B cho 128s).
</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu ngắn gọn nguyên nhân **SIKE** bị phá vỡ hoàn toàn bằng máy tính cổ điển năm 2022 (Castryck–Decru) và bài học về "crypto agility" (tính linh hoạt mật mã).

**Luyện tập thêm.**

1. Vì sao biến thể `-s` của SLH-DSA có chữ ký nhỏ hơn `-f` nhưng thời gian ký lại lâu hơn đáng kể?
2. Kể tên một trường hợp nên dùng **LMS/XMSS** thay vì **SLH-DSA**.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **SLH-DSA (FIPS 205)** là chữ ký không trạng thái chỉ dựa trên hàm băm — giả thiết bảo mật bảo thủ nhất trong ba chuẩn NIST.
- Khoá công khai cực nhỏ ($32$–$64$ B), đổi lại chữ ký lớn ($7{,}8$–$29{,}8$ KB).
- Đa dạng hoá họ toán học (**lưới + hàm băm + mã sửa sai**) bảo vệ hệ thống trước những đột phá thám mã bất ngờ.

</div>

## Tài liệu tham khảo

- NIST FIPS 205 (2024). *Stateless Hash-Based Digital Signature Standard (SLH-DSA)*.
- Bernstein, D. J. et al. (2019). *The SPHINCS+ Signature Framework*. CCS.

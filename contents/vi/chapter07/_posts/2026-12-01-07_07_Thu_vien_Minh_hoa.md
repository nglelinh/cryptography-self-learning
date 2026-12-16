---
layout: post
title: "Thư viện Minh hoạ Chương 07"
chapter: '07'
order: 7
lang: vi
categories:
- chapter07
excerpt: "Công cụ trực quan kiểm tra hiệu ứng tuyết lở SHA-256, ước lượng xác suất đụng độ sinh nhật, và khám phá chứng minh thành viên cây Merkle O(log N)."
---

Trang này tập hợp các công cụ tương tác và bài thực hành Python đi kèm của Chương 07.

## Mô phỏng SHA-256, Nghịch lý ngày sinh và Cây Merkle

Công cụ gồm hai thẻ:

1. **SHA-256 Avalanche & Birthday Bound:** Nhập hai chuỗi bất kỳ khác nhau đúng 1 ký tự để đo số bit sai khác trên tổng số 256 bit đầu ra SHA-256, đồng thời thử thay đổi số bit đầu ra $n$ và số truy vấn $\log_2(q)$ để quan sát ngưỡng đụng độ sinh nhật tại $n/2$.
2. **Merkle Tree & Inclusion Proof:** Chỉnh sửa 4 giao dịch lá, chọn một lá để tạo chứng minh thành viên với $O(\log N)$ nút anh em (nền vàng), rồi thử nhập chuỗi giả mạo để thấy bộ kiểm chứng từ chối tức thì.

{% include interactive-frame.html src="interactives/chapter07/hash_mac_merkle_lab.html" height="580" title="Mô phỏng Hàm băm, Sinh nhật & Cây Merkle" %}

## Câu hỏi khi dùng Minh hoạ

1. Ở Thẻ 1, sửa một chữ số trong `Input A` sang `Input B` (ví dụ `$100` thành `$101`): số bit khác nhau dao động quanh mốc bao nhiêu phần trăm?
2. Ở bộ ước lượng ngày sinh, giữ $n = 64$ bit và thử $\log_2(q) = 28$, $32$, $34$: xác suất đụng độ nhảy vọt như thế nào quanh mốc $n/2 = 32$?
3. Ở Thẻ 2, khi chọn `Leaf 2`, những nút nào đóng vai trò nút anh em trong chứng minh thành viên và vì sao không cần gửi các lá `L0`, `L1`?

## Lab Python đi kèm

- `labs/chapter07/lab07_sha256_length_ext.py`: Hàm nén SHA-256 thuần Python và tấn công kéo dài độ dài phá `SHA256(key || msg)`.
- `labs/chapter07/lab07_hmac_hkdf.py`: Cài đặt chuẩn HMAC-SHA256 (RFC 2104) và HKDF-SHA256 (RFC 5869).
- `labs/chapter07/lab07_merkle_tree.py`: Cây Merkle phân tách miền (`0x00`/`0x01`) và chứng minh thành viên.
- `labs/chapter07/test_lab07.py`: Bộ kiểm thử tự động khớp vector chuẩn RFC 4231 và RFC 5869.

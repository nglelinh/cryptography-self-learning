---
layout: post
title: "Thư viện Minh hoạ Chương 06"
chapter: '06'
order: 7
lang: vi
categories:
- chapter06
excerpt: "Trình mô phỏng trực quan rò rỉ mẫu khối ECB vs CBC/CTR, hiện tượng trùng nonce CTR, và đối chiếu tấn công Padding Oracle với AEAD."
---

Trang này tập hợp các công cụ tương tác và bài thực hành Python đi kèm của Chương 06.

## Mô phỏng ECB vs CBC vs CTR và Padding Oracle vs AEAD

Công cụ gồm hai thẻ:

1. **ECB vs CBC vs CTR (Pattern Leak):** Quan sát trực tiếp cách chế độ ECB làm lộ nguyên hình khuôn mặt trên lưới 16$\times$16 khối, cách CBC và CTR xoá sạch cấu trúc đó, và thảm hoạ khi chế độ CTR dùng lại cùng một nonce trên hai bức ảnh.
2. **Padding Oracle vs AEAD:** Thử sửa trực tiếp byte cuối $C_0[15]$ của một bản mã CBC chưa xác thực, quan sát phản hồi đệm PKCS#7 của máy chủ và nhấn **Auto-Crack Last Byte** để khôi phục byte bí mật, sau đó chuyển sang chế độ AEAD để thấy máy chủ từ chối tức thì trước khi giải mã.

{% include interactive-frame.html src="interactives/chapter06/modes_aead_lab.html" height="580" title="Mô phỏng Chế độ hoạt động & AEAD" %}

## Câu hỏi khi dùng Minh hoạ

1. Ở Thẻ 1, chuyển từ `ECB` sang `CTR Nonce Reuse` rồi so sánh hai bức ảnh đầu ra: vì sao cùng dùng phép biến đổi khối nhưng `CTR Nonce Reuse` lại làm lộ chồng chéo của cả hai bức ảnh?
2. Ở Thẻ 2, khi đặt chế độ `Unauthenticated CBC` và nhấn **Auto-Crack Last Byte**, giá trị `C0[15] ^ delta` nào làm byte cuối của `P'1` trở thành `0x01`, và từ đó suy ra byte gốc `P1[15]` bằng phép tính gì?
3. Chuyển sang `AEAD_ETM` với cùng `delta != 0`: tại sao không một byte nào của `P'1` được giải mã?

## Lab Python đi kèm

- `labs/chapter06/lab06_modes_ecb_cbc_ctr.py`: Cài đặt PKCS#7, ECB, CBC và CTR trên nền AES-128.
- `labs/chapter06/lab06_padding_oracle.py`: Cài đặt tấn công Padding Oracle khôi phục toàn bộ bản rõ nhiều khối từ 1 bit phản hồi đệm.
- `labs/chapter06/lab06_gcm_ghash.py`: Phép nhân $\mathrm{GF}(2^{128})$, GHASH và AES-128-GCM.
- `labs/chapter06/test_lab06.py`: Bộ kiểm thử tự động kiểm tra khớp vector chuẩn NIST SP 800-38D.

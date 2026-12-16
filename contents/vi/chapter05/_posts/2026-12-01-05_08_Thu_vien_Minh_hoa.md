---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '05'
order: 8
lang: vi
categories:
- chapter05
excerpt: "Minh hoạ tự chứa cho Chương 05: tính toán trên trường hữu hạn GF(2^8), dựng S-box AES từ đầu và theo dõi ma trận trạng thái 4×4 của AES-128 qua từng vòng theo chuẩn FIPS 197."
---

Trang này gom các Minh hoạ tương tác của Chương 05. Toàn bộ mã chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Số học GF(2^8) và AES-128 từng vòng

**Tab 1** thực hiện cộng, nhân modulo $x^8 + x^4 + x^3 + x + 1$, nghịch đảo $a^{-1} = a^{254}$ và tính giá trị S-box AES cho mọi byte hệ 16.

**Tab 2** cài đặt đầy đủ AES-128 chuẩn FIPS 197: nhập khoá và bản rõ 16 byte, kéo thanh trượt từ vòng 0 đến vòng 10 để quan sát ma trận trạng thái $4 \times 4$ biến đổi qua từng vòng.

{% include interactive-frame.html path="interactives/chapter05/aes_gf256_lab.html" title="Minh hoạ: Số học GF(2^8) và AES-128 từng vòng" description="Thực hành nhân/nghịch đảo trên GF(2^8) và theo dõi trạng thái AES-128 qua 10 vòng." height="680px" %}

<div class="textbook-example" markdown="1">
**Kết quả kiểm chứng nhanh (FIPS 197).**

| Phép tính | Đầu vào | Kết quả chuẩn |
|---|---|---|
| Nhân $$\mathrm{GF}(2^8)$$ | `a = 57`, `b = 83` | `0xc1` |
| Nghịch đảo & S-box | `a = 53` | `a⁻¹ = 0xca`, `S-box(53) = 0xed` |
| AES-128 Phụ lục B (vòng 10) | `key = 2b7e...4f3c`, `pt = 3243...0734` | `3925841d02dc09fbdc118597196a0b32` |
</div>

## Câu hỏi khi dùng Minh hoạ

1. Ở Tab 1, nhập `a = 00`. Giá trị `a⁻¹` và `S-box(00)` là gì, và tại sao `S-box(00) != 00`?
2. Ở Tab 2, sửa ký tự cuối cùng của bản rõ từ `4` thành `5` (đổi đúng 1 bit). Sau vòng 1 và vòng 2, có bao nhiêu ô trên 16 ô ma trận trạng thái đã thay đổi?

<details markdown="1">
<summary>Gợi ý trả lời</summary>

1. `0⁻¹` được quy ước bằng `00`, nhưng sau phép biến đổi afin cộng `0x63` ta được `S-box(00) = 0x63`, loại bỏ điểm bất động $0 \mapsto 0$.
2. Sau vòng 1 đã có 4 byte trong cùng một cột đổi (nhờ `MixColumns`); sang vòng 2, `ShiftRows` đẩy 4 byte đó ra 4 cột khác nhau và `MixColumns` lan sang toàn bộ cả 16 byte trạng thái!

</details>

## Lab Python đi kèm

- `labs/chapter05/lab05_gf256.py`: số học $\mathrm{GF}(2^8)$, `xtime`, nghịch đảo nhân và dựng bảng S-box AES.
- `labs/chapter05/lab05_aes_from_scratch.py`: AES-128 tự cài đầy đủ mã hoá và giải mã, khớp chuẩn FIPS 197 Phụ lục B và C.1.
- `labs/chapter05/lab05_diff_toy.py`: tính bảng DDT $16 \times 16$ và tấn công thám mã vi sai khôi phục khoá vòng cuối.
- `labs/chapter05/test_lab05.py`: kiểm thử tự động Chương 05 (`pytest labs -q`).

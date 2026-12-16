---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '04'
order: 6
lang: vi
categories:
- chapter04
excerpt: "Minh hoạ tự chứa cho Chương 04: thực hành sinh LFSR trên GF(2), khôi phục đa thức bằng thuật toán Berlekamp–Massey từ 2L bit đầu, và đo hiệu ứng khuếch tán của vòng phần tư ChaCha20."
---

Trang này gom các Minh hoạ tương tác của Chương 04. Mọi tính toán chạy ngay trong trình duyệt, không gửi dữ liệu ra ngoài.

## LFSR, Berlekamp–Massey và ChaCha20 Quarter-Round

**Tab 1** cho phép chọn đa thức kết nối trên $\mathbb{F}_2$ (nguyên thuỷ hoặc không nguyên thuỷ), đặt trạng thái khởi tạo, đo chu kỳ thực tế và quan sát thuật toán Berlekamp–Massey khôi phục chính xác đa thức từ đúng $2L$ bit đầu tiên.

**Tab 2** cài đặt vòng phần tư ChaCha20 theo chuẩn RFC 8439 mục 2.1.1, cho phép lật 1 bit ở đầu vào `a` và đếm ngay số bit thay đổi trên tổng số 128 bit đầu ra (hiệu ứng thác đổ).

{% include interactive-frame.html path="interactives/chapter04/stream_cipher_lab.html" title="Minh hoạ: LFSR, Berlekamp–Massey và ChaCha20 Quarter-Round" description="Thực hành sinh LFSR, khôi phục đa thức Berlekamp–Massey và đo khuếch tán ChaCha20." height="760px" %}

<div class="textbook-example" markdown="1">
**Kết quả kiểm chứng nhanh.**

| Thử nghiệm | Đầu vào | Kết quả mong đợi |
|---|---|---|
| LFSR nguyên thuỷ $$1 + D^3 + D^4$$ | trạng thái `1001` | Chu kỳ 15; BM từ 8 bit khôi phục $$L = 4$$, khớp 100% |
| LFSR không nguyên thuỷ $$1 + D^2 + D^4$$ | trạng thái `1001` | Chu kỳ ngắn hơn 15 (chỉ bằng 6) |
| ChaCha20 Quarter-Round (RFC 8439) | `11111111, 01020304, 9b8d6f43, 01234567` | `ea2a92f4, cb1cf8ce, 4581472e, 5881c4bb` |
</div>

## Câu hỏi khi dùng Minh hoạ

1. Khi chọn đa thức không nguyên thuỷ $1 + D^2 + D^4$, chu kỳ thu được là bao nhiêu và vì sao nhỏ hơn $2^4 - 1 = 15$?
2. Với đa thức bậc 5 ($1 + D^2 + D^5$), Berlekamp–Massey cần tối thiểu bao nhiêu bit đầu tiên để khôi phục đúng đa thức và dự đoán 100% phần còn lại?
3. Ở Tab 2, bấm "Lật 1 bit của a" sau khi chạy vector RFC 8439. Sau đúng 1 vòng phần tư, có bao nhiêu bit trên 128 bit đầu ra bị thay đổi? Nếu chạy cả 20 vòng ChaCha20, tỷ lệ bit đổi kỳ vọng là bao nhiêu?

<details markdown="1">
<summary>Gợi ý trả lời</summary>

1. Chu kỳ là 6 vì $1 + D^2 + D^4 = (1 + D + D^2)^2$ không bất khả quy trên $\mathbb{F}_2$.
2. Cần $2L = 10$ bit đầu tiên để hệ phương trình tuyến tính xác định duy nhất đa thức bậc 5.
3. Chỉ sau 1 vòng phần tư đã có vài chục bit đổi; sau 20 vòng ChaCha20, hiệu ứng thác đổ tiến sát lý tưởng $50\%$ (khoảng 256/512 bit đổi trên cả khối).

</details>

## Lab Python đi kèm

- `labs/chapter04/lab04_lfsr_bm.py`: sinh LFSR trên $\mathbb{F}_2$, đo chu kỳ và khôi phục bằng Berlekamp–Massey.
- `labs/chapter04/lab04_rc4_bias.py`: cài đặt RC4 (khớp RFC 6229) và đo thực nghiệm điểm lệch byte thứ hai Mantin–Shamir.
- `labs/chapter04/lab04_chacha20.py`: cài đặt đầy đủ ChaCha20 chuẩn RFC 8439 (Quarter-Round, Block, Encrypt) và hàm trượt crib `crib_drag`.
- `labs/chapter04/test_lab04.py`: kiểm thử tự động toàn bộ vector chuẩn và thí nghiệm Chương 04 (`pytest labs -q`).

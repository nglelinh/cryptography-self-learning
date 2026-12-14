---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '00'
order: 6
lang: vi
categories:
- chapter00
excerpt: "Minh hoạ trò chơi không phân biệt được: ước lượng lợi thế của kẻ tấn công trên bốn hệ mã đồ chơi và tự chơi vai kẻ tấn công."
---

Trang này gom các Minh hoạ của Chương 00. Mỗi Minh hoạ là một trang tự chứa, chạy ngay trong trình duyệt, không gửi dữ liệu đi đâu.

## Trò chơi không phân biệt được

Minh hoạ dưới đây có hai phần.

**Phần 1 (máy chơi)** chạy thí nghiệm $\mathsf{PrivK}^{\mathsf{eav}}$ của Bài 00.04 hàng nghìn lần với một kẻ tấn công cố định, rồi ước lượng $\Pr[b' = 1 \mid b = 0]$, $\Pr[b' = 1 \mid b = 1]$ và lợi thế. Bốn hệ mã:

| Hệ mã | Kẻ tấn công | Lợi thế thật | Bài liên quan |
|---|---|---|---|
| Mã dịch chuyển | so hai chữ cái liên tiếp | 1 | 00.04, Ví dụ 1 |
| One-time pad trên chữ cái | như trên | 0 | 00.04, Ví dụ 2 |
| OTP lộ chữ cái đầu | đọc chữ đầu | 1 | 00.04, Định lý 1 |
| Lộ toàn bộ với xác suất 0,1 | đọc khi lộ, nếu không thì đoán bừa | 0,1 | 00.04, Ví dụ 3 |

**Phần 2 (tự chơi)** cho bạn đóng vai kẻ tấn công với hai bản rõ cố định "ATTACK" và "ATTEND". Với mã dịch chuyển, bạn sẽ thắng mọi ván nếu nhận ra rằng phép dịch giữ nguyên khoảng cách giữa các chữ cái. Với one-time pad, tỷ lệ thắng của bạn sẽ dao động quanh $0{,}5$ dù bạn cố gắng thế nào.

{% include interactive-frame.html path="interactives/chapter00/ind_game.html" title="Minh hoạ: trò chơi không phân biệt được" description="Chọn hệ mã, chạy nhiều ván để ước lượng lợi thế, hoặc tự đoán b." height="760px" %}

<div class="textbook-statement" markdown="1">
**Điều cần rút ra.** Trong phần 1, lợi thế ước lượng của OTP không bằng đúng 0 mà dao động vài phần nghìn. Đó là sai số mẫu (Định lý 2 của Bài 00.04), không phải rò rỉ. Tăng số ván làm sai số giảm theo tỷ lệ khoảng $1/\sqrt{N}$.
</div>

## Câu hỏi khi dùng Minh hoạ

1. Đặt số ván là 200, chạy OTP năm lần và ghi lại lợi thế ước lượng. Lặp lại với 20 000 ván. Sai số thay đổi thế nào?
2. Với hệ "lộ toàn bộ với xác suất 0,1", kết quả có gần 0,1 không? Thay đổi chiến lược của kẻ tấn công (khi không lộ thì luôn đoán 0) có làm đổi lợi thế không? Đối chiếu Bài tập 3 của Bài 00.04.
3. Trong phần 2, viết ra quy tắc bạn dùng để thắng mã dịch chuyển. Quy tắc đó tương ứng với hàm $f$ nào trong Định lý 1 của Bài 00.04?

<details>
<summary>Gợi ý trả lời</summary>

1. Với 200 ván, lợi thế ước lượng thường cỡ vài phần trăm; với 20 000 ván, cỡ vài phần nghìn: giảm khoảng 10 lần khi $N$ tăng 100 lần.
2. Kết quả gần 0,1; đổi chiến lược khi không lộ không làm đổi lợi thế.
3. "ATTACK" có hiệu các chữ liên tiếp là (19, 0, 7, 2, 8), "ATTEND" là (19, 0, 11, 9, 16). Hàm $f(m)$ = dãy hiệu các chữ liên tiếp modulo 26, không đổi qua mã dịch chuyển.

</details>

## Lab đi kèm

Phiên bản Python của Minh hoạ nằm trong `labs/chapter00/lab00_games.py` (chạy `python3 lab00_games.py`), với bộ kiểm thử `test_lab00_games.py` chạy bằng `pytest`.

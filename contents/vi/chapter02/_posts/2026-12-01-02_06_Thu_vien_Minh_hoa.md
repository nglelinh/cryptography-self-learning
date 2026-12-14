---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '02'
order: 6
lang: vi
categories:
- chapter02
excerpt: "Minh hoạ tính entropy và min-entropy của một đoạn văn, mã hoá one-time pad và trượt crib trên two-time pad."
---

Trang này gom các Minh hoạ của Chương 02. Minh hoạ là một trang tự chứa, chạy ngay trong trình duyệt, không gửi dữ liệu đi đâu. Khoá được sinh bằng crypto.getRandomValues của trình duyệt.

## Entropy, one-time pad và two-time pad

Minh hoạ có hai phần.

**Phần 1** đếm tần suất chữ cái của một đoạn văn bạn nhập, vẽ biểu đồ và tính entropy một chữ $H$ cùng min-entropy $H_\infty$ (Bài 02.01). Với đoạn văn mặc định (167 chữ cái), $H \approx 4{,}05$ bit và $H_\infty \approx 3{,}14$ bit, đều nhỏ hơn $\log_2 26 \approx 4{,}70$.

**Phần 2** mã hoá hai câu bằng XOR với cùng một khoá ngẫu nhiên, hiển thị khoá, hai bản mã và $c_1 \oplus c_2$ ở dạng hex. Sau đó bạn trượt một crib dọc $c_1 \oplus c_2$; các vị trí cho ra đoạn chỉ gồm chữ thường và dấu cách được tô xanh (Bài 02.03).

{% include interactive-frame.html path="interactives/chapter02/otp_lab.html" title="Minh hoạ: entropy và two-time pad" description="Tính entropy một đoạn văn; mã hoá hai câu với cùng khoá và trượt crib." height="1000px" %}

<div class="textbook-statement" markdown="1">
**Điều cần rút ra.** Bấm "Sinh khoá mới" nhiều lần: khoá và hai bản mã thay đổi hoàn toàn, nhưng dòng $c_1 \oplus c_2$ **không đổi**. Khoá đã triệt tiêu, và mọi thông tin kẻ tấn công cần đều nằm trong $m_1 \oplus m_2$.
</div>

## Câu hỏi khi dùng Minh hoạ

1. Dán vào phần 1 một đoạn chỉ gồm chữ "a" lặp lại, rồi một đoạn gõ ngẫu nhiên các phím. Entropy thay đổi thế nào? So với Định lý 1 của Bài 02.01.
2. Ở phần 2, đặt crib là " the " rồi "ing ". Những vị trí tô xanh nào là thật? Làm sao kiểm tra mà không biết bản rõ?
3. Đặt $m_2$ là một chuỗi dấu cách dài bằng $m_1$. Nhìn $c_1 \oplus c_2$, bạn thấy gì?
4. Vì sao Minh hoạ không thể minh hoạ "one-time pad bị phá" khi chỉ có một bản mã?

<details>
<summary>Gợi ý trả lời</summary>

1. Chuỗi toàn "a": $H = 0$. Gõ phím ngẫu nhiên: $H$ gần $4{,}7$ nhưng thường thấp hơn vì tay người gõ không đều.
2. Vị trí đúng cho ra đoạn ghép tiếp được: mở rộng crib bằng chữ đoán từ đoạn vừa tìm, nếu bên kia vẫn ra chữ có nghĩa thì vị trí đó đúng.
3. $c_1 \oplus c_2 = m_1 \oplus$ (dấu cách), tức $m_1$ với mọi chữ thường đổi thành chữ hoa: bản rõ lộ hoàn toàn.
4. Với một bản mã, mọi bản rõ cùng độ dài đều có đúng một khoá giải ra nó (Định lý 1 của Bài 02.03); không có gì để khai thác.

</details>

## Lab đi kèm

- labs/chapter02/lab02_entropy_otp.py: entropy, entropy có điều kiện, kiểm tra bí mật hoàn hảo bằng phân số, one-time pad, tấn công two-time pad, khoảng duy nhất, kẻ tấn công khoá ngắn.
- labs/chapter02/lab02_entropy_source.py: bộ trích von Neumann, ước lượng min-entropy, kiểm tra sức khoẻ nguồn entropy theo NIST SP 800-90B (Bài 02.08).

Chạy kiểm thử bằng lệnh pytest labs -q ở thư mục gốc của khoá.

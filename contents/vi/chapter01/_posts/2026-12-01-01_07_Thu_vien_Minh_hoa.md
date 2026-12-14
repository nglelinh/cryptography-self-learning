---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '01'
order: 7
lang: vi
categories:
- chapter01
excerpt: "Hai Minh hoạ: phân tích tần suất để phá mã dịch chuyển và Vigenère; giấu và lấy tin trong ảnh bằng bit thấp nhất."
---

Trang này gom các Minh hoạ của Chương 01. Mỗi Minh hoạ là một trang tự chứa, chạy ngay trong trình duyệt, không gửi dữ liệu đi đâu.

## Phân tích tần suất: mã dịch chuyển và Vigenère

Minh hoạ có bốn phần:

1. **Mã hoá** một đoạn tiếng Anh bằng mã dịch chuyển hoặc Vigenère với khoá do bạn chọn.
2. **Biểu đồ tần suất** của bản mã đặt cạnh tần suất tiếng Anh, cùng chỉ số trùng hợp (IC).
3. **Phá mã dịch chuyển**: thử 26 khoá, xếp theo $\chi^2$ (Bài 01.01).
4. **Phá Vigenère**: tính IC trung bình theo từng độ dài khoá $L$, chọn $L$ đầu tiên có IC vượt $0{,}058$, rồi phá từng cột bằng $\chi^2$ (Bài 01.03).

{% include interactive-frame.html path="interactives/chapter01/frequency_lab.html" title="Minh hoạ: phân tích tần suất" description="Mã hoá, xem biểu đồ tần suất, phá mã dịch chuyển và Vigenère." height="1100px" %}

<div class="textbook-example" markdown="1">
**Ví dụ.** Với đoạn văn mặc định (260 chữ cái) và từ khoá LEMON, IC trung bình theo độ dài khoá là:

| $$L$$ | 1 | 2 | 3 | 4 | 5 | 6 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| IC trung bình | 0,0477 | 0,0466 | 0,0498 | 0,0481 | **0,0792** | 0,0486 | 0,0529 | **0,0809** |

$L = 5$ và bội của nó $L = 10$ nổi bật hẳn. Phá từng cột trong 5 cột bằng $\chi^2$ cho lại đúng khoá LEMON.
</div>

## Giấu tin trong ảnh

Minh hoạ thứ hai (dùng lại từ thư viện Minh hoạ chung) cho phép giấu một câu vào ảnh bằng phương pháp LSB của Bài 01.06, lấy lại câu đó, và xem các bit thay đổi thế nào.

{% include interactive-frame.html path="interactives/chapter01/steganography_demo.html" title="Minh hoạ: giấu tin trong ảnh" description="Giấu và lấy tin bằng bit thấp nhất của điểm ảnh." height="900px" %}

## Câu hỏi khi dùng Minh hoạ

1. Mã hoá đoạn văn bằng mã dịch chuyển với khoá 7. IC của bản mã có đổi so với bản rõ không? Vì sao?
2. Với Vigenère, thử từ khoá dài 12 chữ. Phần 4 còn tìm đúng độ dài khoá không? Điều gì xảy ra khi khoá dài gần bằng đoạn văn?
3. Rút ngắn đoạn văn còn khoảng 60 chữ cái rồi phá mã dịch chuyển. Khoá đúng còn đứng đầu bảng $\chi^2$ không?
4. Trong Minh hoạ giấu tin, giấu một câu ngắn rồi so ảnh trước và sau. Vì sao mắt không thấy khác biệt, nhưng tấn công $\chi^2$ của Bài 01.06 vẫn có thể phát hiện khi giấu nhiều?

<details>
<summary>Gợi ý trả lời</summary>

1. Không đổi. Mã dịch chuyển chỉ đổi tên chữ cái, nên tập các tần suất giữ nguyên, và IC chỉ phụ thuộc vào tập tần suất đó (Bài 01.03).
2. Với 260 chữ và khoá dài 12, mỗi cột chỉ khoảng 21 chữ: IC từng cột dao động mạnh, có thể chọn sai $L$. Khi khoá dài bằng đoạn văn và ngẫu nhiên, đó là one-time pad và không phân tích tần suất nào phá được (Chương 02).
3. Thường vẫn đứng đầu, nhưng khoảng cách $\chi^2$ với khoá thứ hai hẹp lại; với khoảng 20 chữ thì có thể sai.
4. Mỗi điểm ảnh lệch nhiều nhất 1 đơn vị (PSNR khoảng 51 dB). Nhưng giấu LSB kéo số điểm có giá trị $2k$ và $2k+1$ về bằng nhau, và thống kê $\chi^2$ đo được điều đó.

</details>

## Lab đi kèm

- labs/chapter01/lab01_caesar_freq.py: vét cạn mã dịch chuyển, phá thay thế đơn bảng bằng tần suất và leo đồi.
- labs/chapter01/lab01_vigenere_kasiski.py: Kasiski, IC, khôi phục khoá Vigenère.
- labs/chapter01/lab01_hill_kpa.py: khôi phục khoá Hill từ cặp bản rõ – bản mã.
- labs/chapter01/lab01_enigma.py: mô phỏng Enigma I và lọc vị trí crib.
- labs/chapter01/lab01_stego_lsb.py và lab01_watermark.py: giấu tin LSB, tấn công $\chi^2$, thuỷ vân trải phổ.

Chạy toàn bộ kiểm thử bằng lệnh pytest labs -q ở thư mục gốc của khoá.

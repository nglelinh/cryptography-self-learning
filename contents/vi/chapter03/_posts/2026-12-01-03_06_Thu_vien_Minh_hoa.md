---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '03'
order: 6
lang: vi
categories:
- chapter03
excerpt: "Minh hoạ so sánh ba nguồn bit bằng phép thử tần suất và độ phức tạp tuyến tính, và tự tay khôi phục tham số của một bộ sinh đồng dư tuyến tính để đoán đầu ra."
---

Trang này gom các Minh hoạ của Chương 03. Minh hoạ là một trang tự chứa, chạy ngay trong trình duyệt, không gửi dữ liệu đi đâu.

## Bộ phân biệt PRG và đoán LCG

**Phần 1** sinh $N$ bit từ một trong ba nguồn: LFSR 16 bit, bit thấp nhất của một LCG modulo $2^{32}$, và crypto.getRandomValues của trình duyệt. Với mỗi chuỗi, Minh hoạ chạy hai bộ phân biệt của Bài 03.02: phép thử tần suất và độ phức tạp tuyến tính (Berlekamp–Massey).

**Phần 2** dựng một LCG modulo $2^{31}$ với $a$, $c$, hạt giống bí mật, cho bạn xem các đầu ra, rồi khôi phục $(a, c)$ theo Mệnh đề 1 của Bài 03.05 và đoán 5 đầu ra tiếp theo.

{% include interactive-frame.html path="interactives/chapter03/prg_lab.html" title="Minh hoạ: bộ phân biệt PRG và đoán LCG" description="So sánh ba nguồn bit bằng hai phép thử; khôi phục tham số LCG và đoán đầu ra." height="900px" %}

<div class="textbook-example" markdown="1">
**Kết quả điển hình với $N = 256$.**

| Nguồn | Phép thử tần suất | Độ phức tạp tuyến tính |
|---|---|---|
| LFSR 16 bit | đạt | 16 |
| Bit thấp nhất của LCG modulo $$2^{32}$$ | đạt | 2 (dãy 0101...) |
| crypto.getRandomValues | đạt | khoảng 128 |

Cả ba đều đạt phép thử tần suất. Chỉ phép thử thứ hai tách được hai nguồn yếu khỏi nguồn tốt.
</div>

## Câu hỏi khi dùng Minh hoạ

1. Vì sao bit thấp nhất của LCG modulo $2^{32}$ với $a$, $c$ lẻ luôn xen kẽ 0, 1?
2. Với LFSR, giảm $N$ xuống 32. Độ phức tạp tuyến tính còn là 16 không? Thử $N = 24$.
3. Ở phần 2, khi nào nút "Khôi phục" báo chưa đủ dữ liệu? Vì sao cần hiệu hai đầu ra lẻ?
4. Nguồn của trình duyệt đạt cả hai phép thử. Điều đó có chứng minh nó an toàn không?

<details>
<summary>Gợi ý trả lời</summary>

1. Modulo 2: $x_{i+1} \equiv a x_i + c \equiv x_i + 1$, nên bit thấp đổi mỗi bước. Các bit thấp của LCG modulo lũy thừa của 2 có chu kỳ rất ngắn: bit thứ $j$ có chu kỳ không quá $2^{j+1}$.
2. Với $N = 32 = 2L$, Berlekamp–Massey đã cho đúng 16. Với $N < 2L$ kết quả có thể nhỏ hơn 16, vì chuỗi ngắn có thể được sinh bởi LFSR ngắn hơn.
3. Khi mọi hiệu $x_{i+1} - x_i$ đều chẵn: số chẵn không khả nghịch modulo $2^{31}$. Xem thêm đầu ra cho tới khi có hiệu lẻ.
4. Không. Đạt một danh sách phép thử chỉ loại trừ các bộ phân biệt đó. An toàn của CSPRNG dựa vào thiết kế (Bài 03.05, 03.08), không vào việc vượt phép thử.

</details>

## Lab đi kèm

- labs/chapter03/lab03_prg_distinguisher.py: PRG chẵn lẻ, LFSR, phép thử tần suất, Berlekamp–Massey, ước lượng lợi thế, lập luận lai với nhiều mẫu.
- labs/chapter03/lab03_lcg_predict.py: khôi phục $a$, $c$, $m$ của LCG; khôi phục trạng thái java.util.Random từ hai lần nextInt().
- labs/chapter03/lab03_prf.py: PRF tồi, phân biệt PRP với PRF bằng va chạm, dựng PRF theo GGM.
- labs/chapter03/lab03_csprng.py: sao chép trạng thái Mersenne Twister từ 624 đầu ra; HMAC_DRBG khớp vector kiểm thử NIST.

Chạy kiểm thử bằng lệnh pytest labs -q ở thư mục gốc của khoá.

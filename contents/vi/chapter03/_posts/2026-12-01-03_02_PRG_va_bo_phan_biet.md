---
layout: post
title: "Máy sinh giả ngẫu nhiên (PRG) và bộ phân biệt"
chapter: '03'
order: 2
lang: vi
categories:
- chapter03
excerpt: "Máy sinh giả ngẫu nhiên giãn một hạt giống ngắn thành chuỗi dài không phân biệt được với ngẫu nhiên; ví dụ PRG hỏng, LFSR vượt phép thử thống kê nhưng bị Berlekamp–Massey phá, tính không đoán được bit kế tiếp, và one-time pad giả ngẫu nhiên."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- định nghĩa PRG qua trò chơi phân biệt và đo lợi thế của một bộ phân biệt;
- chứng minh mọi PRG đều bị phân biệt bởi kẻ không giới hạn tính toán, nên an toàn chỉ có nghĩa tính toán;
- giải thích vì sao vượt qua các phép thử thống kê không đủ (ví dụ LFSR và Berlekamp–Massey);
- chứng minh one-time pad giả ngẫu nhiên an toàn trước kẻ nghe lén nếu PRG an toàn.

</div>

## Ý tưởng

One-time pad cần khoá dài bằng thông điệp. Nếu có một thuật toán tất định $G$ biến hạt giống ngắn $s$ (128 bit) thành chuỗi dài $G(s)$ (hàng gigabyte) "trông như ngẫu nhiên", ta dùng $G(s)$ thay cho khoá OTP. "Trông như ngẫu nhiên" được định nghĩa bằng một trò chơi: không thuật toán hiệu quả nào phân biệt được $G(s)$ với chuỗi ngẫu nhiên thật.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (PRG).** Cho $\ell$ là đa thức với $\ell(n) > n$. Một thuật toán tất định thời gian đa thức $G : \{0,1\}^n \to \{0,1\}^{\ell(n)}$ là **máy sinh giả ngẫu nhiên** nếu với mọi bộ phân biệt PPT $D$, tồn tại hàm không đáng kể $\mathsf{negl}$ sao cho

$\big\lvert \Pr[D(G(s)) = 1] - \Pr[D(r) = 1] \big\rvert \le \mathsf{negl}(n),$

trong đó $s$ đều trên $\{0,1\}^n$ và $r$ đều trên $\{0,1\}^{\ell(n)}$. Đại lượng bên trái là **lợi thế** của $D$. Hiệu $\ell(n) - n$ là **hệ số giãn**.
</div>

## Một PRG hỏng

<div class="textbook-example" markdown="1">
**Ví dụ 1.** $G(s) = s \,\|\, (s_1 \oplus \dots \oplus s_n)$, giãn thêm 1 bit. Bộ phân biệt $D$: trả 1 khi bit cuối bằng chẵn lẻ của các bit trước. Khi đó $\Pr[D(G(s)) = 1] = 1$, còn $\Pr[D(r) = 1] = 1/2$, nên lợi thế là $1/2$. Lab đo được $0{,}498$ với 4000 lần thử mỗi bên.
</div>

## Kẻ không giới hạn luôn phân biệt được

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1.** Với mọi $G : \{0,1\}^n \to \{0,1\}^{\ell}$, $\ell > n$, bộ phân biệt "$D(x) = 1$ khi và chỉ khi $x$ nằm trong ảnh của $G$" có lợi thế ít nhất $1 - 2^{n - \ell} \ge 1/2$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $\Pr[D(G(s)) = 1] = 1$. Ảnh của $G$ có nhiều nhất $2^n$ phần tử trong $2^\ell$ chuỗi, nên $\Pr[D(r) = 1] \le 2^{n-\ell}$. Lợi thế ít nhất $1 - 2^{n - \ell} \ge 1 - 1/2$.
</div>

Bộ phân biệt này cần duyệt $2^n$ hạt giống, nên không chạy trong thời gian đa thức. Mệnh đề 1 cho thấy PRG chỉ có thể an toàn theo nghĩa tính toán, và cũng giải thích lại Bài 02.04: khoá ngắn không thể cho bí mật hoàn hảo.

## Phép thử thống kê không đủ

Các bộ phép thử như NIST SP 800-22 kiểm tra những tính chất mà chuỗi ngẫu nhiên có: số bit 0 và 1 gần bằng nhau, độ dài các đoạn lặp hợp lý, và nhiều tính chất khác. Mỗi phép thử là một bộ phân biệt cụ thể. Vượt qua một danh sách cố định các phép thử không có nghĩa là vượt qua **mọi** bộ phân biệt hiệu quả.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (LFSR).** Thanh ghi dịch phản hồi tuyến tính độ dài $L$ sinh dãy bit theo hồi quy tuyến tính trên $\mathrm{GF}(2)$:

$x_{i+L} = c_1 x_{i+L-1} \oplus c_2 x_{i+L-2} \oplus \dots \oplus c_L x_i.$

**Độ phức tạp tuyến tính** của một chuỗi là độ dài LFSR ngắn nhất sinh ra nó.
</div>

Thuật toán Berlekamp–Massey (Massey 1969) tìm độ phức tạp tuyến tính $L$ và hồi quy tương ứng của một chuỗi dài $N$ trong thời gian $O(N^2)$; với chuỗi do LFSR độ dài $L$ sinh ra, $2L$ bit là đủ. Chuỗi ngẫu nhiên dài $N$ có độ phức tạp tuyến tính khoảng $N/2$.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (lab).** LFSR 16 bit với đa thức $x^{16} + x^{14} + x^{13} + x^{11} + 1$ (chu kỳ cực đại $2^{16} - 1$), sinh 1000 bit:

| Chuỗi 1000 bit | p-value phép thử tần suất | Độ phức tạp tuyến tính |
|---|---|---|
| LFSR 16 bit | 0,487 (đạt) | 16 |
| Ngẫu nhiên | 0,343 (đạt) | 497 |

Cả hai đều đạt phép thử tần suất (ngưỡng thường dùng là $p \ge 0{,}01$). Nhưng bộ phân biệt "trả 1 khi độ phức tạp tuyến tính không quá 20" trên chuỗi 64 bit có lợi thế $1{,}0$ trong lab: LFSR luôn cho 16, chuỗi ngẫu nhiên 64 bit gần như luôn cho khoảng 32. Hơn nữa, từ 32 bit đầu ra, Berlekamp–Massey cho lại hồi quy và trạng thái, nên đoán được mọi bit tiếp theo.
</div>

~~~python
import random
from lab03_prg_distinguisher import uniform, g_lfsr, monobit_pvalue, berlekamp_massey

rng = random.Random(1)
s = g_lfsr(uniform(16, rng), 1000)
print(round(monobit_pvalue(s), 3), berlekamp_massey(s))   # 0.487 16
~~~

## Không đoán được bit kế tiếp

Một cách nhìn khác về giả ngẫu nhiên là không đoán được: thấy $i$ bit đầu, không đoán được bit thứ $i+1$ tốt hơn tung đồng xu.

<div class="textbook-theorem" markdown="1">
**Định lý 1 (Yao 1982).** $G$ là PRG khi và chỉ khi với mọi $i$ và mọi thuật toán PPT $P$, $\Pr[P(G(s)_{1..i}) = G(s)_{i+1}] \le \tfrac12 + \mathsf{negl}(n)$.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo một chiều.** Nếu $P$ đoán bit $i+1$ với xác suất $\tfrac12 + \delta$, xây $D(x)$: chạy $P$ trên $x_{1..i}$, trả 1 nếu đoán đúng $x_{i+1}$. Trên $G(s)$, $D$ trả 1 với xác suất $\tfrac12 + \delta$; trên chuỗi ngẫu nhiên, $x_{i+1}$ độc lập với $x_{1..i}$ nên xác suất là đúng $\tfrac12$. Lợi thế của $D$ là $\delta$. Chiều ngược lại dùng lập luận lai (Bài 03.04).
</div>

LFSR vi phạm Định lý 1 theo cách rõ nhất: sau $2L$ bit, mọi bit kế tiếp đều đoán đúng với xác suất 1.

## One-time pad giả ngẫu nhiên

<div class="textbook-definition" markdown="1">
**Định nghĩa 3.** Cho PRG $G$ giãn $n$ bit thành $\ell(n)$ bit. Hệ mã $\Pi_G$: khoá $k$ đều trên $\{0,1\}^n$; mã hoá thông điệp $m \in \{0,1\}^{\ell(n)}$ bằng $c = G(k) \oplus m$; giải mã $m = G(k) \oplus c$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Nếu $G$ là PRG thì $\Pi_G$ an toàn trước kẻ nghe lén: với mọi kẻ tấn công PPT $\mathcal{A}$, $\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1] \le \tfrac12 + \mathsf{negl}(n)$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (rút gọn).** Cho $\mathcal{A}$ bất kỳ. Xây bộ phân biệt $D$ nhận chuỗi $w$ dài $\ell(n)$:

1. chạy $\mathcal{A}$ để nhận $m_0, m_1$;
2. chọn $b$ đều, đưa $c = w \oplus m_b$ cho $\mathcal{A}$, nhận $b'$;
3. trả 1 nếu $b' = b$.

Nếu $w = G(k)$ với $k$ đều, $\mathcal{A}$ thấy đúng thí nghiệm $\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G}$, nên $\Pr[D(G(k)) = 1] = \Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1]$.

Nếu $w = r$ đều, $\mathcal{A}$ thấy đúng thí nghiệm với one-time pad, có bí mật hoàn hảo (Bài 02.03), nên $\Pr[D(r) = 1] = \tfrac12$ (Định lý 1 của Bài 02.02).

$D$ chạy trong thời gian đa thức vì $\mathcal{A}$ như vậy. Do $G$ là PRG,

$\Pr[\mathsf{PrivK}^{\mathsf{eav}}_{\mathcal{A}, \Pi_G} = 1] - \tfrac12 = \Pr[D(G(k)) = 1] - \Pr[D(r) = 1] \le \mathsf{negl}(n).$
</div>

Đây là chứng minh rút gọn đầu tiên của khoá học: một kẻ phá hệ mã được biến thành một kẻ phá PRG. Bài 03.04 trình bày kỹ thuật này một cách tổng quát. Lưu ý $\Pi_G$ vẫn chỉ an toàn cho **một** thông điệp mỗi khoá: dùng lại $k$ thì $G(k)$ lặp lại và ta quay về two-time pad. Mã dòng (Chương 04) giải quyết điều này bằng nonce.

## Bài tập

**Bài tập 1.** Cho PRG $G$ giãn $n$ thành $2n$ bit. Hàm $G'(s) = G(s) \,\|\, G(s)$ có phải PRG không?

<details>
<summary>Đáp án</summary>

Không. Bộ phân biệt kiểm tra nửa đầu bằng nửa sau: với $G'$ luôn đúng, với chuỗi ngẫu nhiên $4n$ bit đúng với xác suất $2^{-2n}$. Lợi thế $1 - 2^{-2n}$.

</details>

**Bài tập 2.** Cho PRG $G$ giãn $n$ thành $n + 1$ bit. $G'(s) = G(s)$ với bit đầu bị lật có phải PRG không?

<details>
<summary>Đáp án</summary>

Có. Nếu $D'$ phân biệt $G'$ với ngẫu nhiên, thì $D(x)$ = "lật bit đầu của $x$ rồi chạy $D'$" phân biệt $G$ với ngẫu nhiên với cùng lợi thế, vì lật một bit giữ nguyên phân phối đều.

</details>

**Bài tập 3.** Một LFSR độ dài $L = 64$ được dùng làm dòng khoá. Cần biết bao nhiêu bit bản rõ để khôi phục toàn bộ dòng khoá?

<details>
<summary>Đáp án</summary>

$2L = 128$ bit bản rõ đã biết cho 128 bit dòng khoá liên tiếp (XOR bản rõ với bản mã), đủ để Berlekamp–Massey tìm hồi quy, rồi sinh mọi bit tiếp theo.

</details>

**Bài tập 4.** Vì sao trong chứng minh Định lý 2, bộ phân biệt $D$ phải tự chọn $b$ ngẫu nhiên?

<details>
<summary>Đáp án</summary>

Để $\mathcal{A}$ thấy đúng phân phối của thí nghiệm $\mathsf{PrivK}^{\mathsf{eav}}$, trong đó $b$ đều. $D$ biết $b$ nên kiểm tra được $\mathcal{A}$ thắng hay không; chính sự khác biệt về tỷ lệ thắng giữa hai trường hợp $w$ là lợi thế của $D$.

</details>

## Tóm tắt

- PRG: giãn hạt giống ngắn thành chuỗi dài mà không bộ phân biệt PPT nào phân biệt được với ngẫu nhiên.
- Kẻ không giới hạn luôn phân biệt được, nên an toàn của PRG chỉ có nghĩa tính toán.
- Vượt phép thử thống kê không đủ: LFSR đạt phép thử tần suất nhưng bị Berlekamp–Massey phá hoàn toàn.
- PRG an toàn thì $c = G(k) \oplus m$ an toàn trước kẻ nghe lén, chứng minh bằng rút gọn về PRG.

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chương 3.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản trực tuyến, chương 3.
- A. C. Yao. "Theory and Applications of Trapdoor Functions". FOCS 1982.
- J. L. Massey. "Shift-Register Synthesis and BCH Decoding". *IEEE Transactions on Information Theory* 15(1), 1969.
- NIST SP 800-22 Rev. 1a. *A Statistical Test Suite for Random and Pseudorandom Number Generators for Cryptographic Applications*, 2010.

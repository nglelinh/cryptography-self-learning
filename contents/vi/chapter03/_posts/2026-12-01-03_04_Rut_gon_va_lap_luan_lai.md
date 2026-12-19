---
layout: post
title: "Chứng minh bằng rút gọn và lập luận lai"
chapter: '03'
order: 4
lang: vi
categories:
- chapter03
excerpt: "Hai kỹ thuật chứng minh của mật mã hiện đại: rút gọn biến kẻ phá hệ thống thành kẻ phá thành phần; lập luận lai đi qua một chuỗi phân phối trung gian, mất một hệ số bằng số bước; áp dụng cho nhiều mẫu PRG và kéo dài đầu ra PRG."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- viết một chứng minh rút gọn theo khuôn mẫu chuẩn và theo dõi thời gian chạy, lợi thế;
- phát biểu và chứng minh bổ đề lai;
- chứng minh $q$ mẫu độc lập của một PRG không phân biệt được với $q$ chuỗi ngẫu nhiên, với mất mát hệ số $q$;
- chứng minh PRG giãn 1 bit cho ra PRG giãn tuỳ ý;
- đọc ý nghĩa cụ thể của "mất mát an toàn" khi chọn tham số.

</div>

## Bài toán mở đầu

Trong mật mã hiện đại, ta hiếm khi chứng minh tuyệt đối được một thuật toán là \"không thể phá\". Thay vào đó, ta chứng minh một mệnh đề điều kiện sắc bén hơn nhiều: *nếu có ai phá được giao thức $\Pi$, ta có thể biến chính kẻ tấn công đó thành hộp đen để phá nguyên thuỷ nền tảng $P$*.

**Câu hỏi:** Khuôn mẫu chứng minh **rút gọn** (reduction) và **lập luận lai** (hybrid argument) hoạt động như thế nào, và vì sao hệ số mất mát an toàn (security loss) trong phép rút gọn lại ảnh hưởng trực tiếp tới việc chọn kích thước khoá thực tế?

## Trực giác và Khám phá

Chứng minh rút gọn giống như bắc một chiếc cầu phản chứng: thay vì tự mình giải bài toán khó, ta đóng gói kẻ tấn công $\mathcal{A}$ vào trong một chương trình bao bọc $\mathcal{B}$ để phá giả thiết gốc. Khi giao thức dùng $q$ bản sao của PRG hay PRF, lập luận lai thay thế từng bản sao một từ thế giới thật sang thế giới lý tưởng qua một chuỗi trò chơi trung gian $H_0, H_1, \dots, H_q$, sao cho hai trò chơi kề nhau $H_{i-1}$ và $H_i$ chỉ khác nhau đúng một lần gọi nguyên thuỷ.

## Định nghĩa và Kết quả chính

### Khuôn mẫu rút gọn

Ta không chứng minh được PRG hay PRF tồn tại (Bài 03.01). Thay vào đó, ta chứng minh các mệnh đề dạng: **nếu** thành phần $P$ an toàn **thì** hệ thống $\Pi$ dựng từ $P$ an toàn. Cách chứng minh là phản chứng có tính xây dựng.

<div class="textbook-statement" markdown="1">
**Khuôn mẫu.** Giả sử có kẻ tấn công $\mathcal{A}$ phá $\Pi$ với lợi thế $\varepsilon$ trong thời gian $t$.

1. Xây thuật toán $\mathcal{B}$ dùng $\mathcal{A}$ như hộp đen, tấn công $P$.
2. $\mathcal{B}$ mô phỏng cho $\mathcal{A}$ môi trường của $\Pi$, dùng thử thách mà $\mathcal{B}$ nhận về $P$.
3. Chỉ ra: khi thử thách là "thật", $\mathcal{A}$ thấy đúng thí nghiệm của $\Pi$; khi thử thách là "ngẫu nhiên", $\mathcal{A}$ thấy một thí nghiệm mà nó không thể thắng quá $\tfrac12$.
4. Kết luận: $\mathcal{B}$ có lợi thế ít nhất $\varepsilon / L$ trong thời gian $t + t'$, với $L$ là **mất mát** (thường là đa thức) và $t'$ là thời gian mô phỏng.

Nếu $P$ an toàn thì $\varepsilon / L$ phải không đáng kể, nên $\varepsilon$ cũng vậy (Mệnh đề 1 của Bài 03.01).
</div>

Chứng minh Định lý 2 của Bài 03.02 (one-time pad giả ngẫu nhiên) là một ví dụ với $L = 1$.

### Bổ đề lai

Nhiều chứng minh cần đi từ phân phối "thật" sang phân phối "lý tưởng" qua nhiều bước nhỏ, mỗi bước chỉ thay một thành phần.

<div class="textbook-theorem" markdown="1">
**Bổ đề 1 (Lai).** Cho các phân phối $H_0, H_1, \dots, H_q$ và bộ phân biệt $D$. Đặt $p_i = \Pr[D(H_i) = 1]$. Khi đó:

1. $\lvert p_0 - p_q \rvert \le \sum_{i=1}^{q} \lvert p_{i-1} - p_i \rvert$;
2. nếu $\lvert p_0 - p_q \rvert = \delta$, thì chọn $i$ đều trong $\{1, \dots, q\}$ cho $\mathbb{E}_i[p_{i-1} - p_i] = (p_0 - p_q)/q$, nên tồn tại $i$ với $\lvert p_{i-1} - p_i \rvert \ge \delta / q$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** $p_0 - p_q = \sum_{i=1}^{q} (p_{i-1} - p_i)$ (tổng lồng nhau). (1) là bất đẳng thức tam giác. (2): trung bình của $q$ số hạng là $(p_0 - p_q)/q$, nên ít nhất một số hạng có trị tuyệt đối không nhỏ hơn $\lvert p_0 - p_q \rvert / q$.
</div>

Điểm then chốt của (2): bộ phân biệt không cần biết $i$ nào tốt; chọn $i$ ngẫu nhiên là đủ để có lợi thế trung bình $\delta / q$.

## Ví dụ minh hoạ và Tính toán

### Áp dụng 1: nhiều mẫu của PRG

<div class="textbook-theorem" markdown="1">
**Định lý 1.** Nếu $G$ là PRG thì với mọi đa thức $q$, phân phối $(G(s_1), \dots, G(s_q))$ với các $s_i$ đều và độc lập không phân biệt được với $(r_1, \dots, r_q)$ đều. Cụ thể, nếu mọi bộ phân biệt chạy trong thời gian $t$ có lợi thế không quá $\varepsilon$ với một mẫu, thì mọi bộ phân biệt chạy trong thời gian khoảng $t$ có lợi thế không quá $q \varepsilon$ với $q$ mẫu.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Định nghĩa $H_i = (r_1, \dots, r_i, G(s_{i+1}), \dots, G(s_q))$: $i$ mẫu đầu ngẫu nhiên, phần còn lại từ $G$. Vậy $H_0$ là phân phối "thật", $H_q$ là phân phối "lý tưởng". Giả sử $D$ phân biệt $H_0$ với $H_q$ với lợi thế $\delta$.

Xây $D'$ nhận một chuỗi $w$: chọn $i$ đều trong $\{1, \dots, q\}$, tự sinh $r_1, \dots, r_{i-1}$ ngẫu nhiên và $G(s_{i+1}), \dots, G(s_q)$ (nó biết $G$ và tự chọn hạt giống), đặt $w$ ở vị trí $i$, chạy $D$. Nếu $w = G(s)$, $D$ thấy đúng $H_{i-1}$; nếu $w$ ngẫu nhiên, $D$ thấy đúng $H_i$. Theo Bổ đề 1(2), lợi thế của $D'$ là $\delta / q$. Vì lợi thế đó không quá $\varepsilon$, ta có $\delta \le q\varepsilon$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1 (lab).** Một PRG "rò rỉ" cho mẫu 16 bit mà bit cuối bằng chẵn lẻ phần đầu với xác suất $2\varepsilon$, ngẫu nhiên với xác suất còn lại. Bộ phân biệt một mẫu (kiểm tra chẵn lẻ) có lợi thế đúng $\varepsilon = 0{,}05$. Với $q$ mẫu, bộ phân biệt "đa số" trả 1 khi quá nửa số mẫu khớp chẵn lẻ:

| $$q$$ | 1 | 4 | 16 | 64 |
|---|---|---|---|---|
| Lợi thế mô phỏng (20 000 lần) | 0,054 | 0,072 | 0,150 | 0,285 |
| Lợi thế chính xác | 0,050 | 0,075 | 0,154 | 0,288 |
| Cận lai $$q\varepsilon$$ | 0,05 | 0,2 | 0,8 | 3,2 |

Lợi thế tăng theo $q$ nhưng chậm hơn nhiều so với cận $q\varepsilon$ (ở đây tăng cỡ $\varepsilon\sqrt{q}$). Cận lai là cận trên an toàn: nó đúng cho **mọi** bộ phân biệt, kể cả những bộ tốt hơn bộ đa số.
</div>

~~~python
from lab03_prg_distinguisher import multi_sample_advantage_exact
print([round(multi_sample_advantage_exact(q, 0.05), 3) for q in (1, 4, 16, 64)])
# [0.05, 0.075, 0.154, 0.288]
~~~

### Áp dụng 2: kéo dài đầu ra của PRG

<div class="textbook-theorem" markdown="1">
**Định lý 2.** Cho PRG $G : \{0,1\}^n \to \{0,1\}^{n+1}$. Với đa thức $p$, định nghĩa $G^{(p)}(s)$: đặt $s_0 = s$; với $i = 1, \dots, p$, viết $G(s_{i-1}) = s_i \,\|\, b_i$ ($s_i$ dài $n$ bit, $b_i$ là 1 bit); trả về $b_1 b_2 \dots b_p$. Khi đó $G^{(p)}$ là PRG giãn $n$ bit thành $p$ bit.
</div>

<div class="textbook-proof" markdown="1">
**Phác thảo chứng minh.** Phân phối lai $H_j$: $j$ bit đầu ngẫu nhiên thật, trạng thái $s_j$ ngẫu nhiên đều, phần còn lại sinh từ $s_j$ như trong $G^{(p)}$. $H_0$ là $G^{(p)}(s)$; $H_p$ là $p$ bit ngẫu nhiên. $H_{j-1}$ và $H_j$ chỉ khác nhau ở một lần gọi $G$: trong $H_{j-1}$, cặp $(s_j, b_j) = G(s_{j-1})$ với $s_{j-1}$ đều; trong $H_j$, cặp đó là $n+1$ bit đều. Bộ phân biệt cho $H_{j-1}, H_j$ cho ra bộ phân biệt cho $G$. Theo Bổ đề 1, lợi thế tổng không quá $p$ lần lợi thế với $G$.
</div>

Định lý 2 cho thấy giãn 1 bit là đủ: mọi hệ số giãn đa thức đều đạt được. Đây cũng là cấu trúc của các mã dòng có trạng thái: cập nhật trạng thái và xuất một phần ở mỗi bước (Chương 04).

## Ứng dụng

### Ý nghĩa cụ thể của mất mát

<div class="textbook-statement" markdown="1">
**Mất mát an toàn.** Một rút gọn với mất mát $L$ nói: lợi thế với hệ thống không quá $L$ lần lợi thế với thành phần. Muốn hệ thống đạt $2^{-64}$ khi $L = q = 2^{30}$ (chẳng hạn $2^{30}$ phiên), thành phần phải đạt $2^{-94}$. Vì vậy các tiêu chuẩn thường để dư địa lớn (khoá 128 hoặc 256 bit) và giới hạn lượng dữ liệu mã hoá dưới một khoá.
</div>

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Trong một lập luận lai gồm $q = 2^{20}$ bước ($H_0, H_1, \dots, H_q$), biết lợi thế phân biệt giữa mỗi cặp kề nhau $H_{i-1}$ và $H_i$ bị chặn trên bởi $\varepsilon_{\mathrm{PRG}} = 2^{-80}$. Dùng bất đẳng thức tam giác (Bổ đề lai), chặn trên lợi thế phân biệt giữa $H_0$ và $H_q$.

<details markdown="1">
<summary>Đáp án</summary>

$\lvert \Pr[D(H_0)=1] - \Pr[D(H_q)=1] \rvert \le \sum_{i=1}^q \lvert \Pr[D(H_{i-1})=1] - \Pr[D(H_i)=1] \rvert \le q \cdot \varepsilon_{\mathrm{PRG}} = 2^{20} \cdot 2^{-80} = 2^{-60}$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong một chứng minh rút gọn từ bài toán nền $P$ sang giao thức $\Pi$, chiều của phép rút gọn đúng phải là: \"giả sử có $\mathcal{A}$ phá $\Pi$ $\Rightarrow$ dựng $\mathcal{B}$ phá $P$\", hay ngược lại? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Phải là **\"giả sử có $\mathcal{A}$ phá $\Pi$ $\Rightarrow$ dựng $\mathcal{B}$ phá $P$\"**. Theo phép phản đảo, điều đó tương đương với: \"nếu không ai phá được $P$ (giả thiết an toàn) thì không ai phá được $\Pi$\". Nếu làm chiều ngược lại, ta chỉ chứng minh được điều tầm thường là $P$ khó khi $\Pi$ khó!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Cho $G : \{0, 1\}^n \to \{0, 1\}^{n+1}$ là một PRG giãn thêm 1 bit. Bằng lập luận lai $k$ bước trên sơ đồ Blum–Micali (lặp $k$ lần để giãn từ $n$ bit lên $n + k$ bit), giải thích tại sao lợi thế phá PRG giãn $k$ bit bị chặn bởi $k \cdot \varepsilon_G$.

<details markdown="1">
<summary>Đáp án</summary>

Xây chuỗi phân phối lai $H_0, H_1, \dots, H_k$ trong đó $H_i$ thay $i$ bit đầu ra đầu tiên bằng bit ngẫu nhiên thật và thay trạng thái hiện tại bằng hạt giống ngẫu nhiên đều $s_i \leftarrow \{0, 1\}^n$, rồi chạy tiếp $k - i$ bước còn lại. Hai bước kề nhau $H_{i-1}$ và $H_i$ chỉ khác nhau đúng một lần thay thế đầu ra của $G(s_{i-1})$ bằng chuỗi ngẫu nhiên đều độ dài $n+1$. Do đó khoảng cách giữa $H_{i-1}$ và $H_i$ không vượt quá $\varepsilon_G$, và tổng sai khác giữa $H_0$ (đầu ra thật) và $H_k$ (ngẫu nhiên đều) bị chặn bởi $k \cdot \varepsilon_G$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Một chứng minh rút gọn có hệ số mất mát lỏng (loose reduction) là $q^2$ (với $q = 2^{30}$ người dùng), còn một chứng minh khác có rút gọn chặt (tight reduction) với hệ số mất mát bằng $1$. Để đảm bảo mức an toàn cụ thể 128 bit cho hệ thống, kích thước khoá trong hai trường hợp khác nhau thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Với rút gọn chặt (mất mát $1$), chỉ cần nguyên thuỷ nền mạnh $128$ bit là đủ. Với mất mát $q^2 = 2^{60}$, để biên $q^2 \varepsilon \le 2^{-128}$ thì nguyên thuỷ nền phải chịu được mức $\varepsilon \le 2^{-188}$ (tức phải tăng kích thước khoá lên cỡ $192$–$256$ bit nếu muốn bám chặt biên chứng minh).

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu vì sao trong thiết kế các chữ ký số và giao thức trao đổi khoá hiện đại (như Ed25519 và TLS 1.3), các nhà mật mã học đặc biệt tìm kiếm **chứng minh rút gọn chặt (tight security proofs)** cho trường hợp đa người dùng (multi-user security).

**Luyện tập thêm.**

**Bài tập 1.** Viết rõ vì sao trong chứng minh Định lý 1, $D'$ chạy trong thời gian đa thức.

<details markdown="1">
<summary>Đáp án</summary>

$D'$ sinh nhiều nhất $q - 1$ chuỗi (mỗi chuỗi tốn thời gian đa thức: lấy ngẫu nhiên hoặc tính $G$), rồi chạy $D$ một lần. $q$ là đa thức và $D$ chạy trong thời gian đa thức, nên tổng là đa thức.

</details>

**Bài tập 2.** Cho PRG $G$ giãn $n$ thành $2n$ bit. Chứng minh $G'(s) = G(G_0(s)) \,\|\, G_1(s)$ (với $G(s) = G_0(s) \,\|\, G_1(s)$) là PRG giãn $n$ thành $3n$ bit.

<details markdown="1">
<summary>Đáp án</summary>

Ba phân phối: $H_0 = G'(s)$; $H_1 = G(u) \,\|\, v$ với $(u, v)$ đều $2n$ bit; $H_2$ đều $3n$ bit. $H_0$ và $H_1$ chỉ khác ở chỗ thay $G(s)$ bằng chuỗi đều: bộ phân biệt chúng cho bộ phân biệt $G$ (tính $G$ trên nửa đầu của thử thách). $H_1$ và $H_2$ khác ở chỗ thay $G(u)$ bằng chuỗi đều, cũng cho bộ phân biệt $G$. Lợi thế tổng không quá $2\varepsilon$.

</details>

**Bài tập 3.** Trong Ví dụ 1, vì sao bộ phân biệt đa số không đạt cận $q\varepsilon$?

<details markdown="1">
<summary>Đáp án</summary>

Số mẫu khớp chẵn lẻ là $\mathrm{Binomial}(q, \tfrac12 + \varepsilon)$ so với $\mathrm{Binomial}(q, \tfrac12)$. Hai phân phối có trung bình cách nhau $q\varepsilon$ nhưng độ lệch chuẩn cỡ $\sqrt{q}/2$, nên khả năng tách chúng tăng cỡ $\varepsilon\sqrt{q}$, không phải $q\varepsilon$. Cận lai không biết cấu trúc này nên lỏng hơn.

</details>

**Bài tập 4.** Một bước lai trong Định lý 2 dùng giả thiết gì về $s_{j-1}$? Điều gì xảy ra nếu $s_{j-1}$ không đều?

<details markdown="1">
<summary>Đáp án</summary>

Cần $s_{j-1}$ đều và không bị lộ cho bộ phân biệt (trong $H_{j-1}$ nó là hạt giống mới đều). Nếu nó không đều, giả thiết PRG không áp dụng được cho lần gọi $G(s_{j-1})$, và bước lai gãy. Vì thế trong mã dòng, lộ trạng thái nội bộ phá hết an toàn của phần đầu ra phía sau.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Rút gọn: biến kẻ phá hệ thống thành kẻ phá thành phần; theo dõi thời gian và mất mát.
- Bổ đề lai: lợi thế qua $q$ bước không quá tổng lợi thế từng bước; chọn bước ngẫu nhiên cho lợi thế $\delta / q$.
- $q$ mẫu PRG mất hệ số $q$; PRG giãn 1 bit kéo dài được thành giãn tuỳ ý.
- Mất mát là cụ thể: nó quyết định độ dài khoá và lượng dữ liệu cho phép mỗi khoá.

</div>

## Tài liệu tham khảo

- J. Katz, Y. Lindell. *Introduction to Modern Cryptography*, 3rd ed., CRC Press, 2020, chương 3 và 8.
- D. Boneh, V. Shoup. *A Graduate Course in Applied Cryptography*, bản trực tuyến, chương 3.
- O. Goldreich. *Foundations of Cryptography, Volume 1: Basic Tools*, Cambridge University Press, 2001, chương 3.
- M. Bellare, P. Rogaway. "The Security of Triple Encryption and a Framework for Code-Based Game-Playing Proofs". EUROCRYPT 2006.

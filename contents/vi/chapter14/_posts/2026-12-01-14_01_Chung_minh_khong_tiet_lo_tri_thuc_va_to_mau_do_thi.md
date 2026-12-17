---
layout: post
title: "Chứng minh không tiết lộ tri thức và tô màu đồ thị"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
excerpt: "Ba tính chất nền tảng của chứng minh không tiết lộ tri thức (đầy đủ, đúng đắn, không tiết lộ), bộ mô phỏng và giao thức 3-tô màu đồ thị."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu chính xác ba tính chất **đầy đủ (completeness)**, **đúng đắn (soundness)** và **không tiết lộ tri thức (zero-knowledge)**;
- giải thích ý tưởng chứng minh không tiết lộ thông qua **bộ mô phỏng (simulator)**;
- phân tích giao thức tương tác cho bài toán **3-tô màu đồ thị** và cách khuếch đại độ đúng đắn.

</div>

## Bài toán mở đầu

Alice muốn thuyết phục Bob rằng cô biết cách tô màu $3$ màu cho một bản đồ gồm $100$ đỉnh sao cho hai đỉnh kề nhau không cùng màu. Nếu Alice gửi thẳng bảng màu, Bob sẽ biết bí mật và có thể chứng minh lại cho người thứ ba. Làm sao để Alice khiến Bob tin chắc $99{,}999\%$ rằng cô thực sự có lời giải mà Bob lại không học được bất kỳ thông tin nào về cách tô màu đó?

## Trực giác và Khám phá

Bí quyết là **cam kết trước, ngẫu nhiên hoá sau**. Mỗi vòng lặp, Alice tráo đổi ngẫu nhiên nhãn của $3$ màu (ví dụ đỏ $\mapsto$ xanh, xanh $\mapsto$ vàng, vàng $\mapsto$ đỏ), khoá kín màu của từng đỉnh trong các chiếc hộp cam kết rồi đặt lên bàn. Bob chỉ được chọn **một cạnh** $e = (u, v)$ bất kỳ và yêu cầu Alice mở đúng hai hộp $u$ và $v$.

Vì Alice đã tráo màu ngẫu nhiên, cặp màu Bob nhìn thấy luôn là một cặp ngẫu nhiên gồm hai màu phân biệt trong tập $\{1, 2, 3\}$ — Bob hoàn toàn không biết đó là màu gốc nào. Ngược lại, nếu Alice gian lận (tô ít nhất một cạnh bị trùng màu), cô có xác suất bị bắt là ít nhất $1/|E|$ trong mỗi vòng.

## Định nghĩa và Kết quả chính

Một hệ chứng minh tương tác $(P, V)$ cho ngôn ngữ $L \in \mathrm{NP}$ với nhân chứng $w$ gồm ba tính chất:

1. **Đầy đủ (Completeness):** nếu $x \in L$ và $P$ giữ nhân chứng hợp lệ $w$, thì $\Pr[\langle P(w), V \rangle(x) = 1] = 1$.
2. **Đúng đắn (Soundness):** nếu $x \notin L$, với mọi kẻ chứng minh $P^*$, xác suất Bob chấp nhận $\Pr[\langle P^*, V \rangle(x) = 1]$ không đáng kể (hoặc bị chặn bởi $\varepsilon < 1$ và giảm còn $\varepsilon^t$ sau $t$ vòng độc lập).
3. **Không tiết lộ tri thức (Zero-Knowledge):** tồn tại thuật toán đa thức ngẫu nhiên **bộ mô phỏng** $S$ không hề biết $w$, sao cho phân phối bản ghi $S(x)$ không thể phân biệt được (hoàn hảo, thống kê, hoặc tính toán) với phân phối tương tác thực $\mathrm{View}_V\langle P(w), V \rangle(x)$.

Với **giao thức 3-tô màu đồ thị** trên $G = (V, E)$:

- Mỗi vòng, $P$ chọn hoán vị ngẫu nhiên $\pi \in S_3$ và gửi cam kết $c_i = \mathrm{Com}(\pi(\mathrm{col}(i)); r_i)$ cho mọi $i \in V$.
- $V$ chọn đều một cạnh $(u, v) \in E$.
- $P$ mở $c_u, c_v$; $V$ chấp nhận nếu hai mở cam kết hợp lệ và hai màu khác nhau.

Sau $t = k \cdot |E|$ vòng độc lập, nếu $G$ không tô được $3$ màu, xác suất $P^*$ lừa trót lọt $V$ giảm xuống còn:

$$\left(1 - \frac{1}{|E|}\right)^{k|E|} \le e^{-k}.$$

Tính không tiết lộ dựa vào tính **che giấu (hiding)** của cam kết: bộ mô phỏng $S$ chọn trước một cạnh $(u, v)$, đặt màu ngẫu nhiên khác nhau cho $u, v$ và đặt màu giả (ví dụ $0$) cho mọi đỉnh còn lại. Nếu $V$ hỏi đúng $(u, v)$ (xác suất $1/|E|$) thì $S$ xuất bản ghi; ngược lại $S$ **tua lại (rewind)** và thử lại.

## Ví dụ minh hoạ và Tính toán

Xét đồ thị $G$ có $|E| = 12$ cạnh. Nếu muốn xác suất gian lận không quá $2^{-40} \approx e^{-27{,}73}$, ta chọn số vòng lặp $t$ thoả $e^{-t/|E|} \le 2^{-40}$, tức:

$$t \ge 12 \cdot 40 \cdot \ln 2 \approx 332{,}7 \implies t = 333 \text{ vòng}.$$

Với một lần hỏi cạnh $(u, v)$, nếu dùng hàm cam kết $\mathrm{Com}(m; r)$ ẩn hoàn toàn, bảng màu gốc $(R, G, B)$ khi bị hoán vị bởi $\pi \in S_3$ sinh ra $6$ cặp màu khác nhau với xác suất đều $1/6$, không phụ thuộc vào bảng màu gốc của đồ thị.

## Ứng dụng

Vì bài toán 3-tô màu là **NP-đầy đủ**, theo định lý Goldreich–Micali–Wigderson (1986), mọi mệnh đề trong $\mathrm{NP}$ đều có chứng minh không tiết lộ tri thức thông qua quy giảm sang 3-tô màu. Dù chi phí quy giảm trong thực tế khá lớn, đây là nền móng lý thuyết trực tiếp cho xác thực danh tính, bằng chứng khả năng thanh toán và các giao thức chống gian lận hiện đại.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Với đồ thị có $|E| = 20$ cạnh, cần tối thiểu bao nhiêu vòng lặp độc lập của giao thức 3-tô màu để xác suất gian lận nhỏ hơn $e^{-10}$?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Ta cần $(1 - 1/20)^t \le e^{-t/20} \le e^{-10}$, suy ra $t \ge 20 \cdot 10 = 200$ vòng (chính xác hơn, $t \ge -10/\ln(0{,}95) \approx 194{,}96$, nên cần tối thiểu $195$ vòng).
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích vì sao tính chất **ràng buộc (binding)** của hàm cam kết $\mathrm{Com}$ là bắt buộc để bảo vệ tính đúng đắn (soundness) của giao thức 3-tô màu.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Nếu cam kết không ràng buộc, Alice có thể gửi một cam kết giả rồi đợi Bob chọn cạnh $(u, v)$ mới mở ra hai màu khác nhau tuỳ ý. Khi đó cô lừa được Bob với xác suất $1$ dù đồ thị không hề $3$-tô màu được.
</details>

### Bậc 3: Phân tích

Nếu Bob **không** chọn cạnh ngẫu nhiên mà Alice biết trước cạnh nào Bob sẽ chọn, chuyện gì xảy ra với tính đúng đắn? Nếu cam kết chỉ có tính che giấu **tính toán** (không phải hoàn hảo), loại zero-knowledge nào đạt được?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Nếu Alice đoán trước cạnh $(u, v)$, cô chỉ cần tô đúng $2$ đỉnh $u, v$ bằng hai màu khác nhau rồi tô tuỳ ý phần còn lại, vượt qua kiểm tra với xác suất $1$. Với cam kết che giấu tính toán, giao thức chỉ đạt **computational zero-knowledge**.
</details>

### Bậc 4: Lập trình / Thực hành

Viết đoạn mã Python ngắn mô phỏng $1000$ vòng kiểm tra của giao thức 3-tô màu trên đồ thị vòng $C_5$ (tô $3$ màu hợp lệ) và đồ thị đầy đủ $K_4$ (không tô được $3$ màu), đo tỉ lệ chấp nhận thực nghiệm của Bob.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Trên $C_5$, mọi cạnh đều có hai màu khác nhau nên tỉ lệ chấp nhận là $100\%$. Trên $K_4$ có $6$ cạnh, nếu tô bằng $3$ màu thì luôn có ít nhất $1$ cạnh trùng màu, nên xác suất chấp nhận mỗi vòng tối đa $5/6 \approx 83{,}3\%$.
</details>

### Bậc 5: Khám phá mở rộng

So sánh **tính không thể phân biệt tính toán**, **thống kê** và **hoàn hảo** trong định nghĩa zero-knowledge. Tại sao người ta thường muốn giao thức chỉ tốn hằng số vòng (constant-round) thay vì $O(|E|)$ vòng?

**Luyện tập thêm.**

1. Tính số lần chạy trung bình của bộ mô phỏng $S$ để sinh đủ $t$ vòng hợp lệ khi $|E| = 10$ và $t = 50$.
2. Chứng minh rằng nếu $G$ chỉ là đồ thị $2$-tô màu (lưỡng phân), một kẻ biết trước có thể kiểm tra ngay điều đó mà không cần ZK nếu ta chỉ bỏ qua bước hoán vị màu.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hệ chứng minh ZK gồm ba trụ cột: **đầy đủ**, **đúng đắn** và **không tiết lộ** (chứng minh qua bộ mô phỏng $S$).
- Giao thức **3-tô màu đồ thị** dùng hoán vị ngẫu nhiên $\pi \in S_3$ và lược đồ cam kết ràng buộc–che giấu để đạt lỗi soundness $(1 - 1/|E|)^t$.
- Nhờ tính NP-đầy đủ của 3-tô màu, mọi bài toán NP về mặt lý thuyết đều có chứng minh không tiết lộ tri thức.

</div>

## Tài liệu tham khảo

- Goldwasser, S., Micali, S., & Rackoff, C. (1985). *The Knowledge Complexity of Interactive Proof-Systems*. STOC.
- Goldreich, O., Micali, S., & Wigderson, A. (1991). *Proofs that Yield Nothing but Their Validity*. Journal of the ACM.
- Boneh, D., & Shoup, V. *A Graduate Course in Applied Cryptography*, Chương về Zero-Knowledge.

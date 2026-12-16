---
layout: post
title: "Ứng dụng hiện đại: Mật mã thị giác và bài toán CAPTCHA"
chapter: '02'
order: 9
lang: vi
categories:
- chapter02
excerpt: "Mật mã thị giác 2-phần theo phép XOR là phiên bản hai chiều của one-time pad; bài học phân tích bí mật hoàn hảo của từng ảnh chia, giới hạn khi cả hai ảnh cùng lộ về máy khách, và các nguyên tắc thiết kế hệ thống CAPTCHA hiện đại."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- biểu diễn mật mã thị giác 2-phần theo phép XOR như một one-time pad hai chiều và chứng minh từng ảnh chia có bí mật hoàn hảo;
- giải thích vì sao khi cả hai ảnh chia cùng có mặt ở phía máy khách, độ tương quan điểm ảnh kề nhau cho phép tìm độ dịch đúng mà không cần nhận diện ngữ nghĩa;
- phát biểu ba khái niệm nền tảng của bài toán CAPTCHA: bất đối xứng nhận thức, bài toán cứng về AI và bất đối xứng kinh tế;
- trình bày bốn trụ cột thiết kế và kiến trúc phòng thủ nhiều tầng (chấm điểm rủi ro, thử thách thích ứng, xác thực phía máy chủ và bằng chứng tính toán) cho hệ thống CAPTCHA hiện đại.

</div>

Ở Bài 02.03, ta thấy one-time pad (OTP) đạt bí mật hoàn hảo nhờ phép XOR với khoá ngẫu nhiên đều. Khi mở rộng ý tưởng đó lên ảnh nhị phân hai chiều, ta thu được **mật mã thị giác** (visual cryptography) — một cấu trúc đẹp về mặt lý thuyết, từng được ứng dụng vào bài toán xác thực người dùng và **CAPTCHA**. Bài này phân tích cả hai mặt: nền tảng toán học của mật mã thị giác, giới hạn của nó trong môi trường thực tế, và cách thiết kế một hệ thống CAPTCHA vững chắc.

## Bài toán mở đầu

Mật mã thị giác 2-phần (visual cryptography) trông như một phép màu của One-Time Pad trong không gian 2D: mỗi ảnh chia riêng lẻ chỉ là nhiễu trắng đen hoàn toàn vô nghĩa, nhưng chồng khít hai ảnh lại thì thông điệp hiện rõ ngay bằng mắt thường. Thế nhưng khi đem cơ chế này lên trình duyệt web làm câu đố CAPTCHA kéo-thả, liệu nó có còn bất khả phá trước bot tự động?

**Câu hỏi:** Mật mã thị giác kế thừa bí mật hoàn hảo của One-Time Pad ở điểm nào, vì sao nó sụp đổ khi cả hai ảnh chia cùng gửi xuống máy khách, và kiến trúc CAPTCHA hiện đại cần kết hợp những trụ cột mật mã và kinh tế nào để chống bot bền vững?

## Trực giác và Khám phá

Tương tự One-Time Pad, bí mật của mật mã thị giác chỉ tồn tại khi kẻ tấn công chỉ thấy **đúng một** ảnh chia. Ngay khi trình duyệt nhận cả hai ảnh $S_1$ và $S_2$ để người dùng kéo ghép, bot chỉ cần duyệt các độ lệch $(\Delta x, \Delta y)$ và đo độ tương quan lân cận của $S_1 \oplus \mathrm{shift}(S_2)$ là tìm ra vị trí khớp chính xác trong vài mili-giây. Để chặn bot thật sự, CAPTCHA hiện đại chuyển cuộc chơi từ che giấu dữ liệu sang **bất đối xứng nhận thức, bằng chứng tính toán (PoW) và xác thực phía máy chủ**.

## Định nghĩa và Kết quả chính

### Mật mã thị giác 2-phần: One-time pad hai chiều

Năm 1994, Moni Naor và Adi Shamir giới thiệu **mật mã thị giác** (visual cryptography): tách một ảnh bí mật thành nhiều ảnh chia (share) trông như nhiễu trắng ngẫu nhiên, sao cho một ảnh chia đơn lẻ không tiết lộ thông tin gì, nhưng khi chồng chúng lên nhau đúng vị trí, mắt người đọc được ảnh gốc ngay lập tức.

Phiên bản đơn giản nhất trên ảnh nhị phân dùng trực tiếp phép XOR từng điểm ảnh, tương đương one-time pad trên lưới $H \times W$ bit.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mật mã thị giác 2-phần theo phép XOR).** Cho ảnh nhị phân gốc $M \in \{0, 1\}^{H \times W}$. Sơ đồ chia bí mật 2-trong-2 (2-out-of-2) hoạt động như sau:

- Sinh ảnh chia thứ nhất $S_1$ chọn đều trên $\{0, 1\}^{H \times W}$ (mỗi điểm ảnh độc lập, bằng $0$ hoặc $1$ với xác suất $1/2$).
- Tính ảnh chia thứ hai $S_2 = S_1 \oplus M$ theo từng điểm ảnh.
- Khôi phục ảnh gốc bằng phép chồng $M = S_1 \oplus S_2$.
</div>

<div class="textbook-theorem" markdown="1">
**Mệnh đề 1 (Bí mật hoàn hảo của từng ảnh chia).** Trong sơ đồ mật mã thị giác 2-phần theo phép XOR, với mọi ảnh gốc $M \in \{0, 1\}^{H \times W}$, mỗi ảnh chia đơn lẻ $S_1$ hoặc $S_2$ đều phân bố đều trên $\{0, 1\}^{H \times W}$ và độc lập với $M$. Do đó, biết riêng $S_1$ hoặc riêng $S_2$ không tiết lộ bất kỳ thông tin nào về $M$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo cách sinh, $S_1$ phân bố đều trên $\{0, 1\}^{H \times W}$ và không phụ thuộc $M$. Với $S_2$, cố định ảnh gốc $M$ và một ảnh bất kỳ $y \in \{0, 1\}^{H \times W}$. Ta có $S_2 = y$ khi và chỉ khi $S_1 = y \oplus M$, là một phần tử duy nhất trong $\{0, 1\}^{H \times W}$. Vì $S_1$ đều,

$\Pr[S_2 = y \mid M] = \Pr[S_1 = y \oplus M] = 2^{-HW},$

không phụ thuộc $M$. Theo Bài 02.02 và Định lý 1 của Bài 02.03, cả $S_1$ lẫn $S_2$ đều đạt bí mật hoàn hảo.
</div>

### Bài toán CAPTCHA và các khái niệm nền tảng

**CAPTCHA** (*Completely Automated Public Turing test to tell Computers and Humans Apart*) được Luis von Ahn, Manuel Blum, Nicholas Hopper và John Langford hình thức hoá năm 2003. Khác với phép thử Turing kinh điển (máy cố thuyết phục người rằng nó là người), CAPTCHA là một **phép thử Turing đảo ngược** (Reverse Turing Test): **máy chủ đóng vai giám khảo** để phân biệt người thật với chương trình tự động (bot).

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ba trụ cột khái niệm của bài toán CAPTCHA).** Một hệ thống CAPTCHA hữu ích dựa trên ba tính chất:

1. **Bất đối xứng nhận thức (Cognitive Asymmetry):** câu đố dễ và nhanh với con người (thường $2\text{--}5$ giây, tỷ lệ vượt qua cao), nhưng khó với phần mềm tự động.
2. **Bài toán cứng về AI (AI-Hard Problem):** việc tự động giải ổn định câu đố đồng nghĩa với việc giải được một bài toán khó về nhận thức thị giác, ngữ nghĩa hoặc suy luận.
3. **Bất đối xứng kinh tế (Economic Asymmetry):** đẩy chi phí phá giải của bot (GPU, thời gian, băng thông, lao động thuê ngoài) cao hơn lợi ích mà bot thu được khi spam hoặc đánh cắp tài khoản: $C_{\text{bot}} > B_{\text{bot}}$.
</div>

Trước sự tiến bộ của học sâu, CAPTCHA đã trải qua bốn thế hệ:

1. **Thế hệ 1 (những năm 2000) — Chữ uốn méo:** thêm nhiễu và biến dạng ký tự; dần bị vượt qua khi mạng nơ-ron tích chập (CNN) và OCR đạt độ chính xác cao hơn cả người.
2. **Thế hệ 2 (những năm 2010) — Chọn ảnh và kéo ghép:** yêu cầu nhận diện vật thể hoặc khớp mảnh ghép; khoảng cách bị thu hẹp bởi các mô hình thị giác và so khớp mẫu.
3. **Thế hệ 3 (từ 2018) — Hành vi vô hình:** chấm điểm rủi ro theo tín hiệu thiết bị, mạng, quỹ đạo chuột và nhịp tương tác; chỉ bật câu đố khi nghi ngờ.
4. **Thế hệ 4 (hiện nay) — Chứng thực tính toán và Privacy Pass:** kết hợp bằng chứng tính toán (Proof of Work) và chứng chỉ ẩn danh (như chuẩn RFC 9576) để giảm phiền hà cho người dùng mà vẫn giữ quyền riêng tư.

## Ví dụ minh hoạ và Tính toán

### Giới hạn thực tế khi cả hai ảnh chia cùng ở phía máy khách

Mệnh đề 1 chỉ đảm bảo an toàn khi kẻ tấn công chỉ thấy **một** ảnh chia. Trong một số cơ chế thử thách trực quan (ví dụ yêu cầu người dùng kéo ảnh chia $S_2$ trượt lên $S_1$ cho đến khi ảnh gốc $M$ hiện ra), trình duyệt phải nhận **cả hai** ảnh $S_1$ và $S_2$. Khi đó, bí mật hoàn hảo không còn áp dụng vì cả bản mã lẫn khoá đều nằm trên máy khách; độ khó lúc này không còn dựa vào entropy khoá nữa mà chỉ phụ thuộc vào không gian độ dịch $(\Delta x, \Delta y)$.

Ảnh gốc $M$ (chữ cái, hình khối, biểu tượng) có **tính mượt không gian** rất cao: hai điểm ảnh kề nhau thường có cùng màu. Ngược lại, ở mọi độ dịch sai $(\Delta x, \Delta y) \neq (0, 0)$, điểm ảnh $S_1(r, c)$ bị XOR với $S_2(r - \Delta y, c - \Delta x)$ vốn dùng một bit khoá độc lập, nên kết quả vẫn là nhiễu trắng với tỷ lệ cặp kề nhau giống màu xấp xỉ $0{,}5$.

<div class="textbook-example" markdown="1">
**Ví dụ 1 (thí nghiệm đồ chơi trên lưới $8 \times 8$).** Xét ảnh nhị phân $M$ kích thước $8 \times 8$ chứa một hình vuông đặc $4 \times 4$ ở chính giữa. Lưới $8 \times 8$ có tổng cộng $8 \cdot 7 + 7 \cdot 8 = 112$ cặp điểm ảnh kề nhau (ngang và dọc). Sinh $S_1$ ngẫu nhiên (hạt giống 42) và $S_2 = S_1 \oplus M$:

| Ảnh / Độ dịch ngang $$\Delta x$$ | Số cặp kề nhau giống màu | Tỷ lệ độ mượt |
|---|---|---|
| Ảnh chia $$S_1$$ đơn lẻ | 59 / 112 | 0,527 |
| Ảnh chia $$S_2$$ đơn lẻ | 67 / 112 | 0,598 |
| Chồng lệch $$\Delta x = 1$$ | 62 / 112 | 0,554 |
| Chồng lệch $$\Delta x = 2$$ | 58 / 112 | 0,518 |
| Chồng lệch $$\Delta x = 3$$ | 54 / 112 | 0,482 |
| Chồng khớp $$\Delta x = 0$$ | 96 / 112 | 0,857 |

Độ mượt tăng vọt từ vùng nhiễu ($\approx 0{,}5$) lên $0{,}857$ tại đúng độ dịch $\Delta x = 0$. Một thuật toán thống kê đơn giản có thể tìm ra đỉnh này mà không cần hiểu nội dung ảnh.
</div>

~~~python
import random

M = [[1 if 2 <= r < 6 and 2 <= c < 6 else 0 for c in range(8)] for r in range(8)]
rng = random.Random(42)
S1 = [[rng.randint(0, 1) for _ in range(8)] for _ in range(8)]
S2 = [[S1[r][c] ^ M[r][c] for c in range(8)] for _ in range(8)]

def smoothness(grid):
    same, total = 0, 0
    H, W = len(grid), len(grid[0])
    for r in range(H):
        for c in range(W):
            if c + 1 < W:
                total += 1
                same += (grid[r][c] == grid[r][c + 1])
            if r + 1 < H:
                total += 1
                same += (grid[r][c] == grid[r + 1][c])
    return same, total, same / total

assert [[S1[r][c] ^ S2[r][c] for c in range(8)] for r in range(8)] == M
for dx in (0, 1, 2, 3):
    shifted = [[S1[r][c] ^ S2[r][(c - dx) % 8] for c in range(8)] for r in range(8)]
    s, t, ratio = smoothness(shifted)
    print(f"dx={dx}: {s}/{t} ({ratio:.3f})")
~~~

<div class="textbook-statement" markdown="1">
**Nguyên lý an toàn.** Bí mật hoàn hảo của OTP hay mật mã thị giác chỉ có nghĩa khi khoá không bị gửi kèm bản mã. Trong thiết kế giao thức, luôn kiểm tra xem kẻ tấn công (kể cả phần mềm tự động chạy trên chính trình duyệt) đang nắm trong tay những thành phần nào.
</div>

{% include reel.html src="visual_cryptography_and_captcha.mp4" caption="Mật mã thị giác 2-phần theo phép XOR, bí mật hoàn hảo của từng ảnh chia và phân tích điểm yếu thống kê khi thiếu lớp bảo vệ bổ sung." %}

## Ứng dụng

### Bằng chứng tính toán và thiết kế hệ thống CAPTCHA

Để tạo rào cản kinh tế ngay cả khi câu đố thị giác bị mô hình AI rút ngắn khoảng cách, nhiều hệ thống kết hợp **bằng chứng tính toán** (Proof of Work — PoW), một ứng dụng trực tiếp của hàm băm mật mã (sẽ học kỹ ở Chương 07).

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Bằng chứng tính toán hàm băm).** Máy chủ gửi thử thách $c$ (gắn với phiên và dấu thời gian) cùng độ khó $d$ bit. Máy khách phải tìm một số $r$ (nonce) sao cho

$\mathrm{SHA\text{-}256}(c \parallel r) < 2^{256 - d},$

tức là $d$ bit đầu tiên của giá trị băm đều bằng $0$.
</div>

Với hàm băm lý tưởng, mỗi lần thử $r$ thành công với xác suất $2^{-d}$, nên số phép băm kỳ vọng là $2^d$ để tìm lời giải, trong khi máy chủ chỉ cần **đúng 1 phép băm** để kiểm tra.

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Độ khó PoW).**

| Độ khó $$d$$ (số bit 0 đầu) | Số phép băm kỳ vọng $$2^d$$ | Chi phí kiểm tra ở máy chủ |
|---|---|---|
| 16 | 65 536 | 1 phép băm |
| 20 | 1 048 576 | 1 phép băm |
| 24 | 16 777 216 | 1 phép băm |

Tăng $d$ thêm $1$ bit làm chi phí tính toán của máy khách tăng gấp đôi, trong khi chi phí xác minh ở máy chủ không đổi. Với người dùng thật gửi một yêu cầu, $d = 18\text{--}20$ chỉ mất một phần nhỏ của giây; với bot muốn gửi hàng triệu yêu cầu song song, chi phí CPU nhân lên rất nhanh.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc thiết kế CAPTCHA hiện đại.** Một hệ thống CAPTCHA vững chắc cần cân bằng bốn trụ cột và triển khai theo kiến trúc phòng thủ ba tầng:

- **Bốn trụ cột:** (1) *Khoảng cách ngữ nghĩa* (buộc hiểu ngữ cảnh, không quy về so khớp điểm ảnh thô); (2) *Độ ngẫu nhiên cao* (sinh thử thách động từ máy chủ, kho dữ liệu đủ rộng chống tra bảng băm); (3) *Rào cản tài nguyên* (PoW kết hợp giới hạn tần suất); (4) *Trải nghiệm và tiếp cận* (gọn nhẹ, có phương án âm thanh/thay thế).
- **Kiến trúc ba tầng:** *Tầng 1* chấm điểm rủi ro theo tín hiệu hành vi và mạng; *Tầng 2* chỉ đưa thử thách thích ứng (PoW + câu đố ngữ nghĩa) cho lưu lượng rủi ro cao; *Tầng 3* xác thực không tin cậy phía máy chủ (kiểm tra chữ ký mật mã, token dùng một lần, hết hạn ngắn, chống phát lại). **Không bao giờ tin kết quả tự báo từ phía trình duyệt.**
</div>

Bốn sai lầm kinh điển cần tránh khi tự thiết kế CAPTCHA: (1) gửi đáp án hoặc dữ liệu gốc cho phép suy ngược đáp án về trình duyệt; (2) dùng kho ảnh nhỏ lặp lại khiến kẻ tấn công lập bảng tra cứu theo mã băm; (3) bỏ qua tín hiệu hành vi và giới hạn tần suất; (4) tăng nhiễu quá mức làm người thật cũng thất bại.

{% include reel.html src="captcha_design_and_fundamentals.mp4" caption="Bài toán CAPTCHA: các khái niệm nền tảng, tiến hoá bốn thế hệ, bốn trụ cột thiết kế và kiến trúc phòng thủ nhiều tầng." %}

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài tập 1.** Cho ảnh nhị phân $M$ kích thước $2 \times 2$ gồm $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ và ảnh chia khoá $S_1 = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Tính ảnh chia thứ hai $S_2 = M \oplus S_1$ và kiểm tra lại $S_1 \oplus S_2$.

<details markdown="1">
<summary>Đáp án</summary>

$S_2 = \begin{pmatrix} 1 \oplus 1 & 0 \oplus 1 \\ 0 \oplus 0 & 1 \oplus 1 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Kiểm tra: $S_1 \oplus S_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = M$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài tập 2.** Trong lược đồ mật mã thị giác 2-phần theo phép XOR, vì sao nhìn riêng ảnh chia $S_2 = M \oplus S_1$ không hề tiết lộ đường nét hay tỷ lệ điểm đen của ảnh gốc $M$?

<details markdown="1">
<summary>Đáp án</summary>

Vì mỗi điểm ảnh của $S_1$ là bit ngẫu nhiên đều độc lập trên $\{0, 1\}$, nên $S_2(r, c) = M(r, c) \oplus S_1(r, c)$ cũng phân bố đều trên $\{0, 1\}$ độc lập với $M$ — giống hệt One-Time Pad trên từng điểm ảnh.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài tập 3.** Khi cả $S_1$ và $S_2$ (đã dịch ngang một khoảng bí mật $x^* \in [0, W-1]$) đều có mặt ở phía máy khách, một bot thử từng độ lệch $\Delta x \in [0, W-1]$ và đếm số cặp điểm ảnh kề nhau giống màu trong ảnh chồng $I_{\Delta x}$. Giải thích tại sao $I_{x^*}$ tạo ra đỉnh nhọn rõ rệt so với mọi $\Delta x \ne x^*$.

<details markdown="1">
<summary>Đáp án</summary>

Khi $\Delta x = x^*$, $I_{x^*} = M$ là ảnh tự nhiên/ký tự có các vùng đồng màu liên tục nên xác suất hai điểm ảnh kề nhau giống màu cao vượt trội (thường $> 0{,}85$). Khi $\Delta x \ne x^*$, $S_1$ không triệt tiêu nhau nên $I_{\Delta x}$ là nhiễu trắng đều với xác suất kề nhau giống màu xấp xỉ $0{,}5$, tạo đỉnh tương phản rõ rệt tại đúng $\Delta x = x^*$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài tập 4.** Phân tích bất đẳng thức kinh tế $C_{\text{bot}} > B_{\text{bot}}$ trong thiết kế CAPTCHA hiện đại. Nếu giá thuê dịch vụ giải CAPTCHA thủ công (CAPTCHA farm) chỉ khoảng $0{,}001$ USD/lần, chỉ riêng câu đố thị giác có đủ để ngăn bot tạo tài khoản spam hàng loạt không?

<details markdown="1">
<summary>Đáp án</summary>

Không đủ: nếu lợi ích $B_{\text{bot}}$ của mỗi tài khoản spam lớn hơn $0{,}001$ USD, kẻ tấn công vẫn có lãi khi thuê farm giải câu đố. Do đó hệ thống phải kết hợp nhiều lớp: đánh giá rủi ro hành vi, Proof-of-Work làm tăng chi phí CPU, giới hạn tần suất (rate limiting) và xác thực token một lần phía máy chủ để đẩy $C_{\text{bot}}$ vượt hẳn $B_{\text{bot}}$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài tập 5.** Tìm hiểu giao thức **Privacy Pass (RFC 9576)** dùng chữ ký mù (blind signatures) để giảm số lần người dùng thật phải giải CAPTCHA mà vẫn bảo vệ quyền riêng tư (không theo dõi người dùng qua các trang web), và so sánh nó với cơ chế chấm điểm rủi ro theo cookie theo dõi truyền thống.

**Luyện tập thêm.**

**Bài tập 1.** Trong mật mã thị giác 2-phần theo phép XOR trên ảnh $H \times W$, giả sử ảnh chia $S_1$ được dùng lại cho hai ảnh bí mật khác nhau $M_1$ và $M_2$: $S_{2,1} = S_1 \oplus M_1$ và $S_{2,2} = S_1 \oplus M_2$. Điều gì xảy ra nếu kẻ tấn công có cả $S_{2,1}$ và $S_{2,2}$? Liên hệ với Bài 02.03.

<details markdown="1">
<summary>Đáp án</summary>

$S_{2,1} \oplus S_{2,2} = (S_1 \oplus M_1) \oplus (S_1 \oplus M_2) = M_1 \oplus M_2$. Khoá $S_1$ bị triệt tiêu hoàn toàn, làm lộ ảnh chồng của $M_1$ và $M_2$. Đây chính là tấn công two-time pad hai chiều.

</details>

**Bài tập 2.** Trong Ví dụ 1, vì sao ở độ dịch sai $\Delta x \neq 0$, tỷ lệ cặp điểm ảnh kề nhau giống màu của ảnh chồng $S_1 \oplus \mathrm{shift}(S_2, \Delta x)$ lại xấp xỉ $0{,}5$?

<details markdown="1">
<summary>Đáp án</summary>

Tại mỗi vị trí $(r, c)$, bit kết quả là $S_1(r, c) \oplus S_1(r, c - \Delta x) \oplus M(r, c - \Delta x)$. Vì $S_1$ gồm các bit độc lập và đều, khi $\Delta x \neq 0$ hai bit của $S_1$ ở hai cột khác nhau là độc lập nhau, nên từng điểm ảnh của ảnh chồng lệch phân bố đều trên $\{0, 1\}$, dẫn đến hai điểm ảnh kề nhau giống màu với xác suất $1/2$.

</details>

**Bài tập 3.** Một máy chủ đặt độ khó PoW $d = 20$ bit. Một bot có thể tính $5 \times 10^6$ phép băm SHA-256 mỗi giây trên một nhân CPU. Trung bình mất bao lâu để bot giải một thử thách trên một nhân? Nếu máy chủ tăng $d$ lên $22$ bit thì thời gian kỳ vọng thay đổi thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Với $d = 20$, số phép băm kỳ vọng là $2^{20} = 1\,048\,576$, mất trung bình $1\,048\,576 / (5 \times 10^6) \approx 0{,}21$ giây. Khi tăng $d$ từ $20$ lên $22$, số phép băm kỳ vọng tăng $2^2 = 4$ lần thành $4\,194\,304$, thời gian trung bình tăng lên khoảng $0{,}84$ giây.

</details>

**Bài tập 4.** Vì sao ở Tầng 3 của kiến trúc CAPTCHA, máy chủ phải dùng **token dùng một lần** (one-time token) gắn với dấu thời gian hết hạn ngắn thay vì chỉ kiểm tra một cờ `passed = true` gửi từ trình duyệt?

<details markdown="1">
<summary>Đáp án</summary>

Cờ `passed = true` từ trình duyệt có thể bị giả mạo trực tiếp qua yêu cầu HTTP mà không cần giải câu đố. Nếu token không phải loại dùng một lần hoặc không có hạn ngắn, kẻ tấn công chỉ cần giải (hoặc thuê giải) đúng một lần rồi phát lại (replay) token đó cho hàng nghìn yêu cầu khác.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mật mã thị giác 2-phần theo phép XOR là phiên bản hai chiều của one-time pad: mỗi ảnh chia đơn lẻ có bí mật hoàn hảo, nhưng an toàn biến mất nếu cả hai ảnh cùng lộ cho một bên hoặc nếu tái sử dụng ảnh chia khoá.
- Bài toán CAPTCHA là phép thử Turing đảo ngược dựa trên bất đối xứng nhận thức, bài toán cứng về AI và bất đối xứng kinh tế ($C_{\text{bot}} > B_{\text{bot}}$).
- Thiết kế CAPTCHA hiện đại kết hợp bốn trụ cột (ngữ nghĩa, độ ngẫu nhiên cao, PoW và giới hạn tần suất, trải nghiệm tốt) trong kiến trúc phòng thủ ba tầng với xác thực không tin cậy phía máy chủ.

</div>

## Tài liệu tham khảo

- M. Naor, A. Shamir. "Visual Cryptography". *EUROCRYPT 1994*, Lecture Notes in Computer Science 950, Springer, 1995.
- L. von Ahn, M. Blum, N. J. Hopper, J. Langford. "CAPTCHA: Using Hard AI Problems for Security". *EUROCRYPT 2003*, LNCS 2656, Springer, 2003.
- A. Back. "Hashcash — A Denial of Service Counter-Measure", 2002.
- A. Davidson, J. Iyengar, C. A. Wood. RFC 9576, *The Privacy Pass Architecture*, 2024.

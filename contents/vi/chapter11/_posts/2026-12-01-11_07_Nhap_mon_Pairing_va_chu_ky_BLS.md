---
layout: post
title: "Nhập môn Song tuyến tính (Pairings) và Chữ ký BLS"
chapter: '11'
order: 7
lang: vi
categories:
- chapter11
excerpt: "Ánh xạ song tuyến tính e: G₁ × G₂ → G_T (Weil/Tate pairing), tính chất e([a]P, [b]Q) = e(P, Q)^{ab}, bài toán BDH và cơ chế chữ ký gộp (signature aggregation) BLS."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phát biểu ba tính chất cốt lõi của một **ánh xạ song tuyến tính (bilinear pairing)** $e: G_1 \times G_2 \to G_T$: song tuyến tính, không suy biến và tính được hiệu quả;
- giải thích cách pairing biến bài toán Decisional Diffie–Hellman (DDH) thành dễ trên $G_1$ nhưng giữ nguyên độ khó của **CDH / BDH**;
- mô tả cơ chế ký, xác minh và **gộp hàng nghìn chữ ký thành một chữ ký duy nhất $48$ byte** trong **BLS (Boneh–Lynn–Shacham)**.

</div>

## Bài toán mở đầu

Trong mạng blockchain Proof-of-Stake như Ethereum 2.0, hàng chục nghìn trình xác thực (validators) phải ký xác nhận lên cùng một block mỗi $12$ giây. Nếu dùng ECDSA hay Ed25519 ($64$ byte/chữ ký), lưu $30.000$ chữ ký riêng lẻ sẽ tốn gần $2$ MB chỉ cho chữ ký ở mỗi slot! Làm thế nào để gộp $30.000$ chữ ký của $30.000$ khoá công khai khác nhau thành **duy nhất $1$ chữ ký $48$-byte** mà ai cũng kiểm tra được chỉ trong một phép toán?

**Câu hỏi:** Phép toán đại số nào trên đường cong elliptic cho phép "nhân hai điểm trên đường cong" ở số mũ để kiểm tra chữ ký gộp?

## Trực giác và Khám phá

Trên đường cong thông thường $E(\mathbb{F}_p)$, ta chỉ có phép **cộng hai điểm** ($P + Q$) và **nhân một điểm với vô hướng** ($[a]P$), chứ không thể nhân hai điểm $P$ và $Q$ với nhau. **Pairing** (như Weil pairing hoặc Ate pairing trên đường cong thân thiện pairing như **BLS12-381**) xây dựng một cầu nối $e: G_1 \times G_2 \to G_T$ (trong đó $G_1, G_2$ là hai nhóm điểm đường cong elliptic cấp $n$, còn $G_T$ là nhóm nhân trong trường mở rộng $\mathbb{F}_{p^k}^\times$, ví dụ $k = 12$):

$$
e([a]P,\; [b]Q) = e(P, Q)^{a b}.
$$

Nhờ tính chất **song tuyến tính (bilinearity)** này:

1. **Chữ ký BLS cực ngắn (chỉ $1$ điểm $\in G_1 \approx 48$ byte):** Khoá bí mật $sk \in \mathbb{Z}_n$, khoá công khai $pk = [sk]G_2 \in G_2$. Ký thông điệp $m$ bằng cách băm $m$ thành một điểm $H(m) \in G_1$ và xuất $\sigma = [sk]H(m) \in G_1$.
2. **Xác minh không cần $sk$:** Kiểm tra $e(\sigma, G_2) \stackrel{?}{=} e(H(m), pk)$! Vì $e([sk]H(m), G_2) = e(H(m), G_2)^{sk} = e(H(m), [sk]G_2)$.
3. **Gộp chữ ký (Aggregation):** Cho $N$ chữ ký $\sigma_i = [sk_i]H(m)$ trên cùng $m$: chỉ cần cộng điểm $\sigma_{\text{agg}} = \sum_{i=1}^N \sigma_i \in G_1$ ($48$ byte!) và cộng khoá công khai $pk_{\text{agg}} = \sum_{i=1}^N pk_i \in G_2$, rồi kiểm tra **duy nhất $1$ lần**: $e(\sigma_{\text{agg}}, G_2) \stackrel{?}{=} e(H(m), pk_{\text{agg}})$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Ánh xạ song tuyến tính / Pairing).** Cho $G_1, G_2, G_T$ là ba nhóm cyclic cùng cấp nguyên tố $n$. Ánh xạ $e: G_1 \times G_2 \to G_T$ là một pairing mật mã nếu:

1. **Song tuyến tính (Bilinearity):** Với mọi $P \in G_1, Q \in G_2$ và $a, b \in \mathbb{Z}_n$, $e([a]P, [b]Q) = e(P, Q)^{ab}$.
2. **Không suy biến (Non-degeneracy):** $e(G_1, G_2) \neq 1_{G_T}$.
3. **Tính được hiệu quả:** Tồn tại thuật toán thời gian đa thức (thuật toán Miller) tính $e(P, Q)$.

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (Chữ ký BLS — Boneh, Lynn, Shacham 2001).** Với hàm băm lên điểm đường cong $H: \{0,1\}^* \to G_1$:

- **KeyGen:** $sk \xleftarrow{\$} \mathbb{Z}_n^\times$, $pk = [sk]G_2 \in G_2$.
- **Sign:** $\sigma = [sk]H(m) \in G_1$.
- **Verify:** Chấp nhận nếu $e(\sigma, G_2) = e(H(m), pk)$.

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kiểm tra chữ ký gộp BLS cho $2$ người ký).** Alice có $sk_1, pk_1 = [sk_1]G_2$ ký $\sigma_1 = [sk_1]H(m)$; Bob có $sk_2, pk_2 = [sk_2]G_2$ ký $\sigma_2 = [sk_2]H(m)$. Chữ ký gộp là $\sigma_{\text{agg}} = \sigma_1 + \sigma_2$. Kiểm tra bằng tính song tuyến tính:

$$
e(\sigma_{\text{agg}}, G_2) = e([sk_1 + sk_2]H(m), G_2) = e(H(m), G_2)^{sk_1 + sk_2} = e(H(m), [sk_1]G_2 + [sk_2]G_2) = e(H(m), pk_1 + pk_2).
$$

**Cảnh báo bảo mật (Rogue Key Attack):** Nếu Bob cố ý đăng ký khoá công khai giả $pk_2 = [sk_2']G_2 - pk_1$, thì $pk_1 + pk_2 = [sk_2']G_2$ giúp Bob tự giả mạo chữ ký gộp của cả Alice và Bob! Để chống tấn công này, mọi hệ thống BLS bắt buộc người dùng nộp **Proof of Possession (PoP)** chứng minh mình thực sự biết $sk_i$, hoặc dùng hệ số băm phân tách $t_i = H'(pk_i, \{pk_j\})$.

</div>

## Ứng dụng

Pairing và BLS là xương sống của mật mã hiện đại thế hệ mới:

- **Ethereum 2.0 (Beacon Chain):** Dùng đường cong **BLS12-381** để gộp chữ ký của hàng chục nghìn validator mỗi block.
- **Mã hoá theo danh tính (IBE — Boneh–Franklin):** Dùng địa chỉ email `alice@example.com` làm khoá công khai trực tiếp thông qua pairing.
- **Chứng minh không tiết lộ thông tin (zk-SNARKs / Groth16 / KZG commitments):** Dựa hoàn toàn vào pairing $e(G_1, G_2)$ để kiểm tra các phương trình đa thức ẩn trong số mũ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Cho $e(P, Q) = g \in G_T$ có cấp $n = 11$. Tính $e([3]P, [4]Q)$ theo $g$.

<details markdown="1">
<summary>Đáp án</summary>

$e([3]P, [4]Q) = e(P, Q)^{3 \cdot 4} = g^{12} = g^{12 \bmod 11} = g^1 = g$.

</details>

### Bậc 2: Hiểu khái niệm

Tại sao trên một nhóm có pairing đối xứng $e: G \times G \to G_T$, bài toán **DDH** (phân biệt $([a]G, [b]G, [ab]G)$ với $([a]G, [b]G, [c]G)$) lại trở nên **dễ**, trong khi bài toán **CDH** vẫn khó?

<details markdown="1">
<summary>Đáp án</summary>

Để kiểm tra xem $C = [c]G$ có đúng bằng $[ab]G$ không, ta chỉ cần tính hai pairing và so sánh: $e([a]G, [b]G) \stackrel{?}{=} e(G, C)$. Nếu $C = [ab]G$ thì hai vế cùng bằng $e(G, G)^{ab}$. Điều này giải quyết DDH ngay lập tức, nhưng không giúp tìm ra điểm $[ab]G$ từ $[a]G, [b]G$ (CDH).

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng minh rằng trong BLS, khi gộp $N$ chữ ký trên **$N$ thông điệp khác nhau** $m_1, \dots, m_N$ (mỗi cặp $(pk_i, m_i)$), ta vẫn gộp được $\sigma_{\text{agg}} = \sum_{i=1}^N \sigma_i$, nhưng khi xác minh cần kiểm tra điều kiện gì?

<details markdown="1">
<summary>Đáp án</summary>

$e(\sigma_{\text{agg}}, G_2) = \prod_{i=1}^N e(H(m_i), pk_i)$. Khi đó cần $N + 1$ phép tính pairing (thay vì $2$ phép như trường hợp cùng một thông điệp $m$), nhưng kích thước chữ ký vẫn rút gọn còn đúng $1$ điểm $48$ byte!

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **BLS12-381** và **Ed25519** về: kích thước chữ ký đơn, khả năng gộp chữ ký từ nhiều khoá công khai khác nhau, và tốc độ xác minh một chữ ký đơn lẻ.

<details markdown="1">
<summary>Đáp án</summary>

BLS12-381 cho chữ ký đơn $48$ byte (nhỏ hơn $64$ byte của Ed25519) và hỗ trợ **gộp chữ ký không tương tác** từ hàng vạn người ký thành $48$ byte — điều Ed25519 không làm được. Đổi lại, xác minh BLS cần tính hàm pairing (thuật toán Miller + luỹ thừa cuối trên $\mathbb{F}_{p^{12}}$), chậm hơn xác minh Ed25519 khoảng $10$–$30$ lần.

</details>

### Bậc 5: Khám phá mở rộng

Tìm hiểu **bậc nhúng (embedding degree $k$)** của đường cong pairing-friendly: vì sao với BLS12-381 ($p \approx 381$ bit, $k = 12$), kích thước $p^k$ đạt $\approx 4572$ bit và đủ an toàn trước Index Calculus trên $G_T \subset \mathbb{F}_{p^{12}}^\times$?

**Luyện tập thêm.** Mô phỏng ý tưởng pairing bằng toán học trên số mũ hoặc đọc đặc tả `draft-irtf-cfrg-bls-signature` (BLS12-381).

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Pairing $e: G_1 \times G_2 \to G_T$ thoả $e([a]P, [b]Q) = e(P, Q)^{ab}$, biến DDH thành dễ nhưng giữ nguyên độ khó CDH/BDH.
- Chữ ký BLS ($\sigma = [sk]H(m)$) cực ngắn ($48$ byte) và cho phép gộp hàng nghìn chữ ký thành một chữ ký duy nhất.
- Cần Proof of Possession (PoP) để chống tấn công Rogue Key khi gộp nhiều khoá công khai, và là nền tảng của Ethereum 2.0, IBE, zk-SNARKs.

</div>

## Tài liệu tham khảo

- D. Boneh, B. Lynn, H. Shacham, *Short Signatures from the Weil Pairing*, ASIACRYPT 2001.
- A. Joux, *A One Round Protocol for Tripartite Diffie–Hellman*, ANTS 2000.

---
layout: post
title: "Mã hoá đồng cấu một phần: Paillier và ứng dụng"
chapter: '14'
order: 6
lang: vi
categories:
- chapter14
excerpt: "Hệ mã hoá khoá công khai Paillier trên vành Z/n²Z cho phép cộng hai bản mã và nhân bản mã với hằng số nguyên mà không cần giải mã."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- thực hiện sinh khoá, mã hoá và giải mã **Paillier** trên $\mathbb{Z}_{n^2}^*$;
- chứng minh tính **cộng đồng cấu** và **nhân vô hướng** của Paillier;
- áp dụng Paillier cho bài toán **bỏ phiếu kín** và **đánh giá tổng lương**.

</div>

## Bài toán mở đầu

Trong hệ thống bỏ phiếu điện tử, máy chủ kiểm phiếu cần cộng toàn bộ phiếu bầu $m_1 + m_2 + \dots + m_k$ mà **không bao giờ được xem nội dung từng lá phiếu**. RSA sách giáo khoa chỉ cho phép nhân bản mã ($c_1 c_2 \mapsto m_1 m_2$) và không có tính bảo mật ngữ nghĩa (IND-CPA). Hệ mã **Paillier (1999)** giải quyết trọn vẹn bài toán cộng trực tiếp trên bản mã.

## Trực giác và Khám phá

Mấu chốt của Paillier là làm việc modulo $n^2$ với $g = n + 1$. Theo khai triển nhị thức Newton:

$$(1 + n)^m = 1 + m n + \binom{m}{2} n^2 + \dots \equiv 1 + m n \pmod{n^2}!$$

Phép **luỹ thừa** biến thành phép **cộng** tuyến tính ở chữ số hàng $n$. Khi nhân thêm lớp che ngẫu nhiên $r^n \bmod n^2$, ta vừa thu được mã hoá xác suất **an toàn ngữ nghĩa (IND-CPA)** vừa giữ nguyên khả năng cộng các số mũ.

## Định nghĩa và Kết quả chính

Với hai số nguyên tố lẻ phân biệt $p, q$, đặt $n = pq$, $\lambda = \mathrm{lcm}(p-1, q-1)$ và $L(u) = (u - 1)/n$:

- **Sinh khoá:** chọn $g = n + 1$, tính $\mu = \bigl(L(g^\lambda \bmod n^2)\bigr)^{-1} \bmod n$. Khoá công khai $(n, g)$, khoá bí mật $(\lambda, \mu)$.
- **Mã hoá $m \in \mathbb{Z}_n$:** chọn ngẫu nhiên $r \in \mathbb{Z}_n^*$ và tính:

$$c = g^m \cdot r^n \bmod n^2.$$

- **Giải mã:**

$$m = L(c^\lambda \bmod n^2) \cdot \mu \bmod n.$$

Tính đúng đắn nhờ định lý Carmichael: $(r^n)^\lambda = r^{\lambda n} \equiv 1 \pmod{n^2}$, còn $(1 + n)^{m\lambda} \equiv 1 + m\lambda n \pmod{n^2}$, nên $L(c^\lambda \bmod n^2) \equiv m\lambda \pmod n$.

**Hai tính chất đồng cấu:**

1. **Cộng hai bản mã:** $c_1 \cdot c_2 \bmod n^2 = g^{m_1 + m_2} (r_1 r_2)^n \bmod n^2 = \mathrm{Enc}(m_1 + m_2 \bmod n)$.
2. **Nhân với hằng số rõ $k$:** $c_1^k \bmod n^2 = g^{k m_1} (r_1^k)^n \bmod n^2 = \mathrm{Enc}(k m_1 \bmod n)$.

## Ví dụ minh hoạ và Tính toán

Chọn $p = 61, q = 53 \implies n = 3233, n^2 = 10\,452\,289, g = 3234, \lambda = \mathrm{lcm}(60, 52) = 780$. Mã hoá $m_1 = 123$ ($r_1 = 17$) và $m_2 = 456$ ($r_2 = 29$):

- Tính trực tiếp $c_{\mathrm{sum}} = c_1 \cdot c_2 \bmod n^2$.
- Giải mã $c_{\mathrm{sum}}$ thu đúng $123 + 456 = 579$.
- Tính $c_{\mathrm{mul}} = c_1^7 \bmod n^2$, giải mã thu đúng $7 \cdot 123 = 861$.

(Bạn có thể tự thay đổi số và xem các con số trung gian tại Tab 2 của bài minh hoạ Chương 14.)

## Ứng dụng

Paillier là trụ cột của **bỏ phiếu kín đồng cấu**, **học máy liên kết bảo mật (federated learning)** (cộng các bản cập nhật gradient đã mã hoá), và các giao thức **2PC/MPC ECDSA** (như Lindell17) dùng để nhân hai phần chia khoá bí mật trực tiếp dưới lớp mã hoá.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Chứng minh khai triển $(n + 1)^m \equiv 1 + mn \pmod{n^2}$ bằng định lý nhị thức Newton với mọi số nguyên không âm $m$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Mọi số hạng có $k \ge 2$ đều chứa thừa số $n^k$ chia hết cho $n^2$, nên biến mất modulo $n^2$, chỉ còn $1 + mn$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Vì sao nếu muốn **trừ** hai bản mã $\mathrm{Enc}(m_1 - m_2 \bmod n)$, ta chỉ cần tính $c_1 \cdot c_2^{-1} \bmod n^2$?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Vì $c_2^{-1} \equiv g^{-m_2} (r_2^{-1})^n \pmod{n^2}$, nhân với $c_1$ cho $g^{m_1 - m_2} (r_1 r_2^{-1})^n \bmod n^2$, đúng là bản mã hợp lệ của $m_1 - m_2 \bmod n$.
</details>

### Bậc 3: Phân tích

Paillier là **cộng đồng cấu (AHE)** nhưng **không** nhân được hai bản mã với nhau. Hệ thống nào cũng an toàn ngữ nghĩa (IND-CPA) nhưng lại chỉ hỗ trợ **nhân** đồng cấu?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
**ElGamal** chuẩn: $(g^{r_1}, m_1 y^{r_1}) \cdot (g^{r_2}, m_2 y^{r_2}) = (g^{r_1+r_2}, (m_1 m_2) y^{r_1+r_2})$. Lưu ý rằng **Exponential ElGamal** (đặt $g^m$ thay vì $m$) cũng hỗ trợ cộng nhưng giải mã phải giải logarit rời rạc nên chỉ hợp với $m$ nhỏ.
</details>

### Bậc 4: Lập trình / Thực hành

Sử dụng `labs/chapter14/lab14_paillier_ot.py` để kiểm chứng phép cộng, trừ và nhân vô hướng trên Paillier với cặp số nguyên tố $p = 61, q = 53$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Chạy `python3 -m unittest test_lab14.py` trong `labs/chapter14/`. Tất cả kiểm thử đồng cấu đều pass.
</details>

### Bậc 5: Khám phá mở rộng

So sánh bài toán **Decisional Composite Residuosity (DCR)** (cơ sở an toàn của Paillier) với bài toán RSA và phân tích thừa số nguyên.

**Luyện tập thêm.**

1. Vì sao trong Paillier, sau khi thực hiện tính toán đồng cấu xong, máy chủ nên nhân thêm với $r'^n \bmod n^2$ trước khi trả bản mã cho người giải mã (**re-randomization**)?
2. Vì sao độ dài khoá Paillier trong thực tế phải tối thiểu $2048$–$3072$ bit (tương ứng bản mã $4096$–$6144$ bit)?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Paillier mã hoá $m \in \mathbb{Z}_n$ thành $c = g^m r^n \bmod n^2$ với $g = n + 1$, dựa trên giả thuyết DCR.
- Khai triển $(1+n)^m \equiv 1 + mn \pmod{n^2}$ mang lại phép cộng đồng cấu $c_1 c_2 \mapsto m_1 + m_2$ và nhân vô hướng $c^k \mapsto km$.
- Paillier đạt IND-CPA nhưng không hỗ trợ nhân hai bản mã (đó là lý do ta cần FHE).

</div>

## Tài liệu tham khảo

- Paillier, P. (1999). *Public-Key Cryptosystems Based on Composite Degree Residuosity Classes*. EUROCRYPT.
- Lindell, Y. (2017). *Fast Secure Two-Party ECDSA Signing*. CRYPTO.

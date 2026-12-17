---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '14'
order: 8
lang: vi
categories:
- chapter14
excerpt: "Minh hoạ tương tác Chương 14: chia sẻ bí mật Shamir (t, n) trên trường hữu hạn, mã hoá cộng đồng cấu Paillier và cam kết Pedersen."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 14. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Shamir Secret Sharing, Paillier HE & Cam kết Pedersen

**Tab 1** sinh đa thức ngẫu nhiên bậc $t - 1$ trên $\mathbb{F}_{97}$, tạo $n$ phần chia và cho phép chọn bất kỳ tập con nào để kiểm chứng **nội suy Lagrange tại $x = 0$** (đủ $t$ phần chia khôi phục chính xác, thiếu $t$ phần chia cho giá trị sai).

**Tab 2** minh hoạ phép cộng đồng cấu $\mathrm{Enc}(m_1)\cdot\mathrm{Enc}(m_2) = \mathrm{Enc}(m_1 + m_2)$ và nhân vô hướng $\mathrm{Enc}(m_1)^k = \mathrm{Enc}(k m_1)$ của **Paillier**, cùng kiểm chứng tính ràng buộc của **cam kết Pedersen**.

{% include interactive-frame.html path="interactives/chapter14/advanced_crypto_lab.html" title="Minh hoạ: Shamir Secret Sharing, Paillier & Pedersen" description="Thực hành chia sẻ bí mật Shamir, nội suy Lagrange, cộng đồng cấu Paillier và cam kết Pedersen trực tiếp trong trình duyệt." height="720px" %}

## Bài tập thực hành Python (`labs/chapter14/`)

- `labs/chapter14/lab14_shamir_pedersen.py`: cài đặt `split_secret`, `lagrange_coeff`, `reconstruct_secret`, `pedersen_commit`, `pedersen_verify`, `sigma_prove_dlog`, `sigma_verify_dlog`, `sigma_extract_witness`.
- `labs/chapter14/lab14_paillier_ot.py`: cài đặt `paillier_keygen`, `paillier_encrypt`, `paillier_decrypt`, `paillier_add_ciphertexts`, `paillier_mul_plaintext`, `simple_dh_ot_demo`.
- `labs/chapter14/test_lab14.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

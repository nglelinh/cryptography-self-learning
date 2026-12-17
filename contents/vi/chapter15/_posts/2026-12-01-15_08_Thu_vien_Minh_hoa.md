---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '15'
order: 8
lang: vi
categories:
- chapter15
excerpt: "Minh hoạ tương tác Chương 15: mã hoá Regev LWE với ngưỡng nhiễu q/4, rút gọn cơ sở lưới 2D LLL/Gauss–Lagrange và ước lượng an toàn Grover."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 15. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Regev LWE, Rút gọn LLL 2D & Tác động Grover

**Tab 1** mô phỏng mã hoá và giải mã $1$ bit kiểu **Regev LWE** trên $\mathbb{Z}_{97}$: bạn có thể tự tăng nhiễu $e_0, e_2$ vượt quá ngưỡng $q/4 \approx 24$ để chứng kiến khoảnh khắc nhiễu làm lật bit giải mã.

**Tab 2** chạy từng bước thuật toán **rút gọn cơ sở lưới 2D (Gauss–Lagrange / LLL)** và bảo toàn định thức lưới, kèm công cụ tính độ an toàn hậu lượng tử trước **thuật toán Grover**.

{% include interactive-frame.html path="interactives/chapter15/pqc_lab.html" title="Minh hoạ: LWE, Rút gọn LLL 2D & Grover" description="Thực hành mã hoá Regev LWE, rút gọn cơ sở lưới LLL 2D và đánh giá bảo mật AES trước thuật toán Grover." height="700px" %}

## Bài tập thực hành Python (`labs/chapter15/`)

- `labs/chapter15/lab15_lwe_lll.py`: cài đặt `lwe_keygen`, `lwe_encrypt_bit`, `lwe_decrypt_bit`, `lll_2d`, `vec_norm_sq`, `lattice_det_2d`.
- `labs/chapter15/lab15_pqc_bb84.py`: cài đặt `poly_mul_negacyclic`, `compress`, `decompress`, `simulate_bb84`.
- `labs/chapter15/test_lab15.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

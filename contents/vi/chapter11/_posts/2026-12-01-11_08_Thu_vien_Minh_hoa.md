---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '11'
order: 8
lang: vi
categories:
- chapter11
excerpt: "Minh hoạ tương tác Chương 11: liệt kê điểm đường cong elliptic trên F_p, kiểm tra Định lý Hasse, mô phỏng ECDH và tái hiện tấn công nonce lặp ECDSA của vụ PS3."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 11. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Đường cong trên F_p, ECDH & Sự cố Nonce lặp ECDSA

**Tab 1** liệt kê toàn bộ điểm trên $E(\mathbb{F}_p): y^2 \equiv x^3 + ax + b \pmod p$, kiểm chứng chặn **Hasse** $[p+1-2\sqrt{p},\; p+1+2\sqrt{p}]$ và chạy trao đổi khoá **ECDH** giữa Alice và Bob.

**Tab 2** mô phỏng **sự cố PlayStation 3**: ký hai thông điệp với cùng nonce $k$, quan sát $r_1 = r_2$ và khôi phục ngay $k$ cùng khoá bí mật $d$.

{% include interactive-frame.html path="interactives/chapter11/ecc_lab.html" title="Minh hoạ: Đường cong Elliptic, ECDH và Sự cố PS3" description="Liệt kê điểm trên F_p, kiểm chứng Định lý Hasse, chạy ECDH và khôi phục khoá ECDSA từ nonce lặp." height="680px" %}

## Bài tập thực hành Python (`labs/chapter11/`)

- `labs/chapter11/lab11_ecc_core.py`: `is_on_curve`, `point_add`, `scalar_mult`, `montgomery_ladder_x`.
- `labs/chapter11/lab11_ecdsa_eddsa.py`: `ecdsa_sign`, `ecdsa_verify`, `recover_key_from_reused_nonce`, `edwards_add`, `edwards_scalar_mult`.
- `labs/chapter11/test_lab11.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

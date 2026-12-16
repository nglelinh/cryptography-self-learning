---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '10'
order: 8
lang: vi
categories:
- chapter10
excerpt: "Minh hoạ tương tác Chương 10: thực hành CRT-RSA, tính đồng hình nhân của RSA sách giáo khoa, tấn công liên phân số Wiener (d nhỏ) và tấn công quảng bá Håstad (e = 3)."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 10. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## CRT-RSA, Đồng hình nhân, Tấn công Wiener & Håstad

**Tab 1** tính khoá RSA, chạy giải mã nhanh **CRT-RSA** từng bước ($d_p, d_q, q_{\mathrm{inv}}, m_p, m_q, h$) và minh hoạ lỗ hổng **đồng hình nhân** $c_1 \cdot c_2 \equiv (m_1 m_2)^e \pmod n$ của RSA sách giáo khoa.

**Tab 2** mô phỏng hai tấn công kinh điển trên tham số yếu: **tấn công Wiener** khai triển liên phân số $e/n$ tìm khoá bí mật $d$ nhỏ, và **tấn công Håstad** ghép $3$ bản mã $e=3$ qua CRT để lấy căn bậc ba nguyên.

{% include interactive-frame.html path="interactives/chapter10/rsa_oaep_attacks_lab.html" title="Minh hoạ: CRT-RSA, Đồng hình nhân, Wiener & Håstad" description="Thực hành CRT-RSA, khai thác đồng hình nhân, tấn công Wiener và Håstad trực tiếp trong trình duyệt." height="700px" %}

## Bài tập thực hành Python (`labs/chapter10/`)

- `labs/chapter10/lab10_rsa_oaep.py`: cài đặt `crt_rsa_decrypt`, `mgf1_sha256`, `oaep_encode`, `oaep_decode`, `rsa_oaep_encrypt`, `rsa_oaep_decrypt`.
- `labs/chapter10/lab10_rsa_attacks.py`: cài đặt `pollard_rho_factor`, `hastad_broadcast_attack`, `wiener_attack`.
- `labs/chapter10/test_lab10.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

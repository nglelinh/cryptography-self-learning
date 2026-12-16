---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '08'
order: 8
lang: vi
categories:
- chapter08
excerpt: "Minh hoạ tự chứa cho Chương 08: chạy từng bước Euclid mở rộng, theo dõi bit lũy thừa nhanh, giải hệ CRT và kiểm chứng Miller–Rabin cùng ký hiệu Legendre."
---

Trang này gom các Minh hoạ tương tác của Chương 08. Toàn bộ mã chạy trực tiếp trong trình duyệt bằng BigInt chuẩn xác, không gửi dữ liệu ra ngoài.

## Số học mô-đun: Euclid, CRT & Miller–Rabin

**Tab 1** tính $\gcd(a, m)$, hệ số Bézout, nghịch đảo $a^{-1} \bmod m$ và theo dõi từng bit của thuật toán bình phương và nhân (Square-and-Multiply).

**Tab 2** giải hệ phương trình đồng dư CRT 3 mô-đun và chạy kiểm tra nguyên tố Miller–Rabin (bắt quả tang số Carmichael như $561$) kèm tính ký hiệu Legendre và căn bậc hai modulo $p$.

{% include interactive-frame.html path="interactives/chapter08/number_theory_lab.html" title="Minh hoạ: Euclid mở rộng, Lũy thừa nhanh, CRT và Miller–Rabin" description="Thực hành Euclid mở rộng, lũy thừa nhanh từng bit, giải hệ CRT và kiểm tra Miller–Rabin." height="680px" %}

## Câu hỏi khi dùng Minh hoạ

1. Ở Tab 1, nhập `a = 17, m = 3120`: nghịch đảo `17⁻¹ mod 3120` bằng bao nhiêu? Nếu đổi `a = 15, m = 3120`, chuyện gì xảy ra?
2. Ở Tab 2, nhập `n = 561` (số Carmichael nhỏ nhất) vào ô Miller–Rabin: nhân chứng $a$ nào bắt quả tang $561$ là hợp số ngay lập tức? Thử thay bằng `n = 1000000007` và `a = 2` để xem căn bậc hai modulo $10^9 + 7$.

<details markdown="1">
<summary>Gợi ý trả lời</summary>

1. `17⁻¹ mod 3120 = 2753`. Với `a = 15`, $\gcd(15, 3120) = 15 \ne 1$ nên không tồn tại nghịch đảo.
2. Nhân chứng đầu tiên `a = 2` phát hiện ngay `561` là hợp số. Với `n = 1000000007` ($n \equiv 3 \pmod 4$) và `a = 2`, $\left(\frac{2}{10^9+7}\right) = +1$ và căn bậc hai tìm được ngay bằng $2^{(n+1)/4} \bmod n$.

</details>

## Lab Python đi kèm

- `labs/chapter08/lab08_euclid_crt.py`: thuật toán `egcd`, `modinv`, `modexp` và `crt`.
- `labs/chapter08/lab08_primality_qr.py`: `is_probable_prime` (Miller–Rabin), `legendre_symbol`, `jacobi_symbol` và `tonelli_shanks`.
- `labs/chapter08/test_lab08.py`: kiểm thử tự động Chương 08 (`python3 labs/chapter08/test_lab08.py`).

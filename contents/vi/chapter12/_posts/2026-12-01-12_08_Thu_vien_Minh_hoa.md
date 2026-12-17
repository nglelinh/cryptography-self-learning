---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '12'
order: 8
lang: vi
categories:
- chapter12
excerpt: "Minh hoạ tương tác Chương 12: thực hành chữ ký Schnorr (Fiat–Shamir) kèm trích xuất khoá khi lặp cam kết r, và ký/xác minh chữ ký hàm băm hậu lượng tử Winternitz OTS (WOTS)."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 12. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Chữ ký Schnorr (Fiat–Shamir) & Chữ ký Hàm băm WOTS

**Tab 1** thực hiện ký và xác minh **chữ ký Schnorr** với Biến đổi Fiat–Shamir $e = H(r \parallel y \parallel m)$, đồng thời minh hoạ cơ chế **Special Soundness** trích xuất ngay khoá bí mật $x$ khi lặp cam kết $r$.

**Tab 2** chạy thuật toán **Winternitz One-Time Signature (WOTS, $w = 16$)** bằng Web Crypto SHA-256 trên trình duyệt: hiển thị $64$ chữ số base-$16$ và $3$ chữ số checksum, kiểm tra chữ ký hợp lệ và từ chối thông điệp bị sửa $1$ ký tự.

{% include interactive-frame.html path="interactives/chapter12/signatures_pki_lab.html" title="Minh hoạ: Chữ ký Schnorr & Chữ ký Hàm băm WOTS" description="Thực hành chữ ký Schnorr Fiat–Shamir và chữ ký hàm băm hậu lượng tử WOTS trực tiếp trong trình duyệt." height="660px" %}

## Bài tập thực hành Python (`labs/chapter12/`)

- `labs/chapter12/lab12_schnorr.py`: `schnorr_keygen`, `schnorr_sign`, `schnorr_verify`, `schnorr_batch_verify`, `extract_key_from_reused_k`.
- `labs/chapter12/lab12_hash_sigs.py`: `lamport_keygen/sign/verify` và `wots_keygen/sign/verify`.
- `labs/chapter12/test_lab12.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

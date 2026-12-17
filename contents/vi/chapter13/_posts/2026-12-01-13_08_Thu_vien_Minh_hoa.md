---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '13'
order: 8
lang: vi
categories:
- chapter13
excerpt: "Minh hoạ tương tác Chương 13: chạy trực tiếp lịch khoá HKDF 3 tầng của TLS 1.3 (RFC 8446) và mô phỏng bánh cóc kép Double Ratchet của giao thức Signal."
---

Trang này gom các Minh hoạ tương tác và bộ thực hành Python của Chương 13. Toàn bộ mã HTML chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Lịch khoá HKDF của TLS 1.3 & Signal Double Ratchet

**Tab 1** mô phỏng lịch khoá 3 tầng của **TLS 1.3** (`Early Secret` $\to$ `Handshake Secret` $\to$ `Master Secret`) bằng Web Crypto HMAC-SHA256. Thử sửa $1$ ký tự trong `transcript` để thấy khoá phiên thay đổi toàn bộ.

**Tab 2** mô phỏng trực quan **Double Ratchet** của Signal: nhấn **Gửi tin nhắn** để thấy chuỗi băm đối xứng (`CK` đổi, `RK` giữ nguyên) và nhấn **Đổi khoá DH** để thấy quá trình tự chữa lành (**Post-Compromise Security** làm mới cả `RK` lẫn `CK`).

{% include interactive-frame.html path="interactives/chapter13/protocols_lab.html" title="Minh hoạ: TLS 1.3 Key Schedule & Signal Double Ratchet" description="Thực hành dẫn xuất khoá TLS 1.3 HKDF và mô phỏng bánh cóc kép Double Ratchet." height="660px" %}

## Bài tập thực hành Python (`labs/chapter13/`)

- `labs/chapter13/lab13_tls13_kdf.py`: cài đặt `hkdf_extract`, `hkdf_expand_label`, `derive_secret`, `tls13_key_schedule`.
- `labs/chapter13/lab13_double_ratchet.py`: cài đặt `kdf_rk`, `kdf_ck`, `RatchetParty`.
- `labs/chapter13/test_lab13.py`: bộ kiểm thử tự động cho toàn bộ hàm thực hành của chương.

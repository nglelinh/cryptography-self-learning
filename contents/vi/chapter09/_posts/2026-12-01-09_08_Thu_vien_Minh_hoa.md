---
layout: post
title: "Thư viện Minh hoạ của chương"
chapter: '09'
order: 8
lang: vi
categories:
- chapter09
excerpt: "Minh hoạ tự chứa cho Chương 09: mô phỏng trao đổi khoá Diffie–Hellman, bật/tắt kẻ tấn công MITM Mallory, và chạy thuật toán Baby-Step Giant-Step trực tiếp trong trình duyệt."
---

Trang này gom các Minh hoạ tương tác của Chương 09. Toàn bộ mã chạy trực tiếp trong trình duyệt, không gửi dữ liệu ra ngoài.

## Diffie–Hellman, Tấn công MITM & Baby-Step Giant-Step

**Tab 1** mô phỏng trao đổi khoá Diffie–Hellman giữa Alice và Bob; chuyển chế độ sang **Mallory đứng giữa (MITM)** để thấy cách kẻ tấn công chủ động tách thành hai khoá $K_{AM}$ và $K_{MB}$.

**Tab 2** chạy thuật toán **Baby-Step Giant-Step** giải phương trình $g^x \equiv h \pmod p$, hiển thị kích thước bảng băm $m = \lceil\sqrt{p-1}\rceil$ và vị trí khớp $(i, j)$.

{% include interactive-frame.html path="interactives/chapter09/dlog_dh_lab.html" title="Minh hoạ: Diffie–Hellman, MITM và Baby-Step Giant-Step" description="Thực hành trao đổi khoá DH, mô phỏng tấn công MITM và giải logarit rời rạc bằng BSGS." height="660px" %}

## Câu hỏi khi dùng Minh hoạ

1. Ở Tab 1, giữ nguyên $p = 2039, g = 4, a = 317, b = 642$: khi chuyển từ Kênh trực tiếp sang MITM, Alice và Bob nhận được khoá nào và tại sao họ không phát hiện ra Mallory?
2. Ở Tab 2, đặt $p = 2039, g = 4, h = 1823$: BSGS cần lưu bao nhiêu baby steps trong bảng băm và tìm được $x$ bằng bao nhiêu?

<details markdown="1">
<summary>Gợi ý trả lời</summary>

1. Ở kênh trực tiếp, cả hai đều nhận $K = 191$. Khi MITM bật, Alice tính $K_{AM} = 123$ còn Bob tính $K_{MB} = 99$ — cả hai đều tưởng đang nói chuyện với nhau vì không có chữ ký xác thực $A, B$.
2. BSGS lưu $\lceil\sqrt{2038}\rceil = 46$ baby steps (hoặc $32$ nếu truyền bậc nhóm con $q=1019$) và tìm ra $x = 731$ ($4^{731} \bmod 2039 = 1823$).

</details>

## Lab Python đi kèm

- `labs/chapter09/lab09_dh_elgamal.py`: trao đổi khoá Diffie–Hellman và mã hoá/giải mã ElGamal.
- `labs/chapter09/lab09_dlp_attacks.py`: `baby_step_giant_step`, `pollard_rho_dlog` và `pohlig_hellman_prime_powers`.
- `labs/chapter09/test_lab09.py`: kiểm thử tự động Chương 09 (`python3 labs/chapter09/test_lab09.py`).

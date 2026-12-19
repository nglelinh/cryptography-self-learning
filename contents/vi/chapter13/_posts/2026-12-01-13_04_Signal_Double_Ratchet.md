---
layout: post
title: "Giao thức Signal (Phần 2): Double Ratchet và Tự chữa lành"
chapter: '13'
order: 4
lang: vi
categories:
- chapter13
excerpt: "Cơ chế bánh cóc kép (Double Ratchet): chuỗi băm đối xứng bảo đảm khoá riêng từng tin nhắn (Forward Secrecy) và DH Ratchet bảo đảm tự chữa lành sau khi lộ khoá (Post-Compromise Security)."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- phân biệt hai bánh cóc trong **Double Ratchet**: **Symmetric-Key Ratchet** (KDF chain) và **DH Ratchet**;
- giải thích khái niệm **Post-Compromise Security (PCS — tự chữa lành)** mà TLS thông thường không có;
- hiểu cách Double Ratchet xử lý tin nhắn đến sai thứ tự hoặc bị mất trên mạng di động.

</div>

## Bài toán mở đầu

Sau khi X3DH hoàn tất, Alice và Bob có chung một khoá gốc `RK` ban đầu. Nếu hai người dùng đúng khoá đó để nhắn chuyện suốt $5$ năm thì thật tai hại: kẻ tấn công lấy được điện thoại Bob một lần sẽ giải mã được toàn bộ $5$ năm tin nhắn cũ *và* đọc lén toàn bộ tin nhắn *tương lai*! Signal giải quyết cả hai chiều thời gian bằng **Double Ratchet (Cơ chế bánh cóc kép)**.

**Câu hỏi:** Hai bánh cóc KDF và DH phối hợp với nhau như thế nào để bảo vệ cả quá khứ (**Forward Secrecy**) lẫn tương lai (**Post-Compromise Security**)?

## Trực giác và Khám phá

Hãy hình dung một chiếc **bánh cóc (ratchet)** chỉ quay được một chiều tiến tới, không bao giờ quay ngược lại được:

1. **Bánh cóc đối xứng (Symmetric-Key Ratchet — bảo vệ quá khứ):** Mỗi khi gửi $1$ tin nhắn, khoá chuỗi `CK` đi qua hàm KDF một chiều sinh ra hai giá trị: `CK_mới` và `MK` (khoá riêng cho đúng tin nhắn đó). Ngay sau khi mã hoá xong, `MK` và `CK_cũ` bị **xoá khỏi bộ nhớ**. Ai ăn trộm `CK_mới` không thể đảo ngược KDF để lấy lại `MK` của các tin nhắn trước!
2. **Bánh cóc Diffie–Hellman (DH Ratchet — tự chữa lành cho tương lai):** Mỗi lần Alice và Bob **nhắn qua lại** (đổi lượt), họ lại đính kèm một khoá công khai X25519 tạm thời hoàn toàn mới trong header tin nhắn! Khi kết hợp DH mới vào `RK` qua `KDF_RK(RK, DH_mới)`, khoá phiên được tiêm **entropy mới** mà kẻ tấn công từng ăn trộm trạng thái cũ hoàn toàn không biết $\implies$ ngay khi Alice và Bob trao đổi xong $1$ cặp tin nhắn, kẻ tấn công **tự động bị đá văng khỏi cuộc trò chuyện** (*Post-Compromise Security — PCS*)!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Hai hàm KDF của Double Ratchet — Perrin & Marlinspike, 2016).**

- **$\mathsf{KDF\_CK}(CK) \to (CK', MK)$:** Thường dùng HMAC-SHA256: $MK = \mathsf{HMAC}(CK, \texttt{0x01})$ và $CK' = \mathsf{HMAC}(CK, \texttt{0x02})$.
- **$\mathsf{KDF\_RK}(RK, dh\_out) \to (RK', CK)$:** Dùng HKDF lấy $RK$ làm salt và $dh\_out$ làm IKM, trả về khoá gốc mới $RK'$ và khoá chuỗi gửi/nhận mới $CK$.

</div>

<div class="textbook-statement" markdown="1">

**Bảo mật hai chiều thời gian của Double Ratchet:**

| Trường hợp kẻ tấn công | Cơ chế phòng vệ | Đạt được nhờ |
| :--- | :--- | :--- |
| Lộ khoá hiện tại, muốn đọc **tin nhắn quá khứ** | **Forward Secrecy** | Xoá `MK`/`CK` cũ (cả 2 ratchet) |
| Lộ khoá hiện tại, muốn đọc **tin nhắn tương lai** | **Post-Compromise Security (PCS)** | **DH Ratchet** tạo khoá DH mới ở lượt tiếp theo |

</div>

## Ví dụ minh hoạ và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Xử lý tin nhắn đến sai thứ tự).** Giả sử Alice gửi 3 tin `#1, #2, #3` liên tiếp, nhưng do mạng 4G chập chờn, Bob nhận được tin `#3` trước tin `#1` và `#2`:

- Bob thấy header của tin `#3` báo số thứ tự $n = 3$ (trong khi Bob đang ở $0$).
- Bob quay bánh cóc đối xứng tiến tới $3$ bước, **lưu tạm** `MK_1` và `MK_2` vào bộ đệm nhỏ `MKSKIPPED`, giải mã ngay tin `#3` bằng `MK_3`.
- Khi `#1` và `#2` đến muộn, Bob lấy `MK_1`, `MK_2` ra giải mã rồi xoá ngay chúng khỏi `MKSKIPPED`! (Giới hạn `MAX_SKIP` để chống tấn công DoS cạn RAM).

</div>

## Ứng dụng

Double Ratchet hiện bảo vệ hàng chục tỷ tin nhắn mỗi ngày trên Signal, WhatsApp, Facebook Messenger, Google Messages (RCS), Matrix (Olm) và được nghiên cứu mở rộng cho chat nhóm lớn trong chuẩn **MLS (RFC 9420)**.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong một đoạn hội thoại mà Alice gửi liên tiếp $5$ tin nhắn (Bob chưa trả lời), bánh cóc **Symmetric-Key** quay bao nhiêu lần và bánh cóc **DH** quay bao nhiêu lần?

<details markdown="1">
<summary>Đáp án</summary>

Bánh cóc **Symmetric-Key** quay **$5$ lần** (mỗi tin $1$ `MK` mới), còn bánh cóc **DH** quay **$0$ lần** (chỉ quay khi Bob gửi tin phản hồi mang theo khoá DH mới).

</details>

### Bậc 2: Hiểu khái niệm

Tại sao chỉ dùng **Symmetric-Key Ratchet** (không có DH Ratchet) thì đạt Forward Secrecy nhưng **không** đạt Post-Compromise Security (PCS)?

<details markdown="1">
<summary>Đáp án</summary>

Vì Symmetric-Key Ratchet là hoàn toàn tất định: nếu kẻ tấn công lấy được `CK` hiện tại, họ chỉ cần tự chạy hàm `KDF_CK` tiến tới là tính ra được toàn bộ `MK` của mọi tin nhắn tương lai!

</details>

### Bậc 3: Phân tích và Chứng minh

Nếu một kẻ tấn công **chủ động** đã lấy được trạng thái `RK` hiện tại của Alice và Bob, liệu DH Ratchet có tự chữa lành được không nếu kẻ tấn công chặn và thay thế khoá DH mới trên đường truyền?

<details markdown="1">
<summary>Đáp án</summary>

Không: nếu kẻ tấn công đang nắm `RK` và tích cực đứng giữa (MITM) thay thế khoá DH mới ở *mỗi* tin nhắn, chúng có thể duy trì quyền nghe lén. PCS bảo đảm tự chữa lành trước kẻ tấn công **thụ động** (lấy trộm khoá một lần rồi rút lui lắng nghe trên mạng).

</details>

### Bậc 4: So sánh và Tư duy phản biện

Tại sao các ứng dụng chat nhóm (như Signal Group / Sender Keys) lại chậm và khó mở rộng khi dùng trực tiếp Double Ratchet cặp đôi ($1$-1) cho nhóm $10.000$ người?

<details markdown="1">
<summary>Đáp án</summary>

Dùng Double Ratchet $1$-1 buộc người gửi phải mã hoá và gửi $10.000$ bản mã riêng biệt cho mỗi tin nhắn (độ phức tạp $O(N)$). Do đó các nhóm cực lớn chuyển sang **MLS (Messaging Layer Security, RFC 9420)** dùng cấu trúc **TreeKEM** đạt chi phí cập nhật khoá chỉ $O(\log N)$.

</details>

### Bậc 5: Khám phá mở rộng

Thử Tab 2 của Minh hoạ tương tác ở Bài 8: nhấn **Gửi tin nhắn** vài lần (quan sát `CK` thay đổi nhưng `RK` giữ nguyên), sau đó nhấn **Đổi khoá DH** (quan sát cả `RK` lẫn `CK` đều được làm mới).

**Luyện tập thêm.** Chạy `test_double_ratchet_and_pcs()` trong `labs/chapter13/test_lab13.py`.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Symmetric-Key Ratchet** tạo khoá riêng cho từng tin nhắn, bảo đảm **Forward Secrecy**.
- **DH Ratchet** trộn khoá Diffie–Hellman mới mỗi lượt đối thoại, bảo đảm **Post-Compromise Security (tự chữa lành)**.
- Cơ chế `MKSKIPPED` giúp giải mã an toàn cả tin nhắn đến trễ hoặc sai thứ tự.

</div>

## Tài liệu tham khảo

- T. Perrin, M. Marlinspike, *The Double Ratchet Algorithm*, Signal Specifications, 2016.

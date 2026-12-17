---
layout: post
title: "Ứng dụng hiện đại"
chapter: '14'
order: 10
lang: vi
categories:
- chapter14
excerpt: "Cách ZKP, MPC/TSS, cam kết và FHE vận hành trong zk-rollup, giao dịch ẩn danh, ví MPC, Private Set Intersection và học máy bảo mật."
---

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài này, người học có thể:

- ghép đúng nguyên thuỷ mật mã nâng cao (ZKP, MPC, OT, AHE/FHE, chữ ký vòng) với bài toán thực tế;
- phân tích đánh đổi về **hiệu năng, kích thước bằng chứng và mô hình tin cậy**;
- nhận diện các rủi ro triển khai thường gặp trong hệ thống thật.

</div>

## Bài toán mở đầu

Các ứng dụng hiện đại hiếm khi dùng đơn lẻ một thuật toán. Một hệ thống ví tài sản số, một nền tảng đấu giá trực tuyến hay một mạng Ethereum Layer-2 đều kết hợp **nhiều khối xây dựng của Chương 14** như các mảnh Lego. Hiểu rõ mảnh nào đặt ở đâu là kỹ năng cốt lõi của kỹ sư mật mã ứng dụng.

## Trực giác và Khám phá

Mỗi nguyên thuỷ trả lời một câu hỏi bảo mật khác nhau:

- *"Làm sao chứng minh tôi tính đúng mà không lộ bí mật?"* $\implies$ **ZKP / zk-SNARK / STARK**.
- *"Làm sao ký/quản lý khoá mà không ai giữ trọn vẹn khoá?"* $\implies$ **Shamir + MPC / TSS**.
- *"Làm sao tính toán trên dữ liệu của tôi mà đám mây không đọc được?"* $\implies$ **Paillier (AHE) / FHE**.
- *"Làm sao ký đại diện cho một nhóm mà không lộ người ký là ai?"* $\implies$ **Chữ ký vòng (Ring Signature)**.

## Định nghĩa và Kết quả chính

Bản đồ ứng dụng thực tế tiêu biểu:

| Ứng dụng | Nguyên thuỷ chính | Thuộc tính bảo mật đạt được | Thách thức kỹ thuật |
| :--- | :--- | :--- | :--- |
| **zk-Rollup (Layer-2)** | zk-SNARK / STARK | Tính gọn (succinctness) & đúng đắn thực thi | Thời gian tạo bằng chứng (prover time) |
| **Giao dịch riêng tư** | Cam kết Pedersen, Bulletproofs, chữ ký vòng | Ẩn số tiền, ẩn người gửi/nhận | Kích thước bằng chứng, tuân thủ quy định |
| **Ví MPC / Lưu ký** | Shamir $(t, n)$, Paillier, OT | Không điểm lỗi đơn (no single point of failure) | Số vòng tương tác & bảo mật kênh mạng |
| **Kiểm tra mật khẩu rò rỉ** | PSI dựa trên OT / OPRF | Không lộ mật khẩu người dùng cho máy chủ | Băng thông khi tập dữ liệu hàng tỷ dòng |
| **AI bảo mật (zkML / FHE-ML)** | CKKS / TFHE / SNARK | Ẩn dữ liệu y tế hoặc trọng số mô hình | Chi phí tính toán tăng $10^2$–$10^4$ lần |

## Ví dụ minh hoạ và Tính toán

Trong một **giao dịch ẩn danh (confidential transaction)** dùng cam kết Pedersen $C = g^v h^r$: nếu người dùng gửi tiền đầu vào $v_{\mathrm{in}} = 10$ thành hai đầu ra $v_1 = 7, v_2 = 3$ với $r_{\mathrm{in}} = r_1 + r_2$, người kiểm tra chỉ cần kiểm tra đẳng thức **đồng cấu**:

$$C_1 \cdot C_2 = g^{v_1 + v_2} h^{r_1 + r_2} = g^{v_{\mathrm{in}}} h^{r_{\mathrm{in}}} = C_{\mathrm{in}},$$

mà **không biết** các số $10, 7, 3$. Tuy nhiên, nếu không kèm bằng chứng phạm vi (**range proof**, như Bulletproofs), kẻ xấu có thể đặt $v_1 = 100$ và $v_2 = -90 \equiv p - 90$ để tạo tiền giả từ không khí!

## Ứng dụng

Từ tính năng **Private Relay / Password Checkup** trong trình duyệt, chữ ký **LSAG/CLSAG** bảo mật giao dịch, đến chứng minh khả năng thanh toán (**Proof of Solvency**) của các sàn giao dịch dùng cây Merkle + cam kết Pedersen + zk-SNARK, mật mã nâng cao đang chuyển dần từ phòng thí nghiệm sang tiêu chuẩn công nghiệp.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

Trong ví dụ cam kết Pedersen trên, nếu $r_{\mathrm{in}} = 12$ và người gửi chọn ngẫu nhiên $r_1 = 5$, hỏi phải chọn $r_2$ bằng bao nhiêu để $C_{\mathrm{in}} = C_1 \cdot C_2$?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Cần $r_1 + r_2 \equiv r_{\mathrm{in}} \pmod q$, nên $r_2 = 12 - 5 = 7$.
</details>

### Bậc 2: Áp dụng và chứng minh ngắn

Giải thích vì sao **giao dịch ẩn danh** dùng cam kết Pedersen bắt buộc phải đi kèm **range proof** (ví dụ $0 \le v < 2^{64}$).

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Vì phép toán diễn ra modulo cấp nhóm $q$, một số "âm" như $-90 \equiv q - 90$ vẫn cộng lại khớp $10$, cho phép kẻ xấu tự đúc số tiền khổng lồ ở đầu ra còn lại nếu không bị chặn khoảng giá trị dương.
</details>

### Bậc 3: Phân tích

Nếu một sàn giao dịch chỉ công bố **Proof of Assets** (tổng tài sản ví nóng/lạnh) mà không kèm **Proof of Liabilities** (tổng số dư khách hàng, thường dùng Merkle Sum Tree + zk-SNARK), bằng chứng khả năng thanh toán thiếu sót gì?

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Không có tổng nợ phải trả (liabilities), người dùng không thể biết tài sản có đủ trả cho tất cả khách hàng hay không (và mỗi khách hàng cần kiểm tra sự tồn tại của chính mình trong cây tổng hợp).
</details>

### Bậc 4: Lập trình / Thực hành

Chạy `pedersen_commit` và `pedersen_verify` trong `labs/chapter14/lab14_shamir_pedersen.py` để kiểm chứng tính đồng cấu $C(v_1, r_1)\cdot C(v_2, r_2) = C(v_1 + v_2, r_1 + r_2)$.

<details markdown="1">
<summary>Gợi ý / Lời giải</summary>
Đã được kiểm thử tự động trong `test_pedersen_commitment` của `labs/chapter14/test_lab14.py`.
</details>

### Bậc 5: Khám phá mở rộng

So sánh hai kiến trúc **chữ ký vòng liên kết được (Linkable Ring Signature)** và **chữ ký nhóm (Group Signature)** trong bài toán bỏ phiếu và chống chi tiêu kép (double spending).

**Luyện tập thêm.**

1. Nêu một lợi ích rõ rệt và một hạn chế của ví **MPC** so với **multisig** trên blockchain.
2. Trong mô hình zk-rollup, nếu bên tạo bằng chứng (prover) ngừng hoạt động (offline), tiền của người dùng có bị mất không?

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hệ thống hiện đại phối hợp nhiều nguyên thuỷ: **ZKP** (kiểm chứng tính đúng), **MPC/TSS** (chia sẻ quyền ký), **FHE/AHE** (tính trên dữ liệu mã hoá) và **chữ ký vòng** (ẩn danh trong nhóm).
- Cam kết **Pedersen** cộng đồng cấu luôn cần đi kèm **range proof** để chặn tấn công tràn số âm modulo $q$.
- Lựa chọn công nghệ luôn xoay quanh tam giác đánh đổi: **tốc độ tính toán – băng thông – giả định tin cậy**.

</div>

## Tài liệu tham khảo

- Bünz, B., Bootle, J., Boneh, D., Poelstra, A., Wuille, P., & Maxwell, G. (2018). *Bulletproofs: Short Proofs for Confidential Transactions and More*. IEEE S&P.
- Thomas, K. et al. (2019). *Protecting Accounts from Credential Stuffing with Password Breach Alerting*. USENIX Security.

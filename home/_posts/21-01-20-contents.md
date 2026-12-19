---
layout: post
title: Nội dung khoá học
chapter: home
order: 2
---

## Tổng quan các chương

Khoá học gồm **9 phần, 16 chương** (Chương 00 đến 15), khoảng 95 bài lõi và 48 bài cuối chương. Một học kỳ dùng Chương 00 đến 12; Chương 13 đến 15 là phần mở rộng tự học.

---

## Phần I. Nền tảng (Chương 00–03)

### [Chương 00: Nhập môn mật mã và mô hình kẻ tấn công]({{ site.baseurl }}/contents/vi/chapter00/) (5 bài lõi + 3 bài cuối chương)

Mật mã học bảo vệ điều gì và dựa trên giả định nào. Chương này đặt nền cho cả khoá: nguyên lý Kerckhoffs, bốn mô hình kẻ tấn công (COA, KPA, CPA, CCA) và cách phát biểu an toàn bằng trò chơi giữa kẻ tấn công và người thách đấu.

### [Chương 01: Mật mã cổ điển và thám mã]({{ site.baseurl }}/contents/vi/chapter01/) (6 bài lõi + 3 bài cuối chương)

Caesar, thay thế đơn bảng, Vigenère, Hill và Enigma: mỗi mã được xây, rồi bị phá bằng phân tích tần suất, chỉ số trùng hợp, Kasiski hoặc tấn công biết bản rõ. Cuối chương là giấu tin (steganography).

### [Chương 02: Lý thuyết thông tin Shannon]({{ site.baseurl }}/contents/vi/chapter02/) (5 bài lõi + 3 bài cuối chương)

Entropy đo độ bất định của khoá và thông điệp. Từ đó định nghĩa bí mật hoàn hảo, chứng minh one-time pad đạt được nó, và chỉ ra giới hạn: khoá phải dài bằng thông điệp. Khoảng duy nhất cho biết khi nào bản mã xác định được bản rõ.

### [Chương 03: An toàn tính toán và tính ngẫu nhiên]({{ site.baseurl }}/contents/vi/chapter03/) (5 bài lõi + 3 bài cuối chương)

Bí mật hoàn hảo quá đắt, nên mật mã hiện đại dùng an toàn tính toán: kẻ tấn công thời gian đa thức chỉ thắng với lợi thế không đáng kể. Chương này giới thiệu PRG, PRF, PRP, kỹ thuật chứng minh bằng rút gọn, lập luận lai (hybrid argument) và bộ sinh số ngẫu nhiên an toàn.

---

## Phần II. Mật mã đối xứng hiện đại (Chương 04–06)

### [Chương 04: Mã dòng]({{ site.baseurl }}/contents/vi/chapter04/) (5 bài lõi + 3 bài cuối chương)

Mã dòng biến khoá ngắn thành dòng khoá giả ngẫu nhiên. LFSR và thuật toán Berlekamp–Massey, các điểm lệch của RC4, thiết kế ARX của ChaCha20, và vì sao dùng lại dòng khoá (two-time pad) phá vỡ mọi thứ.

### [Chương 05: Mã khối]({{ site.baseurl }}/contents/vi/chapter05/) (7 bài lõi + 3 bài cuối chương)

Mã khối là hoán vị giả ngẫu nhiên có khoá. Mạng Feistel và DES, 3DES và tấn công meet-in-the-middle, trường hữu hạn GF(2^8), AES chi tiết từng vòng, thám mã vi sai và tuyến tính, cuối cùng là tấn công kênh kề.

### [Chương 06: Chế độ hoạt động và mã hoá có xác thực]({{ site.baseurl }}/contents/vi/chapter06/) (6 bài lõi + 3 bài cuối chương)

Một mã khối chưa phải là một hệ mã. ECB làm lộ cấu trúc, CBC và CTR đạt IND-CPA, padding oracle phá CBC không xác thực, và AEAD (Encrypt-then-MAC, AES-GCM, ChaCha20-Poly1305) cho cả bảo mật lẫn toàn vẹn.

---

## Phần III. Toàn vẹn và xác thực (Chương 07)

### [Chương 07: Hàm băm, MAC và dẫn xuất khoá]({{ site.baseurl }}/contents/vi/chapter07/) (6 bài lõi + 3 bài cuối chương)

Hàm băm mật mã và ba tính chất của nó, cấu trúc Merkle–Damgård và tấn công kéo dài, bọt biển và SHA-3, nghịch lý ngày sinh, HMAC và Poly1305, hàm dẫn xuất khoá (HKDF, Argon2) và cây Merkle.

---

## Phần IV. Nền tảng số học và đại số (Chương 08)

### [Chương 08: Nền tảng số học và đại số]({{ site.baseurl }}/contents/vi/chapter08/) (6 bài lõi + 3 bài cuối chương)

Công cụ toán cho khoá công khai: thuật toán Euclid mở rộng, nhóm cyclic và định lý Lagrange, Fermat, Euler và định lý phần dư Trung Hoa, lũy thừa nhanh, kiểm tra nguyên tố Miller–Rabin, trường hữu hạn và thặng dư bậc hai.

---

## Phần V. Khoá công khai cổ điển (Chương 09–10)

### [Chương 09: Logarit rời rạc và trao đổi khoá]({{ site.baseurl }}/contents/vi/chapter09/) (6 bài lõi + 3 bài cuối chương)

Bài toán logarit rời rạc, Diffie–Hellman với giả thiết CDH và DDH, mã hoá ElGamal, tấn công người đứng giữa, và các thuật toán giải DLP: baby-step giant-step, Pollard rho, Pohlig–Hellman.

### [Chương 10: RSA]({{ site.baseurl }}/contents/vi/chapter10/) (7 bài lõi + 3 bài cuối chương)

Bài toán RSA, sinh khoá và CRT-RSA, vì sao RSA sách giáo khoa không an toàn, OAEP và an toàn CCA, các thuật toán phân tích thừa số và các tấn công Wiener, Håstad, Coppersmith, Bleichenbacher.

---

## Phần VI. Đường cong elliptic (Chương 11)

### [Chương 11: Mật mã đường cong elliptic]({{ site.baseurl }}/contents/vi/chapter11/) (7 bài lõi + 3 bài cuối chương)

Đường cong elliptic trên số thực và trên trường hữu hạn nguyên tố, định lý Hasse, bài toán ECDLP, đường cong Montgomery và X25519, ECDSA cùng sự cố nonce lặp ở PS3, Ed25519, và nhập môn pairing với chữ ký BLS.

---

## Phần VII. Chữ ký số, PKI và giao thức (Chương 12–13)

### [Chương 12: Chữ ký số và PKI]({{ site.baseurl }}/contents/vi/chapter12/) (5 bài lõi + 3 bài cuối chương)

Định nghĩa chữ ký số và an toàn EUF-CMA, RSA-PSS, chữ ký Schnorr và biến đổi Fiat–Shamir, chứng chỉ X.509, PKI và Certificate Transparency, chữ ký dựa trên hàm băm.

### [Chương 13: Giao thức an toàn trong thực tế]({{ site.baseurl }}/contents/vi/chapter13/) (5 bài lõi + 3 bài cuối chương)

TLS 1.3 và lịch khoá, bí mật tiến (forward secrecy) và 0-RTT, Signal với X3DH và Double Ratchet, SSH, WireGuard và khung Noise, WebAuthn và passkey. Các lỗi lịch sử như Heartbleed, POODLE, Logjam được phân tích ở bài cuối chương.

---

## Phần VIII. Mật mã nâng cao (Chương 14)

### [Chương 14: Mật mã nâng cao]({{ site.baseurl }}/contents/vi/chapter14/) (7 bài lõi + 3 bài cuối chương)

Chứng minh không tiết lộ tri thức từ bài toán tô màu đồ thị đến giao thức Σ và tổng quan zk-SNARK (R1CS, Groth16, PLONK), chia sẻ bí mật Shamir, truyền mù và tính toán đa bên Yao, mã hoá đồng cấu (Paillier, BFV, CKKS, FHE), cam kết và chữ ký vòng.

---

## Phần IX. Mật mã hậu lượng tử (Chương 15)

### [Chương 15: Mật mã hậu lượng tử]({{ site.baseurl }}/contents/vi/chapter15/) (7 bài lõi + 3 bài cuối chương)

Shor và Grover đe doạ gì, lưới và các bài toán SVP, CVP, thuật toán LLL, LWE và Module-LWE, ba chuẩn NIST ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), di trú lai X25519MLKEM768 và so sánh với QKD/BB84.

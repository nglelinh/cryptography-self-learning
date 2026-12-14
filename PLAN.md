# Kế hoạch khoá Mật mã học tự học

Khoá học song ngữ Việt – Anh (mặc định tiếng Việt) cho sinh viên đại học. Site: https://cryptography-self-learning.pages.dev. Kho: `nglelinh/cryptography-self-learning`. Tệp này là kế hoạch; nội dung bài giảng viết cuốn chiếu theo các Phase ở mục 9.

## 1. Mục tiêu và đối tượng

**Đối tượng.** Sinh viên năm hai đến năm cuối ngành công nghệ thông tin, an toàn thông tin, toán – tin và khoa học dữ liệu. Có thể dùng song song với môn Mật mã học hoặc An toàn thông tin.

**Mức độ chặt chẽ: cân bằng.** Mỗi cấu trúc được xây từ đầu, nêu rõ định nghĩa an toàn (trò chơi giữa kẻ tấn công và người thách đấu), chứng minh bằng các rút gọn cốt lõi theo hướng Katz–Lindell và Paar–Pelzl, rồi được tấn công thử bằng mã Python. Phần chứng minh dài (ví dụ an toàn CCA đầy đủ của OAEP) chỉ phác thảo ý tưởng và dẫn nguồn.

**Sau khoá học, sinh viên có thể:**

- phát biểu an toàn của một hệ mã bằng trò chơi và đọc một chứng minh bằng rút gọn;
- giải thích và tấn công thử mã dòng, mã khối, các chế độ hoạt động, hàm băm, MAC, mã hoá có xác thực;
- dùng số học modulo, nhóm, trường hữu hạn và đường cong elliptic để tự cài RSA, Diffie–Hellman, ECDSA;
- mô tả TLS 1.3, Signal, WireGuard, WebAuthn và chỉ ra các lỗi lịch sử (Heartbleed, POODLE, Logjam);
- hiểu chứng minh không tiết lộ tri thức, chia sẻ bí mật, tính toán đa bên, mã hoá đồng cấu;
- nắm tác động của Shor và Grover, cấu trúc LWE và ba chuẩn NIST ML-KEM, ML-DSA, SLH-DSA.

## 2. Kiến thức cần có

- Số học và đại số năm thứ nhất: số nguyên, đồng dư, ma trận, xác suất rời rạc. Chương 08 ôn lại và mở rộng phần số học cần cho khoá công khai.
- Biết đọc Python cơ bản. Mọi phần thực hành dùng Python 3 và SymPy; không cần biết trước thư viện mật mã.
- Không yêu cầu biết lý thuyết độ phức tạp; Chương 03 giới thiệu đủ các khái niệm cần dùng (thời gian đa thức, lợi thế không đáng kể).

## 3. Quy ước viết bài

Quy ước chi tiết (có hiệu lực với mọi lần viết bài) nằm trong `.cursor/rules/cryptography-lessons.mdc` và `AGENTS.md`. Tóm tắt:

- Tệp bài: `contents/{vi,en}/chapterCC/_posts/YYYY-MM-DD-CC_LL_Ten_Bai.md`; bản `vi` và `en` cùng `chapter` và `order`. Bài cuối chương có `order` nối tiếp bài lõi (Thư viện Minh hoạ, Lịch sử, Ứng dụng hiện đại).
- Front matter: `layout: post`, `title`, `chapter`, `order`, `lang`, `categories: [chapterCC]`, `excerpt`. Không dùng nhãn "Bắt buộc" hay "Tuỳ chọn".
- Mục `##`, `###` tự đánh số 1., 1.1, không kèm số bài và không gõ số tay.
- Khối: `textbook-definition`, `textbook-theorem` (cũng dùng cho Bổ đề, Hệ quả), `textbook-proof` (tự thêm ∎), `textbook-statement` cho giả thuyết, nguyên lý, quy tắc và mọi phát biểu quan trọng.
- Công thức: `$...$` trong khối HTML (`<p>`, `<div markdown="1">`...), `$$...$$` trong đoạn markdown và bảng. Không dùng `|` trần trong công thức. `python3 tools/check_latex.py --root . --site _site --quiet` phải báo 0 lỗi.
- Minh hoạ nhúng bằng `{% include interactive-frame.html %}`; reel bằng `{% include reel.html %}`.
- Mọi số liệu trong ví dụ và đáp số bài tập được kiểm bằng Python hoặc SymPy trước khi đăng.
- Không có thông tin cá nhân trên site (tên, email, tiểu sử, liên hệ, bản quyền ghi tên), không liên kết GitHub, không dữ liệu sinh viên (`2026/` nằm trong `.gitignore`).

## 4. Tổng quan 9 phần, 16 chương

Một học kỳ dùng Chương 00 đến 12 (lõi). Chương 13 đến 15 là phần mở rộng tự học. Mỗi chương gồm các bài lõi cộng 3 bài cuối chương: **Thư viện Minh hoạ**, **Lịch sử**, **Ứng dụng hiện đại**.

| Chương | Tên | Bài lõi | Bài cuối chương |
|---|---|---|---|
| | **Phần I. Nền tảng** | | |
| 00 | Nhập môn mật mã và mô hình kẻ tấn công | 5 | 3 |
| 01 | Mật mã cổ điển và thám mã | 6 | 3 |
| 02 | Lý thuyết thông tin Shannon | 5 | 3 |
| 03 | An toàn tính toán và tính ngẫu nhiên | 5 | 3 |
| | **Phần II. Mật mã đối xứng hiện đại** | | |
| 04 | Mã dòng | 5 | 3 |
| 05 | Mã khối | 7 | 3 |
| 06 | Chế độ hoạt động và mã hoá có xác thực | 6 | 3 |
| | **Phần III. Toàn vẹn và xác thực** | | |
| 07 | Hàm băm, MAC và dẫn xuất khoá | 6 | 3 |
| | **Phần IV. Nền tảng số học và đại số** | | |
| 08 | Nền tảng số học và đại số | 6 | 3 |
| | **Phần V. Khoá công khai cổ điển** | | |
| 09 | Logarit rời rạc và trao đổi khoá | 6 | 3 |
| 10 | RSA | 7 | 3 |
| | **Phần VI. Đường cong elliptic** | | |
| 11 | Mật mã đường cong elliptic | 7 | 3 |
| | **Phần VII. Chữ ký số, PKI và giao thức** | | |
| 12 | Chữ ký số và PKI | 5 | 3 |
| 13 | Giao thức an toàn trong thực tế | 5 | 3 |
| | **Phần VIII. Mật mã nâng cao** | | |
| 14 | Mật mã nâng cao | 7 | 3 |
| | **Phần IX. Mật mã hậu lượng tử** | | |
| 15 | Mật mã hậu lượng tử | 7 | 3 |
| | **Tổng** | **95** | **48** |

## 5. Kế hoạch từng chương

### Phần I. Nền tảng

#### Chương 00. Nhập môn mật mã và mô hình kẻ tấn công (Introduction to Cryptography and Adversary Models)

Mật mã học bảo vệ điều gì và dựa trên giả định nào. Chương này đặt nền cho cả khoá: nguyên lý Kerckhoffs, bốn mô hình kẻ tấn công (COA, KPA, CPA, CCA) và cách phát biểu an toàn bằng trò chơi giữa kẻ tấn công và người thách đấu.

**Bài lõi:**

1. Bài 00.01: Mật mã học là gì: bảo mật, toàn vẹn, xác thực, chống chối bỏ
2. Bài 00.02: Mô hình mật mã và nguyên lý Kerckhoffs
3. Bài 00.03: Mô hình kẻ tấn công: COA, KPA, CPA, CCA
4. Bài 00.04: Trò chơi an toàn và định nghĩa không phân biệt được
5. Bài 00.05: Công cụ toán và Python dùng xuyên suốt khoá (xác suất, modulo, SymPy)

**Bài cuối chương:**

6. Bài 00.06: Thư viện Minh hoạ của chương
7. Bài 00.07: Lịch sử: Từ mật thư cổ đại đến mật mã hiện đại
8. Bài 00.08: Ứng dụng hiện đại: Mật mã trong đời sống: HTTPS, ví điện tử, tin nhắn

- **Python lab** (`labs/chapter00/`): lab00_games.py: khung trò chơi IND và đo lợi thế của kẻ tấn công bằng mô phỏng
- **Minh hoạ dùng lại:** chưa có sẵn, sẽ viết mới (Minh hoạ tự chứa trong `interactives/chapter00/`)
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Bốn kiểu tấn công COA, KPA, CPA, CCA; Trò chơi phân biệt: kẻ tấn công đoán bit

#### Chương 01. Mật mã cổ điển và thám mã (Classical Ciphers and Cryptanalysis)

Caesar, thay thế đơn bảng, Vigenère, Hill và Enigma: mỗi mã được xây, rồi bị phá bằng phân tích tần suất, chỉ số trùng hợp, Kasiski hoặc tấn công biết bản rõ. Cuối chương là giấu tin (steganography).

**Bài lõi:**

1. Bài 01.01: Mã dịch chuyển và mã Caesar
2. Bài 01.02: Mã thay thế đơn bảng và phân tích tần suất
3. Bài 01.03: Vigenère, chỉ số trùng hợp và phương pháp Kasiski
4. Bài 01.04: Mã Hill và tấn công khi biết bản rõ
5. Bài 01.05: Máy Enigma và điểm yếu cấu trúc
6. Bài 01.06: Giấu tin (steganography) và cách phát hiện

**Bài cuối chương:**

7. Bài 01.07: Thư viện Minh hoạ của chương
8. Bài 01.08: Lịch sử: Enigma và Bletchley Park
9. Bài 01.09: Ứng dụng hiện đại: Giấu tin và thuỷ vân số

- **Python lab** (`labs/chapter01/`): lab01_caesar_freq.py: vét cạn Caesar và phá thay thế đơn bảng bằng tần suất; lab01_vigenere_kasiski.py: tìm độ dài khoá và khôi phục khoá Vigenère; lab01_hill_kpa.py: khôi phục ma trận khoá Hill từ cặp bản rõ - bản mã
- **Minh hoạ dùng lại:** `steganography_demo`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Phá Caesar bằng tần suất chữ cái; Vigenère bị Kasiski bẻ khoá
- **Liên kết chéo:** Toán rời rạc (đồng dư), Đại số tuyến tính (ma trận khả nghịch modulo)

#### Chương 02. Lý thuyết thông tin Shannon (Shannon's Information Theory)

Entropy đo độ bất định của khoá và thông điệp. Từ đó định nghĩa bí mật hoàn hảo, chứng minh one-time pad đạt được nó, và chỉ ra giới hạn: khoá phải dài bằng thông điệp. Khoảng duy nhất cho biết khi nào bản mã xác định được bản rõ.

**Bài lõi:**

1. Bài 02.01: Entropy Shannon và độ bất định
2. Bài 02.02: Bí mật hoàn hảo
3. Bài 02.03: One-time pad và tính tối ưu
4. Bài 02.04: Giới hạn của bí mật hoàn hảo: độ dài khoá
5. Bài 02.05: Khoảng duy nhất và độ dư của ngôn ngữ

**Bài cuối chương:**

6. Bài 02.06: Thư viện Minh hoạ của chương
7. Bài 02.07: Lịch sử: Shannon năm 1949 và ra đời của mật mã hiện đại
8. Bài 02.08: Ứng dụng hiện đại: Nguồn entropy thật và sinh khoá

- **Python lab** (`labs/chapter02/`): lab02_entropy_otp.py: tính entropy, kiểm tra bí mật hoàn hảo của OTP, phá two-time pad
- **Minh hoạ dùng lại:** chưa có sẵn, sẽ viết mới (Minh hoạ tự chứa trong `interactives/chapter02/`)
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Entropy: đo độ bất định; One-time pad hoàn hảo, two-time pad vỡ
- **Liên kết chéo:** Xác suất và thống kê

#### Chương 03. An toàn tính toán và tính ngẫu nhiên (Computational Security and Randomness)

Bí mật hoàn hảo quá đắt, nên mật mã hiện đại dùng an toàn tính toán: kẻ tấn công thời gian đa thức chỉ thắng với lợi thế không đáng kể. Chương này giới thiệu PRG, PRF, PRP, kỹ thuật chứng minh bằng rút gọn, lập luận lai (hybrid argument) và bộ sinh số ngẫu nhiên an toàn.

**Bài lõi:**

1. Bài 03.01: An toàn tính toán, tham số bảo mật và lợi thế không đáng kể
2. Bài 03.02: Máy sinh giả ngẫu nhiên (PRG) và bộ phân biệt
3. Bài 03.03: Hàm và hoán vị giả ngẫu nhiên (PRF, PRP)
4. Bài 03.04: Chứng minh bằng rút gọn và lập luận lai
5. Bài 03.05: Bộ sinh số ngẫu nhiên an toàn (CSPRNG) và sự cố thực tế

**Bài cuối chương:**

6. Bài 03.06: Thư viện Minh hoạ của chương
7. Bài 03.07: Lịch sử: Từ Blum–Micali đến Goldreich–Goldwasser–Micali
8. Bài 03.08: Ứng dụng hiện đại: getrandom, /dev/urandom và hạt giống an toàn

- **Python lab** (`labs/chapter03/`): lab03_prg_distinguisher.py: bộ phân biệt cho PRG yếu và đo lợi thế; lab03_lcg_predict.py: đoán đầu ra bộ sinh đồng dư tuyến tính
- **Minh hoạ dùng lại:** chưa có sẵn, sẽ viết mới (Minh hoạ tự chứa trong `interactives/chapter03/`)
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Hybrid argument qua chuỗi trò chơi; Bộ phân biệt PRG: thắng hơn 50%
- **Liên kết chéo:** Toán rời rạc (xác suất, độ phức tạp)

### Phần II. Mật mã đối xứng hiện đại

#### Chương 04. Mã dòng (Stream Ciphers)

Mã dòng biến khoá ngắn thành dòng khoá giả ngẫu nhiên. LFSR và thuật toán Berlekamp–Massey, các điểm lệch của RC4, thiết kế ARX của ChaCha20, và vì sao dùng lại dòng khoá (two-time pad) phá vỡ mọi thứ.

**Bài lõi:**

1. Bài 04.01: Mã dòng và dòng khoá giả ngẫu nhiên
2. Bài 04.02: Thanh ghi dịch LFSR và thuật toán Berlekamp–Massey
3. Bài 04.03: RC4 và các điểm lệch thống kê
4. Bài 04.04: ChaCha20
5. Bài 04.05: Dùng lại dòng khoá (two-time pad) và tấn công

**Bài cuối chương:**

6. Bài 04.06: Thư viện Minh hoạ của chương
7. Bài 04.07: Lịch sử: A5/1, WEP và sự suy tàn của RC4
8. Bài 04.08: Ứng dụng hiện đại: ChaCha20 trong TLS và WireGuard

- **Python lab** (`labs/chapter04/`): lab04_lfsr_bm.py: sinh LFSR và khôi phục đa thức bằng Berlekamp–Massey; lab04_rc4_bias.py: đo độ lệch byte thứ hai của RC4; lab04_chacha20.py: cài ChaCha20 và kiểm bằng vector thử RFC 8439
- **Minh hoạ dùng lại:** chưa có sẵn, sẽ viết mới (Minh hoạ tự chứa trong `interactives/chapter04/`)
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** LFSR dịch bit và Berlekamp–Massey; ChaCha20: vòng quarter-round
- **Liên kết chéo:** Đại số tuyến tính (đại số trên GF(2))

#### Chương 05. Mã khối (Block Ciphers)

Mã khối là hoán vị giả ngẫu nhiên có khoá. Mạng Feistel và DES, 3DES và tấn công meet-in-the-middle, trường hữu hạn GF(2^8), AES chi tiết từng vòng, thám mã vi sai và tuyến tính, cuối cùng là tấn công kênh kề.

**Bài lõi:**

1. Bài 05.01: Mã khối và hoán vị giả ngẫu nhiên có khoá
2. Bài 05.02: Mạng Feistel và DES
3. Bài 05.03: 3DES, tìm khoá vét cạn và meet-in-the-middle
4. Bài 05.04: Trường hữu hạn `GF(2^8)` cho AES
5. Bài 05.05: AES chi tiết: SubBytes, ShiftRows, MixColumns, AddRoundKey và lịch khoá
6. Bài 05.06: Thám mã vi sai và tuyến tính
7. Bài 05.07: Tấn công kênh kề: thời gian và bộ nhớ đệm

**Bài cuối chương:**

8. Bài 05.08: Thư viện Minh hoạ của chương
9. Bài 05.09: Lịch sử: Từ DES đến cuộc thi chọn AES
10. Bài 05.10: Ứng dụng hiện đại: AES-NI và mã hoá đĩa

- **Python lab** (`labs/chapter05/`): lab05_gf256.py: số học GF(2^8) và bảng nghịch đảo; lab05_aes_from_scratch.py: AES-128 tự cài, kiểm bằng vector FIPS 197; lab05_diff_toy.py: thám mã vi sai trên mạng SPN nhỏ
- **Minh hoạ dùng lại:** `aes_encryption`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Feistel: hai nửa hoán đổi; AES: một vòng trên ma trận 4×4
- **Liên kết chéo:** Đại số tuyến tính, Toán rời rạc (trường hữu hạn)

#### Chương 06. Chế độ hoạt động và mã hoá có xác thực (Modes of Operation and Authenticated Encryption)

Một mã khối chưa phải là một hệ mã. ECB làm lộ cấu trúc, CBC và CTR đạt IND-CPA, padding oracle phá CBC không xác thực, và AEAD (Encrypt-then-MAC, AES-GCM, ChaCha20-Poly1305) cho cả bảo mật lẫn toàn vẹn.

**Bài lõi:**

1. Bài 06.01: ECB và vì sao hình chim cánh cụt lộ ra
2. Bài 06.02: CBC, CTR và an toàn IND-CPA
3. Bài 06.03: Đệm (padding) và tấn công padding oracle
4. Bài 06.04: MAC và Encrypt-then-MAC
5. Bài 06.05: Mã hoá có xác thực AEAD: AES-GCM
6. Bài 06.06: ChaCha20-Poly1305 và hậu quả dùng lại nonce

**Bài cuối chương:**

7. Bài 06.07: Thư viện Minh hoạ của chương
8. Bài 06.08: Lịch sử: BEAST, Lucky13 và các tấn công vào CBC trong TLS
9. Bài 06.09: Ứng dụng hiện đại: AEAD trong TLS 1.3 và lưu trữ đám mây

- **Python lab** (`labs/chapter06/`): lab06_ecb_detect.py: nhận diện ECB và cắt dán khối; lab06_padding_oracle.py: giải mã CBC bằng padding oracle; lab06_ctr_nonce_reuse.py: khôi phục bản rõ khi dùng lại nonce CTR/GCM
- **Minh hoạ dùng lại:** `aes_encryption`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Chim cánh cụt ECB so với CBC; Padding oracle đoán từng byte

### Phần III. Toàn vẹn và xác thực

#### Chương 07. Hàm băm, MAC và dẫn xuất khoá (Hash Functions, MACs and Key Derivation)

Hàm băm mật mã và ba tính chất của nó, cấu trúc Merkle–Damgård và tấn công kéo dài, bọt biển và SHA-3, nghịch lý ngày sinh, HMAC và Poly1305, hàm dẫn xuất khoá (HKDF, Argon2) và cây Merkle.

**Bài lõi:**

1. Bài 07.01: Hàm băm mật mã và ba tính chất
2. Bài 07.02: Merkle–Damgård, SHA-2 và tấn công kéo dài
3. Bài 07.03: Cấu trúc bọt biển và SHA-3
4. Bài 07.04: Nghịch lý ngày sinh và tìm va chạm
5. Bài 07.05: HMAC, Poly1305 và hàm dẫn xuất khoá (HKDF, Argon2)
6. Bài 07.06: Cây Merkle và cam kết dữ liệu

**Bài cuối chương:**

7. Bài 07.07: Thư viện Minh hoạ của chương
8. Bài 07.08: Lịch sử: Va chạm MD5 và SHA-1 (SHAttered)
9. Bài 07.09: Ứng dụng hiện đại: Git, chứng minh toàn vẹn và băm mật khẩu

- **Python lab** (`labs/chapter07/`): lab07_length_extension.py: tấn công kéo dài trên MAC dạng H(k||m); lab07_birthday.py: tìm va chạm trên băm rút gọn; lab07_hmac_merkle.py: cài HMAC và cây Merkle, kiểm bằng hashlib
- **Minh hoạ dùng lại:** `hash_functions_demo`, `blockchain_fundamentals`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Va chạm và nghịch lý ngày sinh; Cây Merkle và bằng chứng thuộc về
- **Liên kết chéo:** Blockchain (cây Merkle)

### Phần IV. Nền tảng số học và đại số

#### Chương 08. Nền tảng số học và đại số (Number-Theoretic and Algebraic Foundations)

Công cụ toán cho khoá công khai: thuật toán Euclid mở rộng, nhóm cyclic và định lý Lagrange, Fermat, Euler và định lý phần dư Trung Hoa, lũy thừa nhanh, kiểm tra nguyên tố Miller–Rabin, trường hữu hạn và thặng dư bậc hai.

**Bài lõi:**

1. Bài 08.01: Euclid mở rộng và nghịch đảo modulo
2. Bài 08.02: Nhóm, nhóm cyclic và định lý Lagrange
3. Bài 08.03: Fermat, Euler và định lý phần dư Trung Hoa
4. Bài 08.04: Lũy thừa nhanh và độ phức tạp bit
5. Bài 08.05: Kiểm tra nguyên tố Miller–Rabin và sinh số nguyên tố
6. Bài 08.06: Trường hữu hạn, `F_p`, `F_{p^n}` và thặng dư bậc hai

**Bài cuối chương:**

7. Bài 08.07: Thư viện Minh hoạ của chương
8. Bài 08.08: Lịch sử: Fermat, Euler, Gauss và nguồn gốc lý thuyết số
9. Bài 08.09: Ứng dụng hiện đại: Sinh số nguyên tố trong thư viện thực tế

- **Python lab** (`labs/chapter08/`): lab08_xgcd_crt.py: Euclid mở rộng và CRT, kiểm bằng SymPy; lab08_fastpow_mr.py: lũy thừa nhanh và Miller–Rabin; lab08_tonelli_shanks.py: căn bậc hai modulo
- **Minh hoạ dùng lại:** `number_theory_foundations`, `sieve-primes (math-lover)`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Euclid mở rộng từng bước; Lũy thừa nhanh và Miller–Rabin
- **Liên kết chéo:** Toán rời rạc (chương 15: lý thuyết số), Math Enthusiast

### Phần V. Khoá công khai cổ điển

#### Chương 09. Logarit rời rạc và trao đổi khoá (Discrete Logarithm and Key Exchange)

Bài toán logarit rời rạc, Diffie–Hellman với giả thiết CDH và DDH, mã hoá ElGamal, tấn công người đứng giữa, và các thuật toán giải DLP: baby-step giant-step, Pollard rho, Pohlig–Hellman.

**Bài lõi:**

1. Bài 09.01: Bài toán logarit rời rạc
2. Bài 09.02: Trao đổi khoá Diffie–Hellman, giả thiết CDH và DDH
3. Bài 09.03: Mã hoá ElGamal
4. Bài 09.04: Tấn công người đứng giữa và xác thực khoá
5. Bài 09.05: Giải DLP: baby-step giant-step và Pollard rho
6. Bài 09.06: Pohlig–Hellman và chọn nhóm an toàn

**Bài cuối chương:**

7. Bài 09.07: Thư viện Minh hoạ của chương
8. Bài 09.08: Lịch sử: Diffie, Hellman, Merkle năm 1976
9. Bài 09.09: Ứng dụng hiện đại: Trao đổi khoá trong TLS và VPN

- **Python lab** (`labs/chapter09/`): lab09_bsgs_rho.py: BSGS và Pollard rho trên nhóm nhỏ; lab09_pohlig_hellman.py: Pohlig–Hellman khi bậc nhóm trơn; lab09_dh_mitm.py: tấn công người đứng giữa lên DH không xác thực
- **Minh hoạ dùng lại:** `diffie_hellman`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Diffie–Hellman trộn màu; Pollard rho: rùa và thỏ

#### Chương 10. RSA (RSA)

Bài toán RSA, sinh khoá và CRT-RSA, vì sao RSA sách giáo khoa không an toàn, OAEP và an toàn CCA, các thuật toán phân tích thừa số và các tấn công Wiener, Håstad, Coppersmith, Bleichenbacher.

**Bài lõi:**

1. Bài 10.01: RSA và bài toán RSA
2. Bài 10.02: Sinh khoá, chọn tham số và CRT-RSA
3. Bài 10.03: RSA sách giáo khoa không an toàn
4. Bài 10.04: OAEP và an toàn CCA
5. Bài 10.05: Phân tích thừa số: Fermat, Pollard p−1 và sàng bậc hai
6. Bài 10.06: Tấn công Wiener, Håstad và Coppersmith
7. Bài 10.07: Bleichenbacher và tấn công oracle đệm

**Bài cuối chương:**

8. Bài 10.08: Thư viện Minh hoạ của chương
9. Bài 10.09: Lịch sử: Rivest, Shamir, Adleman năm 1977
10. Bài 10.10: Ứng dụng hiện đại: RSA trong chứng chỉ và chữ ký phần mềm

- **Python lab** (`labs/chapter10/`): lab10_rsa_basic.py: RSA từ đầu, kiểm bằng SymPy; lab10_wiener_hastad.py: Wiener và broadcast Håstad; lab10_bleichenbacher_toy.py: tấn công oracle PKCS#1 v1.5 trên khoá nhỏ
- **Minh hoạ dùng lại:** `rsa_encryption_demo`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** RSA: khoá, mã hoá, giải mã; Wiener: phân số liên tục lộ khoá
- **Liên kết chéo:** Toán rời rạc (đồng dư, nguyên tố)

### Phần VI. Đường cong elliptic

#### Chương 11. Mật mã đường cong elliptic (Elliptic Curve Cryptography)

Đường cong elliptic trên số thực và trên trường hữu hạn nguyên tố, định lý Hasse, bài toán ECDLP, đường cong Montgomery và X25519, ECDSA cùng sự cố nonce lặp ở PS3, Ed25519, và nhập môn pairing với chữ ký BLS.

**Bài lõi:**

1. Bài 11.01: Đường cong elliptic trên R và luật cộng điểm
2. Bài 11.02: Đường cong trên `F_p` và định lý Hasse
3. Bài 11.03: ECDLP và chọn đường cong
4. Bài 11.04: Đường cong Montgomery và X25519
5. Bài 11.05: ECDSA và sự cố nonce lặp (PS3)
6. Bài 11.06: Ed25519 và đường cong Edwards
7. Bài 11.07: Nhập môn pairing và chữ ký BLS

**Bài cuối chương:**

8. Bài 11.08: Thư viện Minh hoạ của chương
9. Bài 11.09: Lịch sử: Koblitz, Miller và sự ra đời của ECC
10. Bài 11.10: Ứng dụng hiện đại: ECC trong Bitcoin, TLS và Signal

- **Python lab** (`labs/chapter11/`): lab11_ec_arith.py: cộng điểm và nhân vô hướng trên F_p; lab11_ecdsa_nonce_reuse.py: khôi phục khoá khi ECDSA dùng lại nonce; lab11_x25519.py: thang Montgomery, kiểm bằng vector RFC 7748
- **Minh hoạ dùng lại:** `elliptic_curve_crypto`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Cộng điểm trên đường cong elliptic; Nhân vô hướng và ECDSA nonce lặp
- **Liên kết chéo:** Đại số tuyến tính (hình học xạ ảnh), Blockchain

### Phần VII. Chữ ký số, PKI và giao thức

#### Chương 12. Chữ ký số và PKI (Digital Signatures and PKI)

Định nghĩa chữ ký số và an toàn EUF-CMA, RSA-PSS, chữ ký Schnorr và biến đổi Fiat–Shamir, chứng chỉ X.509, PKI và Certificate Transparency, chữ ký dựa trên hàm băm.

**Bài lõi:**

1. Bài 12.01: Chữ ký số và an toàn EUF-CMA
2. Bài 12.02: RSA-PSS và mô hình hash-then-sign
3. Bài 12.03: Chữ ký Schnorr và biến đổi Fiat–Shamir
4. Bài 12.04: Chứng chỉ X.509, PKI và Certificate Transparency
5. Bài 12.05: Chữ ký dựa trên hàm băm: Lamport và Winternitz

**Bài cuối chương:**

6. Bài 12.06: Thư viện Minh hoạ của chương
7. Bài 12.07: Lịch sử: Từ chữ ký Lamport đến PKI của Internet
8. Bài 12.08: Ứng dụng hiện đại: Chữ ký mã nguồn, firmware và chứng chỉ TLS

- **Python lab** (`labs/chapter12/`): lab12_schnorr.py: chữ ký Schnorr và kiểm tra; lab12_lamport.py: chữ ký Lamport một lần; lab12_forge_textbook.py: giả mạo chữ ký RSA không băm
- **Minh hoạ dùng lại:** `digital_signatures`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Schnorr và Fiat–Shamir: thách thức và đáp; Chuỗi chứng chỉ X.509
- **Liên kết chéo:** Blockchain

#### Chương 13. Giao thức an toàn trong thực tế (Secure Protocols in Practice)

TLS 1.3 và lịch khoá, bí mật tiến (forward secrecy) và 0-RTT, Signal với X3DH và Double Ratchet, SSH, WireGuard và khung Noise, WebAuthn và passkey. Các lỗi lịch sử như Heartbleed, POODLE, Logjam được phân tích ở bài cuối chương.

**Bài lõi:**

1. Bài 13.01: TLS 1.3: bắt tay và lịch khoá
2. Bài 13.02: Bí mật tiến (forward secrecy) và 0-RTT
3. Bài 13.03: Signal: X3DH và Double Ratchet
4. Bài 13.04: SSH, WireGuard và khung Noise
5. Bài 13.05: WebAuthn và passkey

**Bài cuối chương:**

6. Bài 13.06: Thư viện Minh hoạ của chương
7. Bài 13.07: Lịch sử: Heartbleed, POODLE, Logjam và bài học thiết kế
8. Bài 13.08: Ứng dụng hiện đại: Nhắn tin mã hoá đầu cuối và đăng nhập không mật khẩu

- **Python lab** (`labs/chapter13/`): lab13_hkdf_schedule.py: lịch khoá kiểu TLS 1.3 bằng HKDF; lab13_double_ratchet.py: Double Ratchet rút gọn; lab13_noise_nn.py: bắt tay Noise rút gọn
- **Minh hoạ dùng lại:** chưa có sẵn, sẽ viết mới (Minh hoạ tự chứa trong `interactives/chapter13/`)
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** TLS 1.3: bắt tay trên trục thời gian; Double Ratchet: khoá xoay vòng

### Phần VIII. Mật mã nâng cao

#### Chương 14. Mật mã nâng cao (Advanced Cryptography)

Chứng minh không tiết lộ tri thức từ bài toán tô màu đồ thị đến giao thức Σ và tổng quan zk-SNARK (R1CS, Groth16, PLONK), chia sẻ bí mật Shamir, truyền mù và tính toán đa bên Yao, mã hoá đồng cấu (Paillier, BFV, CKKS, FHE), cam kết và chữ ký vòng.

**Bài lõi:**

1. Bài 14.01: Chứng minh không tiết lộ tri thức: ví dụ tô màu đồ thị
2. Bài 14.02: Giao thức Σ và chứng minh tri thức
3. Bài 14.03: Tổng quan zk-SNARK: R1CS, Groth16, PLONK
4. Bài 14.04: Chia sẻ bí mật Shamir
5. Bài 14.05: Truyền mù (OT) và tính toán đa bên Yao
6. Bài 14.06: Mã hoá đồng cấu: Paillier, BFV, CKKS và FHE
7. Bài 14.07: Cam kết và chữ ký vòng

**Bài cuối chương:**

8. Bài 14.08: Thư viện Minh hoạ của chương
9. Bài 14.09: Lịch sử: Goldwasser, Micali, Rackoff và bước ngoặt zero-knowledge
10. Bài 14.10: Ứng dụng hiện đại: ZKP trong blockchain, bỏ phiếu điện tử và học máy bảo mật

- **Python lab** (`labs/chapter14/`): lab14_sigma_schnorr.py: giao thức Σ Schnorr và simulator; lab14_shamir.py: chia sẻ và khôi phục bí mật; lab14_paillier.py: Paillier và phép cộng trên bản mã
- **Minh hoạ dùng lại:** `zero_knowledge_proofs`, `blockchain_fundamentals`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Tô màu đồ thị không tiết lộ lời giải; Shamir: đa thức và điểm
- **Liên kết chéo:** Blockchain (ZKP)

### Phần IX. Mật mã hậu lượng tử

#### Chương 15. Mật mã hậu lượng tử (Post-Quantum Cryptography)

Shor và Grover đe doạ gì, lưới và các bài toán SVP, CVP, thuật toán LLL, LWE và Module-LWE, ba chuẩn NIST ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), di trú lai X25519MLKEM768 và so sánh với QKD/BB84.

**Bài lõi:**

1. Bài 15.01: Thuật toán Shor và tác động lên RSA, DH, ECC
2. Bài 15.02: Thuật toán Grover và kích thước khoá đối xứng
3. Bài 15.03: Lưới, SVP, CVP và thuật toán LLL
4. Bài 15.04: LWE và Module-LWE
5. Bài 15.05: ML-KEM (FIPS 203)
6. Bài 15.06: ML-DSA (FIPS 204) và SLH-DSA (FIPS 205)
7. Bài 15.07: Di trú lai X25519MLKEM768 và so sánh với QKD/BB84

**Bài cuối chương:**

8. Bài 15.08: Thư viện Minh hoạ của chương
9. Bài 15.09: Lịch sử: Cuộc thi chuẩn hoá PQC của NIST
10. Bài 15.10: Ứng dụng hiện đại: Triển khai lai trong trình duyệt và VPN

- **Python lab** (`labs/chapter15/`): lab15_toy_lwe.py: LWE đồ chơi và khôi phục khoá khi tham số yếu; lab15_lll_attack.py: LLL tấn công knapsack và lưới nhỏ; lab15_ntt_kyber_toy.py: NTT và phép nhân đa thức kiểu Kyber
- **Minh hoạ dùng lại:** `quantum_cryptography`, `gram_schmidt (linear-algebra-self-learning)`
- **Reel Manim (2, mỗi reel từ 3 phút, không tiếng trước):** Lưới và vector ngắn nhất; LWE: nhiễu che giấu bí mật
- **Liên kết chéo:** Cơ học lượng tử (Shor, Grover, BB84), Đại số tuyến tính (Gram–Schmidt), Blockchain (PQC)

## 6. Python lab

- Thư mục `labs/chapterCC/*.py` theo kiểu Cryptopals: tự cài bản đồ chơi rồi tự tấn công (phá Vigenère, padding oracle, Pollard rho, Wiener, khôi phục khoá ECDSA trùng nonce, LWE đồ chơi...).
- Mỗi lab có hàm kiểm tra bằng `assert` và đối chiếu với SymPy hoặc vector thử chuẩn (FIPS, RFC) khi có.
- Chỉ dùng thư viện chuẩn của Python và SymPy cho phần lõi; không dùng thư viện mật mã làm đáp án, chỉ dùng để đối chiếu.
- `pytest labs/` chạy trong CI (`.github/workflows/cloudflare-pages.yml`). Phase 0 có `labs/test_smoke.py` tối thiểu; mỗi lab mới thêm `test_*.py` đi kèm.
- Lab chỉ minh hoạ tấn công trên tham số đồ chơi hoặc hệ mã do chính bài học cài đặt, với mục đích học tập.

## 7. Reel Manim

- Mỗi chương 2 reel dọc 9:16, mỗi reel từ 3 phút trở lên, nội dung thật (cảnh hoạt hình, ví dụ, mô phỏng), không kéo dài bằng chuyển động chậm.
- Kiểu glow-pen (`manim/reels/fx_glow.py`): nền tối, chấm sáng, vệt sao chổi mờ dần, tia sáng khi hai đường gặp nhau. Mô phỏng chiếm khoảng 80% thời lượng; công thức chỉ hiện ngắn ở cuối.
- Phát hành bản không tiếng trước; lời dẫn tiếng Việt và mốc thời gian từng cảnh lưu cùng mã reel (`vo_scripts_<tên>.py`) để lồng tiếng sau.
- Chỉ dùng `Text`, không `MathTex`. Mọi con số tính trong mã reel và `assert`.

## 8. Minh hoạ dùng lại và liên kết chéo

Mười một Minh hoạ có sẵn trong kho `interactive_math` dùng thẳng cho các chương:

| Minh hoạ | Chương |
|---|---|
| `number_theory_foundations` | 08 |
| `aes_encryption` | 05, 06 |
| `hash_functions_demo` | 07 |
| `diffie_hellman` | 09 |
| `rsa_encryption_demo` | 10 |
| `elliptic_curve_crypto` | 11 |
| `digital_signatures` | 12 |
| `quantum_cryptography` | 15 |
| `steganography_demo` | 01 |
| `zero_knowledge_proofs` | 14 |
| `blockchain_fundamentals` | 07, 14 |

Thêm `sieve-primes` (kho `math-lover`, Chương 08) và `gram_schmidt` (kho `linear-algebra-self-learning`, Chương 15, cho LLL). Mỗi Minh hoạ chép thành trang HTML tự chứa trong `interactives/chapterCC/`, chữ tiếng Việt, không gọi thư viện ngoài không cần thiết.

**Liên kết chéo:** Toán rời rạc (chương 15: lý thuyết số), Đại số tuyến tính (Gram–Schmidt, GF(2)), Cơ học lượng tử (Shor, Grover, BB84), khoá Blockchain (ZKP, PQC; bài về cây Merkle), Math Enthusiast. Khoá Blockchain dẫn link sang đây cho phần mật mã.

## 9. Lộ trình

Mỗi Phase kết thúc bằng một lần push lên `main` với build xanh. Viết cuốn chiếu: xong chương nào, push chương đó.

### Phase 0: dọn template và hạ tầng

- Điền `_config.yml`, `_config.cloudflare.yml` (không còn `CHANGE ME`), bỏ tên tác giả, email, liên kết GitHub.
- Xoá bài mẫu, Minh hoạ mẫu, reel mẫu; viết lại trang chủ (giới thiệu, nội dung, tài liệu tham khảo).
- Dựng khung 16 chương VI/EN, `_data/course_parts.yml` (9 phần), `labs/` với `test_smoke.py`.
- Viết `PLAN.md` và `.cursor/rules/cryptography-lessons.mdc`.
- Áp dụng tối ưu build từ `math-junior`: `_plugins/site_indexes.rb`, menu bên tính trước, kiểm tra LaTeX tăng dần.
- Cloudflare Pages: project `cryptography-self-learning`, secret GitHub Actions, secret Pages, đăng nhập Mezon (`/auth/*`); Redirect URI `https://cryptography-self-learning.pages.dev/auth/callback` thêm trong Mezon Developers.

**Xong khi:** build production sạch, `check_latex.py` 0 lỗi, `pytest labs/` xanh, workflow deploy xanh, `/`, `/login/`, `/contents/vi/chapter00/` trả 200.

### Phase 1: Phần I (Chương 00 đến 03)

Nền tảng: mô hình kẻ tấn công, mật mã cổ điển, Shannon, an toàn tính toán. 21 bài lõi + 12 bài cuối chương, 8 reel, lab Chương 00 đến 03.

### Phase 2: Phần II và III (Chương 04 đến 07)

Mã dòng, mã khối, chế độ hoạt động và AEAD, hàm băm. 24 bài lõi + 12 bài cuối chương, 8 reel, Minh hoạ `aes_encryption`, `hash_functions_demo`, `blockchain_fundamentals`.

### Phase 3: Phần IV, V, VI (Chương 08 đến 11)

Số học, DLP và Diffie–Hellman, RSA, đường cong elliptic. 26 bài lõi + 12 bài cuối chương, 8 reel, Minh hoạ `number_theory_foundations`, `sieve-primes`, `diffie_hellman`, `rsa_encryption_demo`, `elliptic_curve_crypto`.

### Phase 4: Phần VII, VIII, IX (Chương 12 đến 15)

Chữ ký số và PKI, giao thức thực tế, mật mã nâng cao, hậu lượng tử. 24 bài lõi + 12 bài cuối chương, 8 reel, Minh hoạ `digital_signatures`, `zero_knowledge_proofs`, `quantum_cryptography`, `gram_schmidt`. Cuối Phase: rà soát toàn khoá (liên kết chéo, song ngữ, LaTeX, lab).

## 10. Hạ tầng

- Cloudflare Pages (project `cryptography-self-learning`), deploy bằng `.github/workflows/cloudflare-pages.yml` mỗi lần push `main`. Không dùng GitHub Pages.
- Đăng nhập Mezon qua `functions/auth/*`; các trang bài học được cổng phía trình duyệt bảo vệ, chỉ trang chủ và `/login/` công khai. Hướng dẫn: `MEZON_LOGIN.md`.
- Secret (GitHub Actions: `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`; Pages: `MEZON_CLIENT_ID`, `MEZON_CLIENT_SECRET`, `SESSION_SECRET`) không bao giờ nằm trong kho hay nhật ký.
- CI: build Jekyll production, kiểm tra không xuất bản thư mục riêng tư, kiểm tra LaTeX chỉ trên tệp đổi (đầy đủ khi cấu hình toán đổi hoặc chạy tay), kiểm tra kích thước tệp, test hàm đăng nhập, `pytest labs/`.
- Build nhanh: `_plugins/site_indexes.rb` tính chỉ mục chương và bài một lần mỗi lần build thay vì quét lại cho từng trang.

## 11. Tài liệu tham khảo

Danh sách đầy đủ nằm ở trang chủ (`home/_posts/21-01-20-references.md`): Katz–Lindell, Paar–Pelzl (chính); Boneh–Shoup, Menezes–van Oorschot–Vanstone, Hoffstein–Pipher–Silverman, Ferguson–Schneier–Kohno, Daemen–Rijmen; FIPS 197, 180-4, 202, 203, 204, 205; RFC 8446, 7748, 8032, 8017, 8439, 9106; Cryptopals.

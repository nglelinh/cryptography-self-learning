# Python lab

Bài thực hành kiểu Cryptopals cho khoá Mật mã học tự học: tự cài một hệ mã đồ chơi, rồi tự tấn công nó. Thư mục này không được xuất bản lên site (đã nằm trong `exclude` của Jekyll).

## Cấu trúc

```
labs/
  requirements.txt        pytest, sympy
  test_smoke.py           kiểm tra môi trường (Phase 0)
  chapterCC/              lab của Chương CC (hai chữ số), tạo khi viết chương
    labCC_ten.py          cài đặt + tấn công, có hàm main() và assert
    test_labCC_ten.py     pytest cho lab
```

Danh sách lab từng chương nằm trong `PLAN.md` mục 5.

## Chạy

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r labs/requirements.txt
pytest labs/ -q
```

CI (`.github/workflows/cloudflare-pages.yml`) chạy đúng hai lệnh `pip install` và `pytest` ở trên.

## Quy ước

- Chỉ thư viện chuẩn của Python và SymPy cho phần lõi. Thư viện mật mã bên ngoài (nếu cần) chỉ để đối chiếu kết quả, không dùng làm đáp án.
- Mỗi đáp số, tham số và vector thử được kiểm bằng `assert`: đối chiếu SymPy hoặc vector chuẩn (FIPS, RFC).
- Tấn công chỉ trên tham số đồ chơi hoặc hệ mã do bài học tự cài, với mục đích học tập. Mã trong thư mục này không dùng cho hệ thống thật.
- Không đưa dữ liệu sinh viên, khoá thật hay bí mật vào thư mục này.

# Mật mã học tự học (Cryptography Self-Learning)

Khoá học song ngữ Việt – Anh (mặc định tiếng Việt) về mật mã học cho sinh viên đại học: mật mã cổ điển, lý thuyết thông tin Shannon, mã dòng, mã khối, hàm băm, số học, RSA, đường cong elliptic, chữ ký số và PKI, TLS 1.3 và Signal, chứng minh không tiết lộ tri thức, mật mã hậu lượng tử. 9 phần, 16 chương (00–15), khoảng 95 bài lõi và 48 bài cuối chương, kèm Python lab, Minh hoạ tương tác và reel Manim.

Site: https://cryptography-self-learning.pages.dev (Cloudflare Pages, đăng nhập bằng Mezon).

- Kế hoạch: [PLAN.md](PLAN.md)
- Quy ước cho người viết và agent: [AGENTS.md](AGENTS.md), [.cursor/rules/cryptography-lessons.mdc](.cursor/rules/cryptography-lessons.mdc)
- Đăng nhập Mezon và deploy: [MEZON_LOGIN.md](MEZON_LOGIN.md)
- Python lab: [labs/README.md](labs/README.md)

## Chạy thử

```bash
bundle install
JEKYLL_ENV=production bundle exec jekyll build --config _config.yml,_config.cloudflare.yml -d /tmp/crypto-site
bundle exec jekyll serve --config _config.yml,_config.cloudflare.yml --port 4002   # cổng 4000/4001 để dành cho việc khác
python3 tools/check_latex.py --root . --site /tmp/crypto-site --quiet               # phải 0 lỗi
node --test tests/mezon-auth/auth.test.mjs
pip install -r labs/requirements.txt && pytest labs/
```

## Cấu trúc

```
_config.yml, _config.cloudflare.yml   cấu hình site và bản build Cloudflare Pages
_data/course_parts.yml                9 phần trên menu bên
_includes/, _layouts/, _plugins/      giao diện; site_indexes.rb tính chỉ mục chương và bài một lần mỗi lần build
contents/{vi,en}/chapterCC/           trang chương (index.html) và bài (_posts/)
home/_posts/                          trang chủ: giới thiệu, nội dung, tài liệu tham khảo
interactives/chapterCC/               Minh hoạ HTML tự chứa
labs/                                 Python lab và pytest
manim/reels/                          mã nguồn reel Manim 9:16
functions/auth/, tests/mezon-auth/    đăng nhập Mezon (Pages Functions) và test
tools/check_latex.py                  kiểm tra LaTeX (đầy đủ hoặc tăng dần)
public/                               CSS, JS, video reel đã nén
```

## Dữ liệu riêng tư

Không bao giờ commit điểm, điểm danh, mã số hay danh sách sinh viên. Để chúng trong `2026/` hoặc `private/` (đã nằm trong `.gitignore` và `exclude` của Jekyll).

## Giấy phép

MIT, xem `LICENSE.md`. Bố cục dựa trên Lanyon/Poole.

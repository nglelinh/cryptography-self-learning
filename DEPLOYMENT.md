# Deploy

Site chạy trên **Cloudflare Pages** (project `cryptography-self-learning`) với đăng nhập Mezon. Hướng dẫn đầy đủ, danh sách secret và cách kiểm tra: [MEZON_LOGIN.md](MEZON_LOGIN.md).

- Mỗi lần push `main`, `.github/workflows/cloudflare-pages.yml` build bằng `_config.yml,_config.cloudflare.yml`, chạy các kiểm tra (thư mục riêng tư, LaTeX tăng dần, kích thước tệp, test đăng nhập, `pytest labs/`) rồi deploy lên production.
- Secret GitHub Actions: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`. Secret Pages: `MEZON_CLIENT_ID`, `MEZON_CLIENT_SECRET`, `SESSION_SECRET`. Không bao giờ ghi vào kho hay nhật ký.
- Redirect URI cần đăng ký trong Mezon Developers: `https://cryptography-self-learning.pages.dev/auth/callback`.
- Deploy tay từ một bản xuất sạch của git: `scripts/mezon/deploy.sh <repo-dir> cryptography-self-learning`. Kiểm tra sau deploy: `scripts/mezon/verify.sh cryptography-self-learning /contents/vi/chapter00/`.

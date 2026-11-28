# fanpage-auto

Tự động soạn bài và ảnh cho các fanpage của Hùng.

| Page | Thư mục | Nguồn RSS cho Zapier |
|---|---|---|
| Vietlott Bình Dương | `vietlott/` | https://raw.githubusercontent.com/qlhappyhome/fanpage-auto/main/vietlott/feed.xml |
| Shopee Collect | `shopee/` (sắp có) | https://raw.githubusercontent.com/qlhappyhome/fanpage-auto/main/shopee/feed.xml |

Cách chạy: tác vụ định kỳ của Claude soạn bài + ảnh, chạy `scripts/publish.py`, đẩy lên đây.
Zapier (Zap 2 bước, gói miễn phí) thấy bài mới trong RSS thì đăng ảnh + nội dung lên Facebook.

- Quy tắc viết bài Vietlott: `vietlott/HUONG-DAN.md`
- Link tiếp thị liên kết Shopee **chỉ** được đăng trên Shopee Collect.
- Không lưu mật khẩu hay khoá API trong kho này; dùng GitHub Secrets.

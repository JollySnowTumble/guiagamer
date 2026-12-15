# GuíaGamer

Blog tiếng Tây Ban Nha (es-MX) giải thích các game miễn phí của JaJaGaming — guiagamer.netlify.app.

- Nội dung bài viết: `build/content.py` (6 bài, mỗi bài có mục Fuentes)
- Sinh trang: `python3 build/gen.py` → thư mục `public/` (ảnh thumb lấy từ jajagaming.com lúc build)
- Giao diện: `static/css/style.css` (tím đậm #1d1442 + cam #ff7a1a + vàng #ffd23f)
- Netlify đọc `netlify.toml` (build command + header bảo mật)

Thêm bài mới: thêm 1 mục vào `ARTICULOS` trong `build/content.py`, commit lên main → Netlify tự build lại.

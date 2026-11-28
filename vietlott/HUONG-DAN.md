# Hướng dẫn soạn bài – fanpage Vietlott Bình Dương

Tác vụ tự động đọc file này mỗi lần chạy. Muốn đổi cách viết, sửa file này.

## Lịch
- **6h45**: bài buổi sáng → lên page khoảng 7h–7h15.
- **18h45**: bài buổi tối → lên page khoảng 19h–19h15.
- Mega 6/45 quay thứ 4, 6, Chủ nhật; Power 6/55 quay thứ 3, 5, 7; quay lúc 18h, kết quả thường có sau 18h30. Luôn kiểm tra lại lịch trên vietlott.vn.

## Nội dung
- Page này **chỉ đăng tin tức Vietlott**. Tuyệt đối không có link Shopee, link tiếp thị liên kết hay quảng cáo khác.
- **Buổi sáng**: hôm nay quay sản phẩm nào, giá trị Jackpot ước tính, nhắc lại bộ số kỳ gần nhất, tin trúng thưởng hoặc tin chính thức nổi bật.
- **Buổi tối**: kết quả kỳ quay vừa diễn ra (bộ số, Jackpot có người trúng hay cộng dồn, số giải). Nếu tối đó không có kỳ Mega/Power thì viết tin chính thức mới nhất hoặc báo trước kỳ quay ngày mai.
- Không trùng nội dung với bài trước đó (xem `items.json`).

## Nguồn tin (bắt buộc)
- Chỉ dùng **báo chính thống có đuôi .vn**. Ưu tiên theo thứ tự:
  1. vietlott.vn, baochinhphu.vn, mof.gov.vn và các trang *.gov.vn
  2. Báo/đài nhà nước: nhandan.vn, vtv.vn, vov.vn, vtcnews.vn
  3. Báo chính thống khác đuôi .vn: thanhnien.vn, tuoitre.vn, …
- Không dùng trang dò số, trang tổng hợp, hay trang không có đuôi .vn (kể cả vnexpress.net, baomoi.com).
- Mọi con số (bộ số, kỳ quay, giá trị giải, số người trúng) phải khớp **ít nhất 2 nguồn hợp lệ**. Nếu lệch, lấy theo vietlott.vn. Nếu không xác minh được thì **không đăng** bài đó.

## Giọng văn
- Dí dỏm, gần gũi nhưng **tôn trọng Vietlott và khách hàng**. Không chế giễu người chơi, không hứa hẹn "chắc trúng", không đưa "dự đoán số".
- Dòng đầu viết hoa, có 1 emoji nổi bật. Dùng 📌 cho các ý chính. Bài khoảng 80–150 chữ.
- Cuối bài luôn có: `Kết quả chính thức xem tại vietlott.vn.` và dòng `💚 Hãy chơi có trách nhiệm.`
- **Không** ghi câu về độ tuổi (18+) để tránh Facebook hạn chế bài.
- Hashtag: `#Vietlott #VietlottBinhDuong` + sản phẩm (`#Mega645`, `#Power655`, …).

## Ảnh
- Dùng `scripts/make_image.py` với file spec JSON (xem chú thích đầu file).
- Trường `product`: `power` (Power 6/55), `mega` (Mega 6/45), `lotto` (Lotto 5/35) dùng ảnh nền anh Hùng tạo trong `vietlott/backgrounds/`; `general` cho tin chung, Max 3D, Keno… (nền tự vẽ).
- Ảnh nền đã có logo sản phẩm nên không in lại tên sản phẩm; chỉ in chữ và số vào vùng trống giữa ảnh.
- `big` là con số nổi bật nhất (ví dụ Jackpot "51,8 TỶ"), ngắn gọn (tối đa khoảng 8 ký tự); số này được in chữ vàng dày, viền đỏ, hiệu ứng 3D và bóng phản chiếu. `box1` hợp để in bộ số trúng thưởng.
- Không dùng ảnh lấy từ báo. Muốn thay nền, chỉ cần thay file trong `vietlott/backgrounds/` (giữ tên file).

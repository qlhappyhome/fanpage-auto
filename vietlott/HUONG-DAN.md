# Hướng dẫn soạn bài – fanpage Vietlott Bình Dương

Tác vụ tự động đọc file này mỗi lần chạy. Muốn đổi cách viết, sửa file này.

## Lịch
- **6h45**: bài buổi sáng → lên page khoảng 7h–7h15.
- **19h15**: bài buổi tối → lên page khoảng 19h30–19h45 (đợi báo chính thống đăng đủ kết quả kỳ quay).
- Mega 6/45 quay thứ 4, 6, Chủ nhật; Power 6/55 quay thứ 3, 5, 7; quay lúc 18h, kết quả thường có sau 18h30. Luôn kiểm tra lại lịch trên vietlott.vn.

## Nội dung
- Page này **chỉ đăng tin về Vietlott và thị trường xổ số**. Tuyệt đối không có link Shopee, link tiếp thị liên kết hay quảng cáo khác.
- Mục tiêu: page **phong phú, đa dạng**, không ngày nào cũng chỉ kết quả + Jackpot.

### Các dạng bài (luân phiên)
1. **[Điểm tin]** – *dạng chính của buổi sáng*. Tóm 3–4 tin ngắn về thị trường xổ số từ báo chính thống trong 1–3 ngày qua, mỗi tin 1–2 câu **tự viết lại**, cuối mỗi tin ghi tên báo trong ngoặc (ví dụ "(Báo Chính phủ)"). Chủ đề gợi ý:
   - Chính sách, quy định mới về xổ số (Bộ Tài chính, Chính phủ, nghị định, thông tư)
   - Hoạt động kinh doanh, sản phẩm mới, mở rộng điểm bán của Vietlott
   - Đóng góp ngân sách, hoạt động cộng đồng, từ thiện của Vietlott
   - Tin trúng thưởng nổi bật, nhận thưởng, kỷ lục Jackpot
   - Cảnh báo lừa đảo, giả mạo Vietlott, vé số giả
2. **[Kết quả]** – *buổi tối những ngày có kỳ quay Mega/Power*: bộ số, Jackpot có chủ hay cộng dồn, số giải; thêm 1 câu dí dỏm. Ngày thường có thể gói gọn kết quả trong 1–2 dòng rồi kèm 1–2 tin nóng.
3. **[Hỏi đáp]** – kiến thức cho người chơi: cách chơi từng sản phẩm, cách dò vé, thời hạn lĩnh thưởng (60 ngày), thuế thu nhập khi trúng, nơi nhận thưởng, cách nhận biết vé hợp lệ. Mọi thông tin phải đúng theo vietlott.vn / văn bản pháp luật.
4. **[Chuyện may mắn]** – kể lại ngắn gọn, vui vẻ một câu chuyện trúng thưởng đã được báo chính thống đưa tin (không nêu danh tính người trúng nếu báo không công khai).

### Cách luân phiên
- Buổi sáng: ưu tiên **[Điểm tin]**; khoảng 1–2 buổi sáng/tuần đổi sang **[Hỏi đáp]** hoặc **[Chuyện may mắn]**.
- Buổi tối: **[Kết quả]** khi có kỳ quay Mega/Power; ngày không có kỳ quay thì **[Điểm tin]** tối hoặc **[Hỏi đáp]**.
- Đọc `items.json`: **không lặp cùng dạng bài quá 2 lần liên tiếp**, không lặp tin đã đăng trong 7 ngày.
- Tiêu đề (tham số `--title`) **bắt đầu bằng nhãn dạng bài**, ví dụ `[Điểm tin] Vietlott đóng góp ngân sách...`, để lần chạy sau biết đã đăng dạng gì.

### Lựa chọn tin
- Ưu tiên tin tích cực hoặc trung lập, hữu ích cho khách hàng.
- **Không đăng** tin chỉ trích, thanh tra, điều tra, kiện tụng liên quan đến Vietlott hoặc tin tiêu cực về người chơi. Tin cảnh báo lừa đảo/giả mạo thì được đăng.
- Không chép nguyên văn bài báo: tóm tắt bằng lời của mình, mỗi tin tối đa 2 câu; nếu cần trích dẫn thì dưới 15 chữ.

## Nguồn tin (bắt buộc)
- Chỉ dùng **báo chính thống có đuôi .vn**. Ưu tiên theo thứ tự:
  1. vietlott.vn, baochinhphu.vn, mof.gov.vn và các trang *.gov.vn
  2. Báo/đài nhà nước: nhandan.vn, vtv.vn, vov.vn, vtcnews.vn
  3. Báo chính thống khác đuôi .vn: thanhnien.vn, tuoitre.vn, …
- **Ngoại lệ (anh Hùng duyệt 28/11/2026):** minhchinh.com được tính là **một** nguồn hợp lệ để đối chiếu *số liệu kết quả* (bộ số, kỳ quay, Jackpot, số người trúng) – ví dụ trang trực tiếp https://www.minhchinh.com/truc-tiep-xo-so-tu-chon-power-655.html. Vẫn phải khớp thêm ít nhất 1 nguồn hợp lệ khác; kiểm tra kỹ ngày/kỳ quay trên trang (tránh nhầm kỳ trước). Không ghi tên/link minhchinh.com trong bài; trong bài vẫn ghi "Kết quả chính thức xem tại vietlott.vn".
- Ngoài ngoại lệ trên, không dùng trang dò số, trang tổng hợp, hay trang không có đuôi .vn (kể cả vnexpress.net, baomoi.com).
- Mọi con số (bộ số, kỳ quay, giá trị giải, số người trúng) phải khớp **ít nhất 2 nguồn hợp lệ**. Nếu lệch, lấy theo vietlott.vn. Nếu không xác minh được thì **không đăng** bài đó.

## Giọng văn
- Dí dỏm, gần gũi nhưng **tôn trọng Vietlott và khách hàng**. Không chế giễu người chơi, không hứa hẹn "chắc trúng", không đưa "dự đoán số".
- Dòng đầu viết hoa, có 1 emoji nổi bật. Dùng 📌 cho các ý chính (với [Điểm tin] dùng 📰 1️⃣ 2️⃣ 3️⃣ cho từng tin). Bài khoảng 80–180 chữ.
- Cuối bài luôn có dòng `💚 Hãy chơi có trách nhiệm.` Bài [Kết quả] thêm `Kết quả chính thức xem tại vietlott.vn.`
- Hashtag cho [Điểm tin]: thêm `#DiemTinXoSo`.
- **Không** ghi câu về độ tuổi (18+) để tránh Facebook hạn chế bài.
- Hashtag: `#Vietlott #VietlottBinhDuong` + sản phẩm (`#Mega645`, `#Power655`, …).

## Ảnh
- Dùng `scripts/make_image.py` với file spec JSON (đọc chú thích đầu file để biết đủ các trường).
- `product` chọn ảnh nền: `power`, `mega`, `lotto` (nền anh Hùng tạo trong `vietlott/backgrounds/`, đã có logo nên không in lại tên sản phẩm) hoặc `general` (phần sóng màu không logo, dùng cho tin chung; có thể chọn `general_bg`: power/mega/lotto để đổi màu).
- `style` chọn bố cục – **phải thay đổi, tránh lối mòn**:
  - `balls`: hàng bóng xổ số 3D in bộ số (`balls`, `special`) – hợp bài [Kết quả].
  - `burst`: ruy băng + tia sáng vàng + kim tuyến sau số tiền 3D – hợp Jackpot lớn, tin trúng thưởng, [Chuyện may mắn].
  - `news`: ruy băng tiêu đề + 3–4 thẻ tin đánh số (`title`, `items`) – hợp [Điểm tin], [Hỏi đáp].
  - `classic`: khối chữ giữa ảnh, số vàng 3D có bóng phản chiếu.
- **Không dùng cùng một style 2 bài liên tiếp** khi có thể (xem tiêu đề/ghi chú bài trước trong `items.json`); thay đổi cả `general_bg`, câu chữ trên ruy băng, cách chọn con số nổi bật cho sinh động.
- `big` là con số nổi bật nhất (ví dụ "51,8 TỶ", "3 TIN", "60 NGÀY"), tối đa khoảng 8 ký tự; in chữ vàng dày, viền đỏ, hiệu ứng 3D.
- Luôn mở ảnh ra xem lại: chữ không tràn, không đè logo/bóng, số khớp với bài.
- Không dùng ảnh lấy từ báo. Muốn thay nền, chỉ cần thay file trong `vietlott/backgrounds/` (giữ tên file).

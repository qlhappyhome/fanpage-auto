# Hướng dẫn soạn bài – fanpage Shopee Collect

Tác vụ tự động đọc file này mỗi lần chạy. Muốn đổi cách viết, sửa file này.

## Lịch
- **Mỗi ngày 1 bài.** Tác vụ chạy **19h45** → Zapier đăng lên page khoảng 20h–20h15 (giờ giới trẻ lướt mạng nhiều).
- Nếu `items.json` đã có bài mang ngày hôm nay (mã bài bắt đầu bằng YYYYMMDD của hôm nay) thì **không soạn thêm**, dừng lại và báo "hôm nay đã có bài".

## Đối tượng & tinh thần
- Giới trẻ (Gen Z, sinh viên, người mới đi làm). Bài **vắn tắt, hợp xu hướng, năng lượng tích cực, cuốn hút**.
- Shopee Collect là page về mua sắm/xu hướng, nên khi tự nhiên thì móc nối nhẹ sang chuyện mua sắm, săn sale – không ép.

## Các dạng bài (luân phiên, không lặp cùng dạng 2 ngày liền)
1. **[Tin hot]** – 1 sự kiện/tin nổi bật trong ngày mà giới trẻ quan tâm (thể thao, âm nhạc, công nghệ, văn hoá, sự kiện thành phố…).
2. **[Trend]** – trào lưu đang viral trên mạng xã hội, giải thích ngắn + rủ người xem tham gia/bình luận.
3. **[Săn sale]** – lịch sale sắp tới của Shopee (11.11, 12.12, sale ngày đôi, ngày 15, ngày 25, Tết…), mẹo săn deal. Chỉ đưa lịch/chương trình **đã được công bố**; không bịa mã giảm giá, % giảm.
4. **[Năng lượng tích cực]** – câu chuyện người trẻ vượt khó, thành tích, việc tốt.
5. **[Mẹo hay]** – mẹo học tập, làm việc, chi tiêu thông minh ngắn gọn.
6. **[Mẹo vặt cuộc sống]** – mẹo vặt đời thường ai cũng làm được ngay: nhà cửa, bếp núc, giặt giũ, dọn dẹp, sắp xếp đồ, phòng trọ, điện thoại/đồ công nghệ, đi lại, du lịch, tiết kiệm điện nước.
   - Mỗi bài **1 chủ đề, 3–5 mẹo** đánh số (1️⃣ 2️⃣ 3️⃣…), mỗi mẹo 1 câu, dùng đồ có sẵn trong nhà, làm trong vài phút.
   - Tiêu đề kiểu "lưu lại ngay", "ước gì biết sớm hơn"; cuối bài rủ **lưu bài, tag bạn cùng phòng/hội bạn, bình luận mẹo riêng của bạn**.
   - Chỉ đưa mẹo **phổ biến, đã được kiểm chứng**, an toàn. **Không**: pha trộn hoá chất tẩy rửa, mẹo dính đến điện/gas/lửa nguy hiểm, mẹo chữa bệnh hay làm đẹp chưa kiểm chứng, mẹo làm hỏng đồ đạc.
   - Không cần tin 24–48 giờ; ưu tiên mẹo hợp mùa/thời điểm (mùa mưa, nồm ẩm, dọn nhà đón Tết, mùa thi…). Không lặp mẹo đã đăng (xem `items.json`).
   - Khi tự nhiên thì gợi ý nhẹ món đồ tiện ích mua được trên Shopee (hộp đựng, móc treo…), không ép, không bịa giá.
   - Ảnh gợi ý: `big` như "MẸO HAY", "5 MẸO", "LƯU NGAY".

7. **[Content cột]** – câu đùa "cột" kiểu bẻ lái, lật ngược kỳ vọng: mở đầu nghe như câu triết lý/truyền cảm hứng rồi kết bất ngờ. Ví dụ mẫu anh Hùng thích: *"Những đứa trẻ không có ô, bắt buộc trong cơn mưa phải nỗ lực mà chạy zô quán nhậu."* Lâu lâu mới đăng (khoảng 1–2 lần/tuần, không 2 ngày liền). Không cần tìm tin; tự sáng tác, không chép câu đùa có sẵn trên mạng. Được phép ngắn hơn 50 chữ (1–3 câu cột + 1 câu rủ tương tác + hashtag). Có thể móc sang chuyện săn sale, ví tiền, giỏ hàng cho hợp page. Vẫn giữ hài tử tế như phần Giọng văn; không lấy rượu bia làm trọng tâm mọi lần.

8. **[Quy tắc ngầm]** – bài dạng danh sách đánh số (5–8 điều) kiểu "quy tắc ngầm / dấu hiệu / bài học" cho cả nam và nữ, ý tưởng lấy từ page "Bàn Tròn Quý Ông" (chỉ lấy dạng bài, tự viết nội dung, không chép).
   - Mục tiêu: giúp người trẻ **không dính lỗi cơ bản** về ứng xử (đúng giờ, nhắn tin, ăn uống, nghe người khác, mượn trả, cảm ơn/xin lỗi, nơi làm việc, hẹn hò lịch sự…), tinh thần tích cực, hài nhẹ.
   - **Không**: nội dung tình dục, chuyện phản bội/ngoại tình, chê bai giới tính, kiểu "alpha" thao túng, dạy mưu mẹo lợi dụng người khác.
   - Mỗi điều 1 câu ngắn dùng 1️⃣ 2️⃣…; cuối bài rủ bình luận số điều mình dính + tag bạn bè. Ảnh gợi ý: `big` "7 ĐIỀU", "5 LỖI".
   - Khoảng 1 bài/tuần, không 2 ngày liền.
   - **Kiểu "nhử bình luận" (anh Hùng yêu cầu, học cách page tham khảo):** bài chính chỉ đăng **điều 1–2** (có thể kèm 1 dòng gây tò mò), cuối bài ghi `👉 Điều 3, 4, 5… mình để ở bình luận, vào xem ngay nhé!`. Các điều còn lại + 1 câu chốt viết vào file `shopee/binh-luan/<mã bài>.txt` và trường `binh_luan` trong `items.json`, để anh Hùng dán làm bình luận đầu tiên ngay sau khi bài lên (chưa có công cụ tự bình luận: Windsor/Zapier hiện không có thao tác tạo bình luận). Có thể chia mỗi điều thành 1 bình luận riêng (như page tham khảo) để kéo thêm tương tác.
   - Link affiliate đặt ở **bài chính** (để đo được) hoặc ở bình luận cuối – ghi rõ vị trí vào `items.json` (`vi_tri_link`).
   - Không dùng cách ép tương tác kiểu "bình luận/chia sẻ để nhận…" vì Facebook có thể giảm tiếp cận; chỉ mời xem tiếp ở bình luận một cách tự nhiên.

9. **[Hè & biển]** – chủ đề hè, biển, đi chơi: mẹo chuẩn bị đồ đi biển, chống nắng, bảo quản điện thoại/đồ điện tử khi đi chơi, lịch trình nghỉ dưỡng tiết kiệm, tâm trạng "chill". Giọng hài, tích cực như các dạng khác; khi tự nhiên thì gợi ý nhẹ món tiện ích trên Shopee (túi chống nước, ô, kem chống nắng… không bịa giá/công dụng).
   - Khoảng 1–2 bài/tuần, không 2 ngày liền. Không cần tìm tin 24–48 giờ; ưu tiên mẹo an toàn, phổ biến.
   - **Không** dùng nội dung/ảnh gợi cảm, khoe thân, mô tả cơ thể phụ nữ; không dùng ảnh người từ mạng.

### Tần suất
- **[Mẹo vặt cuộc sống]** khoảng **2–3 bài/tuần** (vẫn không lặp cùng dạng 2 ngày liền); các ngày còn lại luân phiên các dạng khác.
- **[Content cột]** khoảng **1–2 bài/tuần**, không 2 ngày liền.

## Lựa chọn tin
- Nguồn: báo chí chính thống Việt Nam (ưu tiên đuôi .vn: tuoitre.vn, thanhnien.vn, vtv.vn, vnexpress… , kenh14.vn, hoahoctro…), tin trong **24–48 giờ** gần nhất. Đối chiếu ít nhất 2 nguồn với thông tin có con số.
- **Không đăng**: tai nạn, bệnh tật, qua đời, tội phạm, thị phi/scandal người nổi tiếng, chính trị, tôn giáo, tin gây tranh cãi, nội dung người lớn, cờ bạc (kể cả xổ số – xổ số thuộc page Vietlott Bình Dương).
- Không chép nguyên văn: tự viết lại, trích dẫn nếu cần thì dưới 15 chữ.

## Giọng văn & định dạng
- **Giọng văn hài hước, vui vẻ, dí dỏm** là bắt buộc: chơi chữ, so sánh hóm hỉnh, tự trào nhẹ, bắt trend câu nói giới trẻ đang dùng; đọc xong thấy vui, muốn bình luận. Hài nhưng tử tế: không chế giễu ngoại hình, vùng miền, giới tính, nghề nghiệp hay bất kỳ ai; không dùng từ thô tục.
- Dòng đầu VIẾT HOA, 1 emoji mở đầu. 50–120 chữ. Câu ngắn, ngôn ngữ trẻ, thân thiện, không teen code quá đà.
- Dùng 📌 hoặc 💡 cho ý chính; kết bằng 1 câu hỏi/lời rủ tương tác (bình luận, tag bạn bè).
- Hashtag: `#ShopeeCollect` + 2 hashtag theo chủ đề.
- **Link Shopee / tiếp thị liên kết chỉ được đăng trên page này** (không bao giờ ở page Vietlott).
- Shopee không cấp Open API, nên link lấy từ kho `shopee/links.json` do anh Hùng cung cấp (link dạng `s.shopee.vn/...`).
  - **Giai đoạn thử nghiệm (anh Hùng yêu cầu): bài nào cũng gắn 1 link** ở cuối bài để đo hiệu quả.
  - Link đã có `ten` và `gia`: gắn dạng `👉 <tên ngắn> – <giá>: <link>`, chọn món hợp chủ đề nếu được.
  - Link chưa có tên/giá: gắn dạng chung, **không đoán, không mô tả sản phẩm**.
  - **Đoạn kết gửi link** (2–3 dòng cuối bài) theo tinh thần anh Hùng muốn: ấm áp, chân thành, như người bạn thấy món hay nên chia sẻ – mang điều tốt lành đến người đọc. Ví dụ (đổi lời mỗi ngày, không chép y nguyên):
    - `💝 Hôm nay Shopee Collect thấy món này hay lắm, gửi tặng cả nhà tham khảo nè: <link>`
    - `🎁 Món nhỏ xinh mình tìm được hôm nay, chia sẻ để bạn có thêm lựa chọn tốt: <link>`
    - `🌷 Chúc bạn một ngày nhiều niềm vui – kèm một gợi ý mua sắm Shopee Collect chọn riêng cho bạn: <link>`
    - `☀️ Cuối tuần thư thả, ghé xem món hay mình để dành cho bạn nhé: <link>`
  - Có thể kèm lời chúc ngắn (sức khỏe, may mắn, ngày mới vui, cuối tuần an lành) cho hợp ngày.
  - **Không khẳng định "giảm giá sâu", "rẻ nhất", % giảm hay chất lượng** khi chưa biết chắc sản phẩm và giá – có thể nói `nhớ xem giá & ưu đãi hôm nay nhé` để người đọc tự kiểm tra. Khi link đã có `ten`/`gia` thật thì mới nêu giá cụ thể.
  - Xoay vòng: ưu tiên link chưa dùng hoặc dùng lâu nhất.
  - Một link không dùng lại trong 7 ngày; dùng xong ghi ngày vào `da_dung` trong `links.json` (commit cùng bài).
  - Bài có link phải có dòng `(Link tiếp thị liên kết – page nhận hoa hồng nhỏ khi bạn mua, giá không đổi 💛)`.

## Ảnh (không bắt buộc)
- Có ảnh thì tốt, không có cũng được – ưu tiên bài chữ hay hơn ảnh xấu.
- Dùng `scripts/make_shopee_image.py` (xem chú thích đầu file): `bg` là ảnh trong `shopee/backgrounds/` (ảnh anh Hùng cung cấp) hoặc `"gradient"` với `theme` cam / hong / tim / xanh. Đổi nền/màu giữa các ngày.
- `big` là 1 chữ/số ngắn gây chú ý (ví dụ "12.12", "CHILL", "TOP 5"), tối đa ~7 ký tự.
- **Không dùng ảnh lấy từ báo/mạng** (bản quyền, Facebook có thể giảm tiếp cận). Không dùng logo thương hiệu khác.
- Luôn mở ảnh ra kiểm tra trước khi đăng.

### Ảnh nền do anh Hùng cung cấp (xoay vòng)
- Anh Hùng bỏ ảnh tự tạo/tự chụp vào `shopee/backgrounds/`. Mỗi lần chạy, ưu tiên **ảnh nền chưa dùng hoặc dùng lâu nhất** (xem trường `image`/`bg` trong `items.json`), đặt `bg` là tên file ảnh, rồi mở ảnh ra kiểm tra chữ đọc rõ.
- Ảnh có người: chỉ dùng ảnh **lành mạnh** (trang phục đi chơi bình thường, không gợi cảm, không khoe thân). Nếu ảnh không phù hợp thì bỏ qua và dùng nền khác hoặc gradient. Không dùng ảnh lấy từ báo/mạng.
- Chủ đề **[Hè & biển]** nên ưu tiên ảnh nền biển/hè nếu có.

### Tạo ảnh nền bằng Gemini (thử trước, lỗi thì dùng cách cũ)
- Phiên chạy có Zapier thì thử: `inspect_zapier_actions` (selected_api `GoogleMakerSuiteCLIAPI`, tool_name `google_ai_studio_gemini_generate_image`), model `gemini-3.1-flash-image-preview`, apiVersion `v1beta`. Câu lệnh: ảnh dọc 4:5, chủ đề theo bài, **không chữ, không logo**, phần trên để trống cho chữ.
- Người trong ảnh: chỉ nhóm bạn/gia đình mặc đồ đi chơi bình thường, chụp từ xa hoặc dáng lưng, lành mạnh. **Không** ảnh bikini/gợi cảm, không cận thân người, không người nổi tiếng.
- Lưu ảnh nhận được vào `shopee/backgrounds/`, ghép chữ bằng script, mở ảnh kiểm tra. Nếu Gemini báo throttling/lỗi (đã gặp ngày 12/12, có thể do key chưa có hạn mức tạo ảnh) thì **thử tối đa 2 lần rồi bỏ**, dùng nền trong `shopee/backgrounds/` (vd `he-bien-ve.jpg`) hoặc gradient. Không để việc tạo ảnh làm lỡ bài.
- Ghi vào cuối tin nhắn báo cáo: ảnh do Gemini hay nền có sẵn.

## Bình luận dạo mẫu (anh Hùng yêu cầu 22/12/2026)
- Cuối mỗi lần chạy, trong tin nhắn báo cáo cho anh Hùng, thêm mục **"Bình luận dạo hôm nay"**: 5–10 câu bình luận mẫu để anh tự chép và bình luận **bằng tay** vào bài của các page cùng mảng (săn sale, mẹo vặt, lifestyle, hài).
- Mỗi câu 1–2 câu ngắn, giọng hài tử tế, có nội dung thật (câu đùa, mẹo nhỏ, cảm nhận), phù hợp chủ đề bài hôm nay/xu hướng trong ngày. Đa dạng, không lặp câu của các ngày trước.
- **Không** có link, không quảng cáo, không nhắc mã giảm giá, không rủ vào page, không bình luận tiêu cực/chính trị/tranh cãi. Không tự động hoá việc bình luận (dễ bị Facebook coi là spam).
- Không cần lưu vào kho; chỉ viết trong tin nhắn báo cáo.

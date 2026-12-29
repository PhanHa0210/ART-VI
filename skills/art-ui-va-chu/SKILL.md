---
name: art-ui-va-chu
description: Áp hệ thẻ, biểu đồ, chữ và màu 2D ART nguyên bản vào cảnh Reel; kiểm tỷ lệ và độ dễ đọc trên điện thoại. Không dùng phong cách pixel của VID.
---
# Từ câu thoại đến một khung hình
Dùng token tại `assets/ui/style-tokens.json` và primitive trong `renderer/`. Đây là mẫu hình học; thay toàn bộ câu chữ, số liệu và đạo cụ. Thẻ nội dung không phải full-screen; giữ khoảng trống cho diễn xuất.

- Khung thiết kế 720×1280; nhân theo cùng một hệ số nếu xuất 1080×1920. Mốc bố cục ART: đường chân y≈949 (74% chiều cao); thẻ mục phía trên trái, thường x≈96 (13% chiều ngang), y≈228 (18% chiều cao). Hàng dữ liệu rộng ≈530 (74% chiều ngang), cao 66–71, nét 3, bóng cứng lệch ~4 đơn vị. Khi nội dung dài, xuống dòng hoặc rút ý trước khi co chữ. Đây là mốc bố cục mẫu, không phải vùng an toàn tuyệt đối cho mọi app.
- Thứ tự chú ý: nhãn mục đen → căn cứ trắng/ngà → con số kết quả tương phản nhất. Thẻ vuông; chỉ dùng pill khi đó là nút thực sự. Biểu đồ cột chồng hợp cho các phần cộng cùng đơn vị; **không** chồng 2 phương án loại trừ nhau. Với dữ liệu âm hoặc các đại lượng khác đơn vị, đổi cách biểu diễn.
- Palette theo cảnh: vàng, hồng, xanh dương, trắng ngà và đen. Màu nhân vật giữ theo rig V11. Tạo độ tương phản giữa chủ thể và nền; nền trùng màu nhân vật thì chuyển nền hoặc đổi cách đặt nhân vật, **không tự đổi màu thân/cánh**.
- V13 dùng Anton cho tiêu đề nổi và thẻ mục ngắn, Roboto Bold 700 cho chữ thân/số và các dòng bìa phụ; không đổi font tùy tiện. Đây là phông ART đã đối chiếu bằng mask, không khẳng định nhận diện đúng phông gốc của kênh khác. Chữ giải thích ít nén hơn. Không thêm nét đen làm bít dấu; nếu render bể dấu hoặc fallback thì dừng. Dùng font đúng tên và giấy phép trong repo. Nếu đóng kèm font, kiểm giấy phép đúng file font, không gộp tất cả thành OFL.
- Duyệt tối thiểu 3 khung: bìa, thẻ dài/số dài nhất, biểu đồ/chốt. Thu xuống 360×640, phủ vùng nút/caption của nền tảng đăng đích nếu có, kiểm chữ Việt (“ĐỘ”, “TRIỆU”, “THÁNG”), lề, nét viền và độ tách hình–chữ. Kiểm cả khi mất tiếng. Không tự chuyển cảnh ở lúc vừa hiện số.

## Quy cách hình mới
Nền giấy là thớ sợi nhỏ và mảng bột nhẹ, tĩnh, không nhấp nháy, không đốm đen; chỉ biến đổi lớp nền, giữ glyph/viền 4px rõ. So khung 360×640 với nền cũ trước khi nghiệm thu. Chữ thân dùng sans Việt (Roboto Bold 700); giữ heading/font ART xác định trong token. Không áp font của dự án khác. Một biểu đồ tổng có thể là thanh cộng dồn thành phần cùng đơn vị, với tổng lớn duy nhất và hóa đơn nhỏ rõ. Chỉ vẽ phương án so sánh nếu brief cần. 

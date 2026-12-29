---
name: art-ui-va-chu
description: Vẽ thêm component, thẻ UI, icon hoặc vật dụng cho bộ ART-VI Bắp và Bông. Dùng khi mở rộng thư viện nét tay và cần giữ nhịp chuyển động, tiếp xúc với nhân vật và chữ Việt. Phạm vi là hình trong cảnh, không phải CSS giao diện quản trị.
---

# Mở rộng bộ Bắp & Bông

Đọc [quy chuẩn hình và chuyển động](../../DESIGN.md), xem [mẫu hình](../../docs/style/reference.png) và [đoạn diễn](../../docs/style/motion.webp). Xác định điều người xem cần nhận ra, trạng thái trước và sau thao tác, điểm tay chạm nếu có. Nếu yêu cầu chỉ sửa một chi tiết, giữ nguyên những vùng còn lại.

## Chọn nguồn gần nhất

Dùng [thông số](../../assets/ui/style-tokens.json) và [ví dụ hũ tiết kiệm](../../renderer/style_example.py). Khi thử một món mới, tạo mô-đun riêng, giữ mẫu chuẩn để so sánh.

- **Icon** dùng `path`, `oval`, `group`, `heart` trong [ink.py](../../renderer/doodle/ink.py). Vẽ riêng ở khung `BOXES["icon"]`. Nhìn hình 24 px rồi bỏ chi tiết khó đọc.
- **Component** dùng `reveal(layer, f, start)` và màu nhấn đi từ cảnh vào. Tách phần nền, trạng thái và chữ để đổi dữ liệu. Xem `stamps` cho dãy phần tử có thời điểm khác nhau.
- **Thẻ** dùng `card_base`, `FIELDS`, `result_layer`, `mount_card` trong [cards.py](../../renderer/doodle/cards.py). Chọn vùng giữa theo nội dung. Dùng `lettering` để xử lý tiếng Việt. Kiểm tra cả chữ ngắn, dài và số có đơn vị. Dùng `BOXES["cardMotion"]` cho cả chuỗi khi xuất riêng thẻ động để giữ trọn ghi chú lúc thẻ nhún.
- **Đạo cụ** trả về `(svg, tay_bap, tay_bong)`. Dùng `contacts` trong [props.py](../../renderer/doodle/props.py) để đổi điểm cầm từ gốc vật sang hai tay đối xứng. Khi cầm một bên, đặt điểm bên còn lại thành `None`. Thử trực tiếp bằng `cast({"prop":"ten-moi"}, f, prop_draw=ham_ve)` trong [scenes.py](../../renderer/doodle/scenes.py). Kiểm tra trước, trong và sau khi chạm, cả lúc hai tay rời vật.
- **Phản ứng với vật** dùng chung mốc hành động cho vật và nhân vật. Truyền `prop_gesture` vào `cast` khi cần đổi hướng nhìn, biểu cảm hoặc độ nhún trước lúc thẻ vào. Xem `jar_gesture` và `jar_scene`. Mắt đi theo vật, thân nhún sau va chạm, tay vẫn ở chỗ cầm. Khi thêm vào thư viện, nối phản ứng của vật vào `gesture` trong `scenes.py`.
- **Nhân vật** lấy lại các lớp trong [characters.py](../../renderer/doodle/characters.py) và [motions.py](../../renderer/doodle/motions.py). Giữ nhân vật đã duyệt khi thêm vật dụng. Đổi vị trí tay thông qua điểm chạm của vật.

Xuất hình tĩnh bằng `svg(body, BOXES["prop"])` hoặc khung tương ứng. Chạy `python renderer/check_style.py prop duong-dan.svg` với đúng loại `icon`, `part`, `card` hoặc `prop`. Xem lại trong khung dọc và so cạnh một mẫu cũ. Nếu thiếu môi trường chạy, ghi rõ bước chưa kiểm.

## Khi đưa vào thư viện đầy đủ

Với biểu tượng, cập nhật `ICONS` và `small_icon`. Với vật dụng, đăng ký hàm ở `PROPS`. Với thẻ hoặc thành phần mới, cung cấp dữ liệu cho `library()` và `save_asset` trong `renderer/export_kit.py`, khai báo vùng chữ và thời điểm hiện. Nối lựa chọn vào `template/index.html` và kiểm tra đường đi qua `renderer/doodle/project.py`. Đồng bộ cách ghép lớp giữa bản dựng và ảnh xuất từ trình chỉnh sửa.

Xuất lại bằng `python renderer/export_kit.py`, bổ sung trường hợp kiểm thử của món mới và chạy `python tests/check_public.py`. Nếu đang làm từ gói tham chiếu rút gọn, giao mô-đun và hình mẫu để ghép vào repo đầy đủ. Đừng báo đã tích hợp khi mới có bản vẽ rời.

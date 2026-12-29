# Quy trình vẽ Bắp & Bông

Khi tạo thêm thành phần mới, bắt đầu ở [quy chuẩn](../DESIGN.md) và [mẫu tích hợp](../renderer/style_example.py). Các bước bên dưới dành cho ghép cảnh từ thư viện.

1. Mở [thư viện](../template/index.html), chọn cảnh gần với ý cần thể hiện, nhân đôi và đổi tên. Chọn cảnh dẫn chuyện khi chỉ có một bạn, hỏi đáp khi hai bạn trao đổi và thẻ đôi khi có đạo cụ.
2. Chốt [nhân vật](art-bap-va-bong/SKILL.md) rồi chọn [UI và chữ](art-ui-va-chu/SKILL.md). Nhìn ở 360 × 640 để kiểm tra độ rõ của dấu, khoảng trống và đường chân.
3. Chọn [cử động](art-chuyen-dong-2d/SKILL.md), xem từng hình và xem lại cả hai bạn trong bố cục. Lưu JSON, xuất SVG hoặc PNG theo nhu cầu.
4. Khi thay nét gốc, sửa mô-đun tương ứng trong [renderer/doodle](../renderer/doodle/), chạy `python renderer/export_kit.py` rồi `python tests/check_public.py`. Giữ trang tự chứa và cả ZIP trong `build/`.

## Khi cần dùng hình trong video

Xem [cách dựng từ JSON](../renderer/README.md) hoặc [cách ghép vào Remotion](art-dung-remotion/SKILL.md). Nếu bài có tính toán thì dùng [bảng kiểm số](art-viet-kich-ban-so/SKILL.md). [Giọng đọc](art-giong-noi-khop-hinh/SKILL.md) và [nghiệm thu MP4](art-nghiem-thu-mp4/SKILL.md) chỉ áp dụng cho sản phẩm có yêu cầu tương ứng.

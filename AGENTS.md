# ART-VI · Mở rộng bộ Bắp & Bông

Khi người dùng nhờ vẽ thêm component, icon, thẻ, vật dụng hay chuyển động, mặc định tiếp tục phong cách đã duyệt trừ khi người dùng muốn đổi phong cách.

1. Đọc [DESIGN.md](DESIGN.md). Xem [bảng mẫu](docs/style/reference.png) và [nhịp diễn](docs/style/motion.webp). Mở [hướng dẫn vẽ](skills/art-ui-va-chu/SKILL.md) để chọn hàm và phép thử.
2. Lấy thông số từ [style-tokens.json](assets/ui/style-tokens.json). Dùng lại hàm vẽ, bố trí và nhịp trong `renderer/doodle`. Xem [ví dụ hũ tiết kiệm](renderer/style_example.py). Tạo món mới ở tệp riêng. Giữ nguyên nét, biểu cảm, phụ kiện và nhịp của nhân vật nếu yêu cầu chỉ liên quan đến món mới.
3. Xem món mới ở kích thước thật, trong cảnh có Bắp và Bông, khi tay chạm vật và khi kết thúc cử động. Kiểm tra tệp tĩnh bằng `python renderer/check_style.py` theo hướng dẫn trong DESIGN.md. Chạy `python tests/test_style.py` cho các mẫu chuẩn. Nêu rõ phần đã thử.
4. Trong bản repo đầy đủ, nếu người dùng muốn thêm vào thư viện sử dụng, nối mẫu với trình chỉnh sửa và mã dựng, xuất lại bằng `python renderer/export_kit.py` rồi chạy `python tests/check_public.py`. Tránh sửa trực tiếp `template/art.js` hoặc tệp sinh trong `build/`.

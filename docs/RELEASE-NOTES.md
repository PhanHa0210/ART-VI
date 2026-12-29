# Snapshot ART-VI · 29/12/2026
- Bộ 7 skill ART 2D; tích hợp phương pháp Agency có nguồn và tiêu chí riêng.
- SVG nhân vật V11 rút khỏi board trình bày, nguyên đường vector/nhóm/pivot; khung logo/cánh riêng, không chuyển hình méo.
- V13 renderer bỏ nhánh demo cũ, giữ thẻ, giá, 10 scene, token, counter, paper và chữ Việt. Không đóng gói file export.
- Voice local: 13 asset fingerprints, 9 core stock và 4 graph tùy chọn tham chiếu có đồng ý, không có weight/profile. SDK từng chạy local ở cùng phiên bản, wrapper mới cần thử target-system. Model download chỉ qua nguồn chính thức, fail-closed khi hash khác; byte equivalence upstream theo revision chưa xác thực lại.
- Nhạc nguyên bản Bước nhỏ là source riêng, không đóng audio.
- Remotion starter kiến trúc, không phải sản phẩm đã được cài/render.
- Kết quả kiểm bản đóng gói: 10/10 cảnh static native Linux, nhìn bảng contact sheet. So với proof lịch sử 9 cảnh pixel identical, cảnh 7 >99% pixel identical; kiểm tra số học chính xác. Không tạo giọng hoặc video mới; full render/Windows và phần nghe vẫn cần xác minh.

- Kiểm thử cue gate từ chối cờ chưa duyệt và đối chiếu PCM/frame bằng tín hiệu chẩn đoán nội bộ; không sinh giọng hoặc xuất video.
- Backend portable resvg_py 0.6.0 đã smoke-pass 3 cảnh (bìa, dữ liệu dài, tổng); thử trên Linux, chưa kiểm Windows trực tiếp.

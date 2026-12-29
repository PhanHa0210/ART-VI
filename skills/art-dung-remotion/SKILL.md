---
name: art-dung-remotion
description: Dùng tài sản Bắp và Bông từ gói ART-VI trong một dự án Remotion có sẵn, đồng bộ cử động theo chỉ số khung hình.
---

# Ghép vào dự án dựng theo khung

Chạy `python renderer/export_kit.py` từ gốc ART-VI rồi chọn tài sản trong `build/bo-mau-bap-bong`. Dùng SVG hoặc PNG cho lớp tĩnh và chuỗi PNG trong `frames` cho lớp diễn. Đọc tốc độ, số hình, ảnh đầu và điểm đặt chân từ `library.json`.

1. Đặt khung dọc 1080 × 1920. Dùng bố cục đầy đủ khi cần ảnh nền tĩnh hoặc ghép UI, đường chân và từng nhân vật riêng khi diễn.
2. Với thời gian cục bộ tính bằng khung, lấy chỉ số `Math.floor(localFrame * 12 / fps)`. Khi phát lặp dùng phần dư cho 18, cộng 1 rồi đệm tên tệp thành hai chữ số. Khi phát một lần, chuyển về biểu cảm cuối sau hình 18.
3. Giữ điểm (220, 452) của ảnh 440 × 480 tại vị trí chân trên cảnh. Nhân cả hai tọa độ với tỷ lệ phóng đồng nhất. Đặt điểm tựa trước khi nhảy và giữ nguyên suốt chuỗi.
4. Kiểm tra riêng các khung đầu và cuối cảnh, giai đoạn tay chạm vật, lúc bật lên và tiếp đất. Khi cần đạo cụ nằm giữa tay và thân, dùng các lớp từ [mã vẽ](../../renderer/doodle/characters.py) hoặc dựng sẵn cảnh bằng [renderer](../../renderer/README.md).

---
name: art-chuyen-dong-2d
description: Lập storyboard theo nhịp lời và dựng chuyển động SVG cho ART 2D; gồm luồng CPU dự phòng không cần Remotion. Dùng sau khi khóa đối tượng, câu hỏi và dữ liệu.
---
# Diễn một ý bằng một thay đổi trên hình
Ghi mỗi beat một dòng: `frame vào | từ/cụm dẫn | ai/cái gì đổi | chỗ cần nhìn | frame chốt/đứng | ý hiểu được`. Chọn đạo cụ mang nghĩa: nồi cho việc nấu; hai cột so sánh cho hai lựa chọn. Không xếp hai headline, ba chuyển động và một phép tính cùng lúc. Nếu cần cảnh gây tò mò, hé kết quả ở hook nhưng dời căn cứ vào từng thẻ.
- Dùng frame ledger của chính bài. Mẫu cho reveal tiêu đề/row khoảng 6–10 frame @30fps; hàng dữ liệu thường vào trước kết quả. Count-up chỉ dùng cho số tiền giả định; nếu có nguy cơ nhầm số (tuổi thai, kết quả xét nghiệm) hiện số cuối ngay. Thời gian đọc tính *sau* khi chữ đứng.
- Apple-to-apple: cột tổng giữ cùng đáy và tỷ lệ/đơn vị; số “nếu A” và “nếu B” không cùng chồng một cột. Khi một hàng đổi, đứng camera và giữ mốc vật chuẩn. Cắt/đổi màu nền theo ý mới; camera rung/pop không thay thế lời giải thích.
- Các tư thế dự kiến phải có nguyên nhân, hành động, phản ứng rồi đứng để đọc. Đặt nhân vật vào khung bằng `baselineY - scale × 217`, xếp chân trên đường đất trước khi animate. Nếu giữ khung đầu, cần cử chỉ nhỏ dựa trên nét chứ không kéo giãn cả bitmap. Vành hoa xoay khi bừng hiểu, không xoay vô hạn.
- Chọn [Remotion](../art-dung-remotion/SKILL.md) khi có cấu hình phù hợp và tái dùng composition. Phương án không dependency Node mới: Python dựng SVG từ frame timestamp → librsvg+Cairo BGRA → FFmpeg (H.264 yuv420p, AAC) và giữ các WAV tiếng riêng. Tham khảo renderer trong `renderer/`; **không dùng nhân vật cũ hoặc âm ping thay thoại**. Thay bằng rig V11, tài sản của bài và WAV đã duyệt.
- Xuất bản draft vào thư mục phiên mới. Tính số khung từ WAV + nhịp kết có chủ ý. Không dùng `-shortest` một cách mù quáng; nếu WAV ngắn thì pad trước, kiểm đủ đuôi ở MP4. Chạy [kiểm tra sau xuất](../art-nghiem-thu-mp4/SKILL.md). Không tự đăng.

## Nhịp đã chuẩn hóa
Hiện thẻ theo lời từ trên xuống dưới, trái sang phải; nhãn trước giá, đơn giá trước số lượng nếu lời kể theo thứ tự đó, kết quả sau cùng. Không phụ đề số trước khi lời tới ý. Cue phải khóa theo WAV cuối; ghi rõ estimated/ASR/manual. Counter tiền dự trù chạy tại chỗ khoảng 0,90 giây, có easing; giữ số cuối ít nhất 0,55 giây từng mục và khoảng 5 giây ở tổng, ưu tiên thời gian đọc. SFX gắn onset/counter settle, tránh lấn lời. Không rung chữ đang đọc. Một tình huống chi phí duy nhất nếu nội dung muốn dự trù đơn giản.

# ART | Chạy VieNeu cục bộ
Dùng đúng một bộ chạy công khai trong thư mục [voice](../../voice/README.md). Không sao chép helper từ các bản dự án cũ.

1. Tạo virtual environment và pin dependency theo runbook; xác minh CPU, dung lượng, license và quyền mạng trước khi tải.
2. Provision model theo manifest và SHA-256 bằng [models.py](../../voice/models.py). Chỉ downloader được chủ động truy cập nguồn công khai khi được phép; synthesis không gửi văn bản, bản ghi hay embedding ra mạng.
3. Chạy check của [speak.py](../../voice/speak.py), chọn rõ preset stock đã nghe duyệt, thử một đoạn UTF-8 ngắn. Chỉ sử dụng reference do chủ sở hữu cung cấp có đồng ý rõ mục đích nếu module local hỗ trợ guard offline; không fallback tới cloud. Giữ file tham chiếu/embedding ngoài repo.
4. Chia lời theo ý, viết số thành dạng dễ đọc, ngắt khoảng 180–300ms giữa ý và 450–750ms ở kết quả cần xem khi phù hợp. Không kéo dài/ép giọng bằng cách tùy tiện sửa waveform. Xuất thư mục mới, freeze các WAV/cue/hash; xác nhận bằng nghe thật trước khi làm toàn bài.
5. Theo mốc WAV cuối căn nhãn, con số, khẩu hình đóng/O và SFX; không đánh đồng timing đoạn với timing từ. Báo rõ phần nào chỉ là ước tính. Nếu thiếu runtime, model, quyền hoặc không nghe kiểm được, ghi đúng BLOCKED/PENDING.

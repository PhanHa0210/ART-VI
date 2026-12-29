---
name: art-giong-noi-khop-hinh
description: Sinh giọng Việt stock VieNeu local và đồng bộ WAV thật với chữ, động tác ART 2D, có bước nghe kiểm trước bàn giao.
---
# Giọng đọc và cue ART
Dùng [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) chạy local, không gọi dịch vụ TTS từ xa. Kiểm môi trường và model theo [LOCAL-RUN.md](LOCAL-RUN.md); khóa revision, SHA-256 và preset được duyệt. Chọn rõ preset stock theo chất giọng đã duyệt, không có giọng mặc định cố định. Nếu có nhu cầu dùng giọng tham chiếu, chỉ dùng bản thu do chủ sở hữu cung cấp và cho phép rõ mục đích, qua đường inference local được bảo vệ offline; không suy diễn đồng ý từ tên/ảnh/video, không dùng giọng của người khác thiếu quyền. Không bundle model, voice samples, embedding hoặc bản thu riêng.
1. Viết câu ngắn dễ phát âm, đọc số/đơn vị đúng; phân đoạn theo ý, không kéo giãn giọng cho vừa hình. Thử vài take, nghe thật trước khi duyệt; SDK không đảm bảo điều khiển cảm xúc và tốc độ bằng một tham số tùy ý.
2. Tạo nội dung UTF-8 theo mẫu local. Dùng `voice/models.py` và `voice/speak.py` theo [runbook](../../voice/README.md) kiểm đủ weights rồi smoke test; giữ WAV thô, kế hoạch, hash và cue. Không thay lời/voice sau freeze trừ khi dựng và kiểm lại.
3. Căn cue vào WAV thật: dùng playback, ASR/forced alignment nếu có, hoặc estimate waveform với nhãn rõ. Không khẳng định đã nghe từ waveform. Tách ranh giới đoạn khỏi mốc từng từ. Hiện từ trên xuống, trái sang phải theo diễn tiến lời; nhãn trước số; hold đủ đọc. Khẩu hình chỉ nét đóng/O khi thoại, đóng khi nghỉ; không smile.
4. Mix voice và BGM/SFX riêng. Chỉ dùng audio được phép, nhạc nguyên bản hoặc được cấp quyền; giữ nguồn/giấy phép. Canh click/tick khoảng 0,9s của counter và settle, không lấn lời. Đo loudness/true peak master, nghe kiểm tiếng, không clip; không dùng WAV im lặng thay voice.
5. Gate: kiểm đúng nội dung, dấu, số, vùng giọng, nhịp và cues trong file cuối; ảnh decode phải phù hợp cues, âm thanh đầy đủ. Nếu chưa thể nghe, trạng thái PENDING phần nghe dù technical decode pass.

---
name: art-nghiem-thu-mp4
description: Nghiệm thu video ART 2D dọc 9:16 đã dựng, kiểm tra static layout trước render và giải mã MP4 thật sau render; áp dụng khi xuất clip mascot, thẻ số liệu, typography hoặc motion explainer. Không dùng thay kiểm thử VID-PX/3D hoặc tạo video.
---

# ART 2D — cổng nghiệm thu trước khi giao

**Không được giao chỉ vì ffmpeg hoặc render exit 0.** Evidence Collector thu bằng chứng; Reality Checker đối chiếu chính sản phẩm xuất, không duyệt ý đồ hoặc file thiết kế thay MP4. Nếu thiếu một kiểm chứng bắt buộc, trạng thái là **PENDING**, chưa đạt.

## 1. Static gate (trước render)

- Kịch bản có một ý rõ mỗi cảnh, thứ tự tiết lộ thông tin hợp lý; dữ kiện sức khỏe/giá tiền được kiểm theo phạm vi bài, số tiền đơn vị và phép cộng đúng. Số cuối của counter không được nhảy sai. Không coi số liệu của video tham khảo là nguồn.
- Kiểm từng frame thiết kế: vùng chữ dễ đọc khi thu về màn hình 360×640; dấu tiếng Việt không thiếu/ký tự không lỗi, font và weight nhất quán; tương phản chữ/nền, đường viền và khoảng cách hợp lý. Hạn chế chữ dài; kiểm UI safe area của nền tảng đích (không mặc định một lề chung cho mọi kênh). Chữ không đè mascot, prop, phụ đề khác hoặc logo.
- Tư thế, màu, mặt và tỷ lệ mascot theo bộ đã duyệt; tay chân không méo, bàn chân bám baseline, prop có điểm tựa. Kiểm khung xuất hiện đầu và cuối mỗi cảnh, cận điểm tiếp xúc và CTA. Chữ/prop/mascot là layer tách riêng; không dùng toàn-frame zoom/warp để giả cử động.
- Lưu contact sheet ảnh tĩnh, các lỗi và sửa đổi. Static fail thì sửa trước khi render. Reviewer ghi lý do và ảnh bằng chứng, không chỉ ghi “đẹp”.

## 2. Post-render gate (file MP4 giao thật)

Chạy:

    python scripts/verify_mp4.py path/to/final.mp4 --out qa/final --duration 45 --fps 30

Thay duration/fps đúng brief. Dùng `--silent` chỉ khi bài thực sự yêu cầu không âm thanh. Nếu có file subtitle thì thêm `--captions path/to/sub.srt` để kiểm mốc. Công cụ kiểm định dạng, tỷ lệ 9:16, kích thước, timebase, số frame thực sự giải mã, thời lượng, audio presence / lệch duration, peak, đọc được video và dựng board **từ file xuất** tại 360×640. Không tự coi audio có track là âm thanh hay và không OCR chữ cháy vào hình. Warning không tự kết luận lỗi (cảnh tối hoặc khoảng yên có chủ ý).

Evidence Collector lưu: JSON số đo, contact sheet MP4, các mốc event/cut, 3–8 frame liên tiếp quanh reveal, counter, mascot/prop chuyển động; với audio ghi thời điểm cue tương ứng và tệp deliver. Khi cần kiểm chính xác một hành động, trích frame theo index bằng decoder, không làm thumbnail từ screenshot thiết kế.

Reality Checker xem **video chuyển động** tại kích thước điện thoại, không chỉ montage:
1. Đọc được title, thẻ từng bước và subtitle đúng thời gian; không kẹt chữ, không mất nét, số cuối đúng.
2. Mascot bám baseline, chuyển động độc lập, không hình méo/ghost, không toàn camera giật; cảnh đổi đúng logic.
3. Nghe bằng playback thật: voice phát âm tự nhiên nếu có, nhạc/SFX đồng bộ vị trí và action, không clip/âm trùng/đứt. Không đánh dấu đã nghe nếu chỉ có waveform; ghi rõ khả năng kiểm được và còn thiếu.
4. Đối chiếu nội dung cuối với brief và nguồn; xác nhận không để lỗi đồ họa/placeholder/sai font.

Nếu các mục trên đã có chứng cứ, lưu bản `review.json` cùng QA, gồm trường:
```json
{
  "static": true,
  "phone_visual": true,
  "motion": true,
  "audio_listened": true,
  "caption_content": true,
  "factual_and_brief": true,
  "reviewer": "Tên vai trò / người kiểm",
  "notes": "Mốc kiểm và lỗi đã sửa, hoặc xác nhận chủ ý không caption / không audio"
}
```
Chạy lại command thêm `--review qa/final/review.json`. Công cụ chỉ cho trạng thái `PASS` nếu kỹ thuật pass và đủ cờ reviewer; các cờ do reviewer điền sau khi kiểm thật. Video im lặng được duyệt audio khi đúng brief và đã xác minh không có âm thanh ngoài ý muốn.

## 3. Hành động khi fail

- Ví dụ: MP4 dọc, duration đúng, nhưng yên lặng trong bài yêu cầu voice/SFX → FAIL audio, không dùng track zero làm giả. Sửa mix và render/mux lại.
- Ví dụ: số cuối counter sai, tay cắt qua prop, chữ chạm UI hoặc không dấu → FAIL manual dù checker kỹ thuật pass. Sửa layer/caption, xuất lại, chạy QA lại trên file mới.
- Cảnh tối intentional: đánh dấu nhận định, không tự brighten. Cloud không cho xem/nghe thì ghi PENDING, báo đúng blocker, không ghi PASS. Không tự publish.

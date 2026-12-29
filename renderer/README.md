# CPU renderer
Geometry được khôi phục từ V13 (720×1280), flattened các primitive thực dùng: `theme.py` (glyph path), `ui.py` (thẻ, 4px shadow, reveal glyph), `actors.py` (V11), `drawing.py` (props original), `paper.py` (sợi giấy tĩnh), `motion.py`, `counters.py`, `scenes_cost.py` (ví dụ 10 cảnh). Render dùng librsvg/cairo trên Linux hoặc [resvg_py](https://github.com/baseplate-admin/resvg-py) portable, rồi FFmpeg.

`python renderer/render_example.py --proof` sinh 10 static proofs, **không** đòi voice thật, không mặc định dùng cue giả khi render video. Duyệt ở khung điện thoại 360×640 trước.

## Ví dụ đầy đủ, chỉ với dữ liệu và audio đã duyệt

- Script: `examples/prenatal-cost/script.json`. Tạo 10 WAV mono PCM16 48k trong thư mục local `private/ep01/voice`, đặt 01.wav đến 10.wav khớp thứ tự câu thoại.
- Đọc trực tiếp script; không để model, raw clip, WAV hay cue chứa thông tin riêng vào Git.
- Copy `examples/prenatal-cost/cues-template.json` thành tệp riêng và điền số giây **thực tế** từ mỗi WAV, nghe/forced alignment và tự kiểm; các ô null là chỗ chưa biết, không phải timing sẵn. Chỉ đổi approved=true và timing_status=manually-reviewed (hoặc forced-alignment-reviewed) khi đã kiểm và người duyệt đồng ý. Không lấy timestamps của lần render cũ.
- Các cảnh giữ đuôi để người xem đọc số. `prepare_audio.py` pad scene đúng frame; mặc định master là lời gốc, có thể truyền master mono PCM16 48k dài chính xác bằng voice-only đã freeze nếu được phép dùng nhạc. Không tự tạo/nhúng soundtrack nào.

```bash
python renderer/prepare_audio.py --voice-dir private/ep01/voice --reviewed-cues private/ep01/reviewed-cues.json --out private/ep01/frozen
python renderer/render_example.py --voice-dir private/ep01/voice --cues private/ep01/frozen/cues.json --jobs 2
python skills/art-nghiem-thu-mp4/scripts/verify_mp4.py --help
```
Kết quả `build/prenatal-cost/prenatal-cost-example.mp4`; manifest QA đánh dấu phần nghe/nhìn PENDING kể cả technical decode pass. Muốn đổi content phải đổi script, scene và số liệu/cues nhất quán. Thời lượng, fps, audio được kiểm ở đầu ra. Không dùng `--proof` như video thật.

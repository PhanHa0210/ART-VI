# ART-VI · Bộ làm video 2D giáo dục

Bộ source để clone và chạy local: 7 skill đã huấn luyện, nhân vật vector V11 tách lớp, hệ chữ/thẻ/biểu đồ và mặt giấy, renderer CPU SVG → FFmpeg, pipeline giọng đọc Việt VieNeu và mã tạo nhạc nền nguyên bản. Không phải một mô hình AI mới; skill là quy trình/tiêu chí, còn công cụ phải chạy trên máy đã cài đúng.

## Bắt đầu nhanh (Windows / PowerShell)

Cần Git, Python 3.12 64-bit và FFmpeg/ffprobe trong PATH. [FFmpeg](https://ffmpeg.org/download.html) cài từ nguồn chính thức. Không cần GPU cho bản ví dụ SVG.

```powershell
git clone https://github.com/PhanHa0210/ART-VI.git
cd ART-VI
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r renderer/requirements.txt
ffmpeg -version
.\.venv\Scripts\python.exe renderer/render_example.py --proof
```

Linux/macOS: `python3.12 -m venv .venv`; dùng `.venv/bin/python` thay cho đường dẫn Python Windows. Linux dùng librsvg/cairo/gobject khi có; Windows/macOS dùng resvg_py. Có thể chọn backend resvg bằng biến môi trường `ART_SVG_BACKEND=resvg`. Linux librsvg đã thử 10 khung; backend resvg_py portable cũng đã thử 3 khung trên Linux, chưa kiểm Windows trực tiếp.

Bảng proof ở `build/prenatal-cost/V13-static-phone.png`, không phải video và không phải nghiệm thu voice. Đây là ví dụ lịch sử ngày 24/12/2026 để kiểm cách dựng, không mặc định dùng số liệu cũ làm bảng giá mới.

## Cấu trúc

| Thư mục | Dùng cho |
|---|---|
| [skills](skills/QUY-TRINH.md) | 7 skill: kịch bản số liệu, UI/chữ, rig, chuyển động, Remotion, voice/cues, QA MP4 |
| [assets](assets) | SVG V11, màu, tỷ lệ, font Anton và Roboto kèm license |
| [renderer](renderer/README.md) | Renderer native 2D, mặt giấy, glyph reveal, đếm VNĐ, nhân vật chia cánh/khẩu hình, chuẩn bị WAV/cue |
| [examples/prenatal-cost](examples/prenatal-cost/README.md) | Ví dụ một giỏ chi phí, script, nguồn và test card; không chứa giọng hoặc video đã xuất |
| [voice](voice/README.md) | VieNeu local CPU INT8, model manifest và downloader chính thức, tùy chọn tham chiếu với đồng ý rõ ràng |
| [audio/original_bgm](audio/original_bgm/README.md) | Mã nhạc nguyên bản “Bước nhỏ” 104 BPM, không nhúng WAV |
| [docs](docs/RELEASE-NOTES.md) | Phạm vi, kiểm thử, giới hạn và nguồn |

## Tạo bài mới
1. Chọn câu hỏi cụ thể, viết kịch bản ngắn đủ ý; tính giá = đơn giá × số lượt và đối chiếu nguồn nếu là số liệu. Tạo nhân vật/hình theo đúng rig và bố cục.
2. Chạy proof tĩnh ở 360×640. Duyệt chữ, số, tương phản, nét vẽ và safe area. Không đẩy video khi chưa qua duyệt hình.
3. Tạo giọng **local** theo [voice/README.md](voice/README.md). Model tải riêng trên máy người dùng; các tệp weight, private reference, embedding, giọng render không ở Git. Chọn stock hoặc dùng giọng chính chủ với quyền rõ ràng, không gọi dịch vụ voice/ASR ngoài. Ngắt từng ý, nghỉ tự nhiên, không ép tốc độ.
4. Timestamps theo WAV thực đã nghe/đối chiếu. Chỉ bật chữ khi đọc đến. Căn thứ tự hình top-down/left-right. Nhạc nếu dùng phải đúng quyền và không át tiếng.
5. Xuất 1080×1920, 30fps, AAC/MP4 rồi kiểm decode bằng FFmpeg và nghe–xem thực tế; coi kỹ thuật pass và duyệt nghe nhìn là hai việc khác nhau.

Remotion chỉ là đường dựng tùy chọn có [skill và starter](skills/art-dung-remotion/references/runbook.md), không claim đã render bằng Remotion. Renderer native CPU là đường đã sử dụng. Các phụ thuộc có giấy phép riêng; xác minh trước khi dùng thương mại.

**Riêng tư:** không chứa mẫu giọng cá nhân, bản thu, profile, embedding, token/API key, model weights, thư viện video/phim của kênh khác, file xuất. Giữ một thư mục ngoài Git cho bản ghi và model local. Repo public không đồng nghĩa cấp quyền sử dụng thương hiệu, nhân vật hay dữ liệu riêng. Xem [NOTICE](NOTICE.md).

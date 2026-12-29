# Dựng thư viện và cảnh Bắp & Bông

Mọi lệnh dưới đây chạy từ gốc ART-VI. Chỉ cần bước này khi thay nguồn vẽ, đóng ZIP hoặc xuất MP4. Mở trực tiếp [trang chỉnh sửa](../template/index.html) để lấy PNG và SVG.

## Cài trên Windows

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r renderer/requirements.txt
```

Trên macOS hoặc Linux, tạo môi trường bằng `python3.12 -m venv .venv` rồi chạy `source .venv/bin/activate`. Dùng cùng lệnh cài phụ thuộc. Cần FFmpeg có bộ mã hóa libx264 và AAC trong PATH khi xuất MP4. Dùng FFprobe nếu kiểm tra video sau khi dựng.

## Xuất tài sản và kiểm tra

```sh
python renderer/export_kit.py
python tests/check_public.py
```

Lệnh đầu tạo lại các SVG trong `assets/`, bảng cử động, dữ liệu `template/art.js`, thư mục `build/bo-mau-bap-bong/` và bản ZIP cùng tên. Lưu bản tùy chỉnh ở nơi riêng. Chỉnh mã gốc trong [doodle](doodle/) rồi xuất lại để tránh ghi đè thay đổi ở các tệp sinh tự động.

| Muốn thay | Nguồn |
| --- | --- |
| Bảng màu, khổ hình và đường chân | [style-tokens.json](../assets/ui/style-tokens.json) |
| Thân, tay, mắt, tai và khăn | [characters.py](doodle/characters.py) |
| Cử động theo từng hình | [motions.py](doodle/motions.py) |
| Thẻ, vị trí chữ và icon | [cards.py](doodle/cards.py) · [ink.py](doodle/ink.py) |
| Đạo cụ và điểm chạm tay | [props.py](doodle/props.py) |
| Ghép lớp, thời điểm xuất hiện | [layouts.py](doodle/layouts.py) · [scenes.py](doodle/scenes.py) |
| Quy tắc JSON | [project.py](doodle/project.py) · [trình chỉnh sửa](../template/index.html) |

## Dựng từ JSON

```sh
python renderer/render_example.py --proof
python renderer/render_example.py --project bap-bong.json --out build/clip-moi
python renderer/render_example.py --cost-example
```

Không truyền `--project` thì dùng [mau.json](../template/mau.json). Với `--proof`, mỗi cột của `mau-360.png` cho thấy phần đầu và phần cuối một cảnh ở kích thước điện thoại. Khi xuất đầy đủ, mỗi cảnh dài 8 giây với 30 hình/giây và âm thanh đạo cụ, mỗi cảnh có MP4 riêng và bản ghép `bap-va-bong.mp4`. Tệp trùng tên trong thư mục đích sẽ được thay khi xuất thành công.

`--cost-example` dựng ba cảnh Bắp và Bông dùng [số liệu minh họa](../examples/prenatal-cost/README.md). Tiện ích `prepare_audio.py` xử lý bộ lời đọc độc lập, không tham gia dựng JSON.

## Cấu trúc một cảnh

Mảng `scenes` có thứ tự. Dùng cùng cấu trúc cho cả sáu bố cục để chuyển mẫu mà vẫn giữ dữ liệu. Các trường chữ nhận văn bản thuần. Trình dựng kiểm tra dấu tiếng Việt, độ rộng tối thiểu và tên cảnh duy nhất.

- `name` dùng 1–64 ký tự a–z, 0–9, gạch nối, gạch dưới. Bắt đầu bằng chữ hoặc số. Tránh tên thiết bị Windows và tên bản ghép.
- `layout` nhận `duo`, `cover`, `bap`, `bong`, `dialogue` hoặc `result`. `title` có hai dòng mở đầu hoặc hai lượt thoại.
- `label`, `amount`, `note` là tên, kết quả, ghi chú tùy chọn. `rows` có hai mảng dạng `["coin", "Mỗi ngày", "20.000 đ"]`. Biểu tượng gồm `coin`, `calendar`, `photo`, `heart`.
- `accent` nhận `yellow`, `mint`, `peach` hoặc `pink`. `prop` nhận `wallet`, `print`, `sum` hoặc `none`. Đạo cụ xuất hiện trên trang bìa và thẻ đôi.
- `bap` và `bong` nhận `look`, `joy`, `oops`, `push` hoặc `cry`. `bapMotion` và `bongMotion` nhận [mã cử động](../template/HUONG-DAN.md) hoặc chuỗi trống cho phản ứng mặc định.

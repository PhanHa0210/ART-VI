# ART-VI · Bắp & Bông

Thư viện nét tay cho hai nhân vật, cử động, thẻ thông tin và bố cục dọc 9:16. Mở [template/index.html](template/index.html) trên máy để chọn mẫu và sửa trực tiếp. Giữ `art.js` cùng thư mục. Không cần máy chủ, mạng, Python hay cài phông để dùng trình chỉnh sửa.

![Bắp và Bông diễn mười cử động](assets/cu-dong.webp)

## Khi nhờ AI vẽ thêm

Repo có [quy chuẩn vẽ và chuyển động](DESIGN.md) và [hướng dẫn cho AI](AGENTS.md). Thử yêu cầu “Vẽ một chiếc hộp cơm, icon của hộp và thẻ món ăn. Cho Bắp mở nắp, Bông nhìn vào. Giữ phong cách trong DESIGN.md”. AI có thể dùng lại nét, nhịp và điểm cầm ở [mẫu hũ tiết kiệm](renderer/style_example.py).

![Cùng một vật dụng ở kích thước biểu tượng, trên thẻ và trong cảnh](docs/style/reference.png)

Để dùng với AI ở ngoài repo, chạy `python renderer/export_style.py` và gửi `build/phong-cach-bap-bong.zip`. Gói này có tài liệu, mã vẽ, phông, SVG, ảnh và đoạn diễn mẫu. Dùng `python tests/test_style.py` để thử riêng phần này. Các ví dụ ở `docs/style` được giữ riêng với thư viện đang sử dụng.

## Tạo một cảnh mới

1. Chọn **Bố cục**, nhấn **+ Cảnh**, đặt tên tệp và thay nội dung. Có thể dùng thẻ đôi, trang bìa, Bắp dẫn chuyện, Bông dẫn chuyện, hỏi đáp hoặc chốt kết quả.
2. Chọn **Nhân vật** để đặt biểu cảm cuối. Vào **Cử động** để xem từng hình, gán động tác cho từng bạn rồi nhấn **Xem cử động** trên bố cục.
3. Muốn lấy riêng thẻ, biểu tượng, đường chân hoặc đồ vật, dùng **UI & đạo cụ**. Chọn SVG để giữ đường nét hoặc PNG để ghép vào phần mềm thiết kế.
4. **Lưu JSON** trước khi đóng trang. Dùng **Mở mẫu** để chỉnh tiếp. Ba cảnh trong [mau.json](template/mau.json) là ví dụ có thể thay toàn bộ nội dung.

Đọc [hướng dẫn sử dụng](template/HUONG-DAN.md) để chọn định dạng, xem tên cử động và ghép chuỗi PNG.

Muốn thử cả sáu bố cục trong một bài, dùng **Mở mẫu** và chọn [bo-cuc.json](template/bo-cuc.json). Câu chuyện dã ngoại có bìa, hội thoại, thẻ đôi, hai cảnh đơn và cảnh chốt kết quả.

## Thư viện nguồn

| Thành phần | Nơi lấy |
| --- | --- |
| Bắp đeo khăn san hô và Bông cài dâu, mỗi bạn có 5 biểu cảm | [10 SVG tĩnh](assets/characters/) |
| Mỗi bạn có 10 cử động, mỗi vòng 1,5 giây | [Bắp](assets/motions/bap/) · [Bông](assets/motions/bong/) |
| 17 hình UI gồm thẻ 4 màu, bong bóng, băng dính, đường chân và biểu tượng | [UI](assets/ui/) · [Bảng màu và tỷ lệ](assets/ui/style-tokens.json) |
| Ví tiền, máy in ảnh và máy tính | [Đạo cụ](assets/props/) |
| 6 khung dọc 1080 × 1920 | [Bố cục](assets/layouts/) |
| Nét vẽ, chuyển động, chữ và cách ghép lớp | [Mã vẽ](renderer/doodle/) · [Quy trình](skills/QUY-TRINH.md) |

## Đóng gói và dựng thử

Sau khi [cài môi trường](renderer/README.md), chạy từ thư mục gốc của repo.

```sh
python renderer/export_kit.py
python tests/check_public.py
python renderer/render_example.py --proof
```

Gói `build/bo-mau-bap-bong.zip` có trang HTML tự chứa, hướng dẫn, SVG, PNG, WebP, 360 khung PNG rời, danh mục và JSON ví dụ. Để triển khai dưới dạng trang tĩnh, dùng riêng `build/bo-mau-bap-bong/index.html`. Muốn chia sẻ cả tài sản rời, chuyển cả ZIP. Tệp trong `build/` được tạo cục bộ.

Dựng video là bước tùy chọn. Lệnh `python renderer/render_example.py --project bap-bong.json` nhận tệp từ trình chỉnh sửa và cần FFmpeg. Thư viện hoạt động độc lập với các tiện ích giọng đọc và âm thanh trong repo.

Xem [ghi chú thay đổi](docs/RELEASE-NOTES.md), [nguồn phông](assets/fonts/README.md) và [phạm vi sử dụng](NOTICE.md).

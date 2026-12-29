# Bắp & Bông · Quy chuẩn vẽ và chuyển động

Áp dụng khi thêm một món vào bộ ART-VI. Hãy để người xem nhận ra công dụng của món mới qua hình dáng và cách hai nhân vật dùng nó. Giữ chung mực, giấy, chữ, tỷ lệ, đường chân và nhịp phản ứng. Chọn dáng, chi tiết và chuyển động theo công dụng.

![Thẻ số liệu cạnh thẻ tiến độ, biểu tượng và hũ tiết kiệm](docs/style/reference.png)

## Từ một yêu cầu đến một bản vẽ

Ví dụ người dùng muốn biết “Còn mấy ngày nữa thì đạt mục tiêu?”. Một dãy năm ô có ba tim đã tô giúp đọc nhanh hơn một bảng năm dòng. Trên thẻ, hũ chỉ cần nắp, thân và trái tim. Khi đặt giữa hai nhân vật, vẽ thêm vành, khe, đồng xu và hai vị trí cầm. Đồng xu đi sau vành hũ rồi xuất hiện bên trong. Lúc thẻ vào, hai bạn buông tay. Ba ô tim sáng lần lượt, sau đó mới hiện tổng.

| Món cần tạo | Giữ từ mẫu đã duyệt | Phần vẽ riêng |
| --- | --- | --- |
| [Biểu tượng](docs/style/icon.svg) | Khung 48 × 48, tâm (0, 0), nét khoảng 3,2 | Đường bao dễ nhận ra và một chi tiết phân biệt. Thử ở kích thước nhỏ trước khi thêm nét. |
| [Thành phần trên thẻ](docs/style/stamps.svg) | Canh theo vùng nội dung thẻ, dùng màu nhấn đã chọn | Có thể là dấu tích, các bước, lịch hoặc thanh đo. Cho trạng thái thay đổi bằng cả hình lẫn màu. |
| [Thẻ mới](docs/style/card.svg) | Giấy, góc gập, băng dính, chữ và nhịp vào thẻ | Chọn cấu trúc theo ý cần đọc. Có thể thay cả vùng giữa bằng hình, sơ đồ hoặc so sánh. Hai dòng chỉ là cấu trúc của thẻ số liệu. |
| [Đạo cụ](docs/style/prop.svg) | Cùng tỷ lệ với hai bạn, tiếp đất, tay trước nằm trên vật | Vẽ điểm cầm, phần chuyển động và phần che khuất. Vật không cần cầm có thể trả về `None` ở tay tương ứng. |

## Nét và vật liệu

Lấy giá trị hiện hành trong [bảng thông số](assets/ui/style-tokens.json). Các kích thước dưới đây tính theo đơn vị bản vẽ 720 × 1280, chưa nhân 1,5 khi xuất 1080 × 1920.

- **Mực** dùng nâu đen `#251e20`. Nét bao chính 4,1, nét chi tiết khoảng 2,8–3,5. Đầu nét và góc nối tròn. Vẽ cạnh dài bằng đường cong nông hơi lệch, giữ nguyên độ lệch đó ở các khung sau. Tránh thêm nhiễu ngẫu nhiên từng khung.
- **Giấy** dùng nền cảnh `#fdfcfb`, nền thẻ `#fffefa`, vùng trắng của đồ vật `#fffdf9`. Dùng mảng màu phẳng. Diễn tả độ dày bằng góc gập, đường miệng hoặc một vệt sáng ngắn. Tránh bóng đổ phần mềm, gradient, kính mờ, viền kép và hình 3D bóng.
- **Màu nhấn** chọn một trong vàng kem `#ffe5a5`, bạc hà `#a1ddc4`, đào `#ffb7a6`, hồng `#ffc7c6` cho cùng một thẻ. Màu này đi xuyên suốt băng dính, góc gập, trạng thái và vệt tô. San hô `#fb8976` và vàng đậm `#ffcc57` dành cho chi tiết có ý nghĩa như tim, xu, tia sáng. Nhóm `materials` trong JSON dành cho vật liệu đạo cụ.
- **Chữ** dùng Patrick Hand, giữ đủ dấu tiếng Việt và chuẩn hóa NFC. Canh theo nét chữ thật bằng `lettering`. Tiêu đề thẻ cỡ 57, nhãn 43, giá trị 50, kết quả 76, ghi chú 35. Nếu chữ phải co xuống dưới 28, rút gọn hoặc đổi bố cục. Giữ nội dung là dữ liệu cho đến khi xuất đường vector.

## Đặt đúng chỗ

Thẻ mẫu có tâm giấy (360, 462), tiêu đề ở y = 349, đường phân cách y = 396, vùng đọc chính y = 420–540, kết quả ở y = 586 và ghi chú ở y = 696. Chừa khoảng thở trước vùng diễn. Đặt chữ sau vệt tô trong thứ tự vẽ. Căn số theo cạnh phải khi so sánh.

Khi xuất thẻ rời, dùng `BOXES["cardBase"]` cho nền giấy, `BOXES["card"]` cho thẻ tĩnh kèm ghi chú. Với hoạt ảnh, dùng cùng một `BOXES["cardMotion"]` cho mọi khung. Hàm trong `ink.py` tính thêm khoảng trống theo hành trình của thẻ, hiện là 9 đơn vị bên trên và 32 bên dưới. Cắt sát từng khung sẽ làm mất nhịp nhún.

Đường chân ở y = 948. Bắp đứng tại x = 241, Bông tại x = 479. Cảnh đơn ở x = 360. Đạo cụ dùng gốc riêng (0, 0) tại giữa đáy, đặt vào (360, 948) của cảnh. Phần trên vật có y âm. Khung xuất chuẩn của đạo cụ là `[-89, -193, 178, 208]`. Nếu cần khung khác, khai báo riêng cho món đó và kiểm tra lại vùng đọc.

Giữ nguyên gà con vàng, khăn san hô của Bắp và thỏ trắng tai cụp cài dâu của Bông. Dùng lại nhân vật từ thư viện. Thứ tự lớp là đường chân → thân và tay sau → đạo cụ → tay trước. Với vật có khe, tách lớp sau, chi tiết chuyển động và mép trước. Kiểm tra riêng nét nơi tay Bắp gặp khăn phía không có nút thắt. Giữ nguyên bên có nút thắt khi chỉnh tiếp xúc bên kia.

## Nhịp mẫu

![Hũ tiết kiệm và thẻ tiến độ diễn cùng Bắp và Bông](docs/style/motion.webp)

Mốc tính từ 0 ở **30 hình/giây** cho cảnh thẻ dài 8 giây. WebP phía trên là bản xem nhanh 12 hình/giây đã cắt khoảng trống quanh cảnh. Khi viết hoạt ảnh, lấy mốc từ `motion` trong JSON. Dùng các mốc phù hợp với loại cảnh, không ép mọi vật cùng bật nảy.

| Khung trong cảnh thẻ | Hành động |
| --- | --- |
| 0–71 | Đặt câu hỏi và cho nhân vật thao tác. Chọn hành động thật của vật như mở, gập, rơi, in hoặc nhấn. Dấu hiệu phản hồi xuất hiện khi chạm. |
| 72, 77, 81, 85 | Thẻ dịch theo trục y lần lượt 32, −9, 3, 0. Thẻ ổn định trước khi người xem đọc. |
| 90 và 119 | Hai nhịp thông tin. Mỗi nhịp nâng 8 đơn vị và hiện dần trong 6 khung. Nếu là một dãy, cho từng phần lộ lệch nhẹ. |
| 148–155 | Vệt tô mở và kết quả hiện. Để số đứng yên sau khi hiện. |
| 150–194 | Cử động đã chọn chạy 18 hình ở 12 hình/giây. Bìa, hội thoại và kết quả riêng dùng mốc sớm 82. |
| 195–239 | Giữ kết quả và biểu cảm cuối. Tránh chuyển động trang trí cạnh số. |

Dùng chuyển động của từng bộ phận. Giữ điểm tựa khi nén thân hoặc ấn vật. Vòng lặp độc lập cần nối đầu và cuối êm. Thao tác một lần như bỏ xu cần kết thúc ở trạng thái mới. Nếu đổi thời lượng, giữ thứ tự nguyên nhân, phản hồi và thời gian đọc.

Ở mẫu hũ, cả đạo cụ và nhân vật dùng chung mốc `DROP` khi đồng xu lọt qua vành. Hai bạn nhìn theo đồng xu, tay giữ nguyên điểm cầm, người hơi nhún khi xu chạm đáy. Bông phản ứng sau Bắp hai khung. Khi tạo món khác, chọn sự kiện tương ứng như bật nắp hoặc nhấn nút rồi dùng chung mốc đó cho vật, người và tín hiệu trên thẻ.

## Tạo và kiểm tra

Xem [ví dụ chạy được](renderer/style_example.py) cùng [hướng dẫn cho AI](skills/art-ui-va-chu/SKILL.md). Dùng Python 3.12 với `python -m pip install -r renderer/requirements.txt`. Chạy từ thư mục có DESIGN.md.

```sh
python renderer/check_style.py icon docs/style/icon.svg
python renderer/check_style.py part docs/style/stamps.svg
python renderer/check_style.py card docs/style/card.svg
python renderer/check_style.py prop docs/style/prop.svg
python tests/test_style.py
```

Thay đường dẫn bằng SVG tĩnh mới. Công cụ kiểm tra bảng màu, kiểu nét, khung và mép cắt theo loại. Đối với vật đứng, công cụ còn kiểm tra đáy. Loại `part` dùng cho thành phần có khung riêng. Kiểm tra tự động chỉ bao phủ các quy ước đo được. Cần nhìn lại ở 360 × 640, nhất là lúc chạm, khung ngay sau chạm và lúc đứng yên. Đặt cạnh hình gốc để so nét, độ rõ của chữ và cách vật nằm trong tay.

Khi đã duyệt, giao hình rời nền trong suốt, nguồn có thể chỉnh, bản đặt trong cảnh và đoạn diễn nếu món đó chuyển động. Giữ bản tham chiếu khi thử nghiệm. Chỉ cập nhật chuẩn chung nếu người dùng yêu cầu thay đổi phong cách.

**Dùng ngoài repo.** Gửi gói `phong-cach-bap-bong.zip` cho AI có thể đọc tệp và yêu cầu đọc DESIGN.md trước khi tạo món mới. Nếu công cụ chỉ nhận ảnh và chữ, đính kèm hình đầu tài liệu và mô tả phần cần vẽ theo các mục trên. Gửi thêm WebP khi công cụ hỗ trợ chuyển động. Nếu công cụ vẽ sai chữ Việt, lấy hình không chữ rồi đặt chữ bằng hàm của bộ mẫu.

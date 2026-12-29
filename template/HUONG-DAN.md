# Bắp & Bông · Cách dùng thư viện

Mở **index.html** trong Chrome hoặc Edge. Cả bộ chạy ngoại tuyến. Bản trong ZIP đã nhúng sẵn hình và chữ vào trang. Khi dùng từ mã nguồn, giữ `art.js` cạnh `index.html`.

Để xem đủ sáu bố cục trong một câu chuyện, nhấn **Mở mẫu** và chọn `bo-cuc.json`. Dùng danh sách chọn cảnh để xem lần lượt buổi dã ngoại của Bắp và Bông. Khi bấm hình thu nhỏ ở cột bố cục, trang giữ nội dung đang viết và chỉ thay cách trình bày.

1. Trong **Bố cục**, chọn thẻ đôi, trang bìa, một nhân vật dẫn chuyện, hỏi đáp hoặc chốt kết quả. Dùng **+ Cảnh** để nhân đôi cảnh đang chọn. Đặt tên tệp riêng bằng chữ thường a–z, số, dấu gạch nối hoặc gạch dưới.
2. Sửa chữ, màu, biểu tượng, số liệu và đạo cụ. Hai dòng mở đầu của thẻ xuất hiện ở đầu video. Ảnh thẻ hiển thị kết quả cuối. Chọn **Trang bìa** để lấy ảnh tiêu đề. Các giá trị do người viết nhập, hãy kiểm tra phép tính trước khi xuất.
3. Mở **Nhân vật** để lấy biểu cảm tĩnh. Mở **Cử động**, chọn Bắp hoặc Bông rồi chọn một động tác. Kéo thanh thời gian để xem từng hình. Dùng nút **Dùng … cho …** để đưa vào cảnh. Có thể chọn động tác riêng cho cả hai bạn trong bảng chỉnh bố cục.
4. Bấm **Xem cử động** trong bố cục để xem đoạn diễn 1,5 giây. Nút xuất hiện khi có ít nhất một nhân vật trong cảnh được gán động tác. Ảnh tĩnh dùng biểu cảm cuối, riêng trang bìa lấy khoảnh khắc tương tác với đạo cụ.
5. Vào **UI & đạo cụ** để xuất riêng thẻ, tiêu đề, bong bóng, băng dính, đường chân, biểu tượng hoặc đồ vật. Thay màu trong mục này cũng đổi màu nhấn của cảnh hiện tại.
6. **Lưu JSON** để giữ toàn bộ các cảnh đã chỉnh trước khi đóng trang. **Mở mẫu** để làm tiếp từ JSON. Có thể dùng `mau.json` để bắt đầu lại với ba cảnh ví dụ.

## Chọn định dạng

Mở `cu-dong.webp` để so sánh cả hai nhân vật diễn cùng lúc hoặc `cu-dong.png` để xem từng tư thế tiêu biểu.

| Cần dùng | Tệp |
| --- | --- |
| Kéo nhân vật và UI vào phần mềm thiết kế | PNG trong suốt hoặc SVG |
| Lấy đúng một tư thế đang diễn | Dừng hoặc kéo thanh thời gian rồi chọn **PNG khung này** |
| Lặp cả cử động | **Tải SVG động** hoặc lấy WebP có nền trong suốt ở `motions/bap` và `motions/bong` |
| Dựng từng khung bằng phần mềm video | Nhập chuỗi PNG trong `frames`, đặt 12 hình/giây. Ví dụ `frames/bong/wave/01.png` đến `18.png` |
| Dùng một khung dọc hoàn chỉnh | **Tải PNG** hoặc **Tải SVG** ở mục Bố cục, 1080 × 1920 |
| Dựng video từ nhiều cảnh | Lưu JSON rồi dùng `renderer/render_example.py` trong repo ART-VI |

Trong ZIP, `characters` chứa 5 biểu cảm của mỗi bạn, `ui` có 17 mẫu rời, `props` chứa 3 đạo cụ và `layouts` có 6 khung ví dụ. Tên động tác giống nhau cho cả hai nhân vật.

| Tệp | Động tác | Tệp | Động tác |
| --- | --- | --- | --- |
| blink | Chớp mắt | push | Ấn xuống |
| look | Nhìn lên | surprise | Giật mình |
| nod | Gật đầu | cheer | Reo vui |
| wave | Vẫy tay | jump | Nhảy lên |
| point | Chỉ tay | cry | Khóc nhè |

Mỗi vòng có 18 hình ở 12 hình/giây. Chuỗi PNG trong ZIP giữ nguyên khung 440 × 480, điểm đặt chân ở (220, 452) tính từ góc trên trái. Xem danh mục máy đọc được ở `library.json`. Một số phần mềm chỉ hiện khung đầu của SVG động. Khi đó hãy dùng WebP hoặc chuỗi PNG. Chữ đã chuyển thành đường nét để giữ dấu tiếng Việt. Muốn thay chữ, sửa trong trang và xuất lại.


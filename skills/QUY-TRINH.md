# Bộ skill ART 2D / Mầm non hay hỏi
Bản chuẩn 23.12.2026 · Chỉ dùng trong dự án ART 2D. Đây là bảy skill riêng của dự án, không phải bảy agent chạy nền. Không thay đổi VID hay DES. [Nguồn, vai trò và asset](NGUON-VA-PHAM-VI.md).

| Khi nào | Mở skill | Sản phẩm kiểm được |
|---|---|---|
| Chọn góc nội dung | [Kịch bản và kiểm chứng](art-viet-kich-ban-so/SKILL.md) | Câu hỏi, cơ sở số liệu, phép tính độc lập, kết luận có ích |
| Thiết kế hình | [Hệ thẻ và chữ](art-ui-va-chu/SKILL.md) | Bìa, thẻ dài nhất, slide tổng; ảnh 360×640 đọc được |
| Làm nhân vật | [Rig ba Mầm V11](art-rig-bo-ba/SKILL.md) | Ba màu khớp, đúng pose, cánh xoay tách mặt, mắt/miệng đổi được |
| Làm tiếng | [Giọng Việt và khớp hình](art-giong-noi-khop-hinh/SKILL.md) | Voice stock được phép hoặc WAV người đọc; cue theo file cuối |
| Biên tập chuyển động | [Nhịp cảnh và đường dựng CPU](art-chuyen-dong-2d/SKILL.md) | Frame ledger, chuyển động có nghĩa, một việc chính mỗi nhịp |
| Dựng bằng React nếu chọn | [Remotion](art-dung-remotion/SKILL.md) | Composition dọc, script TSX/đồ thị thời gian, hướng dẫn still/render |
| Trước bàn giao | [Kiểm MP4 và bằng chứng](art-nghiem-thu-mp4/SKILL.md) | JSON thông số, board từ MP4, kiểm trực tiếp hình–tiếng |

**Khoá trước khi render:** giả định/đơn vị và câu chốt đã kiểm → kiểm đủ dấu và vùng an toàn của ba khung tĩnh → đúng dáng V11 → nếu bài có lời, chốt người đọc, WAV và nhịp → mới dựng. Nếu người dùng đang duyệt hình hoặc chỉ yêu cầu viết skill, dừng tại đó.

**Khoá sau khi render:** giải mã đúng file MP4; thực sự xem trên khung điện thoại; nghe rõ chữ và theo đúng cue; kiểm trước–trong–sau các điểm quan trọng; sửa fail rồi xem lại. Không có thể nghe thì báo “chưa kiểm phần nghe”. Một clip kỹ thuật, package được cài hoặc file WAV có sóng âm không phải sản phẩm đã nghiệm thu.

**Trạng thái:** đường CPU SVG/FFmpeg và VieNeu local đã sinh sản phẩm thực. Mỗi máy mới vẫn phải chạy kiểm tra dependency, model, font và decode. Remotion starter chưa được nghiệm thu. Không dùng giọng clone. Duyệt giọng stock theo từng dự án.

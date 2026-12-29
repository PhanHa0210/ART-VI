# Ví dụ lịch sử V13 · dự trù chi phí khám thai

Đây là **ví dụ minh họa cho pipeline**, không phải bảng giá hiện hành, lịch khám bắt buộc hay bản duyệt đăng mới. Giỏ số học 10 lượt tại Hà Nội, kể cả các hạng mục có điều kiện; tổng 15.740.000đ. NIPT là khoản lựa chọn tùy gói. Kiểm lại hướng dẫn, phạm vi, các bảng phí hiện hành trước khi dùng số thực tế. Chưa gồm tiền sinh, thuốc và các phát sinh. [Nguồn lịch sử](sources.md).

- `costs-example.json`: xác minh đơn giá × số lượt = thành tiền; tổng khớp.
- `script.json`: 10 cảnh VO cũ (chưa gắn bất kỳ WAV nào).
- `cues-template.json`: chưa duyệt/điền timing, không render thay voice.
- Xem [renderer](../../renderer/README.md) để chạy proof và dựng local.

Dự án mới nên rút lời và rút các thẻ thừa theo skill, giữ các nhịp nghỉ tự nhiên và một tình huống rõ ràng.

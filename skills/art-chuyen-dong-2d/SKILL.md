---
name: art-chuyen-dong-2d
description: Chọn và tạo cử động theo từng hình cho Bắp và Bông, đặt nhịp nhìn, nhịp tay, tiếp xúc đạo cụ và biểu cảm cuối.
---

# Chọn cử động

Xem [bảng động](../../assets/cu-dong.webp). Từng bạn có kho riêng trong [Bắp](../../assets/motions/bap/) và [Bông](../../assets/motions/bong/). Một vòng dài 1,5 giây với 18 hình ở 12 hình/giây.

- Đang nghe hoặc quan sát dùng `blink`, `look`, `nod`.
- Mời người xem, chỉ dẫn hoặc thao tác dùng `wave`, `point`, `push`.
- Phản ứng với kết quả dùng `surprise`, `cheer`, `jump`, `cry`.

Đặt `bapMotion` và `bongMotion` riêng trong JSON. Chọn biểu cảm cần giữ ở cuối qua `bap` và `bong`. Cử động bắt đầu ở khung 150 trong cảnh thẻ và 82 trong cảnh bìa, hỏi đáp hoặc chốt kết quả. Mỗi cảnh có 240 khung, đánh số từ 0.

Nếu thêm động tác, sửa [motions.py](../../renderer/doodle/motions.py). Dùng tay trước để chạm vật, nén thân trước lúc nhảy và trở về điểm tựa khi tiếp đất. Kiểm tra đầu vòng, đỉnh, tiếp đất, khung cuối và điểm nối khi phát lặp. Bổ sung mẫu vào bảng xem chung và cập nhật bài kiểm thử khi đổi số lượng.

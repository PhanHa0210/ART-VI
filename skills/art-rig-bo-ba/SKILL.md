---
name: art-rig-bo-ba
description: Trích và điều khiển ba nhân vật vector V11 đã duyệt của Mầm non hay hỏi. Dùng khi đổi tư thế, khẩu hình hoặc xoay vành hoa mà không đổi nhận diện.
---
# Rig V11 là nguồn hình gốc
Lấy trực tiếp SVG gốc tại `assets/characters/mascot-v11.svg` từ thư mục gốc repo. Không dùng bản cũ làm hình cuối; không vẽ lại theo trí nhớ.
- Ba ID: xanh-la (#16BD62), xanh-duong (#2864C7), hong (#F966D1). Mỗi vành có đúng sáu cánh **cùng mã màu thân**; mặt tròn #FFF3DC ở lớp riêng, không xoay theo hoa. Cánh giữ nguyên đường bao SVG gốc. Kiểm nhóm petal-wheel và fixed-round-face cùng tâm 51,39 nhưng là hai nhóm ngang hàng.
- [Công cụ trích rig](scripts/trich-rig.py) xuất SVG thật, không raster. Ví dụ: chạy bằng Python với tham số `xanh-la /tmp/mam.svg --eye 0 --mouth 3 --ring 30`. Góc xoay là góc vành, không phải góc đầu. Mắt 0/1/2 = thường/nhắm/lo; Bộ SVG có 5 trạng thái miệng lịch sử; khi nói chỉ dùng 0 (nét đóng) và 3 (O), không nhe răng/mỉm. Khi nghỉ dùng 0. Trước mỗi pose chỉ bật đúng một trạng thái của mỗi bộ.
- Thân suôn mềm V11, vai–cổ nối liền, chân ngắn gọn chạm đất; các trục tay/chân lấy data-pivot trên gốc. Động tác tay dùng xoay nhẹ đúng vai hoặc nội suy đường cong *cùng topology*: nét trong và nét ngoài cùng đường d, nếu không sẽ lệch viền. Đạo cụ theo tay khi đã chạm; không kéo giãn cả nhân vật để giả diễn xuất.
- Trước animate: đặt pose trung tính và pose hành động cạnh nhau ở đúng cỡ phát. Kiểm 3 điểm: nhận ra cùng một nhân vật, mặt tĩnh khi vành quay, tay/chân tiếp xúc không bay. Nếu cần nhân vật mới hoặc sửa nhận diện, làm bản đề xuất riêng, không ghi đè nguồn đã duyệt.

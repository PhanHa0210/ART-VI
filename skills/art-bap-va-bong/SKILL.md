---
name: art-bap-va-bong
description: Chọn hoặc vẽ thêm tư thế cho Bắp và Bông, giữ hình dáng, phụ kiện, màu, điểm đặt chân và thứ tự lớp khi ghép với đạo cụ.
---

# Hai nhân vật

- Bắp là gà con màu vàng kem, chỏm lông ngắn, mỏ vàng, má đào, khăn san hô và chân cam. Mặc định Bắp đứng bên trái, hướng vào giữa.
- Bông là thỏ trắng ấm, tai dài có một tai cụp, kẹp dâu, má hồng và đuôi tròn. Mặc định Bông đứng bên phải, hướng vào giữa.
- Chọn `look` khi nghe, `joy` khi vui, `oops` khi ngạc nhiên, `push` khi gắng sức và `cry` khi khóc. Thư viện [SVG](../../assets/characters/) có từng biểu cảm theo tên nhân vật.

Trong [characters.py](../../renderer/doodle/characters.py), thân và tay phía trước được vẽ riêng. Ghép đạo cụ vào giữa hai lớp. Dùng trục chân ở y = 948 của khung 720 × 1280. Tâm nhân vật lần lượt ở x = 241 và x = 479, hoặc x = 360 ở cảnh đơn. Nén thân quanh chân và để tai, khăn, chỏm lông phản ứng nhẹ theo thân.

Khi thêm dáng, cập nhật danh sách `MOODS`, hình trong `characters.py`, cách đặt tay trong `reaction`, nhãn tiếng Việt ở `template/index.html` và bài kiểm thử. Xuất lại thư viện. Xem cả hai hướng để phát hiện tay lẫn vào mặt, kẹp dâu bị che hoặc chân tuột khỏi đường.

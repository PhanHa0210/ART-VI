# Dấu nguồn và phạm vi ART 2D
Sáu nhóm phương pháp đã được chuyển thành tiêu chí trong các skill, không phải cài bảy persona hoặc chạy app của họ.

**Nguồn Git đã đọc và đối chiếu:** [Agency Agents, revision b279797b8f4427a466657b6e051cc329c1374a5b](https://github.com/msitarzewski/agency-agents/tree/b279797b8f4427a466657b6e051cc329c1374a5b), [MIT](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/LICENSE). Phần tiêu chí/ảnh/code ART được soạn riêng. Không chạy installer agency-agents-app hoặc tải prompt làm quyền tự động.

| Vai trò đọc | Đã vận dụng vào đâu |
|---|---|
| [Visual Storyteller](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/design/design-visual-storyteller.md) | Mỗi beat có một thay đổi mang ý; đạo cụ và mốc nhìn nhất quán: kịch bản/chuyển động. |
| [Brand Guardian](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/design/design-brand-guardian.md) | Màu vành hoa trùng thân đúng mã, nhận diện V11, phông đúng từng vai trò, duyệt tĩnh: rig/UI. |
| [Content Creator](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/marketing/marketing-content-creator.md) | Mở bằng câu hỏi thật, số có đơn vị, kết đem lại giá trị, tránh đọc bảng kê: kịch bản. |
| [Short-Video Editing Coach](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/marketing/marketing-short-video-editing-coach.md) | Căn reveal/hold theo lời, không lắc khi đọc; cue, edit, âm, Remotion. |
| [Clinical Evidence Agent](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/healthcare/healthcare-clinical-evidence-agent.md) | Không chẩn đoán từ clip, ghi nguồn/ngày/đối tượng, kiểm số thật với [bảng kiểm](art-viet-kich-ban-so/references/kiem-chung.md). |
| [Reality Checker](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/testing/testing-reality-checker.md) + [Evidence Collector](https://github.com/msitarzewski/agency-agents/blob/b279797b8f4427a466657b6e051cc329c1374a5b/testing/testing-evidence-collector.md) | Lưu timecode, số đo và decoded frames; không nghiệm thu thiếu hình/tiếng: QA. |

**Tài sản ART**
- SVG nhân vật: `assets/characters/mascot-v11.svg` (từ gốc repo); token UI: `assets/ui/style-tokens.json`; renderer: `renderer/`.
- Không đưa vào repo video/âm thanh của kênh tham khảo, dữ liệu riêng hoặc lịch sử hội thoại.
- Cách kể chuyện: phân biệt thứ tự sự kiện và thứ tự người xem nhận thông tin. Tự viết ngôn ngữ và tình huống, không phát lại prompt/asset của bên khác.
- Không nhầm framework với skill. CPU SVG/FFmpeg là đường dựng đã sử dụng; Remotion là starter tùy chọn và phải có quyền sử dụng phù hợp.

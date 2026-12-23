# Bộ skill Học thuật (tiếng Việt)

19 skill cho Claude, dùng cho sinh viên làm khóa luận, học viên cao học, nghiên cứu sinh và giảng viên làm nghiên cứu, viết bài báo, hướng dẫn sinh viên. Dùng được cho mọi ngành: kinh tế, quản trị, giáo dục, y tế công cộng, kỹ thuật, xã hội học…

Tinh thần của bộ: **Claude hỗ trợ bạn học và làm nghiên cứu, không làm hộ để nộp như của bạn.**

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `hocthuat-bat-dau` | Lập hồ sơ nghiên cứu một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `hocthuat-liem-chinh-hoc-thuat` | Gác cổng: không làm hộ, không bịa, khai báo dùng AI theo quy định trường |
| | `hocthuat-chong-bia-trich-dan` | Mọi tài liệu, số liệu có thật và truy được nguồn |
| | `hocthuat-bao-mat-du-lieu-nghien-cuu` | Phiếu đồng thuận, ẩn danh dữ liệu, trích lời người tham gia an toàn |
| Định hướng | `hocthuat-chon-de-tai` | Thu hẹp đề tài thành câu hỏi nghiên cứu khả thi |
| | `hocthuat-tong-quan-tai-lieu` | Chiến lược tìm kiếm, ma trận tổng hợp, khoảng trống |
| | `hocthuat-de-cuong-nghien-cuu` | Khung đề cương, bảng kiểm sự nhất quán mục tiêu, phương pháp |
| | `hocthuat-ke-hoach-tien-do` | Tính ngược từ hạn nộp, báo cáo tiến độ, xử lý trễ |
| Dữ liệu & phương pháp | `hocthuat-thiet-ke-bang-hoi` | Thao tác hóa khái niệm, dịch thang đo, viết câu hỏi |
| | `hocthuat-thong-ke-khao-sat` | Thống kê mô tả, Cronbach alpha (kèm script Python) |
| | `hocthuat-viet-phuong-phap` | Khung chương phương pháp, câu hỏi tự kiểm |
| Viết & hoàn thiện | `hocthuat-trinh-bay-ket-qua` | Bảng, biểu đồ, diễn giải không phóng đại, thảo luận |
| | `hocthuat-sua-van-phong-hoc-thuat` | Góp ý văn phong, đánh dấu từng chỗ sửa |
| | `hocthuat-danh-muc-tai-lieu` | Kiểm tra định dạng, trùng lặp, đối chiếu trích dẫn (kèm script Python) |
| | `hocthuat-doc-phan-bien-bai-bao` | Đọc, đánh giá bài báo, soạn nhận xét phản biện |
| Công bố & bảo vệ | `hocthuat-chon-tap-chi-nop-bai` | So sánh tạp chí, tránh tạp chí săn mồi, thư gửi biên tập |
| | `hocthuat-tra-loi-phan-bien` | Thư trả lời phản biện, bảng giải trình chỉnh sửa |
| | `hocthuat-chuan-bi-bao-ve` | Dàn ý trình bày, slide, luyện hỏi đáp |
| Giảng viên | `hocthuat-huong-dan-sinh-vien` | Thỏa thuận hướng dẫn, phản hồi theo tầng, liêm chính |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-hoc-thuat --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng có dạng `.claude/skills/hocthuat-thong-ke-khao-sat/SKILL.md`. Mở lại Claude Code là dùng được. Hai script Python chỉ cần Python 3, không cần cài thêm thư viện.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Em muốn làm luận văn về chuyển đổi số trong ngân hàng nhưng đề tài rộng quá"
- "Đây là file khảo sát, chạy Cronbach alpha cho thang đo HL1 đến HL5 giúp em"
- "Kiểm tra danh mục tài liệu tham khảo này có trùng hay thiếu năm không"
- "Tạp chí yêu cầu sửa lớn, giúp em viết thư trả lời phản biện"
- "Tuần sau em bảo vệ, luyện hỏi đáp giúp em"

Lần đầu nên nói "bắt đầu với bộ skill học thuật" để Claude lập `ho-so-nghien-cuu.md` (đề tài, trường, kiểu trích dẫn, quy định dùng AI, mốc thời gian). Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không viết hộ bài để nộp như của người dùng. Claude giải thích, gợi ý khung, góp ý bản nháp.
- Không bịa tài liệu tham khảo, số liệu, kết quả. Mọi trích dẫn người dùng tự kiểm tra trên nguồn gốc.
- Khai báo việc dùng AI theo quy định của trường và tạp chí.
- Bảo vệ người tham gia nghiên cứu và dữ liệu cá nhân.

> Các skill hỗ trợ học tập và nghiên cứu, không thay người hướng dẫn, hội đồng hay chuyên gia phương pháp. Quy chế đào tạo, quy định về dùng AI, danh mục tạp chí được tính điểm và quy định về dữ liệu cá nhân thay đổi theo thời gian và khác nhau giữa các trường. Hãy kiểm tra văn bản hiện hành trước khi áp dụng. Người đứng tên công trình chịu trách nhiệm cuối cùng.

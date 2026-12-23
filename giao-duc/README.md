# Bộ skill Giáo dục - Đào tạo (tiếng Việt)

20 skill cho Claude, dùng cho giáo viên phổ thông, giảng viên, trung tâm đào tạo, người dạy khóa học online hoặc academy, và trainer doanh nghiệp. Không gắn với đơn vị, bộ sách hay nền tảng cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `daotao-bat-dau` | Lập hồ sơ lớp học/khóa học một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `daotao-kiem-tra-nguon-va-dap-an` | Kiến thức, số liệu, trích dẫn có nguồn. Đáp án được giải lại |
| | `daotao-an-toan-nguoi-hoc` | Bảo vệ dữ liệu người học, nội dung hợp lứa tuổi, lời nói tôn trọng |
| Dạy học ở trường | `daotao-ke-hoach-bai-day` | Giáo án bám chuẩn đầu ra, chuỗi hoạt động, phân bổ thời gian |
| | `daotao-tro-choi-khoi-dong` | Trò chơi khởi động, ôn tập, phá băng, trực tiếp và online |
| | `daotao-phieu-hoc-tap-phan-hoa` | Phiếu học tập 3 mức cho cùng mục tiêu, kèm đáp án |
| | `daotao-slide-tu-giao-an` | Dàn slide một ý mỗi trang, ghi chú người nói |
| Kiểm tra, đánh giá | `daotao-ma-tran-de-kiem-tra` | Ma trận, bảng đặc tả, đề, đáp án, hướng dẫn chấm |
| | `daotao-ngan-hang-trac-nghiem` | Câu trắc nghiệm có phương án nhiễu tốt, xuất CSV |
| | `daotao-rubric-cham-diem` | Rubric tiêu chí rõ, phiếu tự đánh giá, chấm thử |
| | `daotao-nhan-xet-hoc-sinh` | Nhận xét cá nhân hóa, hàng loạt, tôn trọng |
| Phụ huynh | `daotao-lien-lac-phu-huynh` | Tin nhắn, trả lời phàn nàn, kịch bản và biên bản họp |
| Khóa học online | `daotao-thiet-ke-chuong-trinh` | Mục tiêu → module → bài, bản đồ phủ kết quả đầu ra |
| | `daotao-kich-ban-video-bai-giang` | Kịch bản video có lời thoại, hình ảnh, câu hỏi dừng |
| | `daotao-bai-tap-du-an` | Bài tập thực hành, tình huống, dự án cuối khóa |
| | `daotao-trang-ban-khoa-hoc` | Trang bán khóa trung thực, không hứa thu nhập |
| | `daotao-cham-soc-hoc-vien` | Chuỗi chăm sóc, phát hiện sớm học viên bỏ dở |
| | `daotao-khao-sat-danh-gia-khoa` | Phiếu khảo sát và tổng hợp điểm/khảo sát từ CSV (kèm script Python) |
| Doanh nghiệp | `daotao-dao-tao-noi-bo` | Phân tích nhu cầu, hội nhập, buổi training |
| | `daotao-do-hieu-qua-dao-tao` | Đo 4 cấp, so sánh trước sau, báo cáo không phóng đại |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-giao-duc --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/daotao-ke-hoach-bai-day/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Soạn giáo án bài Phân số lớp 4, 2 tiết, lớp 35 em, trình độ không đều"
- "Làm ma trận và đề giữa kỳ Ngữ văn 8, 90 phút, theo mẫu tổ em gửi kèm"
- "Viết nhận xét cuối kỳ cho bảng điểm này, mỗi em tối đa 40 chữ"
- "Thiết kế khóa online Excel cho nhân viên văn phòng, 6 tuần"
- "Đây là file khảo sát cuối khóa, tổng hợp giúp mình"

Lần đầu nên nói "bắt đầu với bộ skill giáo dục" để Claude lập `ho-so-lop-hoc.md` (đối tượng, môn, hình thức, thời lượng, chuẩn đầu ra). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa kiến thức, số liệu, trích dẫn, tài liệu tham khảo. Thiếu thì hỏi lại hoặc đánh dấu cần kiểm.
- Chương trình và yêu cầu cần đạt bám văn bản người dùng cung cấp hoặc văn bản chính thức hiện hành. Không tự trích số hiệu văn bản khi chưa chắc chắn.
- Đáp án đề luôn được giải lại trước khi phát.
- Không làm bài hộ học sinh theo cách gian lận. Có thể giải thích, gợi ý, làm ví dụ tương tự.
- Bảo vệ dữ liệu và phẩm giá của người học.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế chuyên môn của người dạy và quy định của nhà trường, trung tâm, doanh nghiệp. Chương trình giáo dục và quy định thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành trước khi áp dụng.

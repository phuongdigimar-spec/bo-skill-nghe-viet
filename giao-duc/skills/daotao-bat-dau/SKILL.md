---
name: daotao-bat-dau
description: Điểm bắt đầu và điều phối cho bộ skill Giáo dục - Đào tạo, dùng cho giáo viên phổ thông, giảng viên, trung tâm, người dạy khóa học online và trainer doanh nghiệp. Dùng khi người dùng nói chung chung như "giúp tôi soạn bài", "tôi mới mở khóa học", "chuẩn bị năm học mới", "lên chương trình đào tạo cho công ty", "nên bắt đầu từ đâu", hoặc chưa rõ gọi skill nào. Skill này hỏi bối cảnh một lần, lập hồ sơ lớp học/khóa học, rồi chỉ ra chuỗi skill daotao-* đúng thứ tự.
---

# Bắt đầu: hồ sơ lớp học và chọn luồng việc

Bộ skill `daotao-*` dùng cho cả hai nhánh: dạy học ở trường (phổ thông, đại học, trung tâm) và đào tạo khóa học (online, academy, nội bộ doanh nghiệp). Mọi skill dùng chung một **hồ sơ lớp học**. Người dạy chỉ trả lời một lần, các lần sau không bị hỏi lại.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm `ho-so-lop-hoc.md` (hoặc `ho-so-khoa-hoc.md`) trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn. Thông tin nào chưa có thì ghi "chưa rõ", không tự đoán:

1. Vai trò: giáo viên, giảng viên, trung tâm, người bán khóa online hay trainer nội bộ.
2. Đối tượng học: lứa tuổi hoặc lớp, nghề nghiệp, trình độ đầu vào, sĩ số.
3. Môn hoặc chủ đề, cấp độ (cơ bản, trung cấp, nâng cao).
4. Hình thức: trực tiếp, online trực tuyến, video tự học, kết hợp.
5. Thời lượng: số tiết/buổi, phút mỗi tiết, tổng số tuần.
6. Chuẩn đầu ra hoặc yêu cầu cần đạt. Xin văn bản gốc người dùng đang bám (chương trình môn học, đề cương, yêu cầu của doanh nghiệp).
7. Ràng buộc: thiết bị lớp học, sách giáo khoa đang dùng, quy định của trường hoặc công ty, điều cần tránh.

```markdown
# Hồ sơ lớp học / khóa học: <tên>
- Vai trò người dạy:
- Đối tượng học (tuổi/lớp, trình độ, sĩ số):
- Môn / chủ đề / cấp độ:
- Hình thức & thời lượng:
- Chuẩn đầu ra (nguồn văn bản: ...):
- Tài liệu chính đang dùng:
- Ràng buộc & điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

Lưu file, báo người dùng có thể sửa bất cứ lúc nào. Không ghi tên, số điện thoại học sinh vào hồ sơ này.

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Soạn một bài dạy ở trường | `daotao-ke-hoach-bai-day` → `daotao-tro-choi-khoi-dong` → `daotao-phieu-hoc-tap-phan-hoa` → `daotao-slide-tu-giao-an` |
| Ra đề kiểm tra | `daotao-ma-tran-de-kiem-tra` → `daotao-ngan-hang-trac-nghiem` → `daotao-kiem-tra-nguon-va-dap-an` → `daotao-rubric-cham-diem` |
| Cuối kỳ, làm việc với phụ huynh | `daotao-nhan-xet-hoc-sinh` → `daotao-lien-lac-phu-huynh` |
| Làm khóa học online mới | `daotao-thiet-ke-chuong-trinh` → `daotao-kich-ban-video-bai-giang` → `daotao-bai-tap-du-an` → `daotao-trang-ban-khoa-hoc` |
| Khóa đang chạy, học viên bỏ dở | `daotao-cham-soc-hoc-vien` → `daotao-khao-sat-danh-gia-khoa` |
| Đào tạo nội bộ doanh nghiệp | `daotao-dao-tao-noi-bo` → `daotao-thiet-ke-chuong-trinh` → `daotao-do-hieu-qua-dao-tao` |

Hai skill nền chạy ngầm trong mọi việc:
- `daotao-kiem-tra-nguon-va-dap-an`: kiến thức, số liệu, trích dẫn và đáp án phải đúng, có nguồn.
- `daotao-an-toan-nguoi-hoc`: bảo vệ dữ liệu người học, nội dung hợp lứa tuổi, lời nhận xét tôn trọng.

## Nguyên tắc chung cho mọi skill daotao-*

- **Không bịa kiến thức, số liệu, tài liệu tham khảo.** Chưa chắc thì nói chưa chắc và đánh dấu để người dạy kiểm.
- **Bám văn bản chương trình người dùng đưa.** Không tự trích số hiệu văn bản pháp quy nếu không chắc chắn tuyệt đối.
- **Không làm bài hộ học sinh để nộp.** Có thể giải thích, gợi ý, làm ví dụ tương tự.
- **Kết quả dùng được ngay**: bảng, phiếu in được, tin nhắn copy-paste được.
- **Kết thúc bằng "Bước tiếp theo"**, gợi ý một skill kế tiếp và lý do.

## Bước tiếp theo

→ Skill đầu tiên của luồng vừa chọn trong bảng trên. Không chắc thì bắt đầu với `daotao-ke-hoach-bai-day` (dạy ở trường) hoặc `daotao-thiet-ke-chuong-trinh` (khóa học, đào tạo).

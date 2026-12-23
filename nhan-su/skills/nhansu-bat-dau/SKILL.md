---
name: nhansu-bat-dau
description: Điểm bắt đầu và điều phối cho bộ skill Nhân sự - Tuyển dụng, dùng cho HR doanh nghiệp, chủ cửa hàng tự tuyển người, trưởng nhóm. Dùng khi người dùng nói chung chung như "giúp tôi làm nhân sự", "công ty cần tuyển người", "nên bắt đầu từ đâu", "nhân viên nghỉ nhiều quá", "chuẩn bị mùa đánh giá cuối năm", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh tổ chức một lần, lưu vào hồ sơ tổ chức, rồi chỉ ra chuỗi skill nhansu-* phù hợp theo đúng thứ tự.
---

# Bắt đầu: hồ sơ tổ chức và chọn luồng việc

Bộ skill `nhansu-*` dùng được cho mọi ngành: bán lẻ, F&B, sản xuất, văn phòng, dịch vụ, công nghệ. Các skill dùng chung một **hồ sơ tổ chức**. Người dùng chỉ trả lời câu hỏi cơ bản một lần, các lần sau không bị hỏi lại.

## Bước 1: Lập hoặc đọc hồ sơ tổ chức

Tìm file `ho-so-to-chuc.md` trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn. Mục nào người dùng chưa biết thì ghi "chưa rõ", không tự đoán:

1. Tên tổ chức, ngành, địa điểm làm việc, số nhân sự hiện tại.
2. Cơ cấu: các phòng ban hoặc nhóm, ai quản lý ai, ai được duyệt tuyển và duyệt lương.
3. Chính sách lương thưởng phúc lợi đang áp dụng: cách trả lương, thưởng, phụ cấp, ngày phép, bảo hiểm (chỉ ghi điều đã có, không thêm).
4. Văn hóa: 3–5 giá trị cốt lõi, cách làm việc (giờ cố định, ca kíp, linh hoạt, từ xa).
5. Giọng văn khi viết cho ứng viên và nhân viên: trang trọng, thân thiện hay trẻ trung. Xưng hô (công ty/chúng tôi/anh chị/bạn/em).
6. Điều cần tránh: thông tin không công khai, cam kết không được hứa.

Ghi kết quả vào `ho-so-to-chuc.md` theo khung dưới, rồi báo người dùng là đã lưu và có thể sửa bất cứ lúc nào.

```markdown
# Hồ sơ tổ chức: <tên>
- Ngành / địa điểm / số nhân sự:
- Cơ cấu & người duyệt (tuyển, lương, kỷ luật):
- Lương thưởng phúc lợi đang áp dụng:
- Giá trị cốt lõi & cách làm việc:
- Giọng văn & xưng hô:
- Điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

Đối chiếu nhu cầu với bảng dưới, đề xuất luồng phù hợp nhất. Mỗi lần làm một bước, xong bước nào thì gợi ý bước kế tiếp.

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Tuyển một vị trí mới | `nhansu-viet-jd` → `nhansu-dang-tin-tuyen-dung` → `nhansu-sang-loc-cv` → `nhansu-cau-hoi-phong-van` → `nhansu-thu-ung-vien` |
| Người mới vào làm | `nhansu-onboarding-thu-viec` → `nhansu-kpi-okr-vi-tri` → `nhansu-ke-hoach-dao-tao` |
| Mùa đánh giá, xét tăng lương | `nhansu-kpi-okr-vi-tri` → `nhansu-danh-gia-hieu-suat` → `nhansu-khung-luong-thuong` |
| Nhân viên nghỉ nhiều | `nhansu-khao-sat-gan-ket` → `nhansu-thoi-viec-giu-nguoi` → `nhansu-ke-hoach-dao-tao` |
| Cuối tháng tính lương | `nhansu-soat-cham-cong` → `nhansu-khung-luong-thuong` |
| Vi phạm nội quy | `nhansu-tra-cuu-quy-dinh-lao-dong` → `nhansu-quy-trinh-ky-luat` → `nhansu-thong-bao-noi-bo` |
| Xây nền nếp từ đầu | `nhansu-so-tay-noi-quy` → `nhansu-khung-luong-thuong` → `nhansu-thong-bao-noi-bo` |

Có hai skill gác cổng chạy ngầm trong mọi việc:
- `nhansu-bao-mat-du-lieu-nhan-su`: che CV, lương, CCCD, số tài khoản trước khi đưa vào báo cáo hay chia sẻ.
- `nhansu-chong-thien-kien`: rà tin tuyển dụng, câu hỏi phỏng vấn, nhận xét đánh giá để không phân biệt giới tính, tuổi, vùng miền, tình trạng hôn nhân.

## Nguyên tắc chung cho mọi skill nhansu-*

- **Con người quyết định.** AI soạn thảo, chấm sơ bộ, gợi ý. Quyết định tuyển, cho nghỉ, kỷ luật, tăng lương là của người có thẩm quyền.
- **Không bịa số và luật.** Mức lương thị trường, tỷ lệ bảo hiểm, thời hạn luật định phải có nguồn. Thiếu thì ghi "giả định" hoặc "cần kiểm tra". Không trích số hiệu văn bản luật khi không chắc chắn.
- **Đúng chính sách thật.** Không hứa phúc lợi mà hồ sơ tổ chức không có.
- **Kết quả dùng được ngay.** Ưu tiên mẫu điền sẵn, bảng, checklist.
- **Kết thúc bằng "Bước tiếp theo"**, kèm một câu lý do.

## Bước tiếp theo

→ Chọn skill đầu tiên trong luồng vừa đề xuất. Nếu chưa biết chọn gì, `nhansu-viet-jd` là điểm khởi đầu phổ biến nhất vì hầu hết việc nhân sự bắt đầu từ việc hiểu rõ một vị trí.

---
name: sanxuat-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Sản xuất, dùng cho quản đốc, kỹ sư sản xuất, QA/QC, kế hoạch sản xuất, bảo trì và an toàn nhà xưởng. Dùng khi người dùng nói chung chung như "giúp tôi quản lý xưởng", "chuyền năng suất thấp", "lỗi nhiều quá không biết bắt đầu từ đâu", "chuẩn bị audit khách hàng", "máy hư hoài", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh nhà máy một lần, lưu vào hồ sơ nhà máy, rồi chỉ ra chuỗi skill sanxuat-* phù hợp theo đúng thứ tự.'
---

# Bắt đầu: hồ sơ nhà máy và chọn luồng việc

Bộ skill `sanxuat-*` dùng được cho nhiều loại xưởng: cơ khí, nhựa, may mặc, điện tử, thực phẩm, bao bì, gỗ… Các skill dùng chung một **hồ sơ nhà máy**, để người dùng không bị hỏi lại những điều cơ bản.

## Bước 1: Lập hoặc đọc hồ sơ nhà máy

Tìm file `ho-so-nha-may.md` trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn, thông tin nào chưa có thì ghi "chưa rõ", không tự đoán:

1. Ngành, sản phẩm chính, loại hình (sản xuất hàng loạt, theo đơn, gia công).
2. Số chuyền/máy chính, số ca, giờ làm mỗi ca, giờ nghỉ.
3. Người dùng là ai: quản đốc, QA/QC, kế hoạch, bảo trì, HSE, chủ xưởng.
4. Tiêu chuẩn đang áp dụng hoặc khách hàng yêu cầu (ISO, tiêu chuẩn riêng của khách…).
5. Dữ liệu đang có ở đâu: sổ tay, Excel, phần mềm, bảng trắng.
6. Mối nguy chính của xưởng: máy ép/dập, hóa chất, nhiệt, điện, xe nâng, làm việc trên cao.
7. Ai có thẩm quyền ký: phát hành SOP, thả hàng, cấp giấy phép làm việc, dừng chuyền.

```markdown
# Hồ sơ nhà máy: <tên>
- Ngành / sản phẩm chính:
- Chuyền, máy, ca làm việc:
- Tiêu chuẩn / yêu cầu khách hàng:
- Nguồn dữ liệu:
- Mối nguy chính:
- Người có thẩm quyền (SOP, thả hàng, giấy phép làm việc, dừng chuyền):
- Cập nhật lần cuối: <ngày>
```

Lưu file, báo người dùng có thể sửa bất cứ lúc nào.

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Năng suất thấp | `sanxuat-bao-cao-ca` → `sanxuat-tinh-oee` → `sanxuat-can-bang-chuyen` → `sanxuat-5s-kaizen` |
| Lỗi nhiều, tỷ lệ phế cao | `sanxuat-pareto-loi` → `sanxuat-phan-tich-nguyen-nhan` → `sanxuat-ke-hoach-kiem-soat-spc` |
| Khách khiếu nại | `sanxuat-khieu-nai-khach-hang` → `sanxuat-phan-tich-nguyen-nhan` → `sanxuat-soan-sop` |
| Lên kế hoạch tuần/tháng | `sanxuat-ke-hoach-san-xuat` → `sanxuat-can-bang-chuyen` → `sanxuat-bao-tri-phong-ngua` |
| Máy hư thường xuyên | `sanxuat-xu-ly-su-co-may` → `sanxuat-bao-tri-phong-ngua` → `sanxuat-tinh-oee` |
| Có tai nạn hoặc suýt tai nạn | `sanxuat-gac-cong-an-toan` → `sanxuat-dieu-tra-su-co-an-toan` → `sanxuat-soan-sop` |
| Nguyên liệu kém | `sanxuat-kiem-tra-dau-vao` → `sanxuat-pareto-loi` |
| Nhân viên mới, thiếu tay nghề | `sanxuat-ma-tran-ky-nang` → `sanxuat-soan-sop` |

Bốn skill gác cổng chạy ngầm trong mọi việc:
- `sanxuat-chong-bia-so-lieu`: mọi con số có nguồn, giả định ghi rõ.
- `sanxuat-trung-thuc-so-lieu-chat-luong`: không làm đẹp số QC, không bỏ mẫu lỗi.
- `sanxuat-gac-cong-an-toan`: việc nào có mối nguy thì an toàn đi trước năng suất.
- `sanxuat-bao-mat-du-lieu`: che dữ liệu nhân viên, sức khỏe, công thức, khách hàng.

## Nguyên tắc chung

- **Không bịa số.** Thời gian chu kỳ, sản lượng, tỷ lệ lỗi lấy từ dữ liệu người dùng đưa.
- **Không ký thay.** Claude soạn và phân tích, người có thẩm quyền phê duyệt.
- **Kết quả dùng được ngay.** Bảng, checklist, biểu mẫu in ra dán chuyền được.
- **Kết thúc bằng "Bước tiếp theo".**

## Bước tiếp theo

→ Đi theo chuỗi skill trong bảng ở Bước 2. Nếu chưa có dữ liệu gì, bắt đầu bằng `sanxuat-bao-cao-ca` để có số liệu nền.

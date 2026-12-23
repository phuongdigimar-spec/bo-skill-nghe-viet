---
name: fnb-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill nhà hàng, quán cà phê, quán ăn, bếp trung tâm, đồ uống mang đi. Dùng khi chủ quán, quản lý hoặc bếp trưởng nói chung chung như "giúp tôi quản lý quán", "quán vắng quá", "sắp mở quán mới", "lãi ít mà không biết vì sao", "chuẩn bị menu mùa mới", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh quán một lần, lưu hồ sơ quán, rồi chỉ ra chuỗi skill fnb-* phù hợp theo đúng thứ tự. Chủ động dùng khi chưa có file ho-so-quan.md.'
---

# Bắt đầu: hồ sơ quán và chọn luồng việc

Bộ skill `fnb-*` dùng chung một **hồ sơ quán**. Chủ quán chỉ trả lời câu hỏi cơ bản một lần. Các skill sau đọc hồ sơ này, không hỏi lại, nên kết quả luôn khớp với mô hình thật của quán.

## Bước 1: Lập hoặc đọc hồ sơ quán

Tìm file `ho-so-quan.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn. Mục nào chưa biết thì ghi "chưa rõ", không tự đoán:

1. Tên quán, mô hình (nhà hàng, cà phê, quán ăn, bếp trung tâm, mang đi), số chi nhánh, số chỗ ngồi.
2. Món hoặc đồ uống chủ lực, khoảng giá bán, giờ mở cửa.
3. Kênh bán: tại chỗ, mang đi, app giao đồ ăn nào, đặt tiệc.
4. Khách chính: dân văn phòng, gia đình, học sinh, khách du lịch.
5. Nhân sự: bếp, pha chế, phục vụ, thu ngân, ai là người quyết định.
6. Phần mềm bán hàng đang dùng, có xuất được file doanh thu, file nhập hàng không.
7. Giọng thương hiệu, cách xưng hô với khách, điều cần tránh.

```markdown
# Hồ sơ quán: <tên>
- Mô hình / chi nhánh / số chỗ:
- Món chủ lực / khoảng giá / giờ mở:
- Kênh bán:
- Khách chính:
- Nhân sự & người quyết định:
- Phần mềm, dữ liệu xuất được:
- Giọng thương hiệu & điều cần tránh:
- Bảng chất gây dị ứng theo món: [đã có / chưa có]
- Food cost mục tiêu do chủ quán đặt: [...]%
- Cập nhật lần cuối: <ngày>
```

Lưu xong thì báo chủ quán có thể sửa file bất cứ lúc nào.

## Bước 2: Chọn luồng việc

Mỗi lần làm một bước, xong bước nào gợi ý bước kế tiếp.

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Ra món mới, đổi menu | `fnb-cong-thuc-dinh-luong` → `fnb-tinh-food-cost` → `fnb-an-toan-thuc-pham-di-ung` → `fnb-thiet-ke-menu` |
| Lãi thấp, cần tìm chỗ rò | `fnb-bao-cao-doanh-thu` → `fnb-tinh-food-cost` → `fnb-nhap-hang-ton-kho` → `fnb-xep-ca-chi-phi-lao-dong` |
| Lên app giao đồ ăn | `fnb-tinh-food-cost` → `fnb-kenh-giao-hang` → `fnb-noi-dung-quang-ba` |
| Mở quán, tuyển người mới | `fnb-sop-van-hanh-ca` → `fnb-dao-tao-nhan-vien` → `fnb-xep-ca-chi-phi-lao-dong` |
| Khách phàn nàn, review xấu | `fnb-xu-ly-su-co-khach` → `fnb-tra-loi-danh-gia` → `fnb-sop-van-hanh-ca` |
| Nhận tiệc, đặt bàn đông | `fnb-dat-ban-tiec` → `fnb-an-toan-thuc-pham-di-ung` → `fnb-nhap-hang-ton-kho` |
| Chọn, đổi nhà cung cấp | `fnb-kiem-soat-nha-cung-cap` → `fnb-nhap-hang-ton-kho` → `fnb-tinh-food-cost` |

Ba skill nền áp dụng trong mọi việc:
- `fnb-chong-bia-so-lieu`: mọi con số có nguồn, giả định ghi rõ.
- `fnb-bao-mat-du-lieu`: che thông tin khách đặt bàn, nhân viên, camera.
- `fnb-an-toan-thuc-pham-di-ung`: thành phần món và lời tư vấn về dị ứng không được đoán.

## Nguyên tắc chung cho mọi skill fnb-*

- Không bịa giá nguyên liệu, giá thị trường, doanh thu hay "tỷ lệ chuẩn ngành". Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Quy định an toàn thực phẩm, giấy phép, thuế chỉ nêu chung, nhắc kiểm tra văn bản hiện hành và hỏi cơ quan quản lý địa phương.
- Kết quả dùng được ngay: bảng, checklist dán tường, mẫu tin nhắn.
- Chủ quán và bếp trưởng quyết định cuối cùng.

## Bước tiếp theo

→ Chạy skill đầu tiên trong luồng vừa chọn. Chưa rõ thì bắt đầu từ `fnb-bao-cao-doanh-thu` để nhìn số thật của quán.

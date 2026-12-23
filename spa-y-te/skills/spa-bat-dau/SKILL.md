---
name: spa-bat-dau
description: Điểm bắt đầu và điều phối cho bộ skill Spa - Thẩm mỹ - Phòng khám - Y học cổ truyền/dưỡng sinh. Dùng khi chủ cơ sở, quản lý, lễ tân hay kỹ thuật viên nói chung chung như "giúp tôi quản lý spa", "mới mở phòng khám nên làm gì trước", "spa vắng khách", "khách không quay lại", "chuẩn bị khai trương", "lên kế hoạch tháng tới", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh cơ sở một lần, lưu vào hồ sơ cơ sở, rồi chỉ ra chuỗi skill spa-* phù hợp theo đúng thứ tự.
---

# Bắt đầu: hồ sơ cơ sở và chọn luồng việc

Bộ skill `spa-*` dùng cho spa, thẩm mỹ viện, phòng khám tư, phòng khám y học cổ truyền và cơ sở dưỡng sinh. Các skill dùng chung một **hồ sơ cơ sở**. Người dùng chỉ trả lời câu hỏi cơ bản một lần, các lần sau không bị hỏi lại.

## Bước 1: Lập hoặc đọc hồ sơ cơ sở

Tìm file `ho-so-co-so.md` trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn. Thông tin nào chưa có thì ghi "chưa rõ", không tự đoán:

1. Tên cơ sở, loại hình (spa, thẩm mỹ, phòng khám, YHCT, dưỡng sinh), địa chỉ khu vực.
2. Giấy phép đang có và phạm vi được phép làm. Ai có chứng chỉ hành nghề, làm dịch vụ nào.
3. 5–10 dịch vụ chính, thời lượng, giá lẻ, giá gói.
4. Giờ mở cửa, số giường/phòng, số kỹ thuật viên.
5. Khách chính là ai: độ tuổi, nhu cầu (thư giãn, chăm da, đau mỏi, phục hồi…).
6. Chính sách: đặt lịch, hủy lịch, đặt cọc, bảo lưu thẻ, hoàn tiền.
7. Giọng văn và xưng hô với khách (em/chị, mình/bạn, phòng khám/quý khách).
8. Điều cần tránh: từ ngữ không dùng, dịch vụ không nhận, cam kết không được hứa.

Ghi kết quả theo khung sau, rồi báo người dùng đã lưu và có thể sửa bất cứ lúc nào.

```markdown
# Hồ sơ cơ sở: <tên>
- Loại hình / khu vực:
- Giấy phép & phạm vi hành nghề (ai làm được gì):
- Dịch vụ chính | thời lượng | giá lẻ | giá gói:
- Giờ mở cửa / số giường / số KTV:
- Khách hàng chính:
- Chính sách đặt lịch, hủy, cọc, bảo lưu, hoàn tiền:
- Giọng văn & xưng hô:
- Điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

Đối chiếu nhu cầu với bảng dưới. Mỗi lần làm một bước, xong bước nào gợi ý bước kế tiếp.

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Mở cơ sở / ra dịch vụ mới | `spa-thiet-ke-menu-lieu-trinh` → `spa-tinh-gia-dich-vu` → `spa-sop-ky-thuat-ve-sinh` → `spa-soat-quang-cao-dich-vu` |
| Đón khách chuẩn | `spa-kich-ban-le-tan-tu-van` → `spa-phieu-thong-tin-khach` → `spa-cham-soc-sau-lieu-trinh` |
| Khách không quay lại | `spa-bao-cao-doanh-thu` → `spa-cham-soc-sau-lieu-trinh` → `spa-khuyen-mai-the-thanh-vien` |
| Làm nội dung, quảng cáo | `spa-noi-dung-suc-khoe-duong-sinh` → `spa-soat-quang-cao-dich-vu` |
| Khiếu nại, đánh giá xấu | `spa-xu-ly-khieu-nai-su-co` → `spa-tra-loi-danh-gia` |
| Quản lý nhân sự | `spa-lich-ca-hoa-hong` → `spa-dao-tao-nhan-vien-moi` |
| Họp tháng, xem số | `spa-bao-cao-doanh-thu` → `spa-quan-ly-vat-tu` → `spa-tinh-gia-dich-vu` |

Ba skill nền chạy ngầm trong mọi việc:
- `spa-gioi-han-chuyen-mon`: không chẩn đoán, không kê đơn, biết khi nào phải chuyển khám.
- `spa-bao-mat-khach-hang`: thông tin sức khỏe và ảnh khách là dữ liệu nhạy cảm.
- `spa-chong-bia-thong-tin`: không bịa số liệu, công dụng, đánh giá.

## Nguyên tắc chung cho mọi skill spa-*

- **An toàn của khách trên hết.** Nghi ngờ thì dừng dịch vụ và hỏi người có chuyên môn.
- **Không hứa thay cơ sở.** Không tự đặt chính sách, quà tặng, cam kết mà hồ sơ không có.
- **Đúng giọng cơ sở.** Dùng xưng hô và giọng văn trong hồ sơ.
- **Dùng được ngay.** Ưu tiên bảng, mẫu tin nhắn, checklist in ra được.
- **Kết thúc bằng "Bước tiếp theo".** Gợi ý một skill kế tiếp và lý do.

## Bước tiếp theo

→ Cơ sở mới: `spa-thiet-ke-menu-lieu-trinh`, vì menu rõ là nền cho giá, SOP và tư vấn. Cơ sở đang chạy: `spa-bao-cao-doanh-thu`, để biết nên sửa chỗ nào trước.

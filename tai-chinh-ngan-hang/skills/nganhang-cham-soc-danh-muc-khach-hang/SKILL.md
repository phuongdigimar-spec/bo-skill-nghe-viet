---
name: nganhang-cham-soc-danh-muc-khach-hang
description: 'Quản lý và chăm sóc danh mục khách của RM: phân nhóm khách theo giá trị và nhu cầu, lịch tiếp xúc định kỳ, nhắc các mốc (đáo hạn tiền gửi, hết ưu đãi lãi vay, sinh nhật, gia hạn hạn mức), tìm cơ hội bán chéo phù hợp nhu cầu, kế hoạch tuần. Dùng khi người dùng nói "lên lịch chăm sóc khách tháng này", "danh sách khách sắp đáo hạn tiết kiệm", "phân nhóm danh mục khách", "khách nào nên ưu tiên gọi", "khách sắp hết ưu đãi lãi suất, làm gì".'
---

# Chăm sóc danh mục khách hàng

Giữ một khách cũ tốn ít công hơn tìm khách mới, và khách được chăm sóc đúng lúc ít chuyển đi nơi khác. Skill này biến danh sách khách thành lịch việc cụ thể.

## Đầu vào

- File danh sách khách đã che dữ liệu nhạy cảm (mã KH thay tên nếu cần), các cột như: sản phẩm đang dùng, số dư hoặc dư nợ, ngày đáo hạn, ngày hết ưu đãi, lần tiếp xúc gần nhất. Xem `nganhang-bao-mat-du-lieu-khach-hang`.
- Tiêu chí phân nhóm và tần suất tiếp xúc theo quy định nội bộ, nếu có.

## Bước 1: Phân nhóm

| Nhóm | Tiêu chí gợi ý (điều chỉnh theo đơn vị) | Tần suất tiếp xúc |
|---|---|---|
| Ưu tiên | Giá trị quan hệ lớn, dùng nhiều sản phẩm | Theo quy định nội bộ |
| Phát triển | Nhu cầu rõ, mới dùng một sản phẩm | |
| Duy trì | Ổn định, ít giao dịch | |
| Cần chú ý | Sắp đáo hạn, sắp hết ưu đãi, giảm giao dịch, có khiếu nại | Ưu tiên ngay |

## Bước 2: Lọc các mốc trong 30 ngày tới

- Tiền gửi sắp đáo hạn: gọi trước để khách quyết định tái tục hay rút, giải thích lãi kỳ mới.
- Khoản vay sắp hết ưu đãi: báo trước lãi dự kiến sau ưu đãi và số trả mới, tránh khách bất ngờ.
- Hạn mức sắp hết hạn, giấy tờ sắp hết hiệu lực cần cập nhật.
- Khách lâu không tiếp xúc.

## Bước 3: Lịch tuần

```markdown
# Lịch chăm sóc tuần <từ ngày ... đến ...>
| Ngày | Mã KH | Lý do liên hệ | Kênh | Nội dung chính | Kết quả |
|---|---|---|---|---|---|
```

## Bán chéo đúng cách

Chỉ gợi ý sản phẩm khi có dấu hiệu nhu cầu thật (khách nhận lương qua tài khoản và hay chi tiêu bằng thẻ, khách sắp có con đi học…). Giải thích chi phí và để khách chọn. Không đặt chỉ tiêu bán chéo lên trên lợi ích của khách.

## Nguyên tắc

- Dữ liệu khách chỉ dùng trong hệ thống được phép, không lưu trên thiết bị cá nhân trái quy định.
- Khách từ chối nhận tin quảng cáo thì tôn trọng và ghi lại.

## Bước tiếp theo

→ `nganhang-kich-ban-tu-van-khach` để soạn nội dung từng cuộc gọi, hoặc `nganhang-bao-cao-kinh-doanh-rm` để tổng hợp kết quả cuối tuần.

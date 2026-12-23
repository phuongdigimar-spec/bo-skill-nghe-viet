---
name: spa-bao-cao-doanh-thu
description: 'Làm báo cáo tuần/tháng cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh từ file lịch hẹn, hóa đơn, phần mềm quản lý: doanh thu theo dịch vụ, theo KTV, theo khung giờ, công suất giường, giá trị trung bình mỗi lượt, khách mới và khách quay lại, tỷ lệ quay lại sau 30/60/90 ngày, tỷ lệ bỏ lịch, tiền thẻ trả trước chưa sử dụng. Dùng khi người dùng nói "làm báo cáo tháng cho spa", "đây là file lịch hẹn", "khách có quay lại không", "giờ nào vắng", "dịch vụ nào lời nhất", "họp đầu tháng cần số gì".'
---

# Báo cáo doanh thu và tỷ lệ quay lại

Với cơ sở dịch vụ, doanh thu tháng này chưa nói được nhiều. Điều quyết định sống còn là **khách có quay lại không** và **giường có kín không**. Báo cáo này đặt hai con số đó lên đầu.

## Đầu vào

- File xuất từ phần mềm hoặc sổ tay: ngày giờ, mã khách, dịch vụ, KTV, giá, giảm giá, hình thức thanh toán (lẻ, thẻ, gói), trạng thái (đến, hủy, không đến).
- Số giường, giờ mở cửa trong kỳ.
- Số dư thẻ trả trước đầu kỳ và cuối kỳ (nếu có).
- Che thông tin khách trước khi phân tích, theo `spa-bao-mat-khach-hang`. Chỉ cần mã khách để đếm quay lại.

Cột nào thiếu thì báo rõ chỉ số nào không tính được, không tự điền.

## Chỉ số và cách tính

| Chỉ số | Cách tính |
|---|---|
| Doanh thu dịch vụ | Tổng tiền dịch vụ đã làm trong kỳ (lượt dùng thẻ tính theo giá trị buổi) |
| Tiền thu | Tiền thực nhận trong kỳ, gồm cả bán thẻ mới. Tách riêng với doanh thu dịch vụ |
| Giá trị TB/lượt | Doanh thu dịch vụ ÷ số lượt đã làm |
| Công suất giường | Tổng phút giường có khách ÷ (giờ mở cửa × 60 × số giường) |
| Khách mới / cũ | Mã khách lần đầu xuất hiện trong dữ liệu / đã có trước kỳ |
| Tỷ lệ quay lại 60 ngày | Số khách mới tháng T có quay lại trong 60 ngày ÷ số khách mới tháng T |
| Tỷ lệ bỏ lịch | (Hủy sát giờ + không đến) ÷ tổng lịch đặt |
| Số dư thẻ chưa dùng | Số buổi/tiền khách đã trả mà chưa sử dụng: đây là nghĩa vụ phục vụ |

## Khung báo cáo

```
# Báo cáo <tuần/tháng> <kỳ>  |  Nguồn: <tên file>
## 3 điều quan trọng nhất (mỗi điều 1 câu, có số)
## Tổng quan
| Chỉ số | Kỳ này | Kỳ trước | Thay đổi |
## Theo dịch vụ
| Dịch vụ | Lượt | Doanh thu | % tổng | Giá TB | Lãi gộp ước tính (nếu có giá vốn) |
## Theo KTV
| KTV | Lượt | Doanh thu | Khách chỉ định | Khách quay lại |
## Bản đồ giờ (lượt theo thứ × khung giờ)
## Khách quay lại
| Nhóm khách mới tháng | Số khách | Quay lại 30 ngày | 60 ngày | 90 ngày |
## Thẻ trả trước: bán mới, đã dùng, số dư, thẻ sắp hết hạn
## Đề xuất (tối đa 3, mỗi đề xuất gắn một skill)
Dữ liệu cá nhân và sức khỏe đã được che.
```

## Đọc số thế nào

- Công suất thấp khung giờ cố định → ưu đãi giờ vắng (`spa-khuyen-mai-the-thanh-vien`).
- Khách mới nhiều, quay lại thấp → xem trải nghiệm buổi đầu và chuỗi chăm sóc (`spa-cham-soc-sau-lieu-trinh`).
- Bỏ lịch cao → tin nhắc lịch, chính sách cọc.
- Số dư thẻ lớn mà lượt dùng thấp → rủi ro khiếu nại, nên chủ động mời khách dùng.

## Nguyên tắc

- Mọi số ghi nguồn. Ước tính thì ghi rõ (theo `spa-chong-bia-thong-tin`).
- Không so sánh với "chuẩn ngành" nếu không có nguồn tin cậy.
- So sánh KTV dựa trên dữ liệu, nhắc hoàn cảnh (ca, dịch vụ được giao) trước khi kết luận.

## Bước tiếp theo

→ `spa-cham-soc-sau-lieu-trinh` nếu tỷ lệ quay lại thấp, hoặc `spa-khuyen-mai-the-thanh-vien` nếu cần lấp giờ vắng.

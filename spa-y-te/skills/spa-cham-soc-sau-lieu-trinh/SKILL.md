---
name: spa-cham-soc-sau-lieu-trinh
description: 'Lên chuỗi nhắc lịch và chăm sóc khách sau dịch vụ cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: nhắc lịch hẹn, hướng dẫn sau buổi làm, hỏi thăm sau 1–3 ngày, nhắc buổi tiếp theo của liệu trình, nhắc thẻ sắp hết hạn, gọi lại khách lâu không đến, xin đánh giá. Dùng khi người dùng nói "nhắc lịch khách qua Zalo", "khách mua gói rồi không đến", "tin nhắn hỏi thăm sau massage", "dặn khách gì sau khi làm da", "kéo khách cũ quay lại", "khách bỏ lịch nhiều quá".'
---

# Nhắc lịch và chăm sóc sau liệu trình

Khách quay lại không phải nhờ khuyến mãi, mà nhờ cảm giác được nhớ tới. Một tin hỏi thăm đúng lúc còn giúp phát hiện sớm phản ứng bất thường sau dịch vụ. Nhưng nhắn quá dày thì thành làm phiền.

## Đầu vào cần hỏi

- Dịch vụ và liệu trình (số buổi, khoảng cách giữa các buổi).
- Hướng dẫn sau dịch vụ cơ sở đang dùng (do người phụ trách chuyên môn hoặc nhà sản xuất đưa).
- Kênh: Zalo, SMS, gọi điện. Khách đã đồng ý nhận tin chưa (xem phiếu thông tin).
- Chính sách hủy/đổi lịch, bảo lưu thẻ.

## Chuỗi chăm sóc mẫu

| Mốc | Mục đích | Nội dung chính |
|---|---|---|
| Trước lịch 1 ngày | Giảm bỏ lịch | Giờ, dịch vụ, nhắc đến sớm, cách đổi lịch |
| Ngay sau buổi | Dặn dò | 3–5 điều nên và không nên, theo hướng dẫn đã duyệt |
| Sau 1–3 ngày | Hỏi thăm, phát hiện phản ứng | Hỏi cảm giác; nếu có dấu hiệu bất thường thì hướng dẫn liên hệ ngay |
| Trước buổi kế tiếp | Giữ nhịp liệu trình | Gợi ý giờ, khách chọn |
| Thẻ còn 2 buổi / sắp hết hạn | Minh bạch | Số buổi còn lại, hạn dùng, chính sách bảo lưu |
| 45–60 ngày không đến | Hỏi thăm khách cũ | Hỏi thăm trước, ưu đãi (nếu có) sau |
| Sau buổi thứ 2–3, khách hài lòng | Xin đánh giá | Một lần, không đổi quà lấy 5 sao |

## Mẫu tin nhắn

```
Sau buổi: Cảm ơn chị [tên] đã đến [cơ sở] hôm nay. Sau [dịch vụ], chị lưu ý giúp em:
- [điều 1]  - [điều 2]  - [điều 3]
Nếu thấy [dấu hiệu bất thường] chị nhắn hoặc gọi em ngay theo số [SĐT] nhé.

Hỏi thăm: Chị [tên] ơi, sau buổi [dịch vụ] hôm [thứ], người chị thấy sao rồi ạ?

Khách cũ: Lâu rồi không gặp chị [tên], dạo này chị khỏe không ạ? Khi nào cần thư giãn chị nhắn em giữ giờ đẹp nhé.
```

## Khi khách báo phản ứng

- Khó chịu nhẹ, dự kiến trước theo hướng dẫn: trấn an, nhắc hướng dẫn, hẹn hỏi lại.
- Bất thường (sưng, đau tăng, mẩn lan, sốt, khó thở): khuyên khám ngay, báo quản lý, chuyển `spa-xu-ly-khieu-nai-su-co`.
- Không tự gợi ý thuốc (xem `spa-gioi-han-chuyen-mon`).

## Khung kết quả

```
## Chuỗi chăm sóc cho <dịch vụ/liệu trình>
| Mốc | Kênh | Người gửi | Nội dung (copy-paste) |
## Hướng dẫn sau dịch vụ (cần người phụ trách chuyên môn duyệt)
## Danh sách khách cần gọi lại tuần này (đã che thông tin)
```

## Nguyên tắc

- Chỉ nhắn cho khách đã đồng ý nhận tin. Khách bảo dừng thì dừng.
- Mỗi tuần tối đa 1–2 tin chủ động, trừ tin dặn dò và hỏi thăm sau buổi.
- Hướng dẫn sau dịch vụ không tự viết thêm điều chưa được duyệt.

## Bước tiếp theo

→ `spa-tra-loi-danh-gia` khi khách bắt đầu để lại đánh giá, hoặc `spa-bao-cao-doanh-thu` để đo tỷ lệ quay lại sau khi chạy chuỗi.

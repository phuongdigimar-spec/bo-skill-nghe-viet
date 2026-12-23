---
name: dulich-le-tan-dat-phong
description: 'Hỗ trợ lễ tân và bộ phận đặt phòng của khách sạn, homestay, resort: trả lời yêu cầu đặt phòng, email và tin nhắn xác nhận, chính sách cọc và hủy, quy trình nhận phòng và trả phòng, giao ca lễ tân, xử lý yêu cầu nâng hạng, nhận phòng sớm, trả phòng muộn, khách đến không có đặt chỗ, khách đặt mà không đến. Dùng khi người dùng nói "viết email xác nhận đặt phòng", "khách hỏi phòng gia đình còn không", "quy trình check-in", "khách xin trả phòng muộn", "khách đặt mà không tới", "mẫu tin nhắn chào khách trước ngày đến", "soạn sổ giao ca lễ tân".'
---

# Lễ tân và đặt phòng

Lễ tân là người đầu tiên và cuối cùng khách gặp. Một email xác nhận thiếu thông tin, một lần check-in chậm, một khoản phụ thu không được báo trước là những thứ khách nhớ và viết vào review.

## Đầu vào cần hỏi

- Loại phòng, số phòng, giá theo ngày và kênh, tình trạng phòng hiện tại (từ PMS hoặc sổ phòng).
- Chính sách cọc, hủy, trẻ em, giường phụ, thú cưng, giờ nhận và trả phòng của cơ sở.
- Dịch vụ đi kèm, quy định nội bộ về nâng hạng, nhận sớm, trả muộn.

## Trả lời yêu cầu đặt phòng

1. Cảm ơn, nhắc lại yêu cầu (ngày, số khách, loại phòng).
2. Báo tình trạng đúng như hệ thống. Không còn thì gợi ý ngày hoặc loại phòng khác.
3. Giá: nêu rõ đã gồm ăn sáng, thuế, phí dịch vụ chưa, phụ thu nếu có.
4. Cách giữ phòng, cọc, hạn thanh toán, chính sách hủy.

## Email xác nhận mẫu

```
Kính gửi anh/chị [tên],
[Cơ sở] xác nhận đặt phòng mã [..]:
Nhận phòng: [ngày, từ giờ ..] | Trả phòng: [ngày, trước giờ ..]
Phòng: [loại, số lượng] | Khách: [người lớn, trẻ em] | Giá: [.. /đêm, gồm ..]
Đã cọc: [..] | Còn lại: [..] | Chính sách hủy: [..]
Yêu cầu đặc biệt: [ghi nhận theo tình trạng phòng, chưa đảm bảo nếu chưa xác nhận]
Địa chỉ, cách đi, liên hệ: [..]
```

## Nhận phòng

Chào, xác nhận đặt chỗ, đối chiếu giấy tờ để đăng ký lưu trú theo quy định hiện hành, thu phần còn lại hoặc đặt cọc tạm, giới thiệu giờ ăn sáng, wifi, tiện ích, lối thoát hiểm, hỏi khách cần hỗ trợ gì. Không đọc to số phòng khi có người khác ở quầy.

## Trả phòng

Kiểm minibar và dịch vụ phát sinh theo báo của buồng phòng, in hóa đơn rõ từng khoản, hỏi trải nghiệm, xử lý góp ý ngay nếu được, cảm ơn.

## Tình huống thường gặp

| Tình huống | Hướng xử lý |
|---|---|
| Nhận phòng sớm, trả muộn | Theo tình trạng phòng và chính sách, báo phụ thu trước |
| Khách không có đặt chỗ | Kiểm hệ thống, kênh OTA, email. Còn phòng thì bán theo giá hiện hành |
| Khách đặt không đến | Áp chính sách đã thông báo, ghi chú, liên hệ khách lịch sự |
| Phòng không như mô tả | Xin lỗi, đổi phòng nếu có, báo quản lý |

## Sổ giao ca

Phòng sắp đến, khách đặc biệt, khiếu nại đang xử lý, tiền mặt, đồ khách gửi, việc chưa xong.

## Nguyên tắc

- Không tiết lộ thông tin, số phòng của khách (xem `dulich-bao-mat-du-lieu-khach`).
- Không hứa nâng hạng, view, tầng khi chưa chắc (xem `dulich-cam-ket-an-toan-doan`).

## Bước tiếp theo

→ `dulich-buong-phong` để phối hợp tình trạng phòng. → `dulich-tra-loi-danh-gia` để phản hồi sau khi khách trả phòng.

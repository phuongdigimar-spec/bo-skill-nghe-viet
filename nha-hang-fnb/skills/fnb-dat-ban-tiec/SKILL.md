---
name: fnb-dat-ban-tiec
description: 'Xử lý đặt bàn, đặt tiệc, set menu cho nhà hàng, quán ăn, quán cà phê: tin nhắn xác nhận, chính sách cọc và hủy, báo giá tiệc theo đầu người, phiếu yêu cầu tiệc (số khách, dị ứng, trang trí, giờ), kế hoạch bếp và phục vụ cho ngày tiệc, nhắc khách trước giờ đến. Dùng khi người dùng nói "khách đặt tiệc 40 người", "báo giá set menu", "soạn tin xác nhận đặt bàn", "khách hủy tiệc có trả cọc không", "khách đặt mà không đến", "chuẩn bị sinh nhật cho khách", "nhận tiệc công ty cuối năm".'
---

# Đặt bàn và đặt tiệc

Một bữa tiệc thành công kéo theo nhiều khách mới. Một bữa tiệc lỗi (thiếu chỗ, sai món, khách dị ứng không được báo bếp) có thể thành bài đăng xấu lan rộng. Phần lớn lỗi tiệc xảy ra vì thông tin không được ghi rõ từ lúc nhận đặt.

## Đầu vào cần hỏi

- Ngày giờ, số khách (chắc chắn và tối đa), loại tiệc, người liên hệ.
- Ngân sách theo đầu người hoặc tổng, yêu cầu món, đồ uống mang vào hay dùng của quán.
- Dị ứng, ăn chay, kiêng cữ, trẻ em, người lớn tuổi, khách cần lối đi xe lăn.
- Trang trí, âm thanh, màn chiếu, bánh kem, hóa đơn.
- Chính sách cọc, hủy, phụ thu của quán. Chưa có thì đề xuất để chủ quán duyệt, không tự hứa với khách.

## Phiếu yêu cầu tiệc

```
PHIẾU TIỆC #<mã> | Ngày nhận: <...> | Người nhận: <...>
Khách: <tên rút gọn> | Liên hệ: <ghi ở hệ thống, không in lên phiếu bếp>
Ngày giờ: <...> | Số khách: chắc <..> / tối đa <..> | Khu vực: <...>
Set menu: <món theo thứ tự ra> | Giá/khách: <...> | Đồ uống: <...>
Dị ứng/ăn kiêng: <số người, chất> → đã báo bếp trưởng: <tên, giờ>
Trang trí/thiết bị: <...> | Cọc: <số tiền, ngày> | Chốt số khách trước: <...>
```

## Báo giá set menu

1. Tính giá vốn từng món theo số suất bằng `fnb-tinh-food-cost`.
2. Cộng chi phí riêng của tiệc: trang trí, nhân viên thêm, phí dịch vụ nếu quán có.
3. Giá theo đầu người, ghi rõ đã gồm thuế, phí phục vụ, đồ uống hay chưa.
4. Đưa 2 đến 3 lựa chọn mức giá, nêu rõ khác nhau ở món gì.

## Tin nhắn mẫu

```
Dạ [quán] xác nhận tiệc của anh/chị ngày [..] lúc [..], [..] khách, set [..] giá [..]/khách [đã/chưa gồm ..].
Cọc [..] giúp giữ chỗ. Chính sách hủy: [theo quán]. Số khách chốt trước [ngày].
Anh/chị báo giúp em nếu có khách dị ứng hoặc ăn chay để bếp chuẩn bị riêng ạ.
```

Nhắc trước 1 ngày: giờ đến, số khách, chỗ đậu xe.

## Ngày tiệc

- Kế hoạch bếp: thời gian sơ chế, giờ ra từng món, người phụ trách.
- Phục vụ: sơ đồ bàn, số người, ai lo khách dị ứng.
- Món riêng cho khách dị ứng ra trước, có đánh dấu.
- Lưu mẫu thức ăn nếu quy định yêu cầu với quy mô tiệc đó (xem `fnb-an-toan-thuc-pham-di-ung`).

## Nguyên tắc

- Không hứa món, giá, phòng riêng khi chưa hỏi bếp và chủ quán.
- Dữ liệu khách đặt tiệc dùng cho tiệc đó. Nhắn khuyến mãi sau này cần khách đồng ý (xem `fnb-bao-mat-du-lieu`).

## Bước tiếp theo

→ `fnb-nhap-hang-ton-kho` để đặt nguyên liệu cho tiệc. → `fnb-xep-ca-chi-phi-lao-dong` để thêm người cho ngày tiệc.

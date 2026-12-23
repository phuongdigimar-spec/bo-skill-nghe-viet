---
name: bds-cho-thue-van-hanh
description: 'Vận hành nhà cho thuê cho chủ nhà và người quản lý: sàng lọc người thuê, nội quy, danh mục điều khoản hợp đồng thuê, biên bản bàn giao có ảnh và chỉ số điện nước, bảng theo dõi tiền thuê và cọc, tin nhắn nhắc tiền, xử lý sửa chữa, gia hạn, trả phòng và hoàn cọc; nhắc các nghĩa vụ chung như đăng ký tạm trú, thuế cho thuê, phòng cháy. Dùng khi người dùng nói "có dãy trọ 10 phòng", "cho thuê căn hộ", "soạn hợp đồng thuê nhà", "khách chậm tiền nhà", "khách trả phòng trừ cọc thế nào", "biên bản bàn giao phòng".'
---

# Vận hành nhà cho thuê

Cho thuê ổn định nhờ ba thứ: chọn đúng người thuê, giấy tờ rõ ràng từ đầu, và ghi chép đều đặn. Phần lớn cãi nhau lúc trả phòng đến từ biên bản bàn giao sơ sài.

## Đầu vào cần hỏi

- Loại: phòng trọ, căn hộ, nhà nguyên căn, mặt bằng kinh doanh. Số phòng hoặc căn.
- Giá thuê, cọc, chu kỳ thanh toán, cách tính điện nước và phí dịch vụ.
- Quy định riêng: nuôi thú cưng, số người ở, giờ giấc, để xe.
- Việc cần làm ngay: soạn hợp đồng, bàn giao, đòi tiền, xử lý trả phòng.

## Sàng lọc người thuê

Hỏi: số người ở, công việc, thời gian dự kiến thuê, lý do chuyển. Chỉ thu giấy tờ cần cho hợp đồng và thủ tục cư trú, cất giữ theo `bds-bao-mat-khach-hang`. Không từ chối vì quê quán, tôn giáo, giới tính hay đặc điểm cá nhân không liên quan.

## Điều khoản hợp đồng thuê cần có

Bên cho thuê và bên thuê, tài sản thuê và trang thiết bị, giá thuê và điều chỉnh giá, tiền cọc và điều kiện hoàn cọc, kỳ thanh toán, điện nước và phí, trách nhiệm sửa chữa (hư hỏng do hao mòn và do sử dụng), quyền vào kiểm tra có báo trước, thời hạn, gia hạn, chấm dứt trước hạn và báo trước bao lâu, bàn giao khi kết thúc.

Claude soạn được bản nháp theo danh mục trên. Quy định về hợp đồng thuê nhà, đăng ký cư trú, thuế đối với cá nhân cho thuê tài sản, phòng cháy chữa cháy cho nhà trọ thay đổi theo thời gian. Kiểm tra văn bản hiện hành hoặc hỏi cơ quan địa phương, không nêu mức thuế theo trí nhớ.

## Biên bản bàn giao

```
Phòng/căn <mã> | Ngày <ngày> | Bên giao, bên nhận: <mã>
Chỉ số điện: <…> | Chỉ số nước: <…> | Số chìa khóa/thẻ: <…>
| Hạng mục | Tình trạng | Ảnh số |
|---|---|---|
| Tường, sàn, trần | | |
| Cửa, khóa | | |
| Thiết bị vệ sinh | | |
| Đồ nội thất, điện máy | | |
Hai bên ký và giữ mỗi bên một bản, ảnh lưu ở <thư mục>.
```

## Theo dõi tiền thuê

```
| Phòng | Kỳ | Tiền thuê | Điện | Nước | Phí khác | Tổng | Đã thu | Ngày thu | Còn nợ |
|---|---|---|---|---|---|---|---|---|---|
```

Nhắc tiền lịch sự trước hạn, đúng hạn, rồi sau hạn vài ngày:

```
Chào [tên/phòng], tiền nhà kỳ [tháng] là [tổng], gồm [chi tiết].
Bạn chuyển giúp trước ngày [ngày] nhé. Có khó khăn gì cứ báo trước để mình sắp xếp.
```

## Trả phòng và hoàn cọc

So biên bản lúc nhận với hiện trạng, chụp ảnh, chốt chỉ số điện nước. Khấu trừ cọc chỉ cho khoản có trong hợp đồng và có bằng chứng, lập bảng khấu trừ gửi người thuê. Hao mòn tự nhiên không nên trừ.

## Không làm

Không tự ý vào phòng khi người thuê vắng mà không báo, không khóa cửa hay cắt điện nước để ép trả tiền. Những việc này có thể vi phạm pháp luật. Khi tranh chấp, dùng `bds-xu-ly-khieu-nai-tranh-chap`.

## Bước tiếp theo

→ `bds-viet-tin-dang` khi có phòng trống cần đăng. → `bds-kiem-tra-phap-ly` khi cho thuê lại hoặc nhận ủy quyền cho thuê.

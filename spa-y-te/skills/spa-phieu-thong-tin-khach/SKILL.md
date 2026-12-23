---
name: spa-phieu-thong-tin-khach
description: 'Thiết kế phiếu thông tin khách và bảng hỏi tiền sử sức khỏe trước dịch vụ cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: thông tin liên hệ, nhu cầu, bệnh đang điều trị, thuốc đang dùng, dị ứng, mang thai, cờ đỏ cần dừng, ô đồng ý dịch vụ và đồng ý chụp ảnh, phiếu ghi chép sau mỗi buổi. Dùng khi người dùng nói "làm phiếu thông tin khách", "mẫu hỏi tiền sử trước massage", "phiếu cam kết trước khi làm dịch vụ", "form Google cho khách điền", "KTV cần hỏi gì trước khi làm", "hồ sơ theo dõi liệu trình".'
---

# Phiếu thông tin khách và hỏi tiền sử

Phiếu hỏi tiền sử là lớp bảo vệ đầu tiên cho cả khách lẫn cơ sở. Nó giúp KTV biết khi nào phải làm nhẹ tay, khi nào phải dừng, và để lại dấu vết rằng cơ sở đã hỏi đủ. Phiếu quá dài thì khách điền qua loa, nên chỉ hỏi những gì thật sự dùng tới.

## Đầu vào cần hỏi

- Loại hình và nhóm dịch vụ (lấy từ `ho-so-co-so.md`). Dịch vụ dùng máy, nhiệt, giác hơi, cạo gió, xông, tinh dầu cần thêm câu hỏi riêng.
- Dạng phiếu: giấy in A4/A5, Google Form, phần mềm quản lý.
- Cơ sở có bác sĩ/người phụ trách chuyên môn duyệt phiếu không.

## Cấu trúc phiếu

```
PHIẾU THÔNG TIN KHÁCH HÀNG  |  Ngày: ___  |  Mã khách: ___
1. Thông tin: Họ tên, năm sinh, giới tính, số điện thoại (chỉ những gì cần để liên hệ)
2. Nhu cầu hôm nay: □ Thư giãn □ Đau mỏi (vùng: ___) □ Chăm sóc da □ Khác: ___
3. Sức khỏe (đánh dấu nếu có):
   □ Đang mang thai / sau sinh dưới ___ tháng   □ Huyết áp cao/thấp   □ Bệnh tim mạch
   □ Tiểu đường   □ Rối loạn đông máu / dùng thuốc chống đông   □ Động kinh
   □ Đang điều trị ung thư   □ Mới phẫu thuật/chấn thương (vùng: ___)
   □ Thiết bị cấy ghép (máy tạo nhịp, nẹp vít, túi độn…)   □ Bệnh da đang tiến triển
   □ Dị ứng (mỹ phẩm, tinh dầu, thảo dược, thuốc): ___
   Thuốc đang dùng thường xuyên: ___
4. Câu riêng theo dịch vụ: ví dụ da: đang dùng sản phẩm tẩy/peel, mới đi nắng; nhiệt/xông: chịu nóng kém
5. Cam kết: Tôi đã khai đúng và đủ. Tôi hiểu dịch vụ không thay thế khám chữa bệnh.
   Tôi sẽ báo ngay cho KTV nếu thấy khó chịu.
6. Đồng ý: □ Lưu thông tin để chăm sóc   □ Nhận tin nhắn nhắc lịch   □ Chụp ảnh theo dõi (không đăng)
   □ Đăng ảnh ẩn danh lên kênh của cơ sở (có thể rút lại)
Chữ ký khách: ___            Nhân viên tiếp nhận: ___
```

## Quy tắc xử lý cho KTV

| Khách đánh dấu | Việc cần làm |
|---|---|
| Không có gì | Làm bình thường, vẫn hỏi lại cảm giác trong lúc làm |
| Một mục ở phần 3 | Báo người phụ trách chuyên môn trước khi làm, điều chỉnh hoặc đổi dịch vụ nhẹ hơn |
| Có cờ đỏ theo `spa-gioi-han-chuyen-mon` | Không làm, khuyên khám, ghi lý do vào phiếu |
| Dị ứng | Không dùng sản phẩm liên quan, thử vùng nhỏ nếu quy trình có yêu cầu |

## Phiếu theo dõi sau mỗi buổi

```
| Buổi | Ngày | Dịch vụ | KTV | Vùng làm, lực, sản phẩm dùng | Phản ứng/ghi chú | Hẹn buổi sau |
```

## Nguyên tắc

- Hỏi lại tiền sử khi khách quay lại sau thời gian dài hoặc có thay đổi sức khỏe.
- Phiếu là dữ liệu nhạy cảm. Lưu và chia sẻ theo `spa-bao-mat-khach-hang`.
- Phiếu không phải giấy miễn trách. Cơ sở vẫn chịu trách nhiệm làm đúng quy trình.
- Nếu cần phiếu có giá trị pháp lý cao (thẩm mỹ xâm lấn, phòng khám), nhắc người dùng nhờ luật sư hoặc người phụ trách chuyên môn duyệt.

## Bước tiếp theo

→ `spa-sop-ky-thuat-ve-sinh` để gắn phiếu vào quy trình kỹ thuật từng dịch vụ.

---
name: nganhang-xu-ly-khieu-nai
description: 'Tiếp nhận và xử lý khiếu nại của khách ngân hàng: thu phí sai, lãi tính khác cam kết, giao dịch không thành công, nghi bị lừa đảo chuyển tiền, thái độ nhân viên, cách nhắc nợ. Soạn phản hồi ban đầu, bảng thu thập thông tin, thư trả lời chính thức, và ghi nhận nguyên nhân để phòng ngừa. Dùng khi người dùng nói "khách phản ánh bị trừ phí vô lý", "khách bảo lãi tính sai", "khách bị lừa chuyển tiền, làm gì", "trả lời khiếu nại này giúp", "khách dọa đăng lên mạng".'
---

# Xử lý khiếu nại khách hàng

Khiếu nại xử lý tốt có thể giữ chân khách. Khiếu nại xử lý chậm hay đùn đẩy dễ lan ra mạng xã hội và cơ quan quản lý. Mục tiêu là nhanh, đúng quy trình và minh bạch.

## Bước 1: Phân loại và xử lý gấp

| Loại | Việc làm ngay |
|---|---|
| Nghi lừa đảo, giao dịch không do khách thực hiện | Hướng dẫn khách liên hệ kênh khẩn cấp của đơn vị để khóa dịch vụ, báo bộ phận xử lý gian lận theo quy trình. Khuyên khách báo công an nếu bị lừa |
| Thu phí, tính lãi sai | Lấy thông tin giao dịch, đối chiếu biểu phí và hợp đồng |
| Giao dịch lỗi, treo tiền | Chuyển bộ phận tra soát theo quy trình |
| Thái độ, cách nhắc nợ | Báo trưởng đơn vị, ghi nhận nguyên văn |

## Bước 2: Phản hồi ban đầu

```
Chào anh/chị [tên], [đơn vị] đã nhận phản ánh về [nội dung] ngày [ngày].
Mã tiếp nhận: [mã]. Bộ phận [tên] đang kiểm tra và sẽ phản hồi trước [thời hạn theo quy trình].
Xin lỗi anh/chị vì sự bất tiện. Nếu cần bổ sung, anh/chị liên hệ [kênh chính thức].
```

Không xin mật khẩu, OTP trong quá trình xử lý. Nhắc khách chỉ làm việc qua kênh chính thức, vì kẻ gian hay giả danh nhân viên xử lý khiếu nại.

## Bước 3: Thu thập và đối chiếu

- Thời gian, số tiền, mã giao dịch, kênh giao dịch, ảnh chụp khách gửi (đã che thông tin thừa).
- Biểu phí, hợp đồng, lịch trả nợ áp dụng. Có thể dùng `nganhang-lich-tra-no` để tính lại lãi minh họa và so sánh.
- Kết luận: đơn vị sai, khách hiểu nhầm, hay cần thêm thông tin.

## Bước 4: Thư trả lời chính thức

```markdown
Kính gửi anh/chị [tên],
1. Nội dung phản ánh: ...
2. Kết quả kiểm tra: ... (căn cứ: điều khoản ..., biểu phí ngày ...)
3. Hướng xử lý: hoàn phí / điều chỉnh / giải thích ...
4. Nếu chưa đồng ý, anh/chị có thể [kênh khiếu nại tiếp theo của đơn vị].
```

Viết đúng sự thật. Đơn vị sai thì thừa nhận và nói rõ cách khắc phục. Khách hiểu nhầm thì giải thích bằng lời dễ hiểu, không trách khách.

## Bước 5: Phòng ngừa

Ghi lại nguyên nhân gốc (quy trình, hệ thống, nhân viên, thông tin sản phẩm chưa rõ) và đề xuất sửa.

Quy định về thời hạn giải quyết khiếu nại và bảo vệ người tiêu dùng có thể thay đổi. Kiểm tra quy trình nội bộ và văn bản hiện hành.

## Bước tiếp theo

→ `nganhang-kich-ban-tu-van-khach` nếu khiếu nại do khách hiểu nhầm sản phẩm, để sửa lời tư vấn từ đầu.

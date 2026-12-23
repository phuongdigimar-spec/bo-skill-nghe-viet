---
name: dulich-kenh-ota
description: 'Quản lý kênh bán phòng và tour trực tuyến (OTA, website, fanpage) cho khách sạn, homestay, resort, công ty lữ hành: viết mô tả cơ sở và loại phòng đúng sự thật, chọn ảnh, chính sách hủy theo từng mức giá, đồng bộ giá và phòng giữa các kênh, tính tiền thực nhận sau hoa hồng, rà trang để tránh sai thông tin, khuyến khích khách đặt trực tiếp. Dùng khi người dùng nói "viết mô tả phòng trên OTA", "trang bị chê ảnh khác thực tế", "đặt chính sách hủy thế nào", "bị overbook do lệch kênh", "hoa hồng cao quá", "đăng tour lên trang bán tour".'
---

# Kênh OTA và bán trực tuyến

Phần lớn khách thấy cơ sở lần đầu qua một trang OTA. Mô tả và ảnh quyết định khách có bấm đặt không, nhưng cũng quyết định khách có thất vọng khi đến nơi không. Lệch số phòng giữa các kênh là nguồn overbook phổ biến.

## Đầu vào cần hỏi

- Các kênh đang dùng, có channel manager không, ai cập nhật giá và phòng.
- Thông tin thật về cơ sở: loại phòng, diện tích, giường, view, tiện nghi, khoảng cách tới các điểm (đo thật hoặc theo bản đồ).
- % hoa hồng và phí của từng kênh theo hợp đồng. Không lấy theo trí nhớ.
- Chính sách cọc, hủy, trẻ em, giường phụ, thú cưng.

## Mô tả và ảnh

- Tên loại phòng rõ ràng, khớp nhau giữa các kênh.
- Mô tả: diện tích, loại giường, sức chứa, view (ghi đúng: "view một phần biển" nếu vậy), tiện nghi, điều chưa có (không thang máy, cách biển bao xa).
- Ảnh chụp thật, gần đây, đủ sáng, đúng loại phòng. Không dùng ảnh quá cũ hay chỉnh khác thực tế.
- Khoảng cách và thời gian di chuyển ghi là ước tính, có nguồn (xem `dulich-chong-bia-thong-tin`).

## Chính sách giá và hủy

| Mức giá | Điều kiện | Dùng khi |
|---|---|---|
| Linh hoạt | Hủy miễn phí đến [mốc] | Giá chuẩn |
| Không hoàn tiền | Thanh toán trước, không hủy | Giá thấp hơn, khách chắc chắn |
| Gói | Kèm ăn sáng, đưa đón | Tăng giá trị thay vì giảm giá |

Ghi chính sách giống nhau ở mọi nơi khách đọc: OTA, website, email xác nhận.

## Tiền thực nhận

```
Thực nhận/đêm = giá bán × (1 − % hoa hồng) − phí khác theo hợp đồng
```

So tiền thực nhận giữa kênh trực tiếp và OTA để quyết định phân bổ phòng. Cách tính thuế trên hoa hồng hỏi kế toán.

## Đồng bộ và rà soát định kỳ

- Đóng phòng ngay trên mọi kênh khi bán hết, khi phòng hỏng.
- Mỗi tuần rà: giá, phòng còn, ảnh, chính sách, câu hỏi khách chưa trả lời.
- Overbook xảy ra: xử lý theo `dulich-xu-ly-su-co-doan`, rồi tìm nguyên nhân lệch kênh.

## Khuyến khích đặt trực tiếp

Đưa ưu đãi có thật cho khách đặt trực tiếp (quà chào, nhận phòng sớm theo tình trạng). Tuân thủ điều khoản về giá trong hợp đồng OTA, đọc kỹ hoặc hỏi người có chuyên môn.

## Không làm

- Không tự viết review, không nhờ người đặt ảo để tăng hạng.
- Không ghi hạng sao khi chưa được công nhận.

## Bước tiếp theo

→ `dulich-tra-loi-danh-gia` để trả lời review trên các kênh. → `dulich-doanh-thu-phong` để quyết định giá theo ngày.

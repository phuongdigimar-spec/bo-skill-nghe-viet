---
name: baohiem-thu-de-xuat
description: 'Soạn thư hoặc tin nhắn đề xuất bảo hiểm gửi khách sau buổi tư vấn: tóm tắt nhu cầu khách đã chia sẻ, phương án đề xuất, quyền lợi chính, phí, loại trừ quan trọng, giả định đã dùng, giấy tờ cần chuẩn bị, bước tiếp theo. Có bản dài qua email và bản ngắn qua Zalo. Dùng khi người dùng nói "soạn đề xuất gửi khách", "tóm tắt buổi tư vấn hôm nay", "viết tin nhắn chốt hợp đồng", "gửi khách bản so sánh kèm lời nhắn", "khách xin thêm thời gian suy nghĩ, gửi gì".'
---

# Thư đề xuất sau buổi tư vấn

Khách hiếm khi quyết định ngay tại bàn. Họ về nhà, bàn với vợ chồng, đọc lại. Một bản đề xuất rõ ràng, có cả phần loại trừ, giúp khách quyết định đúng và tránh hiểu lầm về sau.

## Đầu vào

- Nhu cầu và giả định từ `baohiem-phan-tich-nhu-cau-bao-ve`.
- Phương án đã chọn hoặc bảng từ `baohiem-so-sanh-phuong-an`.
- Bảng minh họa hoặc báo giá chính thức (số liệu phải khớp từng đồng).
- Hồ sơ tư vấn viên: xưng hô, giọng văn.
- Kênh gửi: email hay Zalo, khách thích đọc dài hay ngắn.

## Bản email

```
Tiêu đề: Tóm tắt buổi tư vấn bảo hiểm ngày <ngày> - anh/chị <tên>

Chào anh/chị <tên>,
Cảm ơn anh/chị đã dành thời gian hôm <ngày>. Em tóm tắt lại để anh/chị tiện xem cùng gia đình.

1. Điều anh/chị quan tâm: ...
2. Bức tranh bảo vệ: cần ..., đã có ..., khoảng trống ... (giả định: ...)
3. Phương án đề xuất: <tên sản phẩm>, số tiền bảo hiểm ..., phí ... /năm, đóng ... năm
4. Quyền lợi chính: ...
5. Những trường hợp không được chi trả cần lưu ý: ...
6. Phần không đảm bảo (nếu có): ...
7. Thời gian cân nhắc sau khi nhận hợp đồng: ... ngày [theo điều khoản]
8. Nếu anh/chị đồng ý: chuẩn bị ..., kê khai sức khỏe đầy đủ và trung thực
Đính kèm: bảng minh họa, tóm tắt điều khoản.
Anh/chị cứ hỏi thêm bất cứ điều gì. Em <tên>, <SĐT>, mã đại lý <mã>.
```

## Bản Zalo (5–7 dòng)

```
Dạ em gửi anh/chị tóm tắt hôm nay ạ:
- Phương án: <tên>, bảo vệ ..., phí .../năm
- Quyền lợi chính: ...
- Lưu ý không chi trả: ... (chi tiết trong file đính kèm)
Anh/chị cứ thong thả bàn với gia đình, có gì em giải thích thêm ạ.
```

## Nguyên tắc

- Số liệu khớp bảng minh họa. Kiểm tra lại bằng `baohiem-chong-bia-so-lieu` trước khi gửi.
- Luôn có mục loại trừ và phần không đảm bảo, dù ngắn.
- Không tạo áp lực giả: không viết "chỉ còn hôm nay", "phí sắp tăng" nếu không có thông báo chính thức.
- Không gửi lại thông tin sức khỏe của khách trong thư nếu không cần.

## Bước tiếp theo

→ `baohiem-ke-khai-suc-khoe` khi khách đồng ý và chuẩn bị làm hồ sơ yêu cầu bảo hiểm.

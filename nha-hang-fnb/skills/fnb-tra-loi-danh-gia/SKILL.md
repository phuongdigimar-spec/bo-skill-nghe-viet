---
name: fnb-tra-loi-danh-gia
description: 'Trả lời đánh giá của khách trên Google Maps, fanpage, app giao đồ ăn, trang review ẩm thực cho quán ăn, nhà hàng, quán cà phê: cảm ơn review tốt, xử lý review xấu bình tĩnh và đúng sự thật, phân loại review hàng loạt, rút ra vấn đề vận hành lặp lại. Dùng khi chủ quán nói "khách chê món mặn, trả lời sao", "bị review 1 sao vì chờ lâu", "trả lời hết review tháng này", "review này có vẻ bịa", "khách chê nhân viên thái độ", hoặc dán danh sách đánh giá cần phản hồi.'
---

# Trả lời đánh giá

Người chọn quán đọc review và đọc cả cách quán trả lời. Một câu trả lời bình tĩnh, nhận đúng lỗi, nói rõ đã sửa gì, nhiều khi thuyết phục hơn chục review 5 sao. Một câu cãi tay đôi thì ở lại đó rất lâu.

## Đầu vào cần hỏi

- Nội dung review, nền tảng, ngày. Thông tin nội bộ: hóa đơn, ca làm, camera, ghi chú của trưởng ca.
- Quán đã liên hệ riêng với khách chưa, đã xử lý gì.
- Giọng thương hiệu và cách xưng hô trong hồ sơ quán.

## Phân loại

| Loại | Dấu hiệu | Cách trả lời |
|---|---|---|
| Khen | Nêu món, nhân viên, không gian | Cảm ơn cụ thể theo điều khách khen, mời quay lại |
| Góp ý nhẹ | Hài lòng nhưng có điểm chưa ổn | Cảm ơn, ghi nhận điểm cụ thể, nói sẽ làm gì |
| Phàn nàn có cơ sở | Chờ lâu, món lỗi, sai order | Xin lỗi, nhận lỗi đúng phần của quán, mời liên hệ riêng để bù đắp |
| Phàn nàn chưa rõ | Không khớp dữ liệu nội bộ | Lịch sự, hỏi thêm thông tin qua kênh riêng, không buộc tội |
| Liên quan an toàn | Đau bụng, dị vật, dị ứng | Trả lời ngắn, mời liên hệ ngay, chuyển `fnb-xu-ly-su-co-khach` |
| Nghi giả, spam | Không có đơn, nội dung lạc đề | Trả lời trung tính hoặc báo cáo nền tảng theo quy trình của họ |

## Khung trả lời review xấu

```
Chào anh/chị [tên hiển thị], [quán] cảm ơn anh/chị đã góp ý.
Bên em xin lỗi vì [vấn đề cụ thể khách nêu] trong lần ghé [ngày nếu có].
Bên em đã [việc đã làm thật: kiểm tra, nhắc nhở, đổi quy trình].
Mong anh/chị nhắn [kênh liên hệ của quán] để bên em được bù đắp ạ.
```

Ngắn, không lặp mẫu y hệt cho mọi review, không nhắc lại chi tiết làm khách bị lộ (số bàn, giờ, người đi cùng).

## Phân tích hàng loạt

Gom review theo chủ đề (món, tốc độ, thái độ, vệ sinh, giá, giao hàng), đếm số lần, trích ví dụ. Chủ đề nào lặp lại thì đề xuất việc cần sửa và người chịu trách nhiệm.

## Không làm

- Không tiết lộ thông tin khách, hóa đơn, camera trong phần trả lời công khai.
- Không đổ lỗi cho nhân viên cụ thể, không hứa bồi thường vượt chính sách.
- Không viết review giả, không nhờ người khác đánh giá ảo, không đổi quà lấy 5 sao nếu nền tảng cấm.
- Không thừa nhận nguyên nhân ngộ độc trong phần trả lời công khai khi chưa có kết luận.

## Bước tiếp theo

→ `fnb-xu-ly-su-co-khach` nếu cần xử lý riêng với khách. → `fnb-sop-van-hanh-ca` để sửa quy trình gây ra phàn nàn lặp lại.

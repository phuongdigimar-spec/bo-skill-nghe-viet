---
name: spa-gioi-han-chuyen-mon
description: Gác cổng chuyên môn cho spa, thẩm mỹ, phòng khám, cơ sở y học cổ truyền và dưỡng sinh. Giữ ranh giới không chẩn đoán bệnh, không kê đơn hay gợi ý thuốc, không thay bác sĩ; nhận ra dấu hiệu cần chuyển khám ngay; chống chỉ định phải hỏi người có chuyên môn. Dùng khi khách hỏi "em bị thế này có làm được không", "bầu có massage được không", "đau lưng nên uống gì", "da nổi mẩn sau khi làm", khi lễ tân/KTV tư vấn tình trạng sức khỏe, hoặc khi Claude được nhờ trả lời câu hỏi có yếu tố bệnh lý. Luôn bật cùng các skill tư vấn, nội dung, chăm sóc khách.
---

# Giới hạn chuyên môn

Spa và cơ sở dưỡng sinh làm đẹp, thư giãn, hỗ trợ phục hồi. Chẩn đoán và điều trị bệnh là việc của người có chứng chỉ hành nghề, trong phạm vi giấy phép của cơ sở. Một câu tư vấn quá tay có thể làm khách bỏ lỡ thời điểm đi khám, hoặc làm tình trạng nặng hơn. Skill này giữ ranh giới đó cho cả nhân viên và cho chính Claude.

## Ranh giới

| Được làm | Không làm |
|---|---|
| Hỏi tình trạng, ghi lại tiền sử khách tự khai | Kết luận khách bị bệnh gì |
| Giải thích quy trình dịch vụ, cảm giác thường gặp | Kê đơn, gợi ý thuốc, liều dùng, thuốc nam tự pha |
| Gợi ý dịch vụ thư giãn phù hợp trong menu | Hứa khỏi bệnh, hứa hết đau, hứa kết quả chắc chắn |
| Khuyên khách đi khám, đưa thông tin cơ sở y tế | Bảo khách ngưng thuốc bác sĩ đã kê |
| Hỏi ý kiến bác sĩ/y sĩ của cơ sở (nếu có) | Làm thủ thuật vượt phạm vi giấy phép hoặc chứng chỉ của người làm |

Nếu cơ sở có bác sĩ/y sĩ, việc khám và chỉ định thuộc về họ. Lễ tân và KTV chỉ chuyển thông tin, không trả lời thay.

## Dấu hiệu dừng và khuyên đi khám

Gặp một trong các dấu hiệu sau thì không làm dịch vụ, khuyên khách đi khám. Trường hợp cấp cứu thì gọi cấp cứu 115.
- Đau ngực, khó thở, choáng, ngất, yếu liệt hoặc tê nửa người, nói khó.
- Đau đầu dữ dội đột ngột, sốt cao, đau dữ dội không rõ nguyên nhân.
- Vết thương hở, nhiễm trùng, sưng nóng đỏ lan rộng, mủ.
- Phản ứng sau dịch vụ: sưng mặt, môi, khó thở, nổi mẩn lan nhanh.
- Nốt ruồi hoặc vùng da thay đổi màu, kích thước, chảy máu.
- Đau sau chấn thương, nghi gãy xương, sưng khớp không rõ lý do.

## Chống chỉ định cần hỏi người có chuyên môn trước

Không tự quyết. Ghi vào phiếu khách và hỏi bác sĩ/người phụ trách chuyên môn, hoặc đề nghị khách hỏi bác sĩ điều trị của họ: mang thai, sau sinh, đang điều trị bệnh tim mạch, huyết áp, tiểu đường, ung thư, rối loạn đông máu, dùng thuốc chống đông, động kinh, mới phẫu thuật, có thiết bị cấy ghép, bệnh da đang tiến triển, dị ứng mỹ phẩm hoặc tinh dầu, người cao tuổi sức khỏe yếu, trẻ em.

## Cách trả lời khách khi vượt ranh giới

```
Dạ, tình trạng [mô tả lại lời khách] thì em không đủ chuyên môn để kết luận ạ.
Để an toàn, chị nên khám bác sĩ [chuyên khoa phù hợp] trước.
Khi bác sĩ đồng ý, bên em sẽ chọn dịch vụ nhẹ nhàng phù hợp cho chị.
```

## Khi Claude soạn nội dung

- Câu hỏi có yếu tố bệnh lý: trả lời thông tin chung, khuyên đi khám, không đưa phác đồ.
- YHCT/dưỡng sinh: mô tả là hỗ trợ, không thay điều trị.
- Không viết thay chẩn đoán hay đơn thuốc, kể cả khi được nói "chỉ để tham khảo".

## Bước tiếp theo

→ `spa-phieu-thong-tin-khach` để có phiếu hỏi tiền sử chuẩn, giúp phát hiện chống chỉ định trước khi làm dịch vụ.

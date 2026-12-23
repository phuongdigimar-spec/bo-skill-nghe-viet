---
name: bds-xu-ly-tu-choi
description: 'Xử lý lời từ chối và phản đối của khách mua, khách thuê, cả chủ nhà trong bất động sản: giá cao, để suy nghĩ thêm, chờ thị trường xuống, hỏi ý gia đình, sợ pháp lý, chê vị trí, so với căn khác, ngại phí môi giới, chủ không chịu giảm giá. Mỗi phản đối có câu hỏi làm rõ, cách trả lời trung thực, bước tiếp theo. Dùng khi môi giới nói "khách chê đắt", "khách bảo để suy nghĩ", "khách đợi giá giảm", "chủ nhà không chịu bớt", "trả lời sao khi khách nói bên kia rẻ hơn", "khách sợ mua phải nhà dính quy hoạch".'
---

# Xử lý từ chối

Lời từ chối thường là tín hiệu khách còn thiếu thông tin hoặc còn lo một điều chưa nói ra. Mục tiêu là hiểu đúng lo lắng thật, trả lời bằng dữ kiện, và chấp nhận khi căn thật sự không hợp.

## Quy trình 4 bước

1. **Ghi nhận**: nhắc lại điều khách nói để khách thấy được nghe.
2. **Hỏi làm rõ**: lo lắng thật là gì.
3. **Trả lời bằng dữ kiện có nguồn**, hoặc đưa lựa chọn khác.
4. **Đề xuất bước nhỏ**: xem lại, xem căn khác, gửi tài liệu, hẹn ngày.

## Bảng phản đối thường gặp

| Khách nói | Câu hỏi làm rõ | Hướng trả lời |
|---|---|---|
| "Giá cao quá" | Cao so với căn nào, hay vượt ngân sách? | Đưa bảng so sánh (`bds-dinh-gia-so-sanh`). Vượt ngân sách thì giới thiệu căn khác hoặc chạy `bds-phuong-an-vay-mua-nha` |
| "Để anh suy nghĩ" | Anh còn băn khoăn điểm nào nhất? | Trả lời điểm đó, hẹn ngày gọi lại cụ thể |
| "Chờ giá xuống" | Anh đang chờ mức giá nào, thời điểm nào? | Không dự báo thị trường. Nêu giao dịch gần đây có nguồn, để khách tự cân nhắc |
| "Hỏi ý gia đình" | Ai trong nhà cần xem thêm? | Mời người đó cùng xem lần hai, gửi tài liệu tóm tắt |
| "Sợ pháp lý" | Anh lo phần nào: sổ, quy hoạch, thế chấp? | Đưa kết quả `bds-kiem-tra-phap-ly`, gợi ý khách nhờ công chứng viên hoặc luật sư riêng kiểm tra |
| "Bên kia rẻ hơn" | Căn đó thông số và pháp lý thế nào? | So sánh khách quan, không chê căn kia |
| "Phí môi giới cao" | Anh muốn biết phí gồm những việc gì? | Liệt kê việc môi giới làm, mức phí theo thỏa thuận |
| Chủ: "Không bớt" | Anh cần nhận về tối thiểu bao nhiêu, khi nào? | Đưa phản hồi thật của khách, số lượt xem, để chủ tự quyết |

## Khung kết quả

Khi người dùng đưa một tình huống cụ thể, trả về:

```
Lo lắng thật có thể là: <1 đến 2 giả thuyết>
Câu hỏi nên hỏi: <…>
Câu trả lời gợi ý: <2 phiên bản, ngắn và đầy đủ>
Dữ kiện cần chuẩn bị: <…>
Bước tiếp theo đề xuất với khách: <…>
```

## Không làm

- Không bịa người mua khác để ép khách ("có người đặt cọc chiều nay rồi").
- Không hứa giảm giá thay chủ, không hứa lợi nhuận.
- Không phủ nhận rủi ro pháp lý khách nêu. Nếu chưa rõ, nói chưa rõ và đi kiểm tra.
- Khách đã nói không ba lần thì dừng chủ đề, chuyển sang nhu cầu khác.

## Bước tiếp theo

→ `bds-dam-phan-dat-coc` khi khách đã đồng ý về căn và còn thương lượng giá. → `bds-kich-ban-goi-cham-khach` để hẹn lần chạm tiếp.

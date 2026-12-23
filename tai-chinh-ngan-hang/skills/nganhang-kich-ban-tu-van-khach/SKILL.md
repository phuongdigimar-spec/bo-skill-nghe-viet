---
name: nganhang-kich-ban-tu-van-khach
description: 'Soạn kịch bản gọi điện, tin nhắn, email và lời tư vấn tại quầy cho RM và tư vấn viên: mở đầu, khai thác nhu cầu, giới thiệu sản phẩm, giải thích lãi phí, xử lý từ chối, hẹn gặp, theo đúng ranh giới tuân thủ. Dùng khi người dùng nói "soạn kịch bản gọi khách mới", "khách chê lãi cao, trả lời sao", "viết tin nhắn mời khách vay mua nhà", "khách hỏi sao bên kia rẻ hơn", "giải thích lãi thả nổi cho khách dễ hiểu", "email gửi kết quả phê duyệt".'
---

# Kịch bản tư vấn khách

Khách tin RM khi RM nói rõ ràng, đúng sự thật và lắng nghe. Kịch bản tốt giúp không quên nội dung bắt buộc phải công bố, và không nói quá.

## Đầu vào

- Mục tiêu cuộc gọi hoặc tin nhắn: làm quen, tư vấn sản phẩm, gửi kết quả, chăm sóc.
- Thông tin khách đã có (mã KH, nhu cầu, sản phẩm đang dùng), giọng văn trong `ho-so-don-vi.md`.
- Sản phẩm, lãi suất, phí đang hiệu lực.

## Khung kịch bản gọi điện

1. **Mở đầu**: chào, giới thiệu tên, đơn vị, lý do gọi, hỏi khách có tiện nghe không.
2. **Khai thác nhu cầu**: câu hỏi mở về mục tiêu, kế hoạch, khó khăn tài chính khách gặp.
3. **Giới thiệu phù hợp**: một đến hai sản phẩm khớp nhu cầu, nói lợi ích kèm điều kiện và chi phí.
4. **Công bố bắt buộc**: lãi suất áp dụng và cách thay đổi, phí chính, phạt trả trước, rủi ro.
5. **Chốt bước tiếp**: hẹn gặp, gửi danh mục hồ sơ, hoặc để khách suy nghĩ và hẹn ngày gọi lại.

## Xử lý từ chối thường gặp

| Khách nói | Hướng trả lời |
|---|---|
| "Lãi cao quá" | Hỏi khách đang so với gói nào. So chi phí tổng, không chỉ lãi ưu đãi (dùng `nganhang-so-sanh-san-pham`) |
| "Để suy nghĩ thêm" | Tôn trọng, hỏi khách còn băn khoăn điểm nào, hẹn ngày gọi lại |
| "Bên kia duyệt nhanh hơn" | Nêu thời gian xử lý thực tế của đơn vị, không hứa vượt quy trình |
| "Có chắc được duyệt không" | Giải thích các bước thẩm định, không hứa kết quả |
| "Gửi tiền này có lãi hơn tiết kiệm không" | Nếu là sản phẩm đầu tư, nói rõ có thể lỗ, không được bảo hiểm tiền gửi |

## Câu nên tránh

- "Chắc chắn duyệt", "lãi không bao giờ tăng", "sản phẩm này không có rủi ro".
- "Phải mua bảo hiểm mới được vay" khi chính sách không yêu cầu.
- Hỏi mật khẩu, OTP, mã PIN của khách dưới bất kỳ lý do nào.

## Mẫu tin nhắn hẹn gặp

```
Chào anh/chị [tên], em là [tên] bên [đơn vị]. Như trao đổi, em đã chuẩn bị bảng so sánh hai phương án vay cho nhu cầu [mục đích].
Anh/chị tiện gặp [ngày/giờ] tại [địa điểm] để em giải thích chi tiết không ạ?
```

## Nguyên tắc

Mọi kịch bản qua bộ lọc `nganhang-tuan-thu-tu-van-va-aml`. Khách muốn tư vấn đầu tư chuyên sâu thì chuyển đúng người có chứng chỉ.

## Bước tiếp theo

→ `nganhang-cham-soc-danh-muc-khach-hang` để đưa khách vào lịch chăm sóc sau cuộc gọi.

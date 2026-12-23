---
name: cntt-ho-tro-nguoi-dung
description: 'Hỗ trợ IT helpdesk và đội hỗ trợ sản phẩm: phân loại và ưu tiên ticket, hỏi đúng thông tin để chẩn đoán, các bước xử lý sự cố máy tính, mạng, email, phần mềm văn phòng thường gặp, trả lời người dùng dễ hiểu, viết bài hướng dẫn và FAQ, chuyển cấp khi vượt khả năng. Dùng khi người dùng nói "nhân viên báo không vào được mạng", "trả lời ticket này", "viết hướng dẫn cài VPN", "khách không đăng nhập được app", "người dùng hỏi hoài một câu, viết FAQ", "helpdesk", "reset mật khẩu cho nhân viên".'
---

# Hỗ trợ người dùng và helpdesk

Người dùng không quan tâm lỗi kỹ thuật là gì, họ muốn làm việc tiếp được. Hỗ trợ tốt là hỏi đúng câu, giải quyết nhanh, nói dễ hiểu, và ghi lại để lần sau nhanh hơn.

## Đầu vào cần hỏi người báo

- Đang làm gì, trên thiết bị nào, ứng dụng nào, phiên bản nào.
- Thông báo lỗi chính xác (ảnh chụp màn hình, đã che thông tin cá nhân không cần thiết).
- Từ khi nào, trước đó có thay đổi gì (cập nhật, đổi mật khẩu, đổi mạng).
- Một mình bị hay nhiều người cùng bị. Nếu nhiều người: có thể là sự cố hệ thống, chuyển `cntt-xu-ly-su-co`.

## Phân loại và ưu tiên

| Ưu tiên | Khi nào |
|---|---|
| Khẩn | Nhiều người không làm việc được, hoặc nghi bị tấn công, lừa đảo, mất thiết bị chứa dữ liệu |
| Cao | Một người hoàn toàn không làm việc được, có hạn gấp |
| Trung bình | Bị cản trở nhưng có cách tạm |
| Thấp | Yêu cầu cài đặt, câu hỏi cách dùng |

## Quy trình xử lý

1. Xác nhận đã nhận ticket, báo thời gian phản hồi dự kiến theo cam kết của đội.
2. Thử các bước từ đơn giản đến phức tạp, ghi lại bước nào đã làm, kết quả ra sao.
3. Hết khả năng hoặc cần quyền cao hơn thì chuyển cấp, kèm toàn bộ ghi chép để người sau không hỏi lại.
4. Đóng ticket khi người dùng xác nhận đã ổn. Lỗi lặp nhiều lần thì viết FAQ hoặc báo đội phát triển (xem `cntt-bao-cao-loi`).

## An toàn khi hỗ trợ

- **Xác minh danh tính trước khi reset mật khẩu, mở khóa tài khoản, cấp quyền,** theo quy trình công ty. Kẻ gian hay giả làm sếp gọi điện gấp.
- Không hỏi, không ghi, không gửi mật khẩu của người dùng qua chat hay ticket. Dùng cơ chế đặt lại mật khẩu.
- Điều khiển máy từ xa chỉ khi người dùng đồng ý, dùng công cụ công ty cho phép.
- Không tắt phần mềm diệt virus, tường lửa hay chính sách bảo mật để "cho nhanh".
- Email, tin nhắn đáng ngờ người dùng chuyển tới: không bấm link, báo đội bảo mật.

## Mẫu trả lời người dùng

```
Chào anh/chị <tên>, em đã nhận yêu cầu <mã ticket> về <vấn đề>.
Anh/chị thử giúp em các bước sau:
1. …
2. …
Nếu vẫn chưa được, anh/chị gửi em ảnh màn hình thông báo lỗi nhé. Em sẽ hỗ trợ tiếp ngay.
```

## Khung bài hướng dẫn hoặc FAQ

```markdown
# <Cách làm gì>
Áp dụng cho: <hệ điều hành, phiên bản> | Cập nhật: <ngày>
Trước khi bắt đầu: <cần gì>
Các bước: 1… 2… (mỗi bước một hành động, kèm ảnh nếu có)
Nếu gặp lỗi <…> thì: …
Vẫn chưa được: liên hệ <kênh helpdesk>
```

## Nguyên tắc

- Hướng dẫn chỉ ghi các bước đã kiểm chứng trên đúng phiên bản. Giao diện phần mềm thay đổi theo thời gian, ghi ngày cập nhật.
- Viết cho người không chuyên: tránh thuật ngữ, giải thích nếu bắt buộc dùng.

## Bước tiếp theo

→ `cntt-bao-cao-loi` nếu nguyên nhân là lỗi phần mềm cần đội phát triển sửa, hoặc `cntt-tai-lieu-ky-thuat` để đưa cách xử lý vào tài liệu chung.

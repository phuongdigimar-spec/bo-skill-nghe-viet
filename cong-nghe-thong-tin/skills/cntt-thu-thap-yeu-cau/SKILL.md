---
name: cntt-thu-thap-yeu-cau
description: 'Giúp BA và PM lấy yêu cầu từ khách hàng hoặc phòng ban: chuẩn bị bộ câu hỏi phỏng vấn, đọc tài liệu khách gửi để tìm chỗ mơ hồ và mâu thuẫn, lập danh sách bên liên quan, ghi biên bản họp yêu cầu, tổng hợp thành tài liệu yêu cầu nghiệp vụ có phạm vi trong và ngoài. Dùng khi người dùng nói "khách gửi yêu cầu sơ sài", "chuẩn bị họp lấy yêu cầu", "viết BRD", "khách muốn làm app giống X", "phòng kế toán nhờ làm phần mềm", "tóm tắt cuộc họp với khách". Chủ động dùng khi yêu cầu còn mơ hồ trước khi ước lượng.'
---

# Thu thập và làm rõ yêu cầu

Yêu cầu mơ hồ là nguồn gốc của trễ hạn, tranh cãi nghiệm thu và làm lại. Một giờ hỏi kỹ lúc đầu đỡ cả tuần sửa sau này. Skill này biến "khách muốn một cái app" thành danh sách yêu cầu có thể ước lượng và nghiệm thu.

## Đầu vào cần hỏi

- Tài liệu khách gửi (email, file, ảnh màn hình, biên bản cũ). Nhớ che dữ liệu cá nhân theo `cntt-bao-mat-du-lieu`.
- Ai là người dùng, ai là người ra quyết định, ai là người nghiệm thu.
- Mục tiêu kinh doanh: vấn đề gì đang tốn tiền, tốn thời gian, hay mất khách.
- Hạn, ngân sách, hệ thống hiện có cần tích hợp.

## Quy trình

1. **Đọc tài liệu và đánh dấu:** câu mơ hồ ("nhanh", "dễ dùng", "giống Shopee"), mâu thuẫn, thiếu luồng ngoại lệ, thiếu quy tắc nghiệp vụ.
2. **Lập bản đồ bên liên quan:** tên vai trò, quyền lợi, mức ảnh hưởng, kênh liên lạc.
3. **Soạn bộ câu hỏi** theo nhóm: mục tiêu, người dùng, luồng chính, ngoại lệ, dữ liệu, tích hợp, phi chức năng (hiệu năng, bảo mật, số người dùng đồng thời), báo cáo, vận hành sau bàn giao.
4. **Sau buổi họp:** ghi biên bản, chốt câu hỏi còn mở, gửi khách xác nhận bằng văn bản.
5. **Tổng hợp** thành tài liệu yêu cầu nghiệp vụ.

## Mẫu câu hỏi hay bị quên

- Khi thao tác thất bại (mất mạng, hết hàng, sai dữ liệu) thì hệ thống xử lý thế nào?
- Ai được xem, ai được sửa, ai được xóa? Có cần lưu lịch sử thay đổi?
- Dữ liệu cũ có cần chuyển sang không? Định dạng gì, bao nhiêu bản ghi?
- "Giống app X" là giống phần nào cụ thể? Phần nào không cần?
- Thế nào thì được coi là xong và nghiệm thu?

## Khung kết quả

```markdown
# Yêu cầu nghiệp vụ: <tên> | Phiên bản <x> | Ngày <…>
1. Bối cảnh và mục tiêu (đo được nếu có thể)
2. Bên liên quan và người duyệt
3. Phạm vi TRONG: danh sách tính năng, mỗi dòng một mã (BR-01…)
4. Phạm vi NGOÀI: những gì không làm ở giai đoạn này
5. Quy tắc nghiệp vụ
6. Yêu cầu phi chức năng
7. Giả định và ràng buộc
8. Câu hỏi còn mở | Người trả lời | Hạn
```

## Nguyên tắc

- Ghi đúng lời khách, phần suy luận của BA đánh dấu riêng là "đề xuất".
- Không tự điền quy tắc nghiệp vụ khách chưa nói. Ghi vào câu hỏi mở.
- Mục "Phạm vi ngoài" quan trọng ngang "Phạm vi trong", vì nó bảo vệ team khỏi việc phát sinh không tính tiền.

## Bước tiếp theo

→ `cntt-viet-user-story` để chia yêu cầu thành các story có tiêu chí nghiệm thu, sẵn sàng ước lượng.

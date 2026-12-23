---
name: cntt-quan-ly-thay-doi
description: 'Xử lý yêu cầu thay đổi phạm vi trong dự án phần mềm: ghi nhận change request, phân tích ảnh hưởng đến chi phí, tiến độ, chất lượng và các tính năng khác, đưa phương án cho khách chọn, soạn phiếu thay đổi để ký duyệt, trả lời khách khéo khi họ muốn thêm việc miễn phí. Dùng khi người dùng nói "khách muốn thêm tính năng", "khách đổi yêu cầu giữa sprint", "cái này có tính phí không", "viết change request", "khách bảo cái này đáng lẽ phải có sẵn", "scope creep".'
---

# Quản lý thay đổi phạm vi

Thay đổi là bình thường. Thay đổi không được ghi nhận mới là vấn đề: dự án trễ dần, lỗ dần, và đến lúc nghiệm thu thì hai bên nhớ khác nhau. Skill này giúp nói "có" với khách mà vẫn bảo vệ được team.

## Đầu vào cần hỏi

- Nội dung khách yêu cầu (nguyên văn email hoặc tin nhắn, đã che dữ liệu không cần thiết).
- Phạm vi đã ký: tài liệu yêu cầu, đặc tả, hợp đồng, phụ lục.
- Mô hình hợp đồng (fixed price hay T&M) và quy trình thay đổi đã thỏa thuận (nếu có).
- Tình trạng hiện tại: sprint đang chạy, mốc sắp tới.

## Quy trình

1. **Phân loại:** đây là lỗi (hệ thống làm sai so với đặc tả đã duyệt), làm rõ (đặc tả mơ hồ, cần thống nhất cách hiểu) hay thay đổi (yêu cầu mới hoặc khác so với đã duyệt). Đối chiếu với tài liệu, trích dẫn mục cụ thể.
2. **Phân tích ảnh hưởng:** công sức thêm (dùng `cntt-uoc-luong-bao-gia`), ảnh hưởng tiến độ, tính năng nào bị lùi, rủi ro kỹ thuật, ảnh hưởng đến kiểm thử và tài liệu.
3. **Đưa phương án:** thường có ba hướng. Làm thêm và tăng chi phí hoặc thời gian. Đổi lấy một tính năng chưa làm có công sức tương đương. Để sang giai đoạn sau.
4. **Ghi phiếu và chờ duyệt bằng văn bản** trước khi làm.
5. **Cập nhật** backlog, kế hoạch, tài liệu, RAID log.

## Khung phiếu thay đổi

```markdown
# Yêu cầu thay đổi CR-<số> | Ngày <…>
Người yêu cầu: <vai trò> | Mức ưu tiên khách đề xuất: …
Mô tả thay đổi: …
Lý do / giá trị kinh doanh: …
So với phạm vi đã duyệt: <trích mục tài liệu> → thay đổi / bổ sung
Ảnh hưởng: công sức <…> ngày công | tiến độ <…> | tính năng bị ảnh hưởng <…> | rủi ro <…>
Phương án: A … | B … | C …
Đề xuất của team: …
Quyết định: ☐ Duyệt phương án … ☐ Từ chối ☐ Hoãn | Người duyệt, ngày
```

## Mẫu trả lời khách

```
Cảm ơn anh/chị đã góp ý. Bên em đã đối chiếu với tài liệu đặc tả phiên bản <x> (mục <…>):
nội dung này chưa nằm trong phạm vi đã thống nhất.
Bên em đề xuất các phương án sau: …
Anh/chị chọn giúp phương án phù hợp, bên em sẽ cập nhật kế hoạch ngay sau khi có xác nhận.
```

## Nguyên tắc

- Không đồng ý miệng rồi làm. Thay đổi nhỏ cũng ghi lại, vì nhiều thay đổi nhỏ cộng lại thành lớn.
- Không tự kết luận tính phí hay không thay PM và người phụ trách hợp đồng.
- Nếu thực sự là lỗi của team so với đặc tả, nhận và sửa, không biến lỗi thành change request.
- Điều khoản hợp đồng, phạt, nghiệm thu: hỏi pháp chế khi có tranh chấp.

## Bước tiếp theo

→ `cntt-bao-cao-tien-do` để đưa thay đổi đã duyệt vào báo cáo và cập nhật mốc.

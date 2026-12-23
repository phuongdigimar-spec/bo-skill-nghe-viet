---
name: hocthuat-chon-de-tai
description: 'Giúp chọn và thu hẹp đề tài khóa luận, luận văn, luận án hoặc bài báo: từ mối quan tâm ban đầu đến câu hỏi nghiên cứu cụ thể, kiểm tra tính mới, tính khả thi về dữ liệu, thời gian, kỹ năng, và sự phù hợp với ngành. Dùng khi người dùng nói "em chưa biết chọn đề tài gì", "đề tài này rộng quá", "gợi ý vài hướng nghiên cứu về chuyển đổi số", "đề tài này đã có ai làm chưa", "làm sao để đề tài được duyệt". Chủ động dùng khi tên đề tài còn quá chung chung.'
---

# Chọn và thu hẹp đề tài

Đề tài quá rộng là nguyên nhân phổ biến khiến luận văn trễ hạn. Một câu hỏi nghiên cứu rõ ràng, có dữ liệu để trả lời, giúp mọi chương sau dễ viết hơn.

## Đầu vào cần hỏi

1. Mối quan tâm ban đầu, ngành, cấp độ (khóa luận, luận văn, luận án, bài báo).
2. Thời gian còn lại, khả năng tiếp cận dữ liệu (có quen doanh nghiệp, trường, bệnh viện nào không).
3. Kỹ năng phương pháp: định lượng, định tính, phần mềm đã biết.
4. Định hướng của khoa hoặc người hướng dẫn, danh mục đề tài gợi ý (nếu có).

## Quy trình

1. **Từ chủ đề đến vấn đề.** Hỏi: điều gì đang chưa rõ, mâu thuẫn hoặc đáng lo trong chủ đề này? Ai quan tâm đến câu trả lời?
2. **Thu hẹp theo 4 trục:** đối tượng (ai), bối cảnh (ở đâu, ngành nào), thời gian, khía cạnh (biến hoặc hiện tượng nào).
3. **Viết thành câu hỏi nghiên cứu.** Mỗi đề tài 1 câu hỏi chính, 2–4 câu hỏi phụ.
4. **Kiểm tra tính mới.** Gợi ý từ khóa tiếng Việt và tiếng Anh để người dùng tự tìm trên cơ sở dữ liệu học thuật. Claude không khẳng định "chưa ai làm" vì không thể quét hết tài liệu.
5. **Kiểm tra khả thi** bằng bảng dưới.

## Khung kết quả

```
Đề tài đề xuất: …
Câu hỏi chính: …
Câu hỏi phụ: 1) … 2) …
Đối tượng / phạm vi: …
Hướng tiếp cận dự kiến: định lượng / định tính / hỗn hợp

| Tiêu chí khả thi | Đánh giá | Ghi chú |
|---|---|---|
| Có dữ liệu tiếp cận được | Có / Chưa chắc / Không | |
| Vừa thời gian | | |
| Vừa kỹ năng hiện có | | |
| Đóng góp (lý thuyết hoặc thực tiễn) | | |
| Rủi ro đạo đức | | |
Từ khóa tìm tài liệu: VI: … | EN: …
```

Đưa 2–3 phương án để người dùng chọn, mỗi phương án nêu ưu nhược điểm. Quyết định cuối thuộc về người dùng và người hướng dẫn.

## Nguyên tắc

- Không chọn đề tài thay người dùng. Đề tài phải là thứ họ đủ hứng thú để làm nhiều tháng.
- Không bịa "khoảng trống nghiên cứu". Khoảng trống phải được chứng minh bằng tổng quan tài liệu thật.
- Tránh đề tài cần dữ liệu nhạy cảm khi chưa có đường xin phép.

## Bước tiếp theo

→ `hocthuat-tong-quan-tai-lieu` để xác nhận khoảng trống nghiên cứu bằng tài liệu thật.

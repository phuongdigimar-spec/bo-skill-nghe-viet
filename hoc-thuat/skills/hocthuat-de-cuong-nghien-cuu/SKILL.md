---
name: hocthuat-de-cuong-nghien-cuu
description: 'Hỗ trợ xây dựng đề cương nghiên cứu cho khóa luận, luận văn, luận án, đề tài cấp cơ sở: tính cấp thiết, mục tiêu, câu hỏi, giả thuyết, đối tượng và phạm vi, phương pháp, khung lý thuyết, dự kiến đóng góp, kết cấu chương, kế hoạch. Dùng khi người dùng nói "làm đề cương luận văn", "viết thuyết minh đề tài", "mục tiêu nghiên cứu viết sao cho đúng", "đề cương bị thầy trả về", "góp ý đề cương của em". Người dùng tự viết, Claude dựng khung và góp ý.'
---

# Đề cương nghiên cứu

Đề cương là bản hợp đồng giữa người nghiên cứu và hội đồng. Mục tiêu, câu hỏi và phương pháp khớp nhau thì phần còn lại đi đúng hướng. Lệch nhau thì phải sửa cả luận văn.

## Đầu vào cần hỏi

1. Đọc `ho-so-nghien-cuu.md`. Lấy mẫu đề cương của trường hoặc khoa, vì mỗi nơi có cấu trúc riêng.
2. Đề tài và câu hỏi nghiên cứu (nếu chưa có, chạy `hocthuat-chon-de-tai`).
3. Bản nháp hiện có và góp ý của người hướng dẫn (nếu có).

## Khung đề cương phổ biến (thay bằng mẫu của trường nếu có)

```
1. Tính cấp thiết: vấn đề thực tiễn + khoảng trống nghiên cứu (có trích dẫn thật)
2. Tổng quan tình hình nghiên cứu: các hướng chính, kết quả, hạn chế
3. Mục tiêu: 1 mục tiêu chung + 2–4 mục tiêu cụ thể (động từ đo được)
4. Câu hỏi nghiên cứu / giả thuyết
5. Đối tượng và phạm vi: nội dung, không gian, thời gian
6. Phương pháp: thiết kế, mẫu, công cụ, thu thập, phân tích
7. Đóng góp dự kiến: lý thuyết, thực tiễn
8. Kết cấu dự kiến các chương
9. Kế hoạch thực hiện
10. Tài liệu tham khảo
```

## Kiểm tra sự nhất quán

Lập bảng nối từng mục tiêu với câu hỏi, giả thuyết, dữ liệu, cách phân tích và chương trình bày. Ô nào trống là chỗ đề cương bị hở.

```
| Mục tiêu cụ thể | Câu hỏi | Giả thuyết | Dữ liệu | Phân tích | Chương |
|---|---|---|---|---|---|
| MT1 | CH1 | H1, H2 | Khảo sát n = [cần xác nhận] | Hồi quy | Ch.4 |
```

## Lỗi hay gặp để góp ý

- Mục tiêu dùng động từ mơ hồ ("tìm hiểu", "nghiên cứu về") thay vì "xác định", "đo lường", "đánh giá", "đề xuất".
- Tính cấp thiết chỉ nêu thực tiễn, thiếu khoảng trống học thuật.
- Phạm vi quá rộng so với cỡ mẫu khả thi.
- Phương pháp không trả lời được câu hỏi (hỏi "tại sao" nhưng chỉ có thống kê mô tả).
- Tài liệu cũ hoặc chưa kiểm tra tồn tại.

## Nguyên tắc

- Claude dựng khung, đặt câu hỏi, chỉ ra chỗ hở. Người dùng tự viết nội dung (xem `hocthuat-liem-chinh-hoc-thuat`).
- Không bịa số liệu cho phần tính cấp thiết. Ghi `[cần nguồn]`.
- Cỡ mẫu, thời gian không đoán. Hỏi hoặc ghi `[cần xác nhận]`.

## Bước tiếp theo

→ `hocthuat-ke-hoach-tien-do` để chia đề cương thành mốc việc cụ thể, hoặc `hocthuat-viet-phuong-phap` để làm chắc phần phương pháp.

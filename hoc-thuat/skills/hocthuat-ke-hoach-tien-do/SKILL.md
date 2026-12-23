---
name: hocthuat-ke-hoach-tien-do
description: 'Lập kế hoạch và theo dõi tiến độ làm khóa luận, luận văn, luận án hoặc bài báo: chia việc theo mốc của trường, tính ngược từ hạn nộp, dự phòng thời gian, lịch gặp người hướng dẫn, báo cáo tiến độ định kỳ, xử lý khi bị trễ. Dùng khi người dùng nói "còn 3 tháng nữa nộp luận văn", "lập kế hoạch viết luận án", "em đang bị trễ tiến độ", "báo cáo tiến độ cho thầy hướng dẫn", "vừa đi làm vừa viết luận văn", "chia việc nhóm nghiên cứu".'
---

# Kế hoạch tiến độ nghiên cứu

Luận văn hiếm khi trễ vì một việc lớn. Nó trễ vì nhiều việc nhỏ bị đánh giá thấp: chờ duyệt, chờ phiếu khảo sát, chờ người hướng dẫn đọc. Kế hoạch tính ngược từ hạn nộp giúp thấy sớm chỗ nghẽn.

## Đầu vào cần hỏi

1. Các mốc cứng của trường: nộp đề cương, báo cáo giữa kỳ, nộp bản thảo, kiểm tra trùng lặp, bảo vệ. Lấy từ thông báo của trường, không đoán.
2. Hiện đang ở bước nào, phần nào đã xong.
3. Số giờ mỗi tuần dành được, giai đoạn bận (công việc, thi cử).
4. Lịch gặp người hướng dẫn, thời gian thường cần để họ đọc và phản hồi (hỏi người dùng).

## Quy trình

1. Liệt kê các gói việc: tổng quan, công cụ, thu thập, phân tích, viết từng chương, sửa, định dạng, danh mục, slide.
2. Người dùng ước lượng thời gian từng gói. Claude gợi ý cộng dự phòng cho các việc phụ thuộc người khác (duyệt, thu dữ liệu, phản hồi).
3. Tính ngược từ hạn nộp, đặt hạn nội bộ sớm hơn hạn trường.
4. Đánh dấu đường găng: việc trễ sẽ kéo trễ tất cả.

## Khung kế hoạch

```
Hạn trường: <ngày>  Hạn nội bộ: <ngày>
| Tuần | Gói việc | Sản phẩm cuối tuần | Phụ thuộc | Trạng thái |
|---|---|---|---|---|
| 1 | Hoàn thiện bảng hỏi | Bảng hỏi bản thử | Góp ý của GVHD | |
```

## Báo cáo tiến độ gửi người hướng dẫn

```
Kính gửi thầy/cô,
Tuần qua em đã: …
Vướng mắc cần thầy/cô góp ý: …
Kế hoạch tuần tới: …
Tiến độ so với kế hoạch: đúng / trễ __ tuần, cách bù: …
```

## Khi bị trễ

- Xác định việc đang nghẽn và nguyên nhân.
- Cắt phạm vi trước khi cắt chất lượng: bỏ phần mở rộng không bắt buộc, giữ phần trả lời câu hỏi chính. Bàn với người hướng dẫn trước khi thay đổi.
- Báo sớm cho người hướng dẫn. Xin gia hạn (nếu cần) theo đúng thủ tục của trường.
- Không rút ngắn bằng cách bịa dữ liệu hay nhờ người viết hộ.

## Bước tiếp theo

→ Quay về skill của gói việc đang làm, ví dụ `hocthuat-tong-quan-tai-lieu` hoặc `hocthuat-thiet-ke-bang-hoi`.

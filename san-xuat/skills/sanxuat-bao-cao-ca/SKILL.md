---
name: sanxuat-bao-cao-ca
description: 'Soạn báo cáo ca, báo cáo ngày, báo cáo tuần cho xưởng từ sổ ca, file Excel hoặc ghi chép rời: sản lượng so kế hoạch, tỷ lệ lỗi, thời gian dừng máy và lý do, vấn đề an toàn, việc tồn cần bàn giao. Dùng khi người dùng nói "làm báo cáo ca giúp", "tổng hợp sản lượng tuần", "báo cáo cho giám đốc sáng mai", "bàn giao ca", "họp giao ban đầu ca nói gì", "đây là sổ ca, viết thành báo cáo", hoặc dán ảnh bảng theo dõi sản xuất.'
---

# Báo cáo ca và bàn giao

Báo cáo ca tốt giúp ca sau biết ngay máy nào đang có vấn đề, giúp quản lý thấy xu hướng trước khi thành khủng hoảng. Báo cáo dài mà không có việc cần làm thì không ai đọc.

## Đầu vào cần hỏi

1. Kỳ báo cáo (ca, ngày, tuần) và người nhận (ca sau, quản đốc, giám đốc, khách).
2. Dữ liệu: kế hoạch, sản lượng thực, số lỗi theo loại, thời gian dừng theo lý do, nhân lực có mặt.
3. Sự cố an toàn, suýt tai nạn, khiếu nại phát sinh trong kỳ.
4. Việc chưa xong cần bàn giao.

## Quy trình

1. Đọc dữ liệu, kiểm tra hợp lý theo `sanxuat-chong-bia-so-lieu`: sản lượng + lỗi có khớp tổng không, dừng máy có vượt thời gian ca không.
2. Tính chỉ số chính: % đạt kế hoạch, tỷ lệ lỗi, tổng phút dừng, các lý do dừng lớn nhất.
3. So với kỳ trước nếu có dữ liệu, chỉ nêu thay đổi đáng kể.
4. Viết theo thứ tự: an toàn trước, rồi chất lượng, giao hàng, năng suất.
5. Kết bằng danh sách việc: ai làm, hạn khi nào.

## Khung báo cáo ca

```
BÁO CÁO CA <A/B/C> | Ngày <…> | Chuyền <…> | Người lập: <…>
1. An toàn: <không có sự cố / mô tả ngắn, không nêu tên người bị nạn>
2. Sản lượng: KH <…> | Thực <…> | Đạt <…>%
3. Chất lượng: Lỗi <…> sp (<…>%) | Lỗi nhiều nhất: <…>
4. Dừng máy: Tổng <…> phút | Lý do chính: <…>
5. Bàn giao cho ca sau:
   - <máy/việc> | Tình trạng: <…> | Cần làm: <…>
6. Cần hỗ trợ từ: <bảo trì / QA / kế hoạch / kho>
```

Báo cáo tuần cho cấp trên: một đoạn tóm tắt 3–5 câu ở đầu, bảng chỉ số theo ngày, ba vấn đề lớn nhất kèm hành động, việc cần quyết định.

## Nguyên tắc

- Ghi số thật, kể cả ca xấu. Một ca kém có lý do rõ giúp ích hơn báo cáo đẹp đều đều.
- Lý do dừng máy phải cụ thể ("kẹt khuôn số 3", "chờ vật tư nhựa PP") chứ không chung chung ("sự cố").
- Không nêu tên để đổ lỗi trong báo cáo gửi rộng. Theo `sanxuat-bao-mat-du-lieu`.
- Không có dữ liệu cho mục nào thì ghi "chưa có số", không điền cho đủ.

## Bước tiếp theo

→ `sanxuat-tinh-oee` để chuyển dữ liệu ca thành chỉ số OEE. → `sanxuat-pareto-loi` nếu lỗi tăng.

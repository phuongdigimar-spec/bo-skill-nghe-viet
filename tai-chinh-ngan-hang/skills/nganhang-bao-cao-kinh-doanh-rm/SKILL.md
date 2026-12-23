---
name: nganhang-bao-cao-kinh-doanh-rm
description: 'Làm báo cáo kinh doanh tuần, tháng cho RM và trưởng nhóm: dư nợ, huy động, số khách mới, hồ sơ đang xử lý, tỷ lệ chuyển đổi theo phễu, nợ quá hạn, so với chỉ tiêu, nguyên nhân chênh lệch và kế hoạch tuần tới. Dùng khi người dùng gửi file số liệu và nói "làm báo cáo tuần cho sếp", "tháng này đạt bao nhiêu % chỉ tiêu", "phân tích vì sao dư nợ giảm", "báo cáo phễu hồ sơ vay", "tổng hợp kết quả cả nhóm", "chuẩn bị họp giao ban".'
---

# Báo cáo kinh doanh RM

Báo cáo tốt không chỉ chép số mà trả lời ba câu: đang ở đâu so với chỉ tiêu, vì sao, tuần tới làm gì. Skill này giúp làm nhanh và đúng số.

## Đầu vào

- File số liệu xuất từ hệ thống hoặc bảng theo dõi của RM. Dùng mã khách, không cần họ tên (xem `nganhang-bao-mat-du-lieu-khach-hang`).
- Chỉ tiêu kỳ (giao từ cấp trên), số kỳ trước để so sánh.
- Danh sách hồ sơ đang xử lý và trạng thái.

## Các chỉ tiêu thường dùng

| Nhóm | Chỉ tiêu | Cách tính |
|---|---|---|
| Quy mô | Dư nợ cuối kỳ, huy động cuối kỳ | Từ hệ thống |
| Tăng trưởng | Tăng ròng so với đầu kỳ | Cuối kỳ − đầu kỳ |
| Hoàn thành | % chỉ tiêu | Thực hiện ÷ chỉ tiêu × 100 |
| Phễu | Tiếp nhận → nộp đủ hồ sơ → trình → duyệt → giải ngân | Tỷ lệ chuyển đổi từng bước |
| Chất lượng | Dư nợ quá hạn, tỷ lệ quá hạn | Theo cách phân loại của đơn vị |
| Khách | Khách mới, khách rời đi | Từ danh sách |

## Quy trình

1. Đọc file, kiểm tra cột thiếu, dòng trùng, số âm bất thường. Báo lại trước khi tính.
2. Tính chỉ tiêu, so với chỉ tiêu giao và kỳ trước.
3. Tìm nguyên nhân chênh lệch lớn: khoản tất toán lớn, hồ sơ bị trả về ở bước nào, khách đáo hạn không tái tục. Chỉ nêu nguyên nhân có dữ liệu, còn lại ghi "cần kiểm tra".
4. Đề xuất kế hoạch tuần tới gắn với nguyên nhân.

## Khung báo cáo

```markdown
# Báo cáo kinh doanh <RM/nhóm>, kỳ ...
## 1. Kết quả chính
| Chỉ tiêu | Kế hoạch | Thực hiện | % | So kỳ trước |
## 2. Phễu hồ sơ
| Bước | Số hồ sơ | Tỷ lệ chuyển đổi | Lý do rơi chính |
## 3. Chất lượng danh mục
Quá hạn, khách cảnh báo sớm (mã KH, lý do)
## 4. Nguyên nhân chênh lệch (có dữ liệu)
## 5. Kế hoạch tuần/tháng tới
| Việc | Khách liên quan | Kết quả kỳ vọng | Hạn |
```

## Nguyên tắc

- Số lấy từ file, ghi nguồn và ngày xuất dữ liệu. Áp dụng `nganhang-chong-bia-so-lieu`.
- Không đẩy chỉ tiêu bằng cách gợi ý hạ chuẩn thẩm định hay ép khách dùng sản phẩm không cần.

## Bước tiếp theo

→ `nganhang-cham-soc-danh-muc-khach-hang` để chuyển kế hoạch tuần tới thành lịch liên hệ khách cụ thể.

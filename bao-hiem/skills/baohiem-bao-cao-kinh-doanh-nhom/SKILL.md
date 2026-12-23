---
name: baohiem-bao-cao-kinh-doanh-nhom
description: 'Lập báo cáo kinh doanh tuần, tháng cho tư vấn viên và trưởng nhóm bảo hiểm từ file dữ liệu: số cuộc hẹn, buổi tư vấn, hồ sơ nộp, hợp đồng phát hành, phí, tỷ lệ chuyển đổi, hồ sơ bị hoãn hoặc từ chối, tỷ lệ duy trì hợp đồng, hợp đồng hủy trong thời gian cân nhắc, khiếu nại. Dùng khi người dùng nói "làm báo cáo tuần cho nhóm", "tổng hợp kết quả tháng 10", "so với chỉ tiêu thế nào", "vì sao nhóm nhiều hợp đồng mất hiệu lực", "chuẩn bị họp đầu tuần".'
---

# Báo cáo kinh doanh nhóm

Báo cáo chỉ nhìn phí mới dễ khiến cả nhóm chạy theo hợp đồng mới mà bỏ quên hợp đồng cũ. Báo cáo tốt nhìn cả phễu bán hàng lẫn chất lượng: hợp đồng còn hiệu lực bao lâu, có bao nhiêu khiếu nại.

## Đầu vào

- File dữ liệu từ hệ thống hoặc bảng tự theo dõi: thành viên (mã), ngày, hoạt động, hồ sơ, trạng thái, phí.
- Chỉ tiêu kỳ này.
- Kỳ báo cáo và kỳ so sánh.

Dữ liệu dùng mã thành viên và mã khách, không đưa tên khách (xem `baohiem-bao-mat-thong-tin-khach-hang`).

## Chỉ số

| Nhóm | Chỉ số | Công thức |
|---|---|---|
| Hoạt động | Cuộc hẹn, buổi tư vấn | Đếm |
| Phễu | Tỷ lệ hẹn ra tư vấn | buổi tư vấn ÷ cuộc hẹn |
| | Tỷ lệ tư vấn ra hồ sơ | hồ sơ nộp ÷ buổi tư vấn |
| | Tỷ lệ phát hành | hợp đồng phát hành ÷ hồ sơ nộp |
| Kết quả | Phí khai thác mới | Tổng phí năm đầu theo hệ thống |
| | Phí bình quân/hợp đồng | phí ÷ số hợp đồng |
| Chất lượng | Hủy trong thời gian cân nhắc | Đếm và tỷ lệ |
| | Tỷ lệ duy trì | hợp đồng còn hiệu lực sau N tháng ÷ hợp đồng phát hành cùng kỳ (N theo cách doanh nghiệp tính, cần xác nhận) |
| | Hồ sơ hoãn, từ chối | Đếm, lý do |
| | Khiếu nại | Đếm, nhóm lý do |

Mọi số lấy từ file. Số nào tự tính thì ghi công thức. Tỷ lệ tính trên mẫu nhỏ thì ghi rõ cỡ mẫu.

## Khung báo cáo

```markdown
# Báo cáo nhóm <tên> - <kỳ>
## Tóm tắt 3 dòng
## Kết quả so chỉ tiêu
| Chỉ số | Chỉ tiêu | Thực tế | % đạt | Kỳ trước |
## Phễu theo thành viên
| Mã | Hẹn | Tư vấn | Hồ sơ | Phát hành | Phí | Ghi chú |
## Chất lượng
- Hủy trong thời gian cân nhắc: ... (lý do chính)
- Hợp đồng sắp mất hiệu lực cần chăm sóc: ...
- Khiếu nại: ...
## Việc tuần tới
| Việc | Người phụ trách | Hạn |
```

## Đọc số

- Phễu gãy ở đâu thì huấn luyện ở đó: ít hẹn thì xem nguồn khách, tư vấn nhiều mà ít hồ sơ thì xem kỹ năng khai thác.
- Hủy trong thời gian cân nhắc tăng là tín hiệu tư vấn chưa rõ hoặc có áp lực. Rà lại ngay.
- Không xếp hạng công khai làm thành viên ngại báo số thật.

## Bước tiếp theo

→ `baohiem-huan-luyen-nhom` để lên kế hoạch kèm cặp từ điểm gãy trong phễu. → `baohiem-cham-soc-hop-dong` cho danh sách hợp đồng sắp mất hiệu lực.

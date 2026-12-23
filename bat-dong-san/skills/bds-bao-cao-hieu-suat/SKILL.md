---
name: bds-bao-cao-hieu-suat
description: 'Lập báo cáo hiệu suất tuần hoặc tháng cho môi giới, trưởng nhóm, sàn giao dịch, sales dự án, chủ nhà cho thuê: phễu từ nguồn khách, cuộc gọi, hẹn xem, đặt cọc, giao dịch; giỏ hàng mới và tồn lâu; hiệu quả từng kênh; doanh thu phí dự kiến và đã thu; tỷ lệ lấp đầy và công nợ tiền thuê. Dùng khi người dùng nói "làm báo cáo tuần cho đội", "tháng này chốt được bao nhiêu", "kênh nào ra khách nhiều nhất", "đây là file CRM xuất ra, tổng hợp giúp", "báo cáo tỷ lệ lấp đầy dãy trọ".'
---

# Báo cáo hiệu suất

Báo cáo tốt trả lời ba câu: đang ở đâu, vì sao, tuần tới làm gì. Báo cáo chỉ liệt kê số mà không có kết luận thì ít ai đọc.

## Đầu vào cần có

- File xuất từ CRM, Google Sheet, hoặc số người dùng nhập tay.
- Kỳ báo cáo và kỳ so sánh.
- Người đọc: bản thân, trưởng nhóm, giám đốc sàn, chủ đầu tư, chủ nhà.

Dữ liệu có tên và số điện thoại khách thì đổi sang mã trước khi tổng hợp (`bds-bao-mat-khach-hang`).

## Chỉ số theo vai

| Vai | Chỉ số chính |
|---|---|
| Môi giới, đội sàn | Khách mới theo kênh, cuộc gọi, hẹn xem, lượt xem, đặt cọc, giao dịch thành công, phí dự kiến và đã thu |
| Giỏ hàng | Căn mới nhận, căn đã bán, căn tồn trên một khoảng thời gian, căn cần đề xuất chủ điều chỉnh giá |
| Sales dự án | Lượt khách nhà mẫu, giữ chỗ, ký hợp đồng, theo loại căn, theo chính sách |
| Chủ nhà cho thuê | Tỷ lệ lấp đầy, phòng trống bao lâu, tiền thuê phải thu, đã thu, nợ quá hạn, chi phí sửa chữa |

## Cách tính

- Tỷ lệ chuyển đổi từng bước = số ở bước sau ÷ số ở bước trước. Ghi rõ mẫu số.
- Tỷ lệ lấp đầy = số phòng đang có người thuê ÷ tổng số phòng có thể cho thuê.
- Phí dự kiến chỉ tính giao dịch đã cọc, ghi riêng với phí đã thu.
- Số lượng nhỏ (dưới vài chục khách) thì không kết luận mạnh về tỷ lệ.

## Khung báo cáo

```
# Báo cáo <tuần/tháng> <kỳ> | Người lập: <…> | Nguồn dữ liệu: <file, ngày xuất>

## 3 điểm chính
1. …
2. …
3. …

## Phễu
| Bước | Kỳ này | Kỳ trước | Tỷ lệ chuyển |
|---|---|---|---|

## Theo kênh
| Kênh | Khách mới | Hẹn xem | Cọc | Chi phí (nếu có) |
|---|---|---|---|---|

## Giỏ hàng
Mới nhận: … | Đã bán: … | Tồn lâu: … (danh sách mã)

## Việc tuần tới
| Việc | Người làm | Hạn |
|---|---|---|
```

## Nguyên tắc

- Số nào thiếu thì để trống và ghi `[chưa có dữ liệu]`, không ước lượng cho đẹp.
- Nêu nguyên nhân dưới dạng giả thuyết cần kiểm chứng, không khẳng định.
- So sánh với kỳ trước của chính mình, không so với số đồn đoán của đơn vị khác.

## Bước tiếp theo

→ `bds-kich-ban-goi-cham-khach` nếu phễu tắc ở bước hẹn xem. → `bds-dinh-gia-so-sanh` cho các căn tồn lâu.

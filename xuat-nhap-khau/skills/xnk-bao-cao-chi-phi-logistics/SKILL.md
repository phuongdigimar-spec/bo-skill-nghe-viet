---
name: xnk-bao-cao-chi-phi-logistics
description: 'Lập báo cáo tháng hoặc quý cho hoạt động xuất nhập khẩu từ dữ liệu các lô hàng: số lô, sản lượng, chi phí logistics trên mỗi container hoặc mỗi kg, tỷ lệ chi phí trên trị giá hàng, thời gian thông quan, lô trễ, phí phát sinh như lưu container, so sánh forwarder. Dùng khi người dùng nói "làm báo cáo XNK tháng này", "chi phí logistics tăng vì sao", "forwarder nào đang tốt hơn", "tổng hợp phí lưu container cả quý", "báo cáo cho giám đốc về nhập khẩu", "đây là file theo dõi lô hàng, phân tích giúp".'
---

# Báo cáo chi phí và hiệu quả logistics

Chi phí logistics hay bị nhìn từng lô, nên khó thấy xu hướng. Báo cáo tháng giúp trả lời: chi phí trên mỗi đơn vị hàng đang tăng hay giảm, vì cước hay vì phí phát sinh, forwarder nào ổn định.

## Đầu vào cần hỏi

- File theo dõi lô hàng hoặc danh sách hóa đơn phí của kỳ báo cáo.
- Kỳ báo cáo và kỳ so sánh.
- Đơn vị đo chuẩn của doanh nghiệp: mỗi container, mỗi CBM, mỗi kg, hay phần trăm trên trị giá hàng.
- Người đọc báo cáo: giám đốc, kế toán, hay nội bộ phòng XNK.

## Chỉ số gợi ý

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| Số lô, số container, tổng CBM / kg | Đếm, cộng từ file | |
| Chi phí logistics mỗi đơn vị | Tổng chi phí logistics ÷ số đơn vị | Tách cước chặng chính và phí khác |
| Tỷ lệ chi phí logistics trên trị giá hàng | Tổng chi phí logistics ÷ tổng trị giá hàng | Dùng cùng một tỷ giá quy đổi |
| Phí phát sinh | Lưu container, lưu bãi, sửa chứng từ, kiểm hóa | Nên bằng 0, mỗi khoản có nguyên nhân |
| Thời gian thông quan | Từ ngày hàng đến tới ngày thông quan | Lấy trung bình và lô lâu nhất |
| Tỷ lệ lô đúng hạn | Số lô về đúng ngày cam kết ÷ tổng số lô | Định nghĩa "đúng hạn" ghi rõ |
| Theo forwarder | Chi phí, độ trễ, số lỗi chứng từ | So sánh trên tuyến giống nhau |

Không so sánh với "mức trung bình ngành" nếu không có nguồn. Chỉ so với kỳ trước và mục tiêu nội bộ.

## Quy trình

1. Kiểm tra dữ liệu: lô thiếu chi phí, trùng hóa đơn, tiền tệ lẫn lộn, lô chưa đủ chứng từ. Liệt kê trước khi tính.
2. Tính chỉ số, ghi công thức và nguồn theo `xnk-chong-bia-so-lieu`.
3. Tìm nguyên nhân biến động lớn: tách theo tuyến, theo forwarder, theo loại phí.
4. Đề xuất hành động cụ thể, có người phụ trách.

## Khung báo cáo

```markdown
# Báo cáo XNK <kỳ>
## Tóm tắt (3 dòng)
- ...
## Số liệu chính
| Chỉ số | Kỳ này | Kỳ trước | Chênh lệch |
## Phí phát sinh
| Lô | Loại phí | Số tiền | Nguyên nhân | Cách tránh |
## So sánh forwarder (cùng tuyến)
## Vấn đề và đề xuất
| Vấn đề | Đề xuất | Người phụ trách | Hạn |
## Dữ liệu còn thiếu, giả định
```

Tên khách hàng và NCC trong báo cáo gửi rộng nên dùng mã, theo `xnk-bao-mat-du-lieu`.

## Bước tiếp theo

→ `xnk-booking-van-chuyen` để đấu thầu lại cước nếu chi phí tăng. → `xnk-landed-cost` để cập nhật giá vốn mặt hàng chịu ảnh hưởng.

---
name: fnb-bao-cao-doanh-thu
description: 'Làm báo cáo ca, ngày, tuần, tháng cho quán ăn, nhà hàng, quán cà phê, chuỗi nhiều chi nhánh từ file xuất phần mềm bán hàng: doanh thu theo kênh và khung giờ, số hóa đơn, giá trị trung bình mỗi hóa đơn, món bán chạy, food cost thực tế, chi phí lao động, prime cost, so sánh kỳ trước, điểm cần hành động. Dùng khi chủ quán nói "làm báo cáo tháng 10", "doanh thu tuần này sao giảm", "chi nhánh nào kém", "xem số giúp trước buổi họp", "lãi thật tháng này bao nhiêu", hoặc gửi file Excel, CSV doanh thu.'
---

# Báo cáo doanh thu và chi phí

Chủ quán thường nhìn doanh thu mà quên chi phí. Báo cáo tốt trả lời ba câu: bán được bao nhiêu, tốn bao nhiêu để bán, và tuần tới nên làm gì khác. Số nào cũng phải truy được về file gốc.

## Đầu vào cần hỏi

- File xuất từ phần mềm bán hàng: doanh thu theo ngày, giờ, món, kênh, chi nhánh. Hỏi rõ doanh thu đã trừ giảm giá, đã gồm thuế hay chưa.
- Chi phí nguyên liệu: tồn đầu, nhập, tồn cuối (từ `fnb-nhap-hang-ton-kho`).
- Chi phí lao động kỳ đó. Chi phí cố định nếu muốn tính lãi (mặt bằng, điện nước).
- Kỳ so sánh (tuần trước, cùng kỳ tháng trước) và mục tiêu chủ quán đặt.

## Chỉ số chính

```
Giá trị trung bình hóa đơn = doanh thu ÷ số hóa đơn
Food cost thực tế % = (tồn đầu + nhập − tồn cuối) ÷ doanh thu trước thuế
Chi phí lao động % = chi phí lương ÷ doanh thu trước thuế
Prime cost % = food cost % + chi phí lao động %
Doanh thu mỗi chỗ ngồi = doanh thu ÷ số chỗ (nếu có số chỗ)
```

So sánh với mục tiêu của chính quán và với kỳ trước, không so với "chuẩn ngành" không nguồn.

## Quy trình

1. Kiểm tra file: thiếu ngày, trùng hóa đơn, đơn hủy, đơn test. Ghi rõ đã lọc gì.
2. Tính chỉ số theo bảng trên, theo kênh và chi nhánh nếu có.
3. Tìm điểm khác thường: ngày tụt, khung giờ tăng, món đột ngột giảm. Nêu giả thuyết kèm cách kiểm, không kết luận vội.
4. Đề xuất 3 việc cụ thể cho kỳ tới, mỗi việc có người phụ trách và chỉ số theo dõi.

## Khung báo cáo

```
BÁO CÁO <kỳ> | Chi nhánh: <...> | Nguồn: <file, ngày xuất>
1. Tóm tắt 3 dòng: doanh thu, prime cost, điều quan trọng nhất
2. Bảng chỉ số: kỳ này | kỳ trước | chênh lệch | mục tiêu
3. Doanh thu theo kênh, theo khung giờ, theo thứ
4. Top món bán chạy, món tụt mạnh
5. Food cost thực tế so với lý thuyết (nếu có)
6. Điểm bất thường và giả thuyết
7. Ba việc cho kỳ tới: việc | người | chỉ số | hạn
Giả định và dữ liệu thiếu: <...>
```

## Nguyên tắc

- Nhãn nguồn cho mọi số theo `fnb-chong-bia-so-lieu`. Thiếu số thì để trống có ghi chú.
- Báo cáo không cần tên khách, SĐT. Bỏ trước khi xử lý.
- Báo cáo quản trị không thay báo cáo thuế, kế toán. Số liệu nộp cơ quan thuế do kế toán phụ trách.

## Bước tiếp theo

→ `fnb-thiet-ke-menu` nếu vấn đề nằm ở cơ cấu món. → `fnb-xep-ca-chi-phi-lao-dong` nếu chi phí lao động vượt mục tiêu.

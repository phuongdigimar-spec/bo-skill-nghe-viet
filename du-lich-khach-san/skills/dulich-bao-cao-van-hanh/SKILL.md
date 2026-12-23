---
name: dulich-bao-cao-van-hanh
description: 'Làm báo cáo tuần, tháng, mùa cho công ty lữ hành và cơ sở lưu trú: số đoàn, số khách, doanh thu và lãi gộp theo tour, tỷ lệ chốt của sales, khiếu nại; công suất phòng, ADR, RevPAR, doanh thu theo kênh, điểm review, chi phí hoa hồng; so sánh kỳ trước, điểm bất thường, việc cần làm. Dùng khi quản lý nói "làm báo cáo tháng 10", "mùa hè này lãi bao nhiêu", "kênh nào mang khách nhiều nhất", "điểm review giảm vì sao", "chuẩn bị số cho cuộc họp", hoặc gửi file từ PMS, phần mềm tour, bảng tính sales.'
---

# Báo cáo vận hành

Báo cáo tốt trả lời ba câu: đã bán được gì, lãi thật bao nhiêu, kỳ tới cần làm gì khác. Doanh thu cao mà lãi gộp thấp, hay công suất cao mà RevPAR giảm, chỉ hiện ra khi đặt các con số cạnh nhau.

## Đầu vào cần hỏi

- File gốc: danh sách tour và đoàn, quyết toán, file sales (lượt hỏi, báo giá, chốt), file PMS (đêm phòng, doanh thu, kênh), danh sách review và khiếu nại.
- Kỳ báo cáo, kỳ so sánh, mục tiêu do quản lý đặt.
- Doanh thu tính trước hay sau hoa hồng, đã gồm thuế chưa.

## Chỉ số gợi ý

**Lữ hành**
```
Lãi gộp tour = doanh thu tour − chi phí thực tế (theo quyết toán)
Tỷ lệ chốt = số đặt chỗ ÷ số lượt hỏi hoặc báo giá
Giá trị bình quân mỗi khách = doanh thu ÷ số khách
```
**Lưu trú**
```
Công suất, ADR, RevPAR (tính bằng script của dulich-doanh-thu-phong)
Tỷ trọng kênh = đêm phòng theo kênh ÷ tổng đêm phòng
Chi phí hoa hồng = Σ doanh thu kênh × % hoa hồng theo hợp đồng
```
**Chung:** số khiếu nại, điểm review trung bình theo kênh, chủ đề review lặp lại.

## Quy trình

1. Kiểm dữ liệu: thiếu kỳ, trùng, đơn hủy, đơn thử. Ghi đã lọc gì.
2. Tính chỉ số, tách theo tour, kênh, loại phòng nếu dữ liệu có.
3. Tìm điểm bất thường, nêu giả thuyết kèm cách kiểm tra, không kết luận vội.
4. Đề xuất 3 việc cho kỳ tới, có người phụ trách và chỉ số theo dõi.

## Khung báo cáo

```
BÁO CÁO <kỳ> | Đơn vị: <...> | Nguồn: <file, ngày xuất>
1. Tóm tắt 3 dòng
2. Bảng chỉ số: kỳ này | kỳ trước | chênh | mục tiêu
3. Lữ hành: tour theo lãi gộp, tỷ lệ chốt theo sales, khiếu nại
4. Lưu trú: công suất, ADR, RevPAR theo ngày trong tuần, theo kênh
5. Khách nói gì: chủ đề review, khiếu nại nổi bật
6. Điểm bất thường và giả thuyết
7. Ba việc cho kỳ tới: việc | người | chỉ số | hạn
Giả định và dữ liệu thiếu: <...>
```

## Nguyên tắc

- Mọi số có nguồn theo `dulich-chong-bia-thong-tin`. Thiếu thì để trống có ghi chú.
- Báo cáo không cần tên, giấy tờ khách. Bỏ trước khi xử lý (xem `dulich-bao-mat-du-lieu-khach`).
- Đánh giá hiệu quả từng nhân viên sales là thông tin riêng, gửi cho đúng người.
- Báo cáo quản trị không thay báo cáo thuế, kế toán.

## Bước tiếp theo

→ `dulich-doanh-thu-phong` nếu cần chỉnh giá phòng. → `dulich-thiet-ke-lich-trinh` nếu tour lãi thấp cần thiết kế lại.

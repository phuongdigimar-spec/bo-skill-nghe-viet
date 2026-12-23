---
name: ketoan-lich-han-nop
description: Lập lịch hạn nộp tờ khai thuế, nộp tiền thuế, báo cáo tình hình sử dụng hóa đơn (nếu có), báo cáo tài chính, quyết toán thuế, đóng bảo hiểm cho doanh nghiệp nhỏ và hộ kinh doanh theo kỳ khai đã đăng ký, kèm việc chuẩn bị trước mỗi hạn. Dùng khi người dùng hỏi "tháng này phải nộp gì", "lịch khai thuế cả năm", "hạn quyết toán là khi nào", "sắp đến hạn nộp chưa", "nhắc giúp các mốc thuế cho khách hàng dịch vụ". Luôn nhắc đối chiếu lịch chính thức của cơ quan thuế.
---

# Lịch hạn nộp

Trễ hạn là lỗi dễ tránh nhất nhưng vẫn hay gặp, nhất là với kế toán dịch vụ làm cho nhiều khách cùng lúc. Skill này lập lịch theo từng đơn vị, kèm việc phải làm trước mỗi mốc.

## Đầu vào cần hỏi

1. Đọc `ho-so-don-vi.md`: loại hình, phương pháp thuế GTGT, kỳ khai tháng hay quý, năm tài chính, có lao động đóng bảo hiểm không.
2. Các loại thuế và nghĩa vụ đơn vị có: GTGT, TNCN khấu trừ, TNDN, thuế nhà thầu, báo cáo tài chính, bảo hiểm, các khoản khác theo ngành.
3. Khoảng thời gian cần lập lịch (tháng tới, quý tới, cả năm).
4. Kế toán dịch vụ: danh sách khách, mỗi khách một hồ sơ.

## Cách xác định hạn

- **Không tự nêu ngày hạn theo trí nhớ.** Hạn nộp phụ thuộc kỳ khai, loại nghĩa vụ, và có thể thay đổi theo văn bản mới hoặc được gia hạn trong từng năm.
- Hỏi người dùng hạn đang áp dụng, hoặc đề nghị họ tra lịch thuế trên cổng thông tin của cơ quan thuế, thông báo của cơ quan thuế quản lý trực tiếp, văn bản gia hạn nếu có.
- Hạn rơi vào ngày nghỉ, ngày lễ thì cách tính có quy tắc riêng. Ghi chú để người dùng kiểm tra.
- Khi người dùng đã xác nhận một hạn, ghi rõ nguồn vào lịch.

## Khung kết quả

```
# Lịch hạn nộp <đơn vị> - <khoảng thời gian>
| Hạn | Nghĩa vụ | Kỳ | Việc chuẩn bị (bắt đầu từ) | Người làm | Nguồn hạn | Trạng thái |
|---|---|---|---|---|---|---|
| [cần xác nhận] | Tờ khai GTGT | Q4 | Soát hóa đơn từ … | … | chưa tra | Chưa làm |
| … | Nộp tiền thuế | … | Kiểm tra số dư tài khoản | … | … | … |
## Mốc trong 14 ngày tới (ưu tiên)
## Ghi chú: các hạn còn chờ xác nhận nguồn
```

Kế toán dịch vụ: thêm cột "Khách hàng", sắp theo hạn, mỗi tuần lọc ra các mốc sắp đến.

## Lịch chuẩn bị gợi ý

- Trước hạn khoảng 7–10 ngày: chốt hóa đơn, đối chiếu ngân hàng, soát đầu vào.
- Trước hạn 3–5 ngày: lập số nháp, gửi chủ doanh nghiệp duyệt.
- Trước hạn 1–2 ngày: nộp tờ khai, nộp tiền, lưu thông báo chấp nhận.

Khoảng ngày trên là gợi ý làm việc, người dùng tự điều chỉnh.

## Nguyên tắc

- Mọi hạn trong lịch phải có cột nguồn. Chưa tra thì ghi `[cần xác nhận]`, không điền ngày đoán.
- Nhắc người dùng lưu thông báo nộp thành công và giấy nộp tiền làm bằng chứng.
- Có thể đề nghị người dùng đặt nhắc lịch trên điện thoại hay lịch làm việc của họ. Skill không tự tạo nhắc hộ.

## Bước tiếp theo

→ `ketoan-chuan-bi-to-khai` cho mốc gần nhất. → `ketoan-ho-kinh-doanh` nếu đơn vị là hộ kinh doanh.

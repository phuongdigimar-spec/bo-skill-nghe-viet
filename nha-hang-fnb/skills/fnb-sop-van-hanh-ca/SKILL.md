---
name: fnb-sop-van-hanh-ca
description: 'Soạn quy trình chuẩn (SOP) và checklist vận hành ca cho quán ăn, nhà hàng, quán cà phê, bếp trung tâm: mở ca, giao ca, đóng ca, vệ sinh theo khu vực, sổ nhiệt độ, quy trình phục vụ bàn, quy trình pha chế, kiểm két cuối ngày. Dùng khi chủ quán nói "viết checklist mở cửa", "nhân viên hay quên tắt bếp", "chuẩn hóa quy trình phục vụ", "làm SOP cho chi nhánh mới", "bàn giao ca lộn xộn", "lịch vệ sinh tuần", hoặc sau một sự cố cần sửa quy trình.'
---

# SOP và checklist vận hành ca

Quán chạy ổn khi mọi người làm giống nhau mà không cần chủ đứng nhìn. SOP tốt ngắn, dán được lên tường, ai mới vào cũng làm theo được. SOP dài 10 trang thì không ai đọc.

## Đầu vào cần hỏi

- Mô hình, khu vực (bếp nóng, bếp lạnh, quầy bar, sảnh, kho, nhà vệ sinh), giờ mở và đóng, số ca.
- Thiết bị chính cần bật, tắt, vệ sinh. Phần mềm bán hàng, két tiền.
- Sự cố đã xảy ra muốn tránh lặp lại.
- Ai chịu trách nhiệm từng khu vực mỗi ca.

## Quy trình soạn

1. Chia theo thời điểm: trước mở cửa, trong ca, giao ca, đóng cửa. Chia tiếp theo khu vực.
2. Mỗi dòng là một hành động kiểm được: "Ghi nhiệt độ tủ mát số 1 vào sổ" thay vì "Kiểm tra tủ".
3. Gắn người làm và người kiểm. Có ô ký hoặc tick, có giờ.
4. Đưa các điểm an toàn thực phẩm vào checklist (nhiệt độ, nhãn ngày, hàng quá hạn), lấy từ `fnb-an-toan-thuc-pham-di-ung`.
5. Đưa an toàn lao động và phòng cháy: gas, dầu nóng, dao, sàn trơn, lối thoát hiểm. Quy định phòng cháy cụ thể theo hướng dẫn của cơ quan chức năng địa phương.
6. Chạy thử 1 tuần, sửa dòng nào không ai làm được hoặc thừa.

## Khung checklist

```
CHECKLIST [MỞ CA / GIAO CA / ĐÓNG CA] | Khu vực: <...> | Ngày: ___ | Ca: ___
| # | Việc | Chuẩn đạt | Người làm | Giờ | ✓ |
|---|---|---|---|---|---|
| 1 | Bật hệ thống hút khói | Chạy êm, không mùi gas | | | |
Bất thường trong ca: ___________
Ký: người làm ___ | trưởng ca ___
```

## Giao ca và kiểm két

- Bàn giao: món sắp hết, đơn đặt trước, khách đặc biệt (dị ứng, khiếu nại đang xử lý), thiết bị hỏng.
- Kiểm két: tiền mặt, chuyển khoản, thẻ, app, so với báo cáo phần mềm. Chênh lệch ghi lý do, người kiểm ký. Không quy lỗi khi chưa đối chiếu.

## Quy trình phục vụ mẫu

Chào và xếp bàn → đưa menu, hỏi dị ứng → gợi ý món → nhập order, đọc lại → ra món theo thứ tự → hỏi thăm giữa bữa → thanh toán → tiễn khách → dọn bàn chuẩn.

## Nguyên tắc

- Viết câu ngắn, dùng từ nhân viên quen gọi. Thêm ảnh chuẩn nếu có.
- Lưu bản có ngày, mỗi lần sửa ghi phiên bản.

## Bước tiếp theo

→ `fnb-dao-tao-nhan-vien` để huấn luyện theo SOP. → `fnb-xep-ca-chi-phi-lao-dong` để gắn người vào từng ca.

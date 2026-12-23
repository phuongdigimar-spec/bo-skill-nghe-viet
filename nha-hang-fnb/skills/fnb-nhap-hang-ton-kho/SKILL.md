---
name: fnb-nhap-hang-ton-kho
description: 'Quản lý đặt hàng, nhập kho, kiểm kê và hao hụt cho quán ăn, nhà hàng, quán cà phê, bếp trung tâm: tính lượng đặt theo dự báo bán, mức tồn tối thiểu, phiếu kiểm kê cuối ngày hoặc cuối tuần, so sánh tiêu hao thực tế với định lượng, tìm chỗ thất thoát. Dùng khi người dùng nói "mai nên đặt bao nhiêu thịt", "tồn kho lệch", "hàng hủy nhiều quá", "làm phiếu kiểm kê", "nguyên liệu hết giữa ca", "food cost thực tế cao hơn lý thuyết", hoặc gửi file nhập xuất tồn.'
---

# Nhập hàng, tồn kho và hao hụt

Tiền của quán nằm trong tủ lạnh và kho. Đặt thừa thì hủy bỏ, đặt thiếu thì hết món giữa giờ cao điểm. Khoảng chênh giữa food cost lý thuyết (theo công thức) và thực tế (theo kiểm kê) chính là hao hụt, và thường là chỗ lãi bị rò lớn nhất.

## Đầu vào cần hỏi

- Danh mục nguyên liệu, đơn vị tính, hạn dùng, nhà cung cấp, thời gian giao (đặt hôm nay bao giờ có hàng).
- Số bán theo món trong vài tuần gần nhất, theo thứ trong tuần.
- Công thức định lượng (để quy số món ra nguyên liệu).
- Tồn đầu kỳ, nhập trong kỳ, tồn cuối kỳ thực đếm, phiếu hủy.

## Quy trình đặt hàng

1. Dự báo số suất từng món cho những ngày tới, dựa trên cùng thứ các tuần trước. Ghi dịp đặc biệt (lễ, mưa bão, sự kiện gần quán).
2. Quy ra nguyên liệu: số suất × định lượng ÷ tỷ lệ thu hồi.
3. Lượng cần đặt = nhu cầu đến lần giao kế tiếp + tồn an toàn − tồn hiện có. Tồn an toàn do quản lý chọn theo độ rủi ro hết hàng, ghi rõ là lựa chọn của quán.
4. Đồ tươi hạn ngắn: đặt sát, giao nhiều lần. Đồ khô: đặt theo lô nhưng không quá sức chứa kho.

## Kiểm kê và đối chiếu hao hụt

```
Tiêu hao thực tế = tồn đầu + nhập − tồn cuối
Tiêu hao lý thuyết = Σ (số suất bán × định lượng ÷ thu hồi)
Chênh lệch = thực tế − lý thuyết  (dương = hao hụt chưa giải thích)
```

| Nguyên liệu | Đơn vị | Tồn đầu | Nhập | Tồn cuối | Thực tế | Lý thuyết | Chênh | Hủy có phiếu | Chưa giải thích |
|---|---|---|---|---|---|---|---|---|---|

Nguyên nhân hay gặp khi chênh lệch lớn: định lượng thực tế cao hơn card, món tặng hay món làm lại không ghi, hàng nhận thiếu cân, bảo quản sai làm hỏng, ăn nhân viên không ghi, thất thoát. Nêu giả thuyết, đề nghị cách kiểm tra, không kết luận ai có lỗi.

## Phiếu kiểm kê nhanh

- Đếm cùng giờ mỗi kỳ, hai người đếm, theo thứ tự kệ.
- Chỉ đếm nhóm nguyên liệu đắt và hay lệch hằng ngày. Đếm toàn bộ theo tuần hoặc tháng.
- Ghi phiếu hủy ngay khi bỏ hàng: tên, lượng, lý do, người hủy.

## Nguyên tắc

- Số liệu lấy từ phiếu nhập, phần mềm, sổ kiểm kê. Không tự lấp chỗ trống.
- Không dùng hàng quá hạn để giảm hao hụt. An toàn thực phẩm đi trước tiết kiệm (xem `fnb-an-toan-thuc-pham-di-ung`).
- Nghi thất thoát do người: chuyển quản lý xử lý riêng, giữ kín danh tính (xem `fnb-bao-mat-du-lieu`).

## Bước tiếp theo

→ `fnb-kiem-soat-nha-cung-cap` nếu hao hụt do hàng giao thiếu hoặc kém. → `fnb-bao-cao-doanh-thu` để đưa food cost thực tế vào báo cáo tháng.

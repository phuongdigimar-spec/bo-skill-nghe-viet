---
name: hcvp-tai-san-van-phong-pham
description: 'Quản lý tài sản, thiết bị và văn phòng phẩm: sổ tài sản có mã, người sử dụng, vị trí; biên bản bàn giao khi nhân viên vào hoặc nghỉ; kiểm kê định kỳ; định mức và đặt văn phòng phẩm, nước uống, mực in; lịch bảo trì máy lạnh, máy in, xe. Dùng khi người dùng nói "lập sổ tài sản", "kiểm kê cuối năm", "biên bản bàn giao laptop", "tháng này đặt văn phòng phẩm bao nhiêu", "lịch bảo trì điều hòa", "nhân viên nghỉ việc thu hồi thiết bị".'
---

# Tài sản và văn phòng phẩm

Tài sản không có sổ sẽ thất lạc dần, nhất là laptop, điện thoại công ty khi nhân viên nghỉ. Văn phòng phẩm không có định mức thì lúc thiếu lúc thừa. Một sổ đơn giản và lịch kiểm kê giải quyết cả hai.

## Đầu vào cần hỏi

1. Danh sách tài sản hiện có (nếu có), hoặc bắt đầu từ kiểm kê.
2. Ai quản lý, ai được cấp phát.
3. Ngưỡng ghi nhận tài sản cố định theo kế toán đơn vị: hỏi kế toán, không tự đặt.
4. Mức tiêu thụ văn phòng phẩm các tháng trước.

## Sổ tài sản

```
| Mã | Tên, model, số serial | Ngày nhận | Giá trị (theo chứng từ) | Bộ phận / người dùng | Vị trí | Tình trạng | Bảo hành đến | Ghi chú |
```

- Mã gợi ý: `<loại>-<năm>-<số>`, ví dụ `LT-2026-007`. Dán nhãn lên tài sản.
- Giá trị lấy từ hóa đơn. Khấu hao và hạch toán là việc của kế toán.

## Biên bản bàn giao

```
BIÊN BẢN BÀN GIAO TÀI SẢN
Hôm nay <ngày>, tại <đơn vị>
Bên giao: <tên, bộ phận> | Bên nhận: <tên, bộ phận>
| # | Mã | Tên tài sản, serial | Phụ kiện kèm | Tình trạng |
Bên nhận có trách nhiệm bảo quản và sử dụng đúng mục đích công việc.
BÊN GIAO           BÊN NHẬN           XÁC NHẬN HÀNH CHÍNH
```

Khi nhân viên nghỉ: thu hồi theo sổ, kiểm tra tình trạng, phối hợp IT xóa dữ liệu và khóa tài khoản trước khi cấp cho người khác.

## Kiểm kê

1. Chốt ngày kiểm kê, in danh sách từ sổ.
2. Đi từng vị trí, đánh dấu: có, không thấy, hỏng, sai vị trí, ngoài sổ.
3. Lập bảng chênh lệch, người dùng giải trình, lãnh đạo quyết định xử lý.

## Văn phòng phẩm

- Định mức = mức dùng trung bình 3 tháng gần nhất, cộng dự phòng tùy đơn vị. Không có số liệu cũ thì ghi rõ là ước lượng tạm.
- Đặt hàng: số cần đặt = định mức + dự phòng − tồn hiện tại.
- Sổ cấp phát: ngày, bộ phận, món, số lượng, người nhận.

## Lịch bảo trì

```
| Thiết bị | Chu kỳ | Lần gần nhất | Lần tới | Đơn vị bảo trì | Liên hệ |
```

Chu kỳ lấy theo khuyến cáo nhà sản xuất hoặc hợp đồng bảo trì, ghi `[cần xác nhận]` nếu chưa có.

## Bước tiếp theo

→ `hcvp-mua-sam-bao-gia` khi cần mua bổ sung. → `hcvp-xu-ly-su-co-van-phong` khi thiết bị hỏng đột xuất.

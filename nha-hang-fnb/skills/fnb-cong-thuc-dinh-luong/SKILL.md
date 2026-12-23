---
name: fnb-cong-thuc-dinh-luong
description: 'Chuẩn hóa công thức định lượng (recipe card) cho món ăn và đồ uống: nguyên liệu, định lượng theo gram hoặc ml, tỷ lệ thu hồi sau sơ chế, các bước làm, thời gian, nhiệt độ, cách trình bày, chất gây dị ứng, ảnh chuẩn. Dùng khi bếp trưởng hay chủ quán nói "viết công thức chuẩn cho món này", "mỗi người nấu một kiểu", "món ra không đều", "làm recipe card cho pha chế", "chuyển công thức nấu nồi lớn sang từng suất", "mở chi nhánh cần công thức thống nhất". Là đầu vào cho tính food cost và bảng dị ứng.'
---

# Công thức định lượng chuẩn

Món ra không đều là lý do hàng đầu khiến khách quen bỏ đi. Không có định lượng thì cũng không tính được food cost, không kiểm soát được hao hụt, không đào tạo được người mới. Một recipe card tốt để ai đọc cũng làm ra cùng một món.

## Đầu vào cần hỏi

- Tên món, số suất mỗi mẻ, dụng cụ đang dùng (nồi bao nhiêu lít, máy pha gì).
- Cách bếp đang làm thực tế. Bếp nói "một nắm, một muỗng" thì đề nghị cân lại 3 lần, lấy số trung bình.
- Nguyên liệu mua ngoài (sốt, siro, bột pha sẵn): tên hàng, nhà cung cấp, nhãn thành phần.
- Tiêu chuẩn thành phẩm: nhiệt độ ra món, khối lượng, hình ảnh.

## Quy trình

1. Liệt kê nguyên liệu theo thứ tự dùng, đổi mọi đơn vị về g, ml hoặc cái.
2. Ghi định lượng **sau sơ chế** và tỷ lệ thu hồi riêng, để tính food cost đúng.
3. Viết các bước ngắn, mỗi bước một động từ, có thời gian và nhiệt độ nếu cần.
4. Đánh dấu điểm kiểm soát: nấu chín đến đâu, giữ nóng hay giữ lạnh, dùng trong bao lâu.
5. Ghi chất gây dị ứng, chuyển sang `fnb-an-toan-thuc-pham-di-ung`.
6. Bếp trưởng nấu thử theo đúng card, chỉnh, rồi ký duyệt.

## Khung recipe card

```
MÓN: <tên> | Mã: <...> | Ra: <số> suất | Phiên bản: <ngày> | Duyệt: <bếp trưởng>
| Nguyên liệu | Định lượng | Đơn vị | Thu hồi % | Ghi chú sơ chế |
|---|---|---|---|---|
Các bước:
1. ...
Điểm kiểm soát: <nhiệt độ, thời gian, hạn dùng sau sơ chế>
Trình bày: <dụng cụ, vị trí, trang trí> | Ảnh chuẩn: <đường dẫn>
Chất gây dị ứng: <...> | Có thể lẫn: <...>
Khối lượng thành phẩm: <g/ml>
```

## Đổi mẻ lớn sang từng suất

Chia đều theo số suất ra được thực tế, không theo số suất dự tính. Nồi nước dùng nấu ra ít hơn dự kiến vì bay hơi thì đo lại lượng thành phẩm rồi chia.

## Nguyên tắc

- Không ghi "vừa đủ", "tùy khẩu vị" cho nguyên liệu chính.
- Mỗi lần đổi nguyên liệu hay nhà cung cấp: tăng số phiên bản, cập nhật food cost và bảng dị ứng.
- Công thức là tài sản của quán, chia sẻ có kiểm soát.

## Bước tiếp theo

→ `fnb-tinh-food-cost` để tính giá vốn từ card vừa làm. → `fnb-an-toan-thuc-pham-di-ung` để cập nhật bảng dị ứng.

---
name: fnb-thiet-ke-menu
description: 'Thiết kế và tối ưu menu cho nhà hàng, quán ăn, quán cà phê: phân loại món theo độ bán chạy và lãi gộp (ngôi sao, ngựa kéo, câu đố, món nên bỏ), sắp xếp bố cục, viết tên và mô tả món hấp dẫn mà đúng sự thật, ghi ký hiệu dị ứng, quyết định món nào giữ, đổi giá, bỏ. Dùng khi chủ quán nói "menu dài quá", "món nào nên bỏ", "làm menu mới", "viết mô tả món", "khách hay hỏi món nào ngon", "đổi giá menu", "ra menu theo mùa", hoặc có file bán hàng theo món cần phân tích.'
---

# Thiết kế menu

Menu là người bán hàng im lặng của quán. Một menu quá dài làm khách khó chọn, bếp khó chuẩn bị, tồn kho phình ra. Một món bán chạy mà lãi gộp thấp có thể đang ăn mòn lợi nhuận mà không ai để ý.

## Đầu vào cần hỏi

- File bán hàng theo món trong cùng một khoảng thời gian (số lượng bán, giá bán), từ phần mềm bán hàng.
- Giá vốn mỗi món từ `fnb-tinh-food-cost`. Món chưa có giá vốn thì đánh dấu, không ước.
- Bảng dị ứng từ `fnb-an-toan-thuc-pham-di-ung`.
- Định vị quán, khách chính, kênh bán (menu giấy, QR, app).

## Phân tích độ bán chạy và lãi gộp

1. Lãi gộp mỗi món = giá bán trước thuế − giá vốn.
2. So từng món với trung bình nhóm (cùng nhóm món chính, đồ uống…): bán nhiều hay ít hơn, lãi gộp cao hay thấp hơn.
3. Xếp vào 4 ô:

| Ô | Bán | Lãi gộp | Hướng xử lý |
|---|---|---|---|
| Ngôi sao | Nhiều | Cao | Giữ, đặt vị trí đẹp, giữ chất lượng ổn định |
| Ngựa kéo | Nhiều | Thấp | Xem lại định lượng, nhà cung cấp, hoặc tăng giá nhẹ có cân nhắc |
| Câu đố | Ít | Cao | Đổi tên, mô tả, vị trí, cho nhân viên giới thiệu |
| Nên xem lại | Ít | Thấp | Bỏ hoặc thay, nhất là món cần nguyên liệu riêng |

Dữ liệu quá ngắn (vài ngày) hoặc có dịp đặc biệt thì nói rõ kết luận chưa chắc.

## Bố cục và viết món

- Nhóm món theo cách khách ăn (khai vị, món chính, uống), mỗi nhóm không quá nhiều món để khách dễ chọn.
- Đặt món ngôi sao và câu đố ở vị trí mắt dễ thấy, có khung hoặc ảnh.
- Tên món dễ gọi. Mô tả 1 câu: nguyên liệu chính, cách làm, cảm giác ăn. Không phóng đại, không "ngon nhất".
- Ghi ký hiệu dị ứng và chú thích ở cuối trang: "Vui lòng báo nhân viên nếu bạn dị ứng thực phẩm".
- Ghi rõ giá đã gồm thuế, phí phục vụ hay chưa.

## Khung kết quả

```
| Món | Nhóm | SL bán | Lãi gộp/suất | Ô | Đề xuất |
Món đề nghị bỏ: <...> | Món cần đổi mô tả: <...> | Món cần xem giá vốn: <...>
Bản nháp menu: <nhóm → món → mô tả → giá → ký hiệu dị ứng>
```

## Không làm

- Không ghi "100% tự nhiên", "không chất bảo quản", "organic" khi chưa có giấy tờ chứng minh.
- Không dùng ảnh không phải món thật của quán.

## Bước tiếp theo

→ `fnb-noi-dung-quang-ba` để giới thiệu menu mới. → `fnb-dao-tao-nhan-vien` để nhân viên biết món nào nên gợi ý.

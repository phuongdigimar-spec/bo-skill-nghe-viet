---
name: shop-phan-tich-don-huy-hoan
description: Phân tích đơn hủy, đơn hoàn/trả, đơn giao thất bại (bom hàng) của shop bán hàng online để tìm nguyên nhân gốc theo sản phẩm, lý do, khu vực, phương thức thanh toán, đơn vị vận chuyển, thời gian xử lý, tính tiền mất và đề xuất cách giảm. Dùng khi người bán nói "đơn hủy nhiều quá", "tỷ lệ hoàn cao", "bị bom hàng liên tục", "khách trả hàng vì không giống mô tả", "sàn cảnh báo tỷ lệ hủy", hoặc gửi file đơn hủy/hoàn.
---

# Phân tích đơn hủy và hoàn

Mỗi đơn hủy hay hoàn là mất tiền hai lần: mất doanh thu, cộng thêm phí ship, đóng gói, hàng hỏng. Tỷ lệ này cao còn có thể khiến shop bị sàn hạ hiển thị. Mục tiêu là tìm ra **vài nguyên nhân gây ra phần lớn thiệt hại** rồi xử lý chúng trước.

## Bước 1: Dữ liệu

- File đơn hàng có cột trạng thái và lý do hủy/hoàn (xuất từ sàn hoặc tự ghi). Bỏ cột thông tin cá nhân của khách trước khi phân tích (`shop-bao-mat-khach-hang`).
- Chia làm 3 nhóm, vì mỗi nhóm có cách xử lý khác nhau:
  1. **Hủy trước khi gửi**: khách đổi ý, shop hết hàng, shop xử lý chậm, hệ thống tự hủy.
  2. **Giao thất bại / bom hàng**: khách không nhận.
  3. **Hoàn/trả sau khi nhận**: lỗi, sai, không giống mô tả, đổi ý.

## Bước 2: Phân tích

- Tỷ lệ của từng nhóm trên tổng số đơn, và xu hướng theo thời gian.
- Gom lý do thành nhóm rõ ràng, xếp theo số đơn và theo **tiền mất**. Liệt kê nhóm lý do từ lớn đến nhỏ, cho đến khi cộng dồn đạt khoảng 80% thiệt hại.
- Lọc chéo theo: sản phẩm/SKU, khu vực, COD hay trả trước, đơn vị vận chuyển, giờ hoặc ngày đặt, khách mới hay khách cũ, đơn từ khuyến mãi nào.
- Ước tính tiền mất. Thiếu số liệu chi phí thì hỏi người bán, hoặc ghi giả định rõ ràng.

Chỉ kết luận khi mẫu đủ lớn. Một sản phẩm có 2 đơn hoàn trên 3 đơn bán thì chỉ nên ghi "cần theo dõi", chưa đủ để kết luận.

## Bước 3: Gợi ý xử lý theo nguyên nhân

| Nguyên nhân | Hướng xử lý |
|---|---|
| Hết hàng, xử lý chậm | Đồng bộ tồn kho, cài ngưỡng cảnh báo (`shop-ke-hoach-nhap-hang`), quy định giờ chốt đơn |
| Khách đổi ý ngay sau khi đặt | Xác nhận đơn nhanh, nhắc lợi ích sản phẩm, xem lại khuyến mãi có kéo nhầm đối tượng không |
| Bom hàng COD | Tin nhắn hoặc cuộc gọi xác nhận trước khi gửi với đơn giá trị cao, cân nhắc ưu đãi trả trước, xem khu vực nào bom nhiều |
| Không giống mô tả, sai size | Sửa listing: ảnh thật, bảng size rõ ràng, ghi chú chất liệu/màu (`shop-viet-listing`) |
| Hàng lỗi, vỡ | Kiểm hàng trước khi gửi, sửa cách đóng gói, khiếu nại nhà cung cấp hoặc đơn vị vận chuyển |
| Giao chậm | So sánh các đơn vị vận chuyển theo tỷ lệ giao thành công và thời gian giao |

## Kết quả trả về

```
## Tóm tắt: tỷ lệ hủy/bom/hoàn, tiền mất ước tính
## Top nguyên nhân (theo số đơn và theo tiền)
## Điểm nóng (SKU, khu vực, kênh, vận chuyển)
## 3–5 hành động ưu tiên (tác động ước tính, độ khó)
## Chỉ số theo dõi tuần tới
## Ghi chú dữ liệu & giả định
```

## Bước tiếp theo

→ `shop-viet-listing` nếu lỗi nằm ở mô tả, hoặc `shop-xu-ly-doi-tra-khieu-nai` để chuẩn hóa cách xử lý từng ca.

---
name: sanxuat-bao-tri-phong-ngua
description: 'Lập kế hoạch bảo trì phòng ngừa và bảo trì tự quản cho máy móc nhà xưởng: danh mục thiết bị, hạng mục theo ngày, tuần, tháng, năm, checklist kiểm tra đầu ca cho công nhân vận hành, lịch thay thế phụ tùng, tồn kho phụ tùng quan trọng, chỉ số MTBF, MTTR. Dùng khi người dùng nói "lập lịch bảo trì máy", "checklist bảo dưỡng hằng ngày", "máy hay hư, phòng ngừa thế nào", "phụ tùng nào nên trữ sẵn", "tính MTBF MTTR", "kế hoạch bảo trì năm".'
---

# Bảo trì phòng ngừa

Máy hư bất ngờ làm dừng cả chuyền, trễ đơn, và sửa gấp thường tốn hơn sửa có kế hoạch. Bảo trì phòng ngừa đổi một ít giờ dừng có kế hoạch lấy ít giờ dừng bất ngờ hơn.

## Đầu vào cần hỏi

1. Danh sách máy, mức quan trọng (máy dừng thì cả chuyền dừng hay có máy dự phòng).
2. Hướng dẫn bảo trì của nhà sản xuất máy: hạng mục, chu kỳ, loại dầu mỡ, phụ tùng. Đây là nguồn chính cho chu kỳ bảo trì.
3. Lịch sử hư hỏng: ngày, bộ phận, thời gian sửa (từ sổ bảo trì hoặc báo cáo ca).
4. Nhân lực bảo trì, khả năng tự làm hay thuê ngoài.
5. Lịch sản xuất để chọn thời điểm dừng máy.

## Quy trình

1. **Xếp hạng máy** theo mức quan trọng và tần suất hư. Máy quan trọng nhất làm kế hoạch chi tiết trước.
2. **Lập hạng mục** cho mỗi máy theo chu kỳ của nhà sản xuất, điều chỉnh theo lịch sử hư hỏng thực tế. Chu kỳ không có nguồn thì ghi `[cần xác nhận với nhà sản xuất]`.
3. **Tách việc**: việc đơn giản (lau chùi, kiểm tra dầu, siết, nghe tiếng lạ) giao cho người vận hành làm đầu ca. Việc cần chuyên môn hoặc phải mở máy thì thợ bảo trì làm, có khóa thẻ.
4. **Phụ tùng quan trọng**: bộ phận hay hư, thời gian đặt hàng lâu, máy không có dự phòng thì nên trữ sẵn.
5. **Đo hiệu quả** bằng MTBF và MTTR theo thời gian.

```
MTBF = Tổng thời gian chạy ÷ Số lần hư
MTTR = Tổng thời gian sửa ÷ Số lần hư
```

## Khung kết quả

```
KẾ HOẠCH BẢO TRÌ <năm/quý> | Máy: <…> | Mức quan trọng: <A/B/C>
| Hạng mục | Chu kỳ | Người làm | Thời gian dừng | Phụ tùng/vật tư | Nguồn chu kỳ |
Checklist đầu ca (người vận hành): <5–10 mục, có ô tick, có cột "bất thường báo ai">
Phụ tùng trữ sẵn: <mã, số lượng tối thiểu, thời gian đặt hàng>
MTBF/MTTR kỳ này so kỳ trước: <…>
```

## Nguyên tắc

- Mọi việc bảo trì mở máy phải cô lập năng lượng và khóa thẻ theo `sanxuat-gac-cong-an-toan`. Checklist của người vận hành không bao gồm việc phải tháo che chắn.
- Thiết bị có yêu cầu kiểm định theo quy định (nồi hơi, bình áp lực, thiết bị nâng…) phải theo lịch kiểm định của đơn vị có thẩm quyền. Kiểm tra văn bản hiện hành, Claude không thay việc này.
- Không cắt hạng mục bảo trì để chạy hàng khi chưa có quyết định của người phụ trách.

## Bước tiếp theo

→ `sanxuat-xu-ly-su-co-may` khi máy vẫn hư ngoài kế hoạch. → `sanxuat-ke-hoach-san-xuat` để khớp lịch dừng máy.

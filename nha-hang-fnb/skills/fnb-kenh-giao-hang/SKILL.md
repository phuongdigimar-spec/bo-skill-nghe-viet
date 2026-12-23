---
name: fnb-kenh-giao-hang
description: 'Vận hành kênh mang đi và app giao đồ ăn cho quán ăn, quán cà phê, đồ uống mang đi, bếp trung tâm: tính giá bán trên app sau hoa hồng, chọn món phù hợp giao xa, đóng gói giữ chất lượng, mô tả món và ảnh trên gian hàng, khuyến mãi trên app có tính lãi, xử lý đơn sai, đơn hủy, khiếu nại trên app. Dùng khi người dùng nói "lên app giao đồ ăn", "giá trên app để bao nhiêu", "món giao tới bị nguội nhão", "tham gia khuyến mãi của app có lời không", "đơn app bị đánh giá thấp", "viết mô tả gian hàng".'
---

# Kênh mang đi và app giao đồ ăn

App giao hàng mở ra lượng khách lớn, nhưng hoa hồng, khuyến mãi đồng tài trợ và chi phí bao bì có thể làm món lãi tại quán thành món lỗ trên app. Món giao tới nguội, đổ, nhão thì review xấu bám theo gian hàng.

## Đầu vào cần hỏi

- App đang dùng, % hoa hồng và phí khác theo hợp đồng hoặc trang quản lý của quán. Không lấy theo trí nhớ, vì mỗi quán, mỗi thời điểm một khác.
- Giá vốn món (từ `fnb-tinh-food-cost`), chi phí bao bì, muỗng đũa, túi cho từng món.
- Chương trình khuyến mãi app đề nghị: ai chịu bao nhiêu phần.
- Số đơn, đánh giá, lý do hủy từ trang quản lý gian hàng.

## Tính giá trên app

```
Quán còn lại = giá trên app × (1 − % hoa hồng) − phần khuyến mãi quán chịu
Lãi gộp/đơn = quán còn lại − giá vốn − bao bì
```

Chạy script để có số chính xác:

```bash
python ../fnb-tinh-food-cost/scripts/tinh_food_cost.py --cong-thuc mon.csv --food-cost-muc-tieu 32 --phi-kenh 25
```

Cộng chi phí bao bì vào file công thức như một dòng nguyên liệu. Ghi `[cần xác nhận]` nếu chưa rõ app tính phí trên giá trước hay sau khuyến mãi.

## Chọn và chuẩn bị món giao

- Ưu tiên món giữ được chất lượng sau thời gian giao thông thường của quán. Món chiên giòn, món nước nên tách phần.
- Thử: đóng gói, để đúng thời gian giao, mở ra chụp ảnh và nếm. Ghi kết quả.
- Dán tem niêm phong, ghi tên món, giờ đóng gói, ký hiệu dị ứng.

## Gian hàng

- Ảnh là món thật của quán, chụp sau khi đóng gói hoặc bày đúng như khách nhận.
- Mô tả: thành phần chính, khẩu phần, chất gây dị ứng, cách dùng (hâm lại, trộn sốt).
- Ghi chú khách về dị ứng phải được bếp đọc. Không chắc đáp ứng được thì liên hệ khách hoặc từ chối món đó.

## Khuyến mãi trên app

Tính lãi từng đơn trong khuyến mãi trước khi tham gia. Khuyến mãi lỗ chỉ nên chạy khi có mục tiêu rõ (kéo khách mới) và giới hạn thời gian, chủ quán duyệt.

## Đơn sai, khiếu nại trên app

1. Đọc kỹ khiếu nại, xem ảnh khách gửi, kiểm tra phiếu đơn.
2. Lỗi của quán: xin lỗi, xử lý theo cơ chế của app, ghi lại để sửa quy trình.
3. Nghi lỗi khâu giao: phản hồi qua kênh app, không đổ lỗi tài xế công khai.

## Bước tiếp theo

→ `fnb-tra-loi-danh-gia` để trả lời review trên app. → `fnb-noi-dung-quang-ba` để kéo khách sang kênh đặt trực tiếp.

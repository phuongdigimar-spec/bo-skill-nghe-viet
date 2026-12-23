---
name: fnb-noi-dung-quang-ba
description: 'Lên kế hoạch và viết nội dung quảng bá cho quán ăn, nhà hàng, quán cà phê: lịch đăng fanpage, TikTok, Zalo theo tuần, bài giới thiệu món mới, kịch bản video ngắn quay trong bếp, chương trình khuyến mãi có tính lãi, nội dung cho ngày lễ, khai trương, chương trình khách quen. Dùng khi chủ quán nói "viết bài giới thiệu món mới", "lên lịch đăng tuần sau", "làm video TikTok cho quán", "chạy khuyến mãi giờ vắng", "khai trương nên làm gì", "làm thẻ tích điểm", "quán vắng quá cần kéo khách".'
---

# Nội dung và quảng bá

Quán ăn bán bằng mắt và mũi, nên nội dung cho thấy món thật, người thật, không gian thật thường hiệu quả hơn lời quảng cáo dài. Khuyến mãi không tính lãi thì đông khách mà lỗ.

## Đầu vào cần hỏi

- Mục tiêu: kéo khách mới, lấp giờ vắng, đẩy món lãi cao, giữ khách quen, ra món mới.
- Kênh đang có, tần suất đăng làm được, ai chụp và quay.
- Món muốn đẩy (ưu tiên món ngôi sao và câu đố từ `fnb-thiet-ke-menu`).
- Giá vốn món nếu làm khuyến mãi. Ngân sách quảng cáo nếu có.

## Lịch nội dung tuần mẫu

| Ngày | Chủ đề | Dạng | Ghi chú |
|---|---|---|---|
| T2 | Món của tuần | Ảnh + câu chuyện nguyên liệu | Món lãi cao |
| T4 | Hậu trường bếp | Video ngắn | Thấy rõ vệ sinh, quy trình |
| T6 | Khuyến mãi cuối tuần / giờ vắng | Ảnh + điều kiện rõ | Đã tính lãi |
| CN | Khách và không gian | Ảnh có xin phép | Xem `fnb-bao-mat-du-lieu` |

## Kịch bản video ngắn

```
Hook (0–3s): cận cảnh khoảnh khắc ngon nhất (rưới sốt, kéo phô mai, rót cà phê).
Thân (4–20s): 3 bước làm món, nguyên liệu chính, người nấu.
Kết (21–30s): tên món, giá, giờ mở, cách đặt.
```

## Khuyến mãi có tính lãi

1. Tính lãi gộp món sau giảm bằng `fnb-tinh-food-cost` (thử `--gia-ban` với giá sau giảm).
2. Ưu tiên ưu đãi kéo thêm món (tặng đồ uống khi gọi set) hơn giảm thẳng giá món chính.
3. Ghi rõ điều kiện: thời gian, khung giờ, kênh áp dụng, có cộng dồn không.
4. Đặt mục tiêu đo được (số đơn giờ vắng, số khách mới) và xem lại sau khi kết thúc.

## Chương trình khách quen

Thẻ tích điểm, ưu đãi sinh nhật, nhóm Zalo khách quen: cần khách đồng ý nhận tin, có cách rút khỏi danh sách.

## Không làm

- Không dùng ảnh mạng, ảnh món của quán khác. Không chỉnh ảnh khác xa món thật.
- Không ghi "ngon nhất", "số 1", "chữa bệnh", "giảm cân", "100% organic" khi không có căn cứ.
- Không nâng giá gốc rồi ghi giảm giá.
- Không viết review giả hay nhờ người tung tin chê đối thủ.
- Quảng cáo đồ uống có cồn và thực phẩm chức năng có quy định riêng, nhắc kiểm tra văn bản hiện hành.

## Bước tiếp theo

→ `fnb-bao-cao-doanh-thu` để đo kết quả chương trình. → `fnb-kenh-giao-hang` nếu khuyến mãi chạy trên app.

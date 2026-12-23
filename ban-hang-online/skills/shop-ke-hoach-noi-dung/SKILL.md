---
name: shop-ke-hoach-noi-dung
description: Lập kế hoạch nội dung tuần/tháng cho shop bán hàng online trên Facebook, TikTok, Instagram, Zalo OA, kênh sàn (Shopee Video, Shopee Feed, TikTok Shop), gồm lịch đăng, chủ đề, định dạng (video ngắn, ảnh, carousel, livestream), mục tiêu từng bài, câu kêu gọi. Bám theo dịp bán hàng và sản phẩm chủ lực. Dùng khi người bán nói "tháng này đăng gì", "lên lịch nội dung", "hết ý tưởng đăng bài", "kênh ít tương tác", "chuẩn bị nội dung cho đợt sale".
---

# Kế hoạch nội dung cho shop

Một shop nhỏ không cần đăng thật nhiều. Cần đăng **đều đặn, đúng người, và mỗi bài có một nhiệm vụ rõ ràng**.

## Đầu vào

- `ho-so-shop.md`: sản phẩm chủ lực, khách hàng, giọng thương hiệu.
- Khoảng thời gian (tuần hay tháng), kênh nào, đăng được bao nhiêu bài mỗi tuần thật sự (hỏi theo nhân lực và thời gian quay dựng của shop).
- Dịp sắp tới: sale của sàn, ngày lễ, sản phẩm mới, mùa vụ của ngành hàng.

## Bộ khung 4 loại bài (điều chỉnh tỷ lệ theo shop)

| Loại | Nhiệm vụ | Tỷ lệ gợi ý | Ví dụ |
|---|---|---|---|
| Hữu ích | Giúp khách giải quyết vấn đề, xây niềm tin | ~40% | Cách chọn size, mẹo dùng, so sánh loại A/B |
| Chứng minh | Cho thấy sản phẩm thật, khách thật | ~25% | Đóng gói đơn, feedback (đã xin phép), test sản phẩm |
| Gần gũi | Kể chuyện shop, hậu trường | ~15% | Một ngày của shop, câu chuyện nhập hàng |
| Bán hàng | Kêu gọi mua trực tiếp | ~20% | Giới thiệu sản phẩm, deal, đếm ngược sale, lịch livestream |

Ngay trước và trong đợt sale, tăng phần bài bán hàng. Sau sale, tăng phần hữu ích và chứng minh.

## Quy trình

1. Đánh dấu các mốc trong kỳ (sale, lễ, ra mắt sản phẩm), lên lịch ngược từ các mốc đó.
2. Chia đủ số bài theo bộ khung, xoay vòng sản phẩm chủ lực.
3. Mỗi bài ghi: ngày, kênh, loại, định dạng, chủ đề, câu mở đầu (hook), câu kêu gọi, sản phẩm gắn kèm.
4. Đánh dấu bài nào cần quay dựng, để chuyển sang `shop-kich-ban-video-ngan`.
5. Gợi ý cách tái sử dụng: một video dài cắt được nhiều clip ngắn, một bài hữu ích chuyển thành carousel.

## Kết quả trả về

```
## Mục tiêu kỳ này (1–2 mục tiêu đo được)
## Các mốc quan trọng
## Lịch nội dung
| Ngày | Kênh | Loại | Định dạng | Chủ đề | Hook | CTA | Sản phẩm |
## Danh sách cần quay/chụp (gom theo buổi quay)
## Chỉ số theo dõi
```

Nếu người dùng cần dạng bảng tính, xuất CSV hoặc Excel.

## Lưu ý

- Không hứa trước mức tương tác hay doanh số.
- Bài nào có nói công dụng, số liệu, giảm giá thì chạy `shop-soat-noi-dung-quang-cao` trước khi đăng.
- Chọn ý tưởng theo xu hướng phải hợp với giọng thương hiệu. Không dùng nhạc, hình ảnh mà shop không có quyền sử dụng.

## Bước tiếp theo

→ `shop-kich-ban-video-ngan` cho các bài cần quay.

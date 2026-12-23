---
name: shop-nghien-cuu-doi-thu
description: Nghiên cứu đối thủ và thị trường cho một sản phẩm bán online, gồm giá bán, khuyến mãi, cách viết tiêu đề, hình ảnh, điểm khách khen/chê trong đánh giá, khoảng trống để shop khác biệt. Dùng khi người bán định nhập hoặc lên sản phẩm mới, thấy đối thủ bán rẻ hơn, muốn biết "bên kia làm gì mà bán chạy", hoặc đưa link/ảnh chụp gian hàng đối thủ, danh sách sản phẩm cùng loại trên Shopee, TikTok Shop, Lazada, Facebook.
---

# Nghiên cứu đối thủ cho một sản phẩm

Mục tiêu là trả lời ba câu hỏi: **Khách đang trả bao nhiêu? Khách khen chê điều gì? Shop mình khác ở điểm nào?** Không cần một bản báo cáo thị trường dài dòng.

## Đầu vào

- Sản phẩm cần nghiên cứu (tên, phân khúc giá dự kiến).
- Dữ liệu đối thủ, theo thứ tự ưu tiên:
  1. Link, ảnh chụp hoặc file người dùng đưa (đáng tin nhất).
  2. Trang công khai mà Claude truy cập được, nếu có công cụ duyệt web. Nhiều trang sàn TMĐT chặn truy cập tự động. Khi đó đừng cố vượt qua, hãy nhờ người dùng chụp màn hình hoặc copy nội dung.
- Không có dữ liệu thì hướng dẫn người dùng gom 5–10 gian hàng: chụp trang sản phẩm, giá, lượt bán, 10–20 đánh giá 1–3 sao.

## Quy trình

1. **Lập bảng so sánh**, mỗi đối thủ một dòng:

| Shop | Giá niêm yết | Giá sau KM | Quà/freeship | Lượt bán hiển thị | Điểm đánh giá | Điểm nổi bật trong tiêu đề | Ghi chú hình ảnh/video |
|---|---|---|---|---|---|---|---|

   Ô nào không có dữ liệu thì để trống, không đoán.

2. **Đọc đánh giá của khách** để gom các ý khen chê lặp lại. Mỗi ý ghi số lần xuất hiện và trích 1 câu ngắn làm ví dụ. Ưu tiên đánh giá 1–3 sao, vì đó là nơi khách nói thật điều họ thất vọng.
   - Khen nhiều nhất: …
   - Chê nhiều nhất: … (giao chậm, sai màu, đóng gói kém, mùi, size lệch, nhanh hỏng…)

3. **Rút ra khoảng giá thị trường**: thấp nhất, trung vị, cao nhất. Ghi rõ là tính trên bao nhiêu shop.

4. **Tìm khoảng trống khác biệt.** Mỗi ý đề xuất phải gắn với một phát hiện ở bước 2 hoặc 3:
   - Khách hay chê X → shop làm tốt X và nói rõ điều đó trong listing.
   - Đối thủ cạnh tranh giá → shop cạnh tranh bằng combo, quà tặng, bảo hành, tốc độ giao.

## Kết quả trả về

```
## Tóm tắt (3 dòng)
## Bảng đối thủ
## Khách khen / chê (có số lần xuất hiện)
## Khoảng giá thị trường
## 3–5 hướng khác biệt cho shop (mỗi hướng: phát hiện → hành động)
## Dữ liệu còn thiếu
```

## Lưu ý

- Chỉ dùng thông tin công khai. Không bịa số lượt bán hay doanh thu của đối thủ. Lượt bán hiển thị trên sàn chỉ mang tính tham khảo, cần ghi chú như vậy.
- Không đề xuất chiêu trò như đặt đánh giá ảo hay chê bai đối thủ. Vừa vi phạm chính sách sàn, vừa rủi ro pháp lý.

## Bước tiếp theo

→ `shop-tinh-gia-ban` để đặt giá có lãi dựa trên khoảng giá vừa tìm được.

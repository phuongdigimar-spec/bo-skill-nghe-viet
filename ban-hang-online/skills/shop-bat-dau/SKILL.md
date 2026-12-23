---
name: shop-bat-dau
description: Điểm bắt đầu và điều phối cho bộ skill bán hàng online (shop trên Shopee, TikTok Shop, Lazada, Facebook, Zalo, website). Dùng khi người bán nói chung chung như "giúp tôi bán hàng online", "shop tôi bán chậm", "nên làm gì trước", "lên kế hoạch mở bán sản phẩm mới", "chuẩn bị đợt sale", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh shop một lần, ghi lại hồ sơ shop, rồi chỉ ra chuỗi skill shop-* phù hợp theo đúng thứ tự.
---

# Bắt đầu: hồ sơ shop và chọn luồng việc

Bộ skill `shop-*` dùng được cho mọi ngành hàng: thời trang, mỹ phẩm, đồ gia dụng, điện thoại, thực phẩm, đồ handmade, v.v. Các skill dùng chung một **hồ sơ shop**. Người bán chỉ phải trả lời các câu hỏi cơ bản một lần, những lần sau không bị hỏi lại.

## Bước 1: Lập hoặc đọc hồ sơ shop

Tìm file `ho-so-shop.md` trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn (không có thông tin nào thì để "chưa rõ", không tự đoán):

1. Tên shop, ngành hàng, 3–5 sản phẩm chủ lực, khoảng giá.
2. Bán ở kênh nào: sàn nào, Facebook, Zalo, TikTok, website, cửa hàng.
3. Khách chính là ai (độ tuổi, khu vực, mua cho mình hay để tặng).
4. Giọng thương hiệu: thân thiện, sang trọng, vui nhộn hay chuyên gia. Xưng hô với khách thế nào (shop/em/mình, anh/chị/bạn).
5. Chính sách: đổi trả, bảo hành, phí ship, thời gian giao hàng.
6. Điều cấm hoặc cần tránh: từ ngữ không được dùng, đối thủ không nhắc tên, cam kết không được hứa.

Ghi kết quả vào `ho-so-shop.md` theo khung dưới đây, rồi báo người bán là đã lưu và có thể sửa bất cứ lúc nào.

```markdown
# Hồ sơ shop: <tên>
- Ngành hàng / sản phẩm chủ lực:
- Khoảng giá:
- Kênh bán:
- Khách hàng chính:
- Giọng thương hiệu & xưng hô:
- Chính sách đổi trả / bảo hành / ship:
- Điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

Đối chiếu nhu cầu của người bán với bảng dưới, rồi đề xuất luồng phù hợp nhất. Mỗi lần chỉ làm một bước, xong bước nào thì gợi ý bước kế tiếp.

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Lên sản phẩm mới | `shop-nghien-cuu-doi-thu` → `shop-tinh-gia-ban` → `shop-viet-listing` → `shop-soat-noi-dung-quang-cao` |
| Chuẩn bị đợt sale (11.11, 12.12, Tết…) | `shop-bao-cao-doanh-so` → `shop-thiet-ke-khuyen-mai` → `shop-ke-hoach-nhap-hang` → `shop-kich-ban-livestream` |
| Làm nội dung hằng tuần | `shop-ke-hoach-noi-dung` → `shop-kich-ban-video-ngan` → `shop-soat-noi-dung-quang-cao` |
| Tăng tỷ lệ chốt đơn | `shop-chot-don-inbox` → `shop-cham-soc-sau-ban` |
| Đánh giá xấu, khiếu nại | `shop-tra-loi-danh-gia` → `shop-xu-ly-doi-tra-khieu-nai` → `shop-phan-tich-don-huy-hoan` |
| Họp đầu tuần, xem số | `shop-bao-cao-doanh-so` → `shop-phan-tich-don-huy-hoan` → `shop-ke-hoach-nhap-hang` |

Có hai skill nền chạy ngầm trong mọi việc:
- `shop-chong-bia-so-lieu`: mọi con số phải có nguồn. Số nào là giả định thì ghi rõ là giả định.
- `shop-bao-mat-khach-hang`: che số điện thoại, địa chỉ, tên đầy đủ của khách trước khi đưa dữ liệu vào báo cáo hay chia sẻ cho người khác.

## Nguyên tắc chung cho mọi skill shop-*

- **Không bịa số.** Phí sàn, giá vốn, doanh số, tồn kho lấy từ người bán hoặc file họ đưa. Thiếu số liệu thì hỏi, hoặc ghi rõ "giả định: …".
- **Không hứa thay shop.** Không tự đặt ra chính sách đổi trả, bảo hành hay quà tặng mà hồ sơ shop không có.
- **Viết đúng giọng shop.** Dùng đúng cách xưng hô và giọng thương hiệu trong hồ sơ.
- **Kết quả dùng được ngay.** Ưu tiên bảng, mẫu tin nhắn copy-paste được, checklist. Hạn chế lý thuyết dài dòng.
- **Kết thúc bằng "Bước tiếp theo".** Gợi ý một skill kế tiếp hợp lý, kèm một câu giải thích vì sao.

## Bước tiếp theo

→ Skill đầu tiên của luồng vừa chọn ở bảng trên. Nếu chưa biết bắt đầu từ đâu, chạy `shop-bao-cao-doanh-so` để nhìn rõ shop đang ở đâu.

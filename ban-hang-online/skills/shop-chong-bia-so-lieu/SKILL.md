---
name: shop-chong-bia-so-lieu
description: Kiểm tra và gắn nguồn cho mọi con số trong bài viết, báo cáo, bảng giá, kế hoạch của shop bán hàng online (phí sàn, giá vốn, doanh số, tỷ lệ chuyển đổi, số khách, % giảm giá, thông số sản phẩm). Dùng trước khi gửi báo cáo cho sếp/đối tác, trước khi đăng listing hay quảng cáo có số liệu, hoặc khi người dùng hỏi "số này lấy ở đâu", "kiểm tra lại số liệu giúp", "có chỗ nào bịa không". Các skill shop-* khác nên tự áp dụng nguyên tắc của skill này.
---

# Chống bịa số liệu

Một con số sai trong báo cáo hay listing có thể làm shop lỗ vì đặt giá sai, bị khách tố quảng cáo sai, hoặc bị sàn phạt. Skill này giúp mọi con số đều truy được về nguồn.

## Phân loại từng con số

Đọc văn bản hoặc bảng, đánh dấu mỗi con số vào một trong bốn loại:

| Loại | Ý nghĩa | Cách xử lý |
|---|---|---|
| ✅ Có nguồn | Lấy từ file, ảnh chụp hoặc tin nhắn người dùng đưa | Ghi nguồn ngắn gọn: `(nguồn: file don-hang-T10.xlsx, cột Doanh thu)` |
| 🧮 Tính ra | Suy từ các số có nguồn | Ghi công thức: `(= 1.240 đơn × 185.000đ)` |
| ⚠️ Giả định | Ước lượng do thiếu dữ liệu | Ghi rõ `giả định`, lý do, và người dùng cần xác nhận gì |
| ❌ Không nguồn | Không có trong dữ liệu, không tính ra được | Xóa đi, hoặc thay bằng `[cần số liệu: …]` |

## Những chỗ hay bị bịa nhất trong bán hàng online

- **Phí sàn, phí thanh toán, phí vận chuyển.** Các mức phí này đổi thường xuyên và khác nhau theo ngành hàng, loại shop (Mall hay thường), chương trình tham gia. Đừng lấy theo trí nhớ. Hỏi người bán mức phí đang áp dụng, hoặc ghi là giả định và nhắc họ kiểm tra trong trang quản lý shop.
- **Số liệu thị trường** như "thị trường X tăng 30%" hay "80% khách hàng thích…". Chỉ dùng khi có nguồn công khai cụ thể (tên tổ chức, năm, link). Không có thì bỏ.
- **Thông số sản phẩm**: dung tích, chất liệu, xuất xứ, thời hạn bảo hành, công dụng. Chỉ lấy từ thông tin nhà sản xuất hoặc người bán cung cấp.
- **Lời khen của khách, số lượt bán, số sao.** Không tự nghĩ ra review, không thổi phồng "đã bán 10.000+".
- **Phần trăm giảm giá.** Phải tính từ giá gốc thật mà shop đã bán, không lấy từ giá gốc bị nâng lên để giảm cho đẹp.

## Cách trả kết quả

1. Đưa lại văn bản gốc, mỗi con số kèm nhãn ✅/🧮/⚠️/❌.
2. Thêm bảng tóm tắt: số con số mỗi loại, danh sách các chỗ ⚠️ và ❌ cần người dùng bổ sung.
3. Nếu người dùng yêu cầu, viết lại bản sạch: bỏ hết số ❌, ghi chú giả định ở cuối.

Một con số chưa chắc chắn thì nói thẳng là chưa chắc. Như vậy tốt hơn một con số trông chắc chắn nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang làm dở với bản số liệu đã sạch. Nếu là nội dung sắp đăng, chạy tiếp `shop-soat-noi-dung-quang-cao`.

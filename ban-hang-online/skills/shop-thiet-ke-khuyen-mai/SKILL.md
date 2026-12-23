---
name: shop-thiet-ke-khuyen-mai
description: Thiết kế chương trình khuyến mãi có lãi cho shop bán hàng online, gồm voucher, giảm giá, combo, mua X tặng Y, freeship, flash sale, quà tặng, deal ngày đôi (9.9, 11.11, 12.12), Tết, Black Friday. Kiểm tra lãi sau khuyến mãi và đặt ngưỡng an toàn. Dùng khi người bán hỏi "chạy sale gì", "nên giảm bao nhiêu", "làm combo nào", "voucher bao nhiêu thì không lỗ", "chuẩn bị mega sale", hoặc muốn tăng giá trị đơn hàng, đẩy hàng tồn.
---

# Thiết kế khuyến mãi có lãi

Khuyến mãi tốt phải đạt được một mục tiêu rõ ràng mà không làm thủng lãi. Giảm giá sâu thì dễ, giữ được lãi mới khó.

## Bước 1: Chốt mục tiêu (chỉ một mục tiêu chính)

| Mục tiêu | Kiểu khuyến mãi hợp |
|---|---|
| Kéo khách mới, lên đơn đầu | Voucher khách mới, flash sale 1 sản phẩm mồi |
| Tăng giá trị đơn trung bình | Combo, mua 2 giảm thêm, freeship từ ngưỡng, quà khi đạt mức đơn |
| Xả hàng tồn | Combo hàng tồn kèm hàng chạy, giảm theo bậc |
| Giữ khách cũ | Voucher mua lại, ưu đãi riêng cho người theo dõi shop |
| Đẩy thứ hạng sản phẩm mới | Giá mở bán trong thời gian giới hạn, giới hạn số lượng |

## Bước 2: Lấy số liệu

Cần giá bán, chi phí của từng sản phẩm (từ `shop-tinh-gia-ban`), giá trị đơn trung bình hiện tại, ngân sách khuyến mãi. Thiếu số nào thì hỏi người bán, không tự đoán.

## Bước 3: Đề xuất 2–3 phương án, mỗi phương án tính đủ

Với mỗi phương án:
- Cơ chế cụ thể: điều kiện, mức giảm, thời gian, giới hạn số lượng hoặc lượt dùng.
- **Lãi trên mỗi đơn sau khuyến mãi** (chạy `shop-tinh-gia-ban/scripts/tinh_gia.py --giam-gia …` hoặc tính tay).
- **Số đơn cần bán thêm để tổng lãi không giảm.** Công thức: Đơn cần = (Lãi/đơn lúc chưa KM × Số đơn hiện tại) ÷ Lãi/đơn lúc có KM.
- Rủi ro: khách chỉ mua lúc sale, bị dùng voucher chồng voucher, hết hàng giữa chừng.

| Phương án | Cơ chế | Lãi/đơn trước | Lãi/đơn sau | Đơn cần để hòa lãi | Rủi ro |
|---|---|---|---|---|---|

## Bước 4: Ngưỡng an toàn

- Mức giảm tối đa mà vẫn còn lãi (hoặc chỉ lỗ trong mức shop chấp nhận được cho mục tiêu kéo khách).
- Nhắc người bán xem phần voucher mà shop phải tự chịu khi tham gia chương trình của sàn (voucher sàn, voucher shop, phí dịch vụ của chương trình).
- Giới hạn tổng ngân sách và số lượt dùng voucher.

## Bước 5: Kế hoạch chạy

- Lịch: khởi động trước 3–7 ngày (bài đăng, đếm ngược), ngày chính, kết thúc.
- Kiểm tra tồn kho, chuyển sang `shop-ke-hoach-nhap-hang`.
- Nội dung truyền thông (`shop-ke-hoach-noi-dung`) và livestream (`shop-kich-ban-livestream`).
- Chỉ số cần theo dõi: số đơn, giá trị đơn trung bình, lãi gộp, tỷ lệ dùng voucher, tỷ lệ hủy đơn.

## Nguyên tắc

- Giá gốc phải là giá thật, thời hạn phải đúng như đã công bố, điều kiện ghi rõ. Xem `shop-soat-noi-dung-quang-cao`.
- Số liệu mô phỏng thì ghi rõ là mô phỏng, không trình bày như một lời hứa doanh số.

## Bước tiếp theo

→ `shop-ke-hoach-nhap-hang` để bảo đảm đủ hàng cho đợt sale.

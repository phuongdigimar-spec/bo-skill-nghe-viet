---
name: shop-bao-cao-doanh-so
description: Lập báo cáo doanh số tuần/tháng cho shop bán hàng online từ file xuất đơn hàng của Shopee, TikTok Shop, Lazada, website, Excel tự ghi (doanh thu, số đơn, giá trị đơn trung bình, top sản phẩm/SKU, kênh, tỷ lệ hủy/hoàn, lãi gộp nếu có giá vốn, so với kỳ trước), rút ra 3–5 việc cần làm. Dùng khi người bán gửi file đơn hàng và hỏi "tuần này bán sao", "báo cáo doanh thu tháng", "sản phẩm nào bán chạy", "họp đầu tuần cần số", "so sánh với tháng trước".
---

# Báo cáo doanh số

Báo cáo chỉ có giá trị khi nó dẫn tới hành động. Hãy trả lời: **chuyện gì đã xảy ra, vì sao, và tuần sau làm gì**.

## Bước 1: Đọc và làm sạch dữ liệu

- Mở file người dùng đưa (CSV/Excel). Mỗi sàn đặt tên cột khác nhau, nên đầu tiên lập **bảng ánh xạ cột**: cột nào là ngày, mã đơn, SKU/tên sản phẩm, số lượng, giá bán, giảm giá, phí, trạng thái đơn, kênh. Cột nào chưa chắc thì hỏi người dùng trước khi tính.
- Bỏ các cột thông tin cá nhân của khách trước khi phân tích (xem `shop-bao-mat-khach-hang`).
- Xử lý trạng thái đơn: tách đơn **hoàn thành**, **đã hủy**, **hoàn/trả**, **đang giao**. Ghi rõ doanh thu được tính trên những trạng thái nào.
- Kiểm tra dòng trùng, dòng trống, đơn vị tiền tệ, định dạng ngày.
- Ghi lại mọi giả định (ví dụ: "coi đơn 'Đang giao' là chưa tính doanh thu").

## Bước 2: Tính chỉ số

Có công cụ chạy code thì dùng Python/pandas hoặc công thức Excel để tính. Đừng nhẩm với dữ liệu lớn.

| Chỉ số | Cách tính |
|---|---|
| Doanh thu (GMV hoặc thực nhận, ghi rõ loại nào) | Tổng giá trị đơn theo trạng thái đã chọn |
| Số đơn | Đếm mã đơn duy nhất |
| Giá trị đơn trung bình | Doanh thu ÷ số đơn |
| Top sản phẩm | Theo doanh thu và theo số lượng |
| Tỷ lệ hủy, tỷ lệ hoàn | Số đơn hủy (hoặc hoàn) ÷ tổng số đơn đã đặt |
| Lãi gộp (nếu có giá vốn) | Doanh thu − giá vốn − phí sàn − giảm giá shop chịu |
| So với kỳ trước | % thay đổi, chỉ tính khi có dữ liệu kỳ trước |

## Bước 3: Tìm nguyên nhân

Doanh thu thay đổi thì tách ra xem thay đổi đến từ **số đơn** hay từ **giá trị đơn**, rồi tìm sản phẩm hoặc kênh nào đóng góp chính. Chỉ kết luận nguyên nhân khi dữ liệu ủng hộ. Nếu chỉ là phỏng đoán, ghi rõ "có thể do…, cần kiểm tra…".

## Bước 4: Trình bày

```
# Báo cáo doanh số <kỳ>
## Tóm tắt 3 dòng
## Chỉ số chính (bảng, kèm so với kỳ trước)
## Top 5 sản phẩm / Sản phẩm giảm mạnh
## Kênh bán (nếu có nhiều kênh)
## Hủy & hoàn: tỷ lệ, lý do chính
## Nhận định (mỗi ý có số liệu đi kèm)
## 3–5 việc cần làm tuần tới (ai làm, khi nào)
## Ghi chú dữ liệu & giả định
```

Người dùng muốn biểu đồ thì vẽ cột theo ngày/tuần và thanh ngang cho top sản phẩm. Muốn file thì xuất Excel có sheet số liệu.

## Nguyên tắc

Mọi con số phải truy được về file gốc (`shop-chong-bia-so-lieu`). Thiếu dữ liệu kỳ trước thì không bịa phần so sánh.

## Bước tiếp theo

→ `shop-phan-tich-don-huy-hoan` nếu tỷ lệ hủy/hoàn cao. → `shop-ke-hoach-nhap-hang` để quyết định nhập hàng theo tốc độ bán.

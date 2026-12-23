---
name: shop-ke-hoach-nhap-hang
description: Lập kế hoạch nhập hàng và quản lý tồn kho cho shop bán hàng online, gồm tính tốc độ bán theo SKU, số ngày tồn còn lại, điểm đặt hàng lại, số lượng nên nhập theo thời gian chờ hàng, tồn an toàn, hàng chậm bán cần xả, dự trù cho đợt sale. Dùng khi người bán hỏi "nên nhập bao nhiêu", "sắp hết hàng chưa", "hàng tồn nhiều quá", "chuẩn bị hàng cho 11.11/Tết", "vốn có hạn nên nhập mã nào trước", hoặc gửi file tồn kho/đơn hàng.
---

# Kế hoạch nhập hàng và tồn kho

Hai sai lầm tốn tiền nhất: **hết hàng khi đang bán chạy** (mất đơn, rớt thứ hạng) và **ôm hàng chậm bán** (chôn vốn). Skill này cân bằng hai rủi ro đó bằng số liệu.

## Đầu vào

- Dữ liệu bán theo SKU trong 4–12 tuần gần nhất (lấy từ file đơn hàng hoặc kết quả `shop-bao-cao-doanh-so`).
- Tồn kho hiện tại theo SKU, kể cả hàng đang trên đường về.
- **Thời gian chờ hàng** từ lúc đặt tới lúc hàng về kho, theo từng nhà cung cấp. Hỏi người bán.
- Giá vốn, số lượng đặt tối thiểu (MOQ), ngân sách nhập hàng.
- Sự kiện sắp tới (sale, mùa vụ) và mức tăng kỳ vọng. Nếu dùng hệ số tăng thì ghi là giả định, ưu tiên lấy theo đợt sale trước của chính shop.

## Tính toán theo từng SKU

Nên dùng Python hoặc Excel để tính:

```
Tốc độ bán/ngày = Số lượng bán trong N ngày ÷ N   (bỏ những ngày hết hàng nếu biết)
Số ngày tồn còn lại = (Tồn hiện tại + Hàng đang về) ÷ Tốc độ bán/ngày
Tồn an toàn = Tốc độ bán/ngày × Số ngày đệm   (gợi ý 30–50% thời gian chờ, tăng lên nếu nhà cung cấp hay trễ)
Điểm đặt lại = Tốc độ bán/ngày × Thời gian chờ + Tồn an toàn
Lượng nên nhập = Tốc độ bán/ngày × (Thời gian chờ + Số ngày muốn đủ hàng) + Tồn an toàn − Tồn hiện tại − Hàng đang về
```

Làm tròn lên theo MOQ hoặc quy cách thùng. Có đợt sale thì cộng thêm phần dự trù cho sale.

## Phân loại SKU

| Nhóm | Dấu hiệu | Hành động |
|---|---|---|
| 🔴 Sắp hết | Số ngày tồn còn lại < thời gian chờ | Đặt hàng ngay, cân nhắc tạm giảm quảng cáo cho mã này |
| 🟡 Cần đặt | Dưới điểm đặt lại | Lên đơn trong tuần |
| 🟢 Ổn | Đủ hàng cho chu kỳ tới | Theo dõi |
| ⚪ Chậm bán | Số ngày tồn còn lại > 90 ngày, hoặc gần như không bán được | Không nhập thêm. Xả qua combo hoặc khuyến mãi (`shop-thiet-ke-khuyen-mai`) |

## Khi vốn có hạn

Xếp ưu tiên theo: mã bán chạy và lãi tốt → mã sắp hết → mã còn lại. Tính tổng tiền cần để nhập theo đề xuất. Nếu vượt ngân sách, cắt từ cuối danh sách ưu tiên lên, và nói rõ mã nào bị hoãn nhập.

## Kết quả trả về

```
## Tóm tắt: số SKU từng nhóm, tổng tiền cần nhập
## Bảng đề xuất nhập
| SKU | Tốc độ bán/ngày | Tồn + đang về | Ngày tồn còn lại | Điểm đặt lại | Đề xuất nhập | Tiền | Nhóm |
## Hàng chậm bán & cách xả
## Giả định (thời gian chờ, hệ số sale, ngày đệm)
```

## Lưu ý

Dữ liệu ít hơn 4 tuần, hoặc sản phẩm mới chưa có lịch sử, thì nói rõ là độ tin cậy thấp. Khi đó đề xuất nhập ít, nhập nhiều lần.

## Bước tiếp theo

→ `shop-thiet-ke-khuyen-mai` để xả hàng chậm bán. → `shop-bao-cao-doanh-so` để theo dõi tốc độ bán sau khi nhập.

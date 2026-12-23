---
name: shop-tinh-gia-ban
description: Tính giá bán có lãi cho sản phẩm bán online, cộng đủ giá vốn, phí sàn, phí thanh toán, phí vận chuyển shop chịu, đóng gói, quảng cáo, tỷ lệ hoàn hàng, thuế. Tính được giá bán theo % lãi mong muốn, lãi thực của một mức giá, giá thấp nhất chịu được khi giảm giá. Dùng khi người bán hỏi "bán giá bao nhiêu thì lời", "giá này có lỗ không", "trừ hết phí còn lại bao nhiêu", "giảm 30% còn lãi không", "đặt giá sỉ/lẻ", hoặc so sánh lãi giữa các sàn.
---

# Tính giá bán có lãi

Nhiều shop lỗ mà không biết, vì chỉ lấy giá bán trừ giá nhập. Skill này cộng đủ mọi khoản chi phí ẩn.

## Bước 1: Gom chi phí cho một đơn vị sản phẩm

Hỏi người bán những khoản còn thiếu. Khoản nào họ không biết thì dùng giả định và ghi rõ (xem `shop-chong-bia-so-lieu`). **Phí sàn không được lấy theo trí nhớ**, vì nó đổi theo thời gian, ngành hàng, loại shop và chương trình tham gia. Hãy hỏi mức phí đang hiện trong trang quản lý shop của họ.

| Nhóm | Khoản | Đơn vị |
|---|---|---|
| Giá vốn | Giá nhập/sản xuất, vận chuyển về kho, thuế nhập khẩu (nếu có) | đ/sp |
| Phí theo % giá bán | Phí cố định/hoa hồng sàn, phí thanh toán, phí dịch vụ (freeship extra, voucher extra…), phí affiliate/KOC | % |
| Phí cố định/đơn | Đóng gói, phí xử lý đơn, phần phí ship shop chịu | đ/đơn |
| Marketing | Chi phí quảng cáo trên mỗi đơn (= ngân sách ads ÷ số đơn từ ads), hoặc % doanh thu | đ/đơn hoặc % |
| Rủi ro | Tỷ lệ hoàn/hủy × chi phí mất trên mỗi đơn hoàn (ship 2 chiều, hàng hỏng) | đ/đơn |
| Thuế | Thuế theo % doanh thu hoặc cách tính khác của hộ kinh doanh/doanh nghiệp, hỏi người bán đang áp dụng mức nào | % |

## Bước 2: Tính

Dùng script đi kèm để tính chính xác. Script không cần cài thêm thư viện:

```bash
python scripts/tinh_gia.py --gia-von 85000 --phi-phan-tram 14.5 --phi-co-dinh 6000 --ads-moi-don 12000 --ty-le-hoan 5 --mat-moi-don-hoan 30000 --lai-muc-tieu 20
```

- Có `--gia-ban` thì script tính lãi thực của mức giá đó.
- Có `--lai-muc-tieu` (% lãi trên giá bán) thì script tính giá bán cần đặt.
- Có `--giam-gia` thì script tính lãi sau khi giảm giá.
- Thêm `--json` nếu cần kết quả dạng máy đọc.

Không chạy được script thì tính tay bằng công thức:

```
Chi phí theo % = Giá bán × (tổng % phí + % thuế)
Chi phí cố định/đơn = Giá vốn + phí cố định + ads/đơn + (tỷ lệ hoàn × mất mỗi đơn hoàn)
Lãi = Giá bán − Chi phí theo % − Chi phí cố định/đơn
Giá bán cần đặt = Chi phí cố định/đơn ÷ (1 − tổng % phí − % thuế − % lãi mục tiêu)
Giá hòa vốn = Chi phí cố định/đơn ÷ (1 − tổng % phí − % thuế)
```

## Bước 3: Trình bày

1. **Bảng chi phí** từng khoản, ghi nguồn hoặc nhãn giả định.
2. **Ba mức giá**: hòa vốn, giá đề xuất (đạt lãi mục tiêu), giá niêm yết gợi ý (cao hơn để còn chỗ giảm giá khi chạy khuyến mãi).
3. **So với khoảng giá thị trường**, nếu đã chạy `shop-nghien-cuu-doi-thu`. Nếu giá đề xuất cao hơn thị trường nhiều, nêu rõ các cách xử lý: giảm chi phí, bán combo để tăng giá trị đơn, hoặc định vị cao cấp hơn.
4. **Độ nhạy**: lãi thay đổi thế nào nếu phí ads tăng gấp đôi, hoặc tỷ lệ hoàn lên 15%.

## Lưu ý về giá niêm yết

Gợi ý giá niêm yết cao hơn để có chỗ giảm giá là cách làm phổ biến. Tuy vậy, giá gốc dùng để tính % giảm phải là giá shop từng bán thật, không nâng khống rồi giảm. Làm vậy là gây hiểu nhầm cho khách và có thể bị sàn xử lý.

## Bước tiếp theo

→ `shop-viet-listing` để viết trang sản phẩm, hoặc `shop-thiet-ke-khuyen-mai` nếu đang chuẩn bị đợt sale.

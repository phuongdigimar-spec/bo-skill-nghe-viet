---
name: hcvp-mua-sam-bao-gia
description: 'Quy trình mua sắm cho văn phòng: lập đề nghị mua, yêu cầu báo giá gửi nhà cung cấp, so sánh 3 báo giá theo tổng tiền có VAT, hạng mục thiếu, giao hàng, bảo hành (kèm script Python), tờ trình chọn nhà cung cấp, nghiệm thu. Dùng khi người dùng nói "so sánh 3 báo giá", "mua bàn ghế văn phòng", "xin báo giá máy in", "làm tờ trình chọn nhà cung cấp", "bên nào rẻ hơn", "lập đề nghị mua sắm", hoặc đưa file báo giá.'
---

# Mua sắm và so sánh báo giá

Mua sắm là chỗ dễ bị nghi ngờ nhất trong hành chính. Một bảng so sánh minh bạch, cùng tiêu chí, có số liệu truy được, vừa giúp chọn đúng vừa bảo vệ người làm.

## Đầu vào cần hỏi

1. Cần mua gì, số lượng, quy cách tối thiểu, ai đề nghị, dùng vào việc gì.
2. Quy trình của đơn vị (từ `ho-so-van-phong.md`): hạn mức, số báo giá cần có, ai duyệt.
3. Ngân sách được duyệt (nếu có).
4. Các báo giá đã nhận: file, ảnh, email.

## Bước 1: Yêu cầu báo giá cùng một chuẩn

Gửi cùng một nội dung cho mọi nhà cung cấp để so được:

```
Kính gửi <NCC>, <đơn vị> đề nghị báo giá:
| # | Hạng mục | Quy cách | Số lượng | Đơn vị tính |
Yêu cầu: giá đã/chưa gồm VAT (ghi rõ), thời gian giao, địa điểm giao, bảo hành, điều khoản thanh toán, hiệu lực báo giá.
Hạn gửi báo giá: <ngày>. Đầu mối: <tên, email công việc>.
```

## Bước 2: So sánh bằng script

Nhập báo giá vào CSV, tên hạng mục viết giống nhau giữa các nhà cung cấp. Đơn giá ghi số thuần, chưa VAT.

```bash
python scripts/so_sanh_bao_gia.py --tao-mau bao-gia-mau.csv
python scripts/so_sanh_bao_gia.py bao-gia.csv
python scripts/so_sanh_bao_gia.py bao-gia.csv --json
```

Script tính tổng trước VAT, VAT, tổng sau VAT cho từng nhà cung cấp, đánh dấu bên báo giá thiếu hạng mục (không xếp hạng tổng để tránh so lệch), tính chênh lệch % so với bên thấp nhất, chỉ ra đơn giá thấp nhất từng hạng mục, thời gian giao chậm nhất và bảo hành ngắn nhất.

Tính tay nếu cần: Tổng = Σ (số lượng × đơn giá) × (1 + VAT%). Thuế suất VAT lấy đúng như ghi trên báo giá, không tự áp.

## Bước 3: Bảng so sánh và tờ trình

```
| Tiêu chí | NCC A | NCC B | NCC C |
| Tổng sau VAT | | | |
| Đủ hạng mục, đúng quy cách | | | |
| Giao hàng | | | |
| Bảo hành | | | |
| Thanh toán | | | |
| Hiệu lực báo giá | | | |
Đề xuất: <NCC>, lý do: <…>. Nếu không chọn bên rẻ nhất, nêu rõ vì sao.
```

Dùng khung tờ trình trong `hcvp-soan-cong-van-to-trinh`, đính kèm các báo giá gốc.

## Nguyên tắc

- Mọi số trong bảng lấy từ báo giá gốc (xem `hcvp-chong-bia-so-lieu`). Không tự ước giá thị trường.
- Kiểm tra báo giá có tên, dấu hoặc chữ ký của nhà cung cấp, ngày và hiệu lực.
- Người đề xuất có quan hệ với nhà cung cấp thì nêu ra để lãnh đạo biết.
- Claude chỉ so sánh và đề xuất. Người có thẩm quyền duyệt chọn nhà cung cấp.

## Bước tiếp theo

→ `hcvp-tai-san-van-phong-pham` để ghi tăng tài sản sau khi nhận hàng. → `hcvp-soan-cong-van-to-trinh` để làm tờ trình chọn nhà cung cấp.

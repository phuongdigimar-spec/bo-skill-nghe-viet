---
name: xnk-landed-cost
description: 'Tính giá vốn hàng nhập về tới kho (landed cost) và phân bổ cho từng mặt hàng trong lô: tiền hàng, cước quốc tế, bảo hiểm, thuế nhập khẩu, thuế tiêu thụ đặc biệt, VAT nhập khẩu, local charge, phí hải quan, vận chuyển nội địa. Có script Python phân bổ theo trị giá, trọng lượng, thể tích. Dùng khi người dùng hỏi "hàng về tới kho giá bao nhiêu một cái", "tính giá vốn lô hàng nhập", "so giá FOB và CIF", "chia cước cho từng mã hàng thế nào", "cần chuẩn bị bao nhiêu tiền thuế", "nhập về bán giá này có lời không".'
---

# Tính landed cost và phân bổ theo mặt hàng

Giá trên invoice chỉ là một phần. Cước, bảo hiểm, thuế, phí cảng, phí dịch vụ, vận chuyển nội địa cộng lại có thể làm giá vốn đổi hẳn. Phân bổ sai làm mặt hàng nặng, cồng kềnh trông lãi hơn thực tế.

## Bước 1: Gom dữ liệu

| Nhóm | Dữ liệu | Nguồn |
|---|---|---|
| Hàng | Mã hàng, số lượng, đơn giá, trọng lượng, thể tích | Invoice, packing list |
| Điều kiện giao hàng | EXW, FOB, CFR, CIF... | Hợp đồng |
| Vận chuyển | Cước quốc tế, phụ phí | Báo giá forwarder có ngày |
| Bảo hiểm | Phí bảo hiểm hoặc tỷ lệ | Đơn bảo hiểm, báo giá |
| Thuế | Thuế suất NK, TTĐB (nếu có), VAT của từng mã | Tra theo mã HS đã chốt, biểu thuế hiện hành |
| Tỷ giá | Tỷ giá dùng tính thuế và ghi sổ | Người dùng xác nhận |
| Phí sau khi hàng về | Local charge, dịch vụ hải quan, kiểm tra chuyên ngành, nâng hạ, vận chuyển về kho | Hóa đơn, báo giá |

Thuế suất để trống thì không tính. Ghi `[cần tra]` theo `xnk-gac-cong-khai-bao-hai-quan`.

## Bước 2: Chạy script

```bash
python scripts/landed_cost.py --tao-mau hang.csv
python scripts/landed_cost.py hang.csv --ty-gia 25000 --dieu-kien FOB --cuoc 1200 --bao-hiem 150 --phi-noi-dia 18000000
```

- `--phan-bo-cuoc` và `--phan-bo-phi`: `gia-tri`, `trong-luong`, `the-tich`, `so-luong`. Cước biển LCL hay hàng cồng kềnh nên chia theo thể tích, hàng nặng theo trọng lượng.
- `--bao-hiem-pct`: tính bảo hiểm theo tỷ lệ trên (tiền hàng + cước) nếu chưa có số tiền.
- `--vat-khong-khau-tru`: dùng khi doanh nghiệp không được khấu trừ VAT đầu vào, VAT nhập khẩu sẽ cộng vào giá vốn.
- `--json`: xuất kết quả cho bảng tính.

Công thức script dùng, để kiểm tra tay:

```
Trị giá tính thuế (ước tính) = (tiền hàng + cước phân bổ + bảo hiểm phân bổ) × tỷ giá
Thuế NK = Trị giá tính thuế × thuế suất NK
Thuế TTĐB = (Trị giá tính thuế + thuế NK) × thuế suất TTĐB
VAT NK = (Trị giá tính thuế + thuế NK + thuế TTĐB) × thuế suất VAT
Landed cost = Trị giá tính thuế + thuế NK + TTĐB + phí nội địa phân bổ (+ VAT nếu không khấu trừ)
```

Script chưa tính thuế bảo vệ môi trường, thuế phòng vệ thương mại và các khoản điều chỉnh trị giá đặc thù. Có thì cộng tay và ghi rõ. Cách xác định trị giá hải quan chính thức theo quy định hiện hành, số thuế chính thức theo tờ khai.

## Bước 3: Trình bày

1. Bảng giả định: tỷ giá, điều kiện giao hàng, cách phân bổ, nguồn thuế suất.
2. Bảng từng mặt hàng: trị giá tính thuế, từng loại thuế, phí, landed cost, giá vốn mỗi đơn vị.
3. Tổng tiền cần chuẩn bị, tách riêng VAT nhập khẩu (tiền phải nộp trước dù được khấu trừ sau).
4. Độ nhạy: giá vốn đổi thế nào nếu tỷ giá tăng, cước tăng, hoặc không có C/O ưu đãi.

## Bước tiếp theo

→ `xnk-bao-gia-incoterms` nếu cần so điều kiện mua FOB và CIF. → `xnk-bao-cao-chi-phi-logistics` để theo dõi chi phí qua nhiều lô.

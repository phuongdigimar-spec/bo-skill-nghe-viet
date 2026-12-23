---
name: bds-phuong-an-vay-mua-nha
description: 'Lập phương án vay mua nhà cho khách: tính số tiền vay từ giá nhà và vốn tự có, lịch trả nợ theo dư nợ giảm dần hoặc trả đều, lãi ưu đãi rồi thả nổi theo nhiều kịch bản, ân hạn gốc, tỷ lệ trả nợ trên thu nhập, xuất lịch chi tiết ra CSV (kèm script Python). Dùng khi người dùng hỏi "vay 2 tỷ 20 năm mỗi tháng trả bao nhiêu", "hết ưu đãi lãi lên thì trả thế nào", "lương 40 triệu mua được nhà bao nhiêu", "so sánh vay 15 năm và 25 năm", "lập bảng trả nợ cho khách". Không phải tư vấn tài chính.'
---

# Phương án vay mua nhà

Khách thường chỉ nhớ con số lãi ưu đãi năm đầu. Cú sốc đến khi hết ưu đãi và lãi thả nổi. Một bảng tính rõ ràng theo nhiều kịch bản giúp khách tự quyết có vay nổi hay không, và giúp môi giới không hứa những điều mình không kiểm soát.

## Đầu vào cần hỏi

| Thông tin | Nguồn |
|---|---|
| Giá nhà, vốn tự có, hoặc số tiền muốn vay | Khách |
| Thời hạn vay (tháng) | Khách, trong giới hạn ngân hàng cho phép |
| Lãi ưu đãi, số tháng ưu đãi | Bảng tính hoặc thông báo của ngân hàng khách đang làm việc |
| Cách tính lãi sau ưu đãi (lãi tham chiếu + biên độ) | Hợp đồng tín dụng mẫu của ngân hàng |
| Các kịch bản lãi thả nổi muốn thử | Khách chọn, ví dụ mức hiện tại, cao hơn vài điểm, cao hơn nhiều |
| Cách trả: gốc đều hay tổng trả đều, có ân hạn gốc không | Ngân hàng |
| Thu nhập ròng hằng tháng của hộ | Khách, nếu muốn tính tỷ lệ trả nợ |

Không tự đặt lãi suất theo trí nhớ. Chưa có số ngân hàng thì ghi rõ là kịch bản minh họa.

## Tính bằng script

```bash
python scripts/vay_mua_nha.py --so-tien-vay 2000000000 --thoi-han-thang 240 --lai-uu-dai 7.5 --thang-uu-dai 24 --lai-tha-noi 10,12,14 --thu-nhap 45000000
```

- `--gia-nha` và `--von-tu-co` thay cho `--so-tien-vay`.
- `--kieu tra-deu` nếu ngân hàng tính tổng trả đều. Mặc định `goc-deu` (dư nợ giảm dần, gốc chia đều).
- `--an-han-goc 12` nếu 12 tháng đầu chỉ trả lãi.
- `--csv lich.csv` để xuất lịch từng tháng của kịch bản đầu. `--json` để máy đọc. `--mau` in lệnh mẫu.

Công thức tính tay (gốc đều): gốc mỗi kỳ = số vay ÷ số kỳ. Lãi kỳ = dư nợ đầu kỳ × lãi năm ÷ 12. Tổng trả kỳ = gốc + lãi.

## Khung kết quả cho khách

```
Phương án vay: <số vay>, <thời hạn>, <cách trả>, nguồn lãi suất: <ngân hàng, ngày>
| Kịch bản lãi sau ưu đãi | Trả tháng đầu | Trả tháng đầu sau ưu đãi | Tháng cao nhất | Tổng lãi | Trả nợ/thu nhập |
|---|---|---|---|---|---|
Nhận xét: kịch bản nào làm tỷ lệ trả nợ quá sức hộ gia đình (ngưỡng do khách và ngân hàng đặt)
Việc cần hỏi ngân hàng: phí trả trước hạn, bảo hiểm khoản vay, cách tính lãi theo ngày, biên độ
Lưu ý: bảng minh họa, số chính thức theo hợp đồng tín dụng.
```

## Nguyên tắc

- Luôn có kịch bản lãi tăng. Không chỉ trình bày năm ưu đãi.
- Không khuyên khách nên vay hay không, nên chọn ngân hàng nào. Claude không phải chuyên gia tư vấn tài chính được cấp phép. Khách tự quyết sau khi hỏi ngân hàng.
- Không hứa "giá nhà tăng sẽ bù lãi".
- Thông tin thu nhập của khách là dữ liệu nhạy cảm (`bds-bao-mat-khach-hang`).

## Bước tiếp theo

→ `bds-dan-khach-xem-nha` khi khách đã biết tầm tài chính phù hợp. → `bds-tu-van-khach-mua` để lọc lại danh sách căn theo khả năng vay.

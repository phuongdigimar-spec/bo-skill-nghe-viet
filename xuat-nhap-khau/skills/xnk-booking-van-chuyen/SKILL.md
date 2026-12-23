---
name: xnk-booking-van-chuyen
description: 'So sánh báo giá cước và đặt chỗ vận chuyển quốc tế: đường biển FCL, LCL, hàng không, đường bộ. Quy đổi về cùng một tổng chi phí trên cùng một điều kiện, tính CBM, trọng lượng tính cước hàng không, chọn loại container, lập yêu cầu booking và chi tiết shipping instruction. Dùng khi người dùng nói "so sánh giúp 3 báo giá forwarder", "hàng 8 khối nên đi LCL hay FCL", "đi air tính cước theo cân nặng nào", "soạn booking request", "gửi SI cho hãng tàu", "forwarder báo giá all-in có thiếu phí gì không".'
---

# So sánh cước và booking

Báo giá cước rẻ nhất trên giấy thường chưa phải tổng chi phí rẻ nhất. Phụ phí, local charge, thời gian chuyển tải, số ngày lưu container miễn phí mới quyết định chi phí thật. Skill này đưa mọi báo giá về cùng một mặt bằng.

## Đầu vào cần hỏi

- Hàng: số kiện, kích thước từng kiện, trọng lượng cả bì, hàng thường hay hàng nguy hiểm, hàng lạnh, quá khổ.
- Tuyến: nơi nhận hàng, cảng đi, cảng đến, nơi giao cuối. Ngày hàng sẵn sàng, ngày cần có hàng.
- Điều kiện giao hàng (để biết phí nào doanh nghiệp phải trả).
- Các báo giá đã nhận, có ngày và hiệu lực.

## Tính nhanh

```
CBM mỗi kiện = dài (m) × rộng (m) × cao (m); tổng CBM = CBM mỗi kiện × số kiện
Hàng không: trọng lượng thể tích = thể tích quy đổi theo hệ số của hãng/forwarder [cần xác nhận hệ số]
Trọng lượng tính cước = lớn hơn giữa trọng lượng thực và trọng lượng thể tích
```

Không tự áp hệ số quy đổi hay sức chứa container theo trí nhớ. Hỏi forwarder hoặc lấy trong báo giá. Sức chứa thực tế còn tùy cách xếp và giới hạn trọng lượng đường bộ.

## Bảng so sánh báo giá

| Mục | Forwarder A | Forwarder B | Forwarder C |
|---|---|---|---|
| Ngày báo giá / hiệu lực | | | |
| Cước chặng chính | | | |
| Phụ phí (nhiên liệu, mùa cao điểm, ...) | | | |
| Phí tại đầu đi | | | |
| Phí tại đầu đến (local charge, D/O, ...) | | | |
| Vận chuyển nội địa | | | |
| **Tổng quy đổi VND** | | | |
| Thời gian vận chuyển, chuyển tải | | | |
| Lịch chạy, ngày cắt máng (cut-off) | | | |
| Số ngày miễn lưu container, lưu bãi | | | |
| Phí chưa bao gồm, điều kiện thay đổi giá | | | |

Ô nào báo giá không ghi thì để `[hỏi lại]`, không coi là bằng 0.

## Yêu cầu booking và shipping instruction

```
Shipper / Consignee / Notify party: <theo hợp đồng hoặc L/C>
Cảng đi / cảng đến / nơi giao: ...
Hàng hóa: mô tả, mã HS (nếu yêu cầu), số kiện, trọng lượng cả bì, CBM
Container: loại, số lượng | Hàng nguy hiểm: có/không (cần tài liệu an toàn nếu có)
Ngày hàng sẵn sàng: ... | Tàu/chuyến mong muốn: ...
Loại vận đơn, số bản gốc, cước trả trước/trả sau: ...
Yêu cầu đặc biệt: ...
```

Thông tin trên shipping instruction phải khớp chứng từ đã soát ở `xnk-soat-bo-chung-tu`, vì vận đơn sẽ in theo đó.

## Bước tiếp theo

→ `xnk-theo-doi-lo-hang` để theo dõi từ lúc booking tới khi hàng về kho. → `xnk-landed-cost` để cập nhật giá vốn với cước đã chốt.

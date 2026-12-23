---
name: xnk-soat-bo-chung-tu
description: 'Soát bộ chứng từ của một lô hàng: hợp đồng, commercial invoice, packing list, vận đơn (B/L hoặc AWB), C/O, chứng thư bảo hiểm, giấy chứng nhận kiểm tra, tờ khai. Đối chiếu chéo tên hàng, số lượng, trọng lượng, thể tích, trị giá, Incoterms, các bên, cảng, ký mã hiệu, báo từng điểm lệch. Dùng khi người dùng nói "kiểm tra bộ chứng từ trước khi gửi ngân hàng", "invoice với packing list có khớp không", "vận đơn nháp kiểm tra giúp", "soạn invoice và packing list", "chuẩn bị hồ sơ để khai hải quan".'
---

# Soát bộ chứng từ

Hải quan, ngân hàng, người mua đều đọc cùng một bộ chứng từ. Chỉ cần trọng lượng trên vận đơn khác packing list, hay tên người nhận sai một chữ, là có thể bị hỏi, bị chậm thông quan hoặc bị từ chối thanh toán.

## Đầu vào cần hỏi

- Các chứng từ hiện có (bản nháp hoặc bản chính), dạng file hoặc dán nội dung.
- Hợp đồng và L/C (nếu có) làm chuẩn đối chiếu.
- Mục đích: khai hải quan, xuất trình ngân hàng, gửi người mua.

Trước khi phân tích, nhắc người dùng che số tài khoản và thông tin cá nhân không cần thiết theo `xnk-bao-mat-du-lieu`.

## Bảng đối chiếu chéo

| Thông tin | Hợp đồng / L/C | Invoice | Packing list | Vận đơn | C/O | Bảo hiểm | Khớp? |
|---|---|---|---|---|---|---|---|
| Người bán / người gửi hàng | | | | | | | |
| Người mua / người nhận hàng / bên được thông báo | | | | | | | |
| Mô tả hàng | | | | | | | |
| Mã HS (nếu ghi) | | | | | | | |
| Số lượng, đơn vị | | | | | | | |
| Số kiện, loại kiện | | | | | | | |
| Trọng lượng tịnh / cả bì | | | | | | | |
| Thể tích | | | | | | | |
| Đơn giá, tổng trị giá, tiền tệ | | | | | | | |
| Incoterms | | | | | | | |
| Cảng đi, cảng đến | | | | | | | |
| Số container, số chì | | | | | | | |
| Ký mã hiệu | | | | | | | |
| Ngày chứng từ, ngày giao hàng | | | | | | | |

Ô nào không có thông tin để trống, không suy đoán.

## Kiểm tra thêm

- Phép tính trên invoice: số lượng × đơn giá, cộng tổng. Trọng lượng cộng dồn trên packing list.
- Vận đơn: loại vận đơn, số bản gốc, cách ghi người nhận hàng (đích danh hay theo lệnh) có đúng yêu cầu thanh toán không, cước trả trước hay trả sau khớp Incoterms không.
- Chứng thư bảo hiểm: số tiền bảo hiểm, điều kiện bảo hiểm theo hợp đồng hoặc L/C, ngày phát hành không muộn hơn ngày giao hàng.
- Thứ tự ngày tháng hợp lý: hợp đồng, invoice, ngày xếp hàng, ngày cấp C/O.

## Khung kết quả

```markdown
## Kết quả soát bộ chứng từ lô <số lô>
Tổng điểm lệch: ... (Nghiêm trọng: ... | Cần sửa: ... | Lưu ý: ...)

| # | Chứng từ | Nội dung lệch | Theo chuẩn (HĐ/LC) | Đề xuất | Ai sửa |
|---|---|---|---|---|---|
```

Nghiêm trọng là lỗi có thể làm từ chối thanh toán hoặc sai tờ khai. Không tự sửa số liệu cho khớp. Ghi rõ chứng từ nào cần bên nào phát hành lại.

## Soạn invoice, packing list

Nếu người dùng nhờ soạn: chỉ dùng số liệu từ hợp đồng và dữ liệu đóng hàng thật. Trường thiếu ghi `[cần xác nhận]`. Không làm invoice có trị giá khác giao dịch thật.

## Bước tiếp theo

→ `xnk-gac-cong-khai-bao-hai-quan` để chạy checklist trước khi nộp tờ khai. → `xnk-luu-tru-ho-so` để lưu bộ chứng từ đã chốt.

---
name: ketoan-du-bao-dong-tien
description: 'Lập dự báo dòng tiền 13 tuần (một quý cuốn chiếu) cho doanh nghiệp nhỏ và hộ kinh doanh: tiền đầu kỳ, thu từ khách theo lịch công nợ, chi nhà cung cấp, lương, thuế, bảo hiểm, thuê nhà, trả nợ vay, chỉ ra tuần thiếu tiền và cách xử lý. Dùng khi chủ doanh nghiệp hỏi "tháng sau có đủ tiền trả lương không", "dự báo dòng tiền", "tiền mặt còn chạy được bao lâu", "khi nào cần vay thêm", "lập kế hoạch thu chi quý tới", "sao lãi mà vẫn hết tiền".'
---

# Dự báo dòng tiền 13 tuần

Doanh nghiệp nhỏ ít khi chết vì lỗ, mà hay chết vì hết tiền. Dự báo theo tuần cho 13 tuần đủ chi tiết để thấy trước tuần nào thiếu, và đủ ngắn để số liệu còn đáng tin.

## Đầu vào cần hỏi

1. Số dư tiền mặt và tiền gửi ngân hàng tại ngày bắt đầu (đã đối chiếu, xem `ketoan-doi-chieu-ngan-hang`).
2. Công nợ phải thu: khách, số tiền, hạn thanh toán, khách này thường trả đúng hạn hay chậm bao lâu.
3. Công nợ phải trả và các khoản chi cố định: lương, bảo hiểm, thuê mặt bằng, điện nước, trả gốc và lãi vay, thuế theo lịch nộp.
4. Doanh thu dự kiến mới (bán chịu hay thu ngay), kế hoạch mua hàng, đầu tư.
5. Mức tiền tối thiểu chủ doanh nghiệp muốn luôn giữ.

## Quy trình

1. **Tuần 1–4 dựa vào số đã biết**: hóa đơn đã xuất, đơn hàng đã ký, lịch chi cố định.
2. **Tuần 5–13 dựa vào giả định**: doanh thu bình quân, tỷ lệ thu đúng hạn. Mỗi giả định ghi rõ nguồn (ví dụ "bình quân 3 tháng gần nhất theo sổ").
3. **Thu theo thực tế trả tiền**, không theo ngày hóa đơn. Khách hay trả chậm 20 ngày thì lùi 3 tuần.
4. **Chi thuế theo lịch hạn nộp** người dùng đã xác nhận (`ketoan-lich-han-nop`).
5. **Tìm tuần thiếu**: tiền cuối tuần thấp hơn mức tối thiểu.
6. **Chạy kịch bản**: khách lớn trả chậm thêm 1 tháng, doanh thu giảm 20%.

## Khung kết quả

```
# Dự báo dòng tiền 13 tuần từ … đến …
| Dòng | T1 | T2 | … | T13 |
|---|---|---|---|---|
| Tiền đầu tuần | | | | |
| Thu từ khách (theo công nợ) | | | | |
| Thu khác | | | | |
| Chi nhà cung cấp | | | | |
| Lương & bảo hiểm | | | | |
| Thuế | | | | |
| Thuê, điện nước, chi cố định | | | | |
| Trả nợ vay | | | | |
| Tiền cuối tuần | | | | |
| So với mức tối thiểu | | | | |
## Tuần cảnh báo và số tiền thiếu
## Giả định chính (nguồn)
## Kịch bản xấu
## Phương án: đẩy nhanh thu, giãn chi, vay ngắn hạn, hoãn đầu tư
```

## Phương án khi thiếu tiền

- Đẩy nhanh thu: nhắc khách sắp đến hạn, chiết khấu thanh toán sớm (`ketoan-thu-hoi-no`).
- Giãn chi: thương lượng lại lịch trả nhà cung cấp, ưu tiên khoản có phạt.
- Không đề xuất trì hoãn nộp thuế hay bảo hiểm như một giải pháp, vì phát sinh tiền chậm nộp và rủi ro pháp lý.

## Nguyên tắc

- Tách rõ số đã chắc chắn và số giả định. Dự báo chỉ tốt bằng giả định của nó.
- Cập nhật mỗi tuần: thay tuần vừa qua bằng số thực tế, thêm một tuần mới ở cuối.
- Lời khuyên vay vốn chỉ dừng ở mức cần bao nhiêu và khi nào. Chọn sản phẩm vay là việc của chủ doanh nghiệp và ngân hàng.

## Bước tiếp theo

→ `ketoan-thu-hoi-no` nếu thiếu tiền do khách chậm trả. → `ketoan-ngan-sach-thuc-te` để kiểm soát chi theo kế hoạch.

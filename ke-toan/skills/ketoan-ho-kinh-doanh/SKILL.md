---
name: ketoan-ho-kinh-doanh
description: 'Hỗ trợ chủ hộ kinh doanh, cá nhân kinh doanh về sổ sách và thuế: xác định phương pháp nộp thuế đang áp dụng, ghi sổ doanh thu chi phí đơn giản, theo dõi hóa đơn và tiền thu, chuẩn bị số liệu kê khai theo kỳ, lưu chứng từ, chuẩn bị khi chuyển đổi phương pháp hoặc lên doanh nghiệp. Dùng khi người dùng nói "hộ kinh doanh khai thuế thế nào", "tôi bán hàng online có phải nộp thuế không", "ghi sổ doanh thu cho hộ kinh doanh", "chuyển từ thuế khoán sang kê khai", "có nên lên công ty không".'
---

# Hộ kinh doanh: sổ sách và kê khai

Quy định về thuế và sổ sách cho hộ kinh doanh đã và đang thay đổi khá nhiều: cách tính thuế, phương pháp khoán hay kê khai, ngưỡng doanh thu chịu thuế, nghĩa vụ dùng hóa đơn điện tử hoặc máy tính tiền, sổ kế toán bắt buộc. Vì vậy skill này luôn bắt đầu bằng việc xác nhận chế độ đang áp dụng, không giả định.

## Đầu vào cần hỏi

1. Ngành nghề, địa điểm kinh doanh, có bán online hay qua sàn không.
2. Phương pháp nộp thuế hộ đang áp dụng theo thông báo hoặc đăng ký với cơ quan thuế. Không rõ thì đề nghị xem thông báo gần nhất hoặc hỏi cơ quan thuế quản lý.
3. Doanh thu ước tính năm, có dùng hóa đơn điện tử hay máy tính tiền không.
4. Tỷ lệ thuế GTGT và TNCN theo ngành, ngưỡng doanh thu không phải nộp thuế. **Người dùng xác nhận theo văn bản hiện hành.**
5. Đang ghi chép bằng gì: sổ tay, Excel, phần mềm bán hàng.

## Sổ ghi chép tối thiểu

Dù áp dụng phương pháp nào, nên có ba sổ đơn giản. Mẫu sổ chính thức, nếu bắt buộc, người dùng lấy theo quy định hiện hành:

| Sổ | Cột chính |
|---|---|
| Doanh thu | Ngày, số hóa đơn hoặc chứng từ, nội dung, kênh bán (cửa hàng, sàn, chuyển khoản), số tiền |
| Chi phí | Ngày, chứng từ, nội dung, nhà cung cấp, số tiền, thanh toán bằng gì |
| Tiền | Thu, chi, số dư tiền mặt và từng tài khoản ngân hàng |

Mẹo thực tế: tách tài khoản ngân hàng kinh doanh khỏi tài khoản cá nhân. Đối chiếu doanh thu với tiền về từ sàn và chuyển khoản mỗi tháng (dùng script ở `ketoan-doi-chieu-ngan-hang`).

## Chuẩn bị số liệu kê khai

```
# Số liệu kê khai hộ kinh doanh - kỳ …
Phương pháp nộp thuế (người dùng xác nhận): …
| Nhóm ngành | Doanh thu | Tỷ lệ GTGT (xác nhận) | Thuế GTGT | Tỷ lệ TNCN (xác nhận) | Thuế TNCN | Nguồn số |
|---|---|---|---|---|---|---|
Doanh thu từ sàn đã được sàn khấu trừ, nộp thay (nếu có): …
Tổng thuế phải nộp trong kỳ: …
Hạn nộp: [xác nhận theo ketoan-lich-han-nop]
Việc cần làm: …
```

Doanh thu qua sàn thương mại điện tử: hỏi người dùng sàn có khấu trừ, nộp thay thuế không, lấy chứng từ khấu trừ từ sàn để tránh nộp trùng.

## Khi cân nhắc chuyển lên doanh nghiệp

Chỉ liệt kê các yếu tố để chủ hộ cân nhắc: quy mô doanh thu, nhu cầu xuất hóa đơn cho khách doanh nghiệp, số lao động, chi phí kế toán, trách nhiệm pháp lý, khả năng vay vốn. Quyết định cuối cần tư vấn thuế hoặc pháp lý.

## Nguyên tắc

- Không khẳng định "doanh thu dưới X thì không phải nộp thuế" hay nêu tỷ lệ thuế theo trí nhớ. Các con số này phải người dùng xác nhận từ văn bản hiện hành hoặc cơ quan thuế.
- Không gợi ý giấu doanh thu, chia nhỏ tài khoản để né thuế.
- Bảo mật số tài khoản, CCCD của chủ hộ (`ketoan-bao-mat-du-lieu`).

## Bước tiếp theo

→ `ketoan-lich-han-nop` để lập lịch kê khai, nộp thuế. → `ketoan-doi-chieu-ngan-hang` để khớp doanh thu với tiền thực nhận.

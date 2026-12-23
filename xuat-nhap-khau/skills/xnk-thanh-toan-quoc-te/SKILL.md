---
name: xnk-thanh-toan-quoc-te
description: 'Hỗ trợ chọn và làm việc với phương thức thanh toán quốc tế: chuyển tiền T/T, nhờ thu D/P và D/A, thư tín dụng L/C. Rà nháp L/C so với hợp đồng, liệt kê điều kiện khó đáp ứng, lập danh sách chứng từ và hạn xuất trình, xử lý bất hợp lệ. Dùng khi người dùng hỏi "nên thanh toán T/T hay L/C", "kiểm tra giúp L/C nháp", "L/C yêu cầu chứng từ gì", "ngân hàng báo bộ chứng từ bất hợp lệ", "trả trước 30% có rủi ro không", "khách xin đổi sang D/A". Không phải tư vấn tài chính hay đầu tư.'
---

# Thanh toán quốc tế

Thanh toán là chỗ doanh nghiệp dễ mất tiền nhất: trả trước rồi không nhận được hàng, giao hàng rồi không được trả, hoặc có L/C mà vẫn bị từ chối vì chứng từ lệch một chữ.

## Đầu vào cần hỏi

- Vai trò: người mua hay người bán. Giá trị lô, mức độ tin cậy đối tác.
- Phương thức đang đề xuất và lý do.
- Hợp đồng hoặc PI. Nháp L/C hoặc L/C đã phát hành nếu có.
- Ngân hàng doanh nghiệp đang làm việc. Phí ngân hàng và hạn mức: hỏi ngân hàng, không ước đoán.

## So sánh rủi ro (định tính)

| Phương thức | Người bán | Người mua | Ghi chú |
|---|---|---|---|
| T/T trả trước | An toàn | Rủi ro cao | Dùng khi tin đối tác hoặc giá trị nhỏ |
| T/T trả sau | Rủi ro cao | An toàn | Cần đối tác quen, có thể kết hợp bảo hiểm tín dụng |
| Nhờ thu D/P | Trung bình | Trung bình | Ngân hàng không cam kết trả tiền |
| Nhờ thu D/A | Cao hơn D/P | Thuận lợi | Người mua nhận chứng từ khi chấp nhận hối phiếu |
| L/C | Thấp hơn, nếu chứng từ phù hợp | Thấp hơn | Phí cao hơn, thủ tục chặt |

Lựa chọn cuối cùng là của doanh nghiệp, cân nhắc cùng ngân hàng.

## Rà nháp L/C

So từng mục với hợp đồng và khả năng thực tế:

```
[ ] Loại L/C, số tiền, đơn vị tiền tệ, dung sai số tiền và số lượng
[ ] Tên, địa chỉ người thụ hưởng đúng từng ký tự
[ ] Ngày hết hạn và nơi hết hạn
[ ] Ngày giao hàng chậm nhất khả thi với lịch tàu thực tế
[ ] Thời hạn xuất trình chứng từ sau ngày giao hàng đủ để gom chứng từ
[ ] Giao hàng từng phần, chuyển tải: cho phép hay cấm, có khớp lịch trình không
[ ] Cảng đi, cảng đến, Incoterms khớp hợp đồng
[ ] Mô tả hàng khớp hợp đồng, không có chi tiết người bán không đáp ứng được
[ ] Danh sách chứng từ: ai cấp, có lấy được không, số bản gốc và bản sao
[ ] Điều kiện khó: chứng từ do người mua ký, giấy chứng nhận khó xin, yêu cầu mâu thuẫn
[ ] Phí ngân hàng bên nào chịu
[ ] Quy tắc áp dụng ghi trong L/C
```

Điều kiện nào khó đáp ứng thì đề nghị sửa **trước khi giao hàng**, vì sau đó gần như mất quyền thương lượng.

## Khi bị báo bất hợp lệ

1. Đọc kỹ từng lỗi ngân hàng nêu, đối chiếu với nguyên văn L/C.
2. Phân loại: sửa được và xuất trình lại trong hạn, hay phải xin người mua chấp nhận bất hợp lệ.
3. Soạn email cho người mua và ngân hàng (xem `xnk-email-doi-tac`).
4. Ghi lại nguyên nhân để lô sau không lặp lại.

## Nguyên tắc

- Không đưa nhận định về tỷ giá, đầu tư, phòng ngừa rủi ro tỷ giá như lời khuyên tài chính. Đề nghị hỏi ngân hàng.
- Không chuyển tiền theo số tài khoản mới nhận qua email chưa xác minh. Xem `xnk-bao-mat-du-lieu`.

## Bước tiếp theo

→ `xnk-soat-bo-chung-tu` để kiểm tra bộ chứng từ trước khi xuất trình ngân hàng.

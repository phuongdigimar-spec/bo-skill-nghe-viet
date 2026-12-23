---
name: xnk-ra-soat-hop-dong
description: 'Rà soát hợp đồng mua bán hàng hóa quốc tế, đơn đặt hàng (PO), proforma invoice trước khi ký: mô tả hàng, quy cách chất lượng, số lượng và dung sai, giá và Incoterms, giao hàng, thanh toán, chứng từ yêu cầu, bảo hành, khiếu nại, bất khả kháng, luật áp dụng, giải quyết tranh chấp. Dùng khi người dùng nói "xem giúp hợp đồng NCC gửi", "PI này có thiếu gì không", "soạn hợp đồng xuất khẩu", "điều khoản thanh toán thế này có an toàn không", "khách đòi phạt chậm giao". Không thay luật sư.'
---

# Rà soát hợp đồng ngoại thương

Khi có sự cố, hợp đồng là thứ duy nhất hai bên cùng nhìn vào. Phần lớn tranh chấp XNK đến từ điều khoản mơ hồ: "hàng chất lượng tốt", "giao trong tháng", "thanh toán sau khi nhận hàng". Skill này tìm chỗ hở trước khi ký.

## Đầu vào cần hỏi

- Bản hợp đồng, PO hoặc PI. Doanh nghiệp là bên mua hay bên bán.
- Giao dịch lần đầu hay đối tác quen. Giá trị lô.
- Điều doanh nghiệp lo nhất: chất lượng, giao chậm, không được thanh toán, hàng bị giữ ở hải quan.
- Kết quả từ `xnk-tra-cuu-giay-phep-kiem-tra` và `xnk-xuat-xu-co` nếu đã có.

## Bảng rà soát

| Điều khoản | Câu hỏi kiểm tra | Mức rủi ro | Đề xuất sửa |
|---|---|---|---|
| Tên, địa chỉ các bên | Khớp giấy phép kinh doanh, khớp tên chủ tài khoản nhận tiền chưa | | |
| Mô tả hàng | Có model, quy cách, chất liệu, tiêu chuẩn đo được không | | |
| Số lượng | Đơn vị tính rõ chưa, dung sai bao nhiêu phần trăm, ai được chọn | | |
| Giá | Đơn vị tiền tệ, Incoterms kèm địa điểm và phiên bản | | |
| Giao hàng | Ngày hoặc khoảng ngày cụ thể, giao từng phần có được không, chuyển tải có được không | | |
| Đóng gói, ký mã hiệu | Quy cách đóng gói, nhãn, pallet, yêu cầu xử lý gỗ nếu có | | |
| Thanh toán | Phương thức, thời điểm, tỷ lệ đặt cọc, chứng từ đổi tiền | | |
| Chứng từ | Danh sách chứng từ người bán phải cung cấp, số bản, hạn gửi | | |
| Kiểm tra, giám định | Ai giám định, ở đâu, kết quả của ai là cuối cùng | | |
| Khiếu nại | Thời hạn khiếu nại, bằng chứng cần có, cách bồi thường | | |
| Bảo hành | Thời gian, phạm vi, ai chịu chi phí gửi trả | | |
| Phạt, bồi thường | Phạt chậm giao, chậm thanh toán, mức trần | | |
| Bất khả kháng | Định nghĩa, thời hạn thông báo, hệ quả | | |
| Luật áp dụng, tranh chấp | Luật nước nào, trọng tài hay tòa án, ở đâu, ngôn ngữ | | |

Mức rủi ro: Cao (có thể mất tiền hoặc mất hàng), Trung bình, Thấp.

## Cách trả kết quả

1. Bảng rà soát đã điền, sắp xếp rủi ro cao lên đầu.
2. Câu chữ đề xuất sửa bằng tiếng Anh và tiếng Việt cho từng điều khoản rủi ro cao.
3. Danh sách câu hỏi cần hỏi lại đối tác.
4. Điều khoản nên hỏi luật sư: luật áp dụng nước ngoài, trọng tài nước ngoài, giá trị lớn, điều khoản phạt bất thường.

## Nguyên tắc

- Không tự đặt mức phạt, thời hạn khiếu nại theo "thông lệ" không có nguồn. Đưa phương án để doanh nghiệp quyết.
- Hợp đồng phải khớp với L/C nếu thanh toán L/C. Lệch là nguồn gốc của bộ chứng từ bất hợp lệ.
- Claude hỗ trợ rà soát, không thay ý kiến pháp lý. Hợp đồng giá trị lớn hoặc đối tác mới nên có luật sư xem.

## Bước tiếp theo

→ `xnk-thanh-toan-quoc-te` nếu thanh toán bằng L/C hoặc nhờ thu. → `xnk-email-doi-tac` để gửi đối tác đề nghị sửa điều khoản.

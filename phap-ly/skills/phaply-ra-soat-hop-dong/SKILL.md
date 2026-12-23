---
name: phaply-ra-soat-hop-dong
description: 'Rà soát hợp đồng do đối tác gửi hoặc nội bộ soạn trước khi ký: kiểm tra chủ thể và thẩm quyền ký, đối tượng, giá và thanh toán, giao nhận, nghiệm thu, bảo hành, phạt và bồi thường, chấm dứt, giải quyết tranh chấp; chấm mức rủi ro từng điều và đề xuất câu sửa. Dùng khi người dùng nói "rà giúp hợp đồng này", "có nên ký không", "hợp đồng có bẫy gì không", "bên kia gửi dự thảo, góp ý giúp", "check hợp đồng mua bán/dịch vụ/thuê nhà xưởng".'
---

# Rà soát hợp đồng

Phần lớn tranh chấp hợp đồng bắt nguồn từ điều khoản mơ hồ hoặc thiếu, không phải từ điều khoản sai luật. Rà soát tốt là đọc hợp đồng như thể ngày mai sẽ có tranh chấp, và hỏi: điều này bảo vệ mình hay bảo vệ bên kia?

## Đầu vào cần có

1. Bản hợp đồng đầy đủ, kể cả phụ lục và tài liệu dẫn chiếu.
2. Mình là bên nào (mua/bán, thuê/cho thuê, cung cấp/sử dụng dịch vụ).
3. Bối cảnh thương mại: giá trị, thời hạn, mức quan trọng, quan hệ với đối tác, khả năng đàm phán.
4. Điều khoản "lằn ranh đỏ" trong `ho-so-phap-ly.md` (nếu có).

## Danh mục rà soát

| Nhóm | Câu hỏi kiểm tra |
|---|---|
| Chủ thể | Tên pháp nhân, mã số, địa chỉ khớp giấy tờ? Người ký có thẩm quyền hoặc giấy ủy quyền còn hạn? |
| Đối tượng | Hàng hóa/dịch vụ mô tả đủ quy cách, số lượng, chất lượng, tiêu chuẩn đo được? |
| Giá, thanh toán | Đã gồm thuế chưa, đồng tiền, tiến độ, điều kiện thanh toán, chứng từ, phạt chậm trả |
| Giao nhận, nghiệm thu | Địa điểm, thời hạn, chuyển rủi ro, thủ tục nghiệm thu, im lặng có coi là đồng ý không |
| Bảo hành, trách nhiệm | Thời hạn, phạm vi, giới hạn trách nhiệm, trường hợp loại trừ |
| Phạt, bồi thường | Mức phạt, trần phạt, có cộng dồn với bồi thường không [cần đối chiếu quy định hiện hành về mức phạt] |
| Chấm dứt | Ai được đơn phương chấm dứt, báo trước bao lâu, hậu quả, thanh toán phần đã làm |
| Bất khả kháng | Định nghĩa, nghĩa vụ thông báo, hậu quả khi kéo dài |
| Tranh chấp | Luật áp dụng, tòa án hay trọng tài, địa điểm, ngôn ngữ ưu tiên |
| Hình thức | Số bản, hiệu lực, sửa đổi phải bằng văn bản, phụ lục là phần không tách rời |

## Chấm mức rủi ro

- 🔴 Cao: có thể gây thiệt hại lớn hoặc mất quyền, cần sửa trước khi ký.
- 🟡 Trung bình: nên đàm phán, chấp nhận được nếu có lý do thương mại.
- 🟢 Thấp: chỉ sửa câu chữ cho rõ.

## Khung kết quả

```
Hợp đồng: <tên, bản ngày …> | Mình là: <bên …> | Giá trị: <…>
Kết luận nhanh: <ký được / ký sau khi sửa các điểm 🔴 / không nên ký khi chưa có luật sư>

| # | Điều | Vấn đề | Mức | Đề xuất câu sửa | Lý do |
|---|---|---|---|---|---|

Điều khoản còn thiếu: …
Câu hỏi cần hỏi đối tác: …
Căn cứ cần kiểm tra hiệu lực: …
```

## Nguyên tắc

- Đề xuất câu sửa cụ thể, không chỉ nói "cần làm rõ".
- Ghi rõ điều số mấy, trích đúng câu gốc để người đọc đối chiếu.
- Không kết luận điều khoản "vô hiệu" hay "trái luật" khi chưa qua `phaply-kiem-tra-hieu-luc-van-ban` và ý kiến luật sư.
- Hợp đồng giá trị lớn, có yếu tố nước ngoài, bất động sản, đầu tư: khuyên luật sư xem lại trước khi ký.

## Bước tiếp theo

→ `phaply-dieu-khoan-rui-ro` để viết phương án đàm phán cho các điểm 🔴, rồi `phaply-so-sanh-phien-ban-hop-dong` khi đối tác gửi lại bản sửa.

---
name: ketoan-chi-phi-duoc-tru
description: 'Rà soát chi phí trước khi tính thuế TNDN để nhận diện khoản có nguy cơ không được trừ: thiếu hóa đơn chứng từ, thanh toán tiền mặt vượt ngưỡng, không liên quan hoạt động kinh doanh, vượt mức khống chế, chi cá nhân, phúc lợi, tiền phạt, khấu hao không đúng, lương không có hợp đồng. Dùng khi người dùng hỏi "khoản này có được tính chi phí không", "rà chi phí trước quyết toán", "chi tiếp khách có được trừ không", "mua hàng không có hóa đơn tính sao", "điều chỉnh tăng chi phí không được trừ".'
---

# Rà soát chi phí được trừ

Chi phí hạch toán trên sổ chưa chắc được trừ khi tính thuế TNDN. Khoản bị loại khi kiểm tra sẽ làm tăng thuế phải nộp, kèm tiền chậm nộp và có thể bị phạt. Rà trước khi quyết toán giúp chủ động điều chỉnh hoặc bổ sung hồ sơ.

## Đầu vào cần hỏi

1. Sổ chi tiết các tài khoản chi phí trong kỳ, hoặc danh sách khoản chi cần hỏi.
2. Hóa đơn, chứng từ thanh toán, hợp đồng, quy chế nội bộ (quy chế lương thưởng, quy chế chi tiêu, công tác phí).
3. Ngành nghề, các ưu đãi thuế đơn vị đang được hưởng (nếu có).
4. Ngưỡng và mức khống chế đang áp dụng. **Người dùng xác nhận theo văn bản hiện hành**, vì các mức này thay đổi.

## Các nhóm điều kiện cần kiểm tra

Nhìn chung, một khoản chi cần thỏa ba câu hỏi. Chi tiết từng điều kiện người dùng đối chiếu với văn bản hiện hành:

1. **Có thực và liên quan** đến hoạt động sản xuất kinh doanh của đơn vị không.
2. **Có đủ hóa đơn, chứng từ** hợp pháp theo quy định không.
3. **Có chứng từ thanh toán không dùng tiền mặt** với khoản từ ngưỡng quy định trở lên không.

Ngoài ra, xem khoản chi có thuộc danh mục bị loại trừ hoặc có mức khống chế không.

## Khoản hay có vấn đề

| Nhóm | Câu hỏi cần đặt |
|---|---|
| Lương, thưởng | Có hợp đồng lao động, quy chế, bảng chấm công, đã chi trả thực tế chưa |
| Chi phúc lợi | Có quy chế, có nằm trong giới hạn người dùng xác nhận không |
| Tiếp khách, quà tặng | Có hóa đơn, mục đích kinh doanh rõ không |
| Chi cho cá nhân chủ DN | Có thật là chi cho hoạt động kinh doanh không |
| Tài sản, khấu hao | Đúng tiêu chuẩn, đúng khung, có giới hạn riêng (ví dụ một số loại xe) không |
| Mua hàng của cá nhân không có hóa đơn | Có lập bảng kê theo mẫu và đáp ứng điều kiện người dùng xác nhận không |
| Tiền phạt, tiền chậm nộp | Loại phạt nào, có bị loại trừ không |
| Chi phí trả trước, trích trước | Có căn cứ, có hoàn nhập đúng kỳ không |

## Khung kết quả

```
# Rà soát chi phí được trừ - kỳ …
| Khoản chi | Số tiền | Tài khoản | Vấn đề | Mức rủi ro | Việc cần làm (bổ sung chứng từ / điều chỉnh tăng) |
|---|---|---|---|---|---|
## Tổng chi phí có nguy cơ không được trừ (ước tính)
## Khoản có thể khắc phục bằng bổ sung hồ sơ
## Khoản nên đưa vào điều chỉnh khi quyết toán
## Quy định đã dùng: nội dung, nguồn, hiệu lực
```

## Nguyên tắc

- Skill chỉ chỉ ra nguy cơ, không đưa kết luận cuối cùng là "được trừ" hay "không được trừ". Kết luận thuộc về kế toán phụ trách, tư vấn thuế, và cuối cùng là cơ quan thuế.
- Không gợi ý lập chứng từ khống, hợp thức hóa khoản chi không có thật, hay tách nhỏ hóa đơn để né ngưỡng.
- Không nêu ngưỡng, mức khống chế theo trí nhớ. Ghi `[cần xác nhận]`.

## Bước tiếp theo

→ `ketoan-chuan-bi-to-khai` để đưa điều chỉnh vào tờ khai TNDN. → `ketoan-goi-y-hach-toan` nếu cần ghi lại khoản chi cho đúng bản chất.

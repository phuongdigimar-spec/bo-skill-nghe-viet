---
name: ketoan-tai-san-khau-hao
description: 'Quản lý tài sản cố định và công cụ dụng cụ: phân loại khi mua (tài sản cố định, công cụ dụng cụ hay chi phí), lập thẻ và sổ theo dõi, tính khấu hao theo phương pháp đơn vị đã đăng ký, phân bổ công cụ dụng cụ, xử lý thanh lý, nhượng bán, đánh giá lại, kiểm kê tài sản. Dùng khi người dùng hỏi "mua máy tính có phải tài sản cố định không", "tính khấu hao xe ô tô", "lập bảng khấu hao", "thanh lý tài sản hạch toán sao", "phân bổ công cụ dụng cụ mấy tháng", "kiểm kê tài sản cuối năm".'
---

# Tài sản và khấu hao

Tài sản ghi sai loại làm lệch chi phí từng kỳ. Khấu hao vượt mức cho phép có thể bị loại khi tính thuế. Skill này giúp ghi nhận đúng ngay từ đầu và giữ sổ theo dõi gọn.

## Đầu vào cần hỏi

1. Danh sách tài sản: tên, ngày đưa vào sử dụng, nguyên giá (giá mua cộng chi phí liên quan, chưa gồm thuế GTGT được khấu trừ), bộ phận sử dụng.
2. Tiêu chuẩn ghi nhận tài sản cố định đơn vị đang áp dụng (ngưỡng giá trị, thời gian sử dụng). **Người dùng xác nhận theo quy định hiện hành.**
3. Phương pháp khấu hao và thời gian khấu hao đã chọn cho từng nhóm, nằm trong khung quy định. Người dùng xác nhận khung.
4. Chính sách phân bổ công cụ dụng cụ của đơn vị.

## Bước 1: Phân loại khi mua

| Câu hỏi | Nếu có | Nếu không |
|---|---|---|
| Đạt đủ tiêu chuẩn tài sản cố định người dùng xác nhận? | Ghi tài sản cố định | Hỏi tiếp |
| Dùng được nhiều kỳ? | Công cụ dụng cụ, phân bổ dần | Chi phí trong kỳ |

Các trường hợp cần hỏi kỹ: tài sản dùng chung cho cá nhân chủ doanh nghiệp, xe ô tô (có thể có giới hạn riêng khi tính chi phí được trừ), tài sản đi thuê, nâng cấp sửa chữa lớn, phần mềm.

## Bước 2: Tính khấu hao

Phương pháp đường thẳng là phổ biến nhất:

```
Khấu hao năm = Nguyên giá ÷ thời gian khấu hao (năm)
Khấu hao tháng = Khấu hao năm ÷ 12
Tháng đầu: tính theo số ngày sử dụng nếu chính sách đơn vị quy định như vậy
Giá trị còn lại = Nguyên giá − khấu hao lũy kế
```

Phương pháp khác (số dư giảm dần, theo sản lượng) chỉ dùng khi đơn vị đã chọn và đáp ứng điều kiện. Hỏi người dùng.

## Khung sổ theo dõi

```
| Mã TS | Tên | Ngày sử dụng | Nguyên giá | Thời gian KH | KH tháng | KH lũy kế | Giá trị còn lại | Bộ phận | Ghi chú |
```

Thêm bảng khấu hao tháng theo bộ phận để ghi vào chi phí tương ứng. Bút toán gợi ý chuyển sang `ketoan-goi-y-hach-toan`.

## Thanh lý, nhượng bán, kiểm kê

- Thanh lý, nhượng bán: cần quyết định, biên bản, hóa đơn (nếu bán). Ghi giảm nguyên giá và khấu hao lũy kế, ghi nhận thu nhập và chi phí khác.
- Kiểm kê cuối năm: đối chiếu sổ với thực tế, ghi tài sản thiếu, thừa, hỏng, không còn dùng.
- Tài sản đã hết khấu hao vẫn dùng thì vẫn theo dõi trên sổ.

## Nguyên tắc

- Không tự nêu ngưỡng nguyên giá, khung thời gian khấu hao, hay giới hạn chi phí khấu hao được trừ. Đó là các số thay đổi theo văn bản, người dùng phải xác nhận.
- Thay đổi thời gian hay phương pháp khấu hao giữa chừng có điều kiện riêng. Báo người dùng kiểm tra trước khi làm.
- Bảng khấu hao là bản tính hỗ trợ, người phụ trách kế toán duyệt.

## Bước tiếp theo

→ `ketoan-khoa-so-cuoi-thang` để đưa khấu hao vào kỳ. → `ketoan-chi-phi-duoc-tru` nếu có tài sản nghi bị giới hạn chi phí.

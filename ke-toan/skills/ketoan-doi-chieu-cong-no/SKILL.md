---
name: ketoan-doi-chieu-cong-no
description: 'Đối chiếu công nợ phải thu khách hàng (TK 131) và phải trả nhà cung cấp (TK 331): lập bảng tổng hợp theo từng đối tượng, phân tích tuổi nợ, tìm chênh lệch với số bên kia xác nhận, soạn biên bản đối chiếu công nợ gửi khách và nhà cung cấp. Dùng khi người dùng nói "đối chiếu công nợ cuối năm", "khách báo số nợ khác sổ mình", "làm biên bản xác nhận công nợ", "ai đang nợ mình bao nhiêu", "tổng hợp phải trả nhà cung cấp", hoặc chuẩn bị quyết toán, kiểm toán.'
---

# Đối chiếu công nợ

Công nợ sai thì báo cáo sai, đòi tiền nhầm, trả tiền trùng. Đối chiếu định kỳ với từng khách và nhà cung cấp giúp phát hiện sớm, và biên bản có xác nhận hai bên là chứng từ quan trọng khi quyết toán.

## Đầu vào cần hỏi

1. Sổ chi tiết công nợ theo đối tượng (131, 331) kỳ cần đối chiếu, có số dư đầu kỳ, phát sinh, số dư cuối kỳ.
2. Danh sách hóa đơn chưa thanh toán, ngày hóa đơn, hạn thanh toán theo hợp đồng.
3. Nếu đã có: biên bản hoặc bảng kê bên kia gửi.
4. Ngày chốt đối chiếu.

## Quy trình

1. **Tổng hợp theo đối tượng.** Kiểm tra tổng chi tiết bằng số dư tài khoản tổng hợp trên bảng cân đối số phát sinh. Không bằng thì tìm lỗi trước, đừng gửi biên bản.
2. **Soát số dư bất thường.** Khách hàng có số dư Có (trả trước hoặc trả thừa), nhà cung cấp có số dư Nợ (ứng trước). Số dư nhỏ treo lâu, đối tượng trùng tên hoặc trùng mã số thuế.
3. **Phân tích tuổi nợ.** Chia theo nhóm: chưa đến hạn, quá hạn 1–30, 31–90, 91–180, trên 180 ngày. Nhóm quá hạn lâu đưa sang `ketoan-thu-hoi-no`.
4. **So với số bên kia.** Lập bảng chênh lệch theo từng chứng từ: hóa đơn bên kia chưa ghi, tiền đã chuyển nhưng bên kia chưa nhận, hàng trả lại, chiết khấu, phí chuyển khoản bị trừ.
5. **Soạn biên bản** cho từng đối tượng cần xác nhận.

## Khung biên bản đối chiếu

```
BIÊN BẢN ĐỐI CHIẾU CÔNG NỢ
Ngày chốt số liệu: …/…/…
Bên A: <tên, MST, địa chỉ, người đại diện>
Bên B: <tên, MST, địa chỉ, người đại diện>
1. Số dư đầu kỳ ngày …: … đ (Bên … nợ Bên …)
2. Phát sinh trong kỳ: tăng … đ (bảng kê hóa đơn đính kèm) / giảm … đ (thanh toán, trả lại, chiết khấu)
3. Số dư cuối kỳ ngày …: … đ. Bằng chữ: …
Hai bên thống nhất số liệu trên. Nếu có chênh lệch, ghi rõ: …
Đại diện Bên A (ký, ghi rõ họ tên, đóng dấu)     Đại diện Bên B (ký, ghi rõ họ tên, đóng dấu)
```

Kèm email ngắn: đề nghị bên kia kiểm tra, ký xác nhận hoặc phản hồi chênh lệch trước một ngày cụ thể.

## Khung báo cáo nội bộ

```
# Công nợ <phải thu/phải trả> tại ngày …
## Tổng số dư, khớp với sổ cái: có/không
## Bảng tuổi nợ theo đối tượng
## Chênh lệch với bên kia và nguyên nhân
## Số dư bất thường cần xử lý
## Việc cần làm
```

## Nguyên tắc

- Mọi số trên biên bản phải truy về hóa đơn và chứng từ thanh toán (`ketoan-chong-bia-so-lieu`).
- Không tự ý xóa nợ hay bù trừ công nợ giữa các đối tượng khi chưa có thỏa thuận bằng văn bản và người có thẩm quyền duyệt.
- Việc trích lập dự phòng nợ khó đòi hay xử lý xóa nợ có điều kiện riêng theo quy định hiện hành. Chỉ nêu là cần xem xét, không tự kết luận.

## Bước tiếp theo

→ `ketoan-thu-hoi-no` cho các khoản quá hạn. → `ketoan-du-bao-dong-tien` để đưa lịch thu chi vào dự báo.

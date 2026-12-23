---
name: ketoan-tinh-luong-bao-hiem
description: Lập bảng lương tháng gồm lương theo ngày công, phụ cấp, làm thêm giờ, các khoản bảo hiểm bắt buộc phần người lao động và doanh nghiệp, thuế TNCN khấu trừ, tạm ứng, thực lĩnh, kèm bút toán gợi ý và bảng tổng hợp chi phí lương. Dùng khi người dùng nói "tính lương tháng này", "làm bảng lương có bảo hiểm", "lương gross ra net", "nhân viên nghỉ giữa tháng tính lương sao", "khấu trừ thuế TNCN cho nhân viên", "tổng chi phí một nhân viên là bao nhiêu". Mọi tỷ lệ phải do người dùng xác nhận theo quy định hiện hành.
---

# Tính lương và bảo hiểm

Bảng lương vừa ảnh hưởng thu nhập của từng người, vừa liên quan chi phí được trừ, thuế TNCN và bảo hiểm. Sai một tỷ lệ là sai cả bảng. Vì vậy skill này không tự điền tỷ lệ nào, mà lập bảng tham số để người dùng xác nhận trước.

## Đầu vào cần hỏi

1. Danh sách nhân viên dạng mã (NV01, NV02…), không cần họ tên đầy đủ hay CCCD (`ketoan-bao-mat-du-lieu`).
2. Từng người: loại hợp đồng, lương theo hợp đồng, mức lương đóng bảo hiểm, phụ cấp (khoản nào tính đóng bảo hiểm, khoản nào chịu thuế), số người phụ thuộc đã đăng ký, cư trú hay không cư trú.
3. Bảng chấm công: ngày công chuẩn của tháng, ngày công thực tế, giờ làm thêm theo loại.
4. Tạm ứng, khấu trừ khác.

## Bước 1: Bảng tham số (người dùng xác nhận)

| Tham số | Giá trị | Nguồn / hiệu lực |
|---|---|---|
| Tỷ lệ BHXH, BHYT, BHTN phần người lao động | [cần xác nhận] | |
| Tỷ lệ BHXH, BHYT, BHTN, bảo hiểm tai nạn lao động phần doanh nghiệp | [cần xác nhận] | |
| Kinh phí công đoàn (nếu có) | [cần xác nhận] | |
| Mức trần, mức sàn lương đóng bảo hiểm | [cần xác nhận] | |
| Giảm trừ bản thân, giảm trừ mỗi người phụ thuộc | [cần xác nhận] | |
| Biểu thuế TNCN từ tiền lương | [cần xác nhận] | |
| Hệ số làm thêm giờ theo loại ngày | [cần xác nhận] | |
| Các khoản phụ cấp được miễn thuế hoặc không tính đóng bảo hiểm | [cần xác nhận] | |

Không có giá trị nào được điền theo trí nhớ. Người dùng điền hoặc gửi văn bản để trích.

## Bước 2: Công thức

```
Lương theo công = Lương hợp đồng ÷ ngày công chuẩn × ngày công thực tế
Tổng thu nhập = Lương theo công + phụ cấp + tiền làm thêm + thưởng
BH người lao động = Lương đóng BH (sau khi áp trần/sàn) × tổng tỷ lệ phần NLĐ
Thu nhập chịu thuế = Tổng thu nhập − các khoản được miễn
Thu nhập tính thuế = Thu nhập chịu thuế − BH bắt buộc NLĐ − giảm trừ gia cảnh
Thuế TNCN = áp biểu thuế người dùng xác nhận (lũy tiến hoặc tỷ lệ cố định tùy trường hợp)
Thực lĩnh = Tổng thu nhập − BH NLĐ − thuế TNCN − tạm ứng − khấu trừ khác
Chi phí DN = Tổng thu nhập + BH phần doanh nghiệp + KPCĐ
```

Có công cụ chạy code thì lập bằng Excel có công thức hoặc Python, không nhẩm.

## Khung kết quả

```
# Bảng lương tháng … - <đơn vị>
## Bảng tham số đã xác nhận (nguồn, hiệu lực)
## Bảng lương chi tiết theo mã NV
## Tổng hợp: tổng thu nhập, BH NLĐ, BH DN, thuế TNCN, thực lĩnh, tổng chi phí
## Bút toán gợi ý (chờ duyệt, xem ketoan-goi-y-hach-toan)
## Trường hợp đặc biệt cần xem: nghỉ việc, thai sản, thử việc, cộng tác viên
```

## Nguyên tắc

- Trường hợp khó (thử việc, hợp đồng dưới thời hạn quy định, người nước ngoài, cộng tác viên, chi trả một lần) có cách tính thuế và bảo hiểm khác. Nêu ra để người dùng kiểm tra quy định, không tự áp.
- Bảng lương chi tiết chỉ gửi người có thẩm quyền. Báo cáo chung chỉ đưa số tổng.
- Bảng lương là bản tính hỗ trợ. Người phụ trách nhân sự, kế toán duyệt trước khi chi trả.

## Bước tiếp theo

→ `ketoan-goi-y-hach-toan` để ghi sổ lương và bảo hiểm. → `ketoan-chuan-bi-to-khai` khi đến kỳ khai thuế TNCN.

---
name: ketoan-bat-dau
description: Điểm bắt đầu và điều phối cho bộ skill kế toán - thuế dành cho doanh nghiệp nhỏ và hộ kinh doanh. Dùng khi người dùng nói chung chung như "giúp tôi làm kế toán", "công ty mới thành lập cần làm gì về sổ sách", "hộ kinh doanh của tôi phải khai thuế thế nào", "cuối tháng cần làm những việc gì", "nhận làm dịch vụ kế toán cho khách mới", hoặc chưa rõ nên gọi skill nào. Skill này hỏi thông tin đơn vị một lần, lưu vào hồ sơ đơn vị, rồi chỉ ra chuỗi skill ketoan-* phù hợp theo đúng thứ tự.
---

# Bắt đầu: hồ sơ đơn vị và chọn luồng việc

Bộ skill `ketoan-*` dùng cho kế toán nội bộ, kế toán dịch vụ nhận làm cho nhiều khách, và chủ hộ kinh doanh hay chủ doanh nghiệp nhỏ tự làm sổ. Các skill dùng chung một **hồ sơ đơn vị**. Trả lời một lần, những lần sau không bị hỏi lại.

## Bước 1: Lập hoặc đọc hồ sơ đơn vị

Tìm file `ho-so-don-vi.md` trong thư mục làm việc. Kế toán dịch vụ có nhiều khách thì mỗi khách một thư mục, mỗi thư mục một hồ sơ. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn. Câu nào người dùng chưa biết thì ghi "chưa rõ", không tự đoán:

1. Tên đơn vị, mã số thuế (có thể để trống nếu không muốn chia sẻ), ngành nghề chính.
2. Loại hình: hộ kinh doanh, doanh nghiệp tư nhân, công ty TNHH, công ty cổ phần, khác.
3. Chế độ kế toán đang áp dụng. **Người dùng tự xác nhận**, vì mỗi loại hình và quy mô có thể áp dụng chế độ khác nhau, và các văn bản này có thay đổi theo thời gian.
4. Phương pháp tính thuế GTGT (khấu trừ, trực tiếp, hay tỷ lệ trên doanh thu với hộ kinh doanh) và kỳ khai (tháng hay quý). Lấy theo thông tin đơn vị đã đăng ký với cơ quan thuế.
5. Phần mềm đang dùng: phần mềm kế toán, hóa đơn điện tử, ngân hàng điện tử, Excel tự lập.
6. Số lao động, có đóng bảo hiểm không, kỳ trả lương.
7. Năm tài chính, người ký báo cáo (kế toán trưởng hay người phụ trách kế toán), đơn vị có dùng dịch vụ kế toán bên ngoài không.

```markdown
# Hồ sơ đơn vị: <tên>
- Loại hình / ngành nghề:
- Chế độ kế toán (người dùng xác nhận):
- Phương pháp thuế GTGT / kỳ khai:
- Phần mềm kế toán / hóa đơn / ngân hàng:
- Lao động & bảo hiểm / kỳ lương:
- Năm tài chính / người ký:
- Ghi chú riêng (ưu đãi thuế, ngành đặc thù…):
- Cập nhật lần cuối: <ngày>
```

Lưu xong, báo người dùng có thể sửa bất cứ lúc nào. Không ghi số tài khoản ngân hàng, mật khẩu, số CCCD vào hồ sơ này (xem `ketoan-bao-mat-du-lieu`).

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Việc hằng tháng | `ketoan-soat-hoa-don-dau-vao` → `ketoan-goi-y-hach-toan` → `ketoan-doi-chieu-ngan-hang` → `ketoan-khoa-so-cuoi-thang` |
| Chuẩn bị khai thuế | `ketoan-lich-han-nop` → `ketoan-chuan-bi-to-khai` → `ketoan-chi-phi-duoc-tru` |
| Hộ kinh doanh | `ketoan-ho-kinh-doanh` → `ketoan-lich-han-nop` |
| Tiền và công nợ | `ketoan-doi-chieu-cong-no` → `ketoan-thu-hoi-no` → `ketoan-du-bao-dong-tien` |
| Lương | `ketoan-tinh-luong-bao-hiem` → `ketoan-goi-y-hach-toan` |
| Cuối năm / kiểm kê | `ketoan-kiem-ke-kho` → `ketoan-tai-san-khau-hao` → `ketoan-khoa-so-cuoi-thang` |
| Chủ DN muốn hiểu số | `ketoan-doc-bao-cao-tai-chinh` → `ketoan-ngan-sach-thuc-te` |
| Nhận thông báo của thuế | `ketoan-giai-trinh-co-quan-thue` |

Hai skill nền chạy ngầm trong mọi việc:
- `ketoan-chong-bia-so-lieu`: mọi số có chứng từ, mọi quy định thuế phải tra văn bản hiện hành.
- `ketoan-bao-mat-du-lieu`: che lương, CCCD, số tài khoản trước khi chia sẻ.

## Nguyên tắc chung cho mọi skill ketoan-*

- **Không bịa số, tỷ lệ, ngưỡng, thời hạn.** Thuế suất, tỷ lệ bảo hiểm, mức giảm trừ, hạn nộp đều thay đổi. Hỏi người dùng hoặc ghi "cần tra văn bản hiện hành".
- **Hỗ trợ, không thay chữ ký.** Kết quả là bản nháp để kế toán, kế toán trưởng hoặc tư vấn thuế kiểm tra và chịu trách nhiệm.
- **Kết quả dùng được ngay.** Bảng, checklist, mẫu công văn. Hạn chế lý thuyết.
- **Kết thúc bằng "Bước tiếp theo"** kèm một câu lý do.

## Bước tiếp theo

→ Skill đầu tiên trong luồng việc vừa chọn ở bảng trên. Chưa biết bắt đầu từ đâu thì chạy `ketoan-lich-han-nop`, vì nhìn các mốc sắp đến hạn sẽ thấy ngay việc nào cần làm trước.

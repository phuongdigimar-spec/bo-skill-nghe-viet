---
name: nganhang-tai-san-bao-dam
description: 'Rà soát tài sản bảo đảm cho khoản vay: pháp lý (chủ sở hữu, đồng sở hữu, tình trạng thế chấp, quy hoạch, tranh chấp), tính tỷ lệ cho vay trên giá trị tài sản theo chính sách nội bộ, danh sách việc cần làm với định giá, công chứng, đăng ký biện pháp bảo đảm. Dùng khi người dùng hỏi "nhà này thế chấp được không", "đất đứng tên hai vợ chồng thì cần gì", "định giá 3 tỷ cho vay tối đa bao nhiêu", "checklist tài sản bảo đảm", "tài sản hình thành trong tương lai cần lưu ý gì".'
---

# Tài sản bảo đảm

Tài sản bảo đảm là lớp phòng vệ thứ hai, không thay nguồn trả nợ. Lỗi pháp lý ở tài sản thường chỉ lộ ra khi phải xử lý nợ, lúc đó đã muộn. Skill này giúp rà sớm.

## Đầu vào

- Loại tài sản: bất động sản, tài sản hình thành trong tương lai, xe, máy móc, hàng tồn kho, tiền gửi, giấy tờ có giá.
- Bản chụp giấy tờ sở hữu (đã che thông tin không cần), thông tin chủ sở hữu, đồng sở hữu.
- Kết quả định giá của bộ phận định giá hoặc đơn vị định giá được chấp thuận.
- Tỷ lệ cho vay tối đa trên giá trị tài sản theo chính sách nội bộ cho từng loại.

## Checklist pháp lý

| Mục | Kiểm tra | Ghi chú |
|---|---|---|
| Chủ sở hữu | Tên trên giấy tờ khớp giấy tờ tùy thân; tài sản chung vợ chồng, đồng sở hữu cần đủ người ký | |
| Tình trạng | Đang thế chấp nơi khác, bị kê biên, tranh chấp, hạn chế chuyển nhượng | Tra cứu theo quy trình đơn vị |
| Hiện trạng | Đo đạc, xây dựng khớp giấy tờ; người đang ở, đang thuê | Ghi nhận khi thẩm định thực địa |
| Quy hoạch | Có thuộc diện quy hoạch, giải tỏa | Hỏi cơ quan có thẩm quyền, không đoán |
| Tài sản tương lai | Pháp lý dự án, bảo lãnh của chủ đầu tư, tiến độ | Theo danh sách dự án nội bộ |

## Tính tỷ lệ cho vay

```
Giá trị tài sản dùng tính = giá trị định giá (nguồn: biên bản định giá ngày ...)
Số tiền vay tối đa theo tài sản = Giá trị tài sản × tỷ lệ cho vay nội bộ
Số tiền đề xuất = min(nhu cầu thực, theo khả năng trả nợ, theo tài sản)
```

Khoản vay phải qua được cả hai điều kiện: khả năng trả nợ (`nganhang-lich-tra-no`) và giá trị tài sản. Tài sản lớn không bù cho nguồn trả nợ yếu.

## Khung kết quả

```markdown
# Tài sản bảo đảm: <mã KH>
- Mô tả tài sản / chủ sở hữu:
- Pháp lý: đạt / cần bổ sung (liệt kê)
- Giá trị định giá (nguồn, ngày):
- Tỷ lệ cho vay nội bộ áp dụng (nguồn):
- Số tiền tối đa theo tài sản:
- Rủi ro: thanh khoản, biến động giá, hiện trạng
- Việc cần làm: định giá lại / công chứng / đăng ký bảo đảm / bảo hiểm tài sản (nếu chính sách yêu cầu)
```

## Nguyên tắc

- Claude không định giá tài sản và không đưa giá thị trường theo trí nhớ.
- Thủ tục công chứng, đăng ký biện pháp bảo đảm theo quy định hiện hành và hướng dẫn của pháp chế đơn vị.

## Bước tiếp theo

→ `nganhang-to-trinh-tin-dung` để tổng hợp phương án vay và tài sản vào tờ trình.

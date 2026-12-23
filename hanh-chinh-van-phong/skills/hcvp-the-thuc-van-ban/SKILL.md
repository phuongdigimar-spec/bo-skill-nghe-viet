---
name: hcvp-the-thuc-van-ban
description: 'Gác cổng thể thức và kỹ thuật trình bày văn bản hành chính: quốc hiệu tiêu ngữ, tên cơ quan, số ký hiệu, địa danh ngày tháng, trích yếu, chữ ký, dấu, nơi nhận, phông chữ, lề, cách viết hoa. Rà văn bản trước khi trình ký và phát hành, luôn nhắc đối chiếu quy định hiện hành mà đơn vị áp dụng. Dùng khi người dùng nói "kiểm tra thể thức giúp", "văn bản này trình bày đúng chưa", "ký thay ghi thế nào", "nơi nhận ghi sao", "viết hoa chỗ nào", hoặc trước khi đóng dấu phát hành.'
---

# Thể thức và kỹ thuật trình bày văn bản

Văn bản sai thể thức có thể bị trả lại, bị coi là không hợp lệ, hoặc đơn giản là làm đơn vị trông thiếu chuyên nghiệp. Cơ quan nhà nước phải theo quy định về công tác văn thư hiện hành. Doanh nghiệp thường tham khảo quy định đó và có quy chế riêng. Skill này rà theo các thành phần chung, còn chi tiết kỹ thuật (cỡ chữ, lề, vị trí) phải lấy theo quy định hoặc file mẫu đơn vị đang dùng.

## Bước 1: Xác định chuẩn đối chiếu

Hỏi hoặc đọc trong `ho-so-van-phong.md`: đơn vị áp dụng quy định nào, có quy chế văn thư hay file mẫu không. Không có thì rà theo các thành phần chung dưới đây và ghi rõ "chưa đối chiếu được với quy định cụ thể của đơn vị". Không tự nêu số hiệu văn bản quy định thể thức theo trí nhớ. Nếu người dùng đưa văn bản quy định, nhắc kiểm tra còn hiệu lực.

## Bước 2: Rà các thành phần

| Thành phần | Kiểm tra |
|---|---|
| Quốc hiệu, tiêu ngữ | Có đủ nếu đơn vị dùng, đúng chính tả, đúng cách trình bày theo mẫu |
| Tên cơ quan ban hành | Có cơ quan chủ quản nếu cần, viết đúng tên đăng ký |
| Số, ký hiệu | Lấy từ sổ đăng ký, ký hiệu đúng loại văn bản và đơn vị soạn |
| Địa danh, ngày tháng | Đúng địa danh, ngày tháng không viết tắt sai, ngày dưới 10 và tháng 1, 2 theo cách đơn vị quy định |
| Tên loại, trích yếu | Trích yếu ngắn, nêu đúng nội dung chính. Công văn có trích yếu dạng "V/v …" |
| Nội dung | Có căn cứ (nếu cần), bố cục rõ, không lẫn ngôi xưng |
| Thẩm quyền ký | Ký thay (KT.), thừa lệnh (TL.), thừa ủy quyền (TUQ.) dùng đúng trường hợp |
| Chức vụ, họ tên người ký | Khớp hồ sơ, không ghi học hàm học vị nếu quy chế không cho |
| Dấu | Đóng đúng vị trí theo quy định, không đóng dấu khi chưa có chữ ký |
| Nơi nhận | Có "Như trên", lưu văn thư, lưu đơn vị soạn thảo nếu đơn vị quy định |
| Dấu chỉ độ mật, độ khẩn | Chỉ ghi khi đúng quy định, không tự ý đóng |
| Phụ lục, số trang | Có số trang từ trang 2, phụ lục ghi rõ thuộc văn bản nào |

## Bước 3: Rà kỹ thuật trình bày

Khổ giấy, phông chữ Unicode, cỡ chữ từng thành phần, kiểu chữ đứng hay nghiêng, đậm hay thường, lề trên dưới trái phải, giãn dòng: đối chiếu với file mẫu hoặc quy định đơn vị. Ghi lệch cụ thể, ví dụ "trích yếu đang in nghiêng, mẫu đơn vị yêu cầu đứng đậm".

Viết hoa: tên riêng, tên cơ quan, chức danh khi đi với tên người, tên văn bản khi viện dẫn đầy đủ. Không viết hoa tùy hứng giữa câu để nhấn mạnh.

## Khung kết quả

```
RÀ THỂ THỨC: <tên văn bản>
Chuẩn đối chiếu: <quy định/file mẫu> | Hiệu lực: đã kiểm tra / cần kiểm tra
| # | Thành phần | Hiện trạng | Sửa thành | Mức (bắt buộc/nên sửa) |
Kết luận: đủ điều kiện trình ký / cần sửa <n> lỗi bắt buộc
```

## Không làm

- Không tự đánh số văn bản, không tự quyết người ký thay.
- Không coi kết quả rà là xác nhận cuối. Văn thư và người ký chịu trách nhiệm phát hành.

## Bước tiếp theo

→ `hcvp-so-cong-van-den-di` để vào sổ văn bản đi sau khi ký. → `hcvp-chong-bia-so-lieu` nếu văn bản có nhiều số liệu và căn cứ.

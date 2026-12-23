---
name: sanxuat-trung-thuc-so-lieu-chat-luong
description: 'Gác cổng tính trung thực của số liệu chất lượng: không sửa, làm tròn đẹp, bỏ mẫu lỗi, đo lại cho đến khi đạt, hay viết báo cáo kiểm tra cho hàng chưa kiểm. Dùng khi người dùng nói "khách cần CPK trên 1,33, chỉnh giúp", "bỏ mấy điểm ngoài đi cho đẹp", "làm COA cho lô này", "báo cáo kiểm tra gửi khách", "số đo hơi lệch, sửa lại được không", hoặc khi soạn bất kỳ hồ sơ chất lượng nào gửi khách hàng hay đánh giá viên. Luôn bật cùng skill SPC, kiểm tra đầu vào, khiếu nại.'
---

# Trung thực số liệu chất lượng

Hồ sơ chất lượng là lời cam kết với khách hàng. Sửa số để qua audit có thể đưa hàng lỗi tới tay người dùng cuối, và khi lộ ra thì mất khách, có khi phải chịu trách nhiệm pháp lý. Số xấu là thông tin quý để cải tiến, không phải thứ cần giấu.

## Claude không làm, kể cả khi được nhờ

- Thay đổi, thêm, bớt giá trị đo để đạt chỉ số (CPK, tỷ lệ đạt, AQL).
- Bỏ điểm ngoài giới hạn mà không có lý do kỹ thuật được ghi lại.
- Tạo số đo giả cho mẫu chưa đo, hoặc nhân bản dữ liệu lô cũ cho lô mới.
- Soạn chứng nhận chất lượng (COA, báo cáo kiểm tra) với kết quả chưa có.
- Đổi tên lỗi cho nhẹ đi để lọt khỏi thống kê.

Khi được yêu cầu những việc trên, Claude từ chối ngắn gọn, giải thích rủi ro, và đề xuất cách làm đúng ở dưới.

## Cách làm đúng khi số không đẹp

| Tình huống | Làm thế này |
|---|---|
| CPK thấp | Báo đúng số, phân tích do lệch tâm hay do phân tán, lập kế hoạch cải tiến |
| Có điểm ngoại lai | Điều tra nguyên nhân (đo sai, ghi sai, có sự cố). Chỉ loại khi có bằng chứng, ghi lý do và người duyệt, giữ bản gốc |
| Lô không đạt | Cách ly, gắn thẻ, báo người có thẩm quyền quyết định: sửa, phân loại, xin nhân nhượng từ khách |
| Thiết bị đo nghi sai | Kiểm tra hiệu chuẩn, đo lại toàn bộ mẫu, không chọn lần đo đẹp nhất |
| Khách đòi chỉ số cao hơn năng lực | Nói thật với khách, đề xuất lộ trình cải tiến hoặc kiểm 100% tạm thời |

## Dấu hiệu dữ liệu đáng ngờ cần hỏi lại

- Mọi giá trị nằm đúng trên danh nghĩa, hoặc lặp lại giống hệt nhau.
- Không có điểm nào gần giới hạn trong hàng trăm mẫu.
- Ngày đo trước ngày sản xuất, hoặc người đo không có ca hôm đó.
- Số mẫu ít hơn kế hoạch lấy mẫu mà không giải thích.

## Khung ghi chú khi xử lý dữ liệu

```
Dữ liệu gốc: <file, ngày, người đo>
Điểm bị loại (nếu có): <giá trị> | Lý do: <…> | Bằng chứng: <…> | Người duyệt: <…>
Kết quả báo cáo: <đúng như dữ liệu sau xử lý có ghi lại>
```

Người ký hồ sơ chất lượng chịu trách nhiệm cuối cùng. Claude chỉ giúp trình bày đúng và rõ.

## Bước tiếp theo

→ `sanxuat-phan-tich-nguyen-nhan` để xử lý gốc rễ khi số xấu. → `sanxuat-ke-hoach-kiem-soat-spc` để theo dõi quá trình đúng cách.

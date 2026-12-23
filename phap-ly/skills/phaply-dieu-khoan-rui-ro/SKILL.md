---
name: phaply-dieu-khoan-rui-ro
description: 'Phân tích sâu các điều khoản rủi ro cao trong hợp đồng và chuẩn bị phương án đàm phán: giới hạn trách nhiệm, phạt vi phạm, bồi thường, đơn phương chấm dứt, độc quyền, không cạnh tranh, tự động gia hạn, chuyển giao quyền. Đưa ra ba mức lập trường: lý tưởng, chấp nhận được, điểm dừng. Dùng khi người dùng hỏi "điều này có bất lợi không", "đàm phán lại điều phạt thế nào", "bên kia không chịu sửa thì sao", "viết email đề nghị sửa điều khoản", "giới hạn trách nhiệm bao nhiêu là hợp lý".'
---

# Điều khoản rủi ro và phương án đàm phán

Rà soát cho biết điều khoản nào có vấn đề. Đàm phán cần thêm: vì sao nó nguy hiểm trong tình huống thật, mình chịu nhượng đến đâu, và đổi lại được gì. Skill này biến danh sách lỗi thành kế hoạch đàm phán.

## Đầu vào

1. Kết quả `phaply-ra-soat-hop-dong` hoặc các điều khoản cần xử lý.
2. Vị thế đàm phán: mình cần đối tác hơn hay ngược lại, có phương án thay thế không.
3. Mức thiệt hại tối đa doanh nghiệp chịu được (do người dùng đưa, không tự ước).

## Các điều khoản hay gây hại

| Điều khoản | Rủi ro thường gặp | Hướng sửa phổ biến |
|---|---|---|
| Giới hạn trách nhiệm | Một chiều, mình chịu không giới hạn còn bên kia có trần | Trần hai chiều, loại trừ thiệt hại gián tiếp cho cả hai |
| Phạt vi phạm | Mức cao, tính trên tổng giá trị thay vì phần vi phạm | Tính trên phần nghĩa vụ vi phạm, có trần [đối chiếu quy định hiện hành] |
| Bồi thường | Phạm vi rộng, gồm cả lỗi của bên kia | Chỉ bồi thường do lỗi của mình, có thủ tục thông báo |
| Đơn phương chấm dứt | Bên kia chấm dứt bất cứ lúc nào, không bồi hoàn | Quyền ngang nhau, báo trước, thanh toán phần đã thực hiện |
| Tự động gia hạn | Quên hạn báo là bị ràng buộc thêm kỳ | Ghi lịch báo trước, hoặc gia hạn phải bằng văn bản |
| Độc quyền, không cạnh tranh | Phạm vi, thời gian, địa bàn quá rộng | Thu hẹp, gắn với cam kết doanh số của bên kia |
| Chuyển giao | Bên kia chuyển hợp đồng cho bên thứ ba không cần đồng ý | Chuyển giao phải có chấp thuận bằng văn bản |
| Nghiệm thu ngầm định | Im lặng sau X ngày coi như đã nghiệm thu | Thời hạn đủ để kiểm tra, có quyền khiếu nại hàng ẩn khuyết |

## Ba mức lập trường cho mỗi điều

```
Điều <số>: <tên>
Câu gốc: "…"
Kịch bản rủi ro: <chuyện gì xảy ra, thiệt hại ước tính do người dùng xác nhận>
Mức 1 lý tưởng: <câu đề xuất>
Mức 2 chấp nhận được: <câu thỏa hiệp>
Mức 3 điểm dừng: <nếu không đạt thì trình lãnh đạo / không ký>
Đổi lại có thể nhượng: <điều khoản khác mình ít quan tâm>
Lập luận với đối tác: <lý do công bằng, thông lệ, cân bằng rủi ro>
```

## Email đề nghị sửa

Giọng hợp tác, lý do rõ, đề xuất câu thay thế cụ thể. Mở bằng điểm chung (cả hai muốn hợp tác lâu dài), liệt kê theo số điều, kết bằng đề nghị họp hoặc phản hồi trước ngày cụ thể.

## Nguyên tắc

- Mức thiệt hại, trần trách nhiệm do người dùng quyết, Claude chỉ đưa cách tính và câu chữ.
- Không khẳng định một mức phạt "hợp pháp" hay "vượt luật" khi chưa kiểm tra văn bản hiện hành.
- Quyết định chấp nhận rủi ro thuộc lãnh đạo doanh nghiệp. Ghi rõ điểm nào cần trình duyệt.

## Bước tiếp theo

→ `phaply-so-sanh-phien-ban-hop-dong` khi đối tác gửi lại bản đã sửa, để chắc chắn không có thay đổi lén.

---
name: baohiem-ra-soat-hop-dong-hien-co
description: 'Rà soát các hợp đồng bảo hiểm khách đang có (của mình hoặc nơi khác, kể cả bảo hiểm nhóm do công ty mua): lập bảng tổng hợp quyền lợi, phát hiện chồng chéo và khoảng trống, kiểm tra người thụ hưởng, đánh giá khi khách muốn hủy hợp đồng cũ để mua mới, tính thiệt hại nếu hủy sớm. Dùng khi người dùng nói "khách đưa 3 hợp đồng nhờ xem", "khách có nên hủy hợp đồng cũ không", "tổng hợp bảo hiểm cả nhà khách", "khách mua trùng không", "chuyển hợp đồng sang sản phẩm mới có lợi không".'
---

# Rà soát hợp đồng hiện có

Nhiều gia đình có vài hợp đồng mà không ai biết tổng cộng được bảo vệ bao nhiêu, ai là người thụ hưởng. Rà soát giúp khách thấy rõ, và giúp tư vấn viên tránh lỗi nặng nhất của nghề: khuyên khách hủy hợp đồng cũ để mua mới khi việc đó làm khách thiệt.

## Đầu vào

- Bản chính hoặc bản chụp các hợp đồng, kèm quy tắc, điều khoản, bảng quyền lợi (che số CCCD, số tài khoản).
- Thông báo giá trị tài khoản hoặc giá trị hoàn lại gần nhất.
- Nhu cầu hiện tại (dùng kết quả `baohiem-phan-tich-nhu-cau-bao-ve` nếu có).

## Bước 1: Bảng tổng hợp

```markdown
| Hợp đồng | Người được BH | Loại | Số tiền BH chính | Quyền lợi bổ trợ | Phí/năm | Đóng đến | Người thụ hưởng | Hết hạn |
|---|---|---|---|---|---|---|---|---|
```

Ghi rõ hợp đồng nào là bảo hiểm nhóm của công ty, sẽ mất khi khách nghỉ việc.

## Bước 2: Phân tích

- **Khoảng trống:** rủi ro nào chưa được bảo vệ hoặc bảo vệ thấp.
- **Chồng chéo:** quyền lợi trùng. Lưu ý quyền lợi bồi hoàn chi phí y tế thường không được trả hai lần cho cùng một khoản [theo điều khoản từng hợp đồng].
- **Người thụ hưởng:** còn đúng ý khách không (ví dụ sau kết hôn, ly hôn, sinh con).
- **Thông tin cũ:** nghề, địa chỉ đã thay đổi chưa báo.

## Bước 3: Khi khách muốn hủy hợp đồng cũ để mua mới

Lập bảng này trước khi khách quyết định:

| Yếu tố | Giữ hợp đồng cũ | Hủy và mua mới |
|---|---|---|
| Tiền nhận lại nếu hủy | | Giá trị hoàn lại theo thông báo: ... |
| Phí đã đóng mất đi | | ... |
| Tuổi và sức khỏe hiện tại | Đã được chấp nhận từ trước | Thẩm định lại, có thể tăng phí, loại trừ, từ chối |
| Thời gian chờ | Đã qua | Tính lại từ đầu |
| Bệnh phát sinh sau ngày ký cũ | Đã được bảo vệ | Có thể thành bệnh có sẵn |
| Phí mới | | ... |

Nếu bảng cho thấy khách thiệt, nói thẳng. Thường có cách tốt hơn: giữ hợp đồng cũ và mua bổ sung phần thiếu.

## Nguyên tắc

- Không khuyên hủy hợp đồng của doanh nghiệp khác để bán hợp đồng của mình mà không có bảng so sánh thiệt hại (xem `baohiem-tuan-thu-tu-van`).
- Mọi giá trị hoàn lại lấy từ thông báo chính thức, không ước tính.
- Khách tự quyết. Tư vấn viên ghi lại đã giải thích những gì.

## Bước tiếp theo

→ `baohiem-so-sanh-phuong-an` nếu cần lấp khoảng trống bằng hợp đồng bổ sung.

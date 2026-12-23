---
name: bds-tin-dang-trung-thuc
description: 'Gác cổng tin đăng và tài liệu bán hàng bất động sản: rà câu hứa lợi nhuận, cam kết tăng giá, cam kết thuê lại, thông tin quy hoạch hay hạ tầng không có nguồn, giá ảo, ảnh không đúng thực tế, diện tích mập mờ, che giấu khuyết điểm; đề xuất câu thay thế trung thực mà vẫn hấp dẫn. Dùng trước khi đăng tin, gửi brochure, đăng video, hoặc khi người dùng hỏi "viết thế này có bị phạt không", "được ghi sinh lời không", "ghi sắp có metro được không", "tin này ổn chưa". Luôn bật sau bds-viet-tin-dang và bds-noi-dung-mang-xa-hoi.'
---

# Tin đăng trung thực

Tin đăng phóng đại có thể kéo được cuộc gọi, nhưng cũng kéo theo khách mất niềm tin, khiếu nại, bị nền tảng gỡ tin hoặc bị xử phạt. Quy định về thông tin kinh doanh bất động sản và quảng cáo thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành và quy định của nền tảng đăng tin.

## Các lỗi cần bắt

| Lỗi | Ví dụ cần sửa | Hướng viết lại |
|---|---|---|
| Hứa lợi nhuận, tăng giá | "Sinh lời 30%/năm", "mua là lãi", "x2 sau 2 năm" | Nêu dữ kiện: giá thuê hiện tại có hợp đồng, không dự báo |
| Cam kết thay chủ đầu tư | "Cam kết thuê lại 10%", "bao lợi nhuận" | Chỉ ghi nếu có văn bản chủ đầu tư, kèm điều kiện, và ghi rõ bên cam kết |
| Quy hoạch không nguồn | "Sắp có cầu", "sắp lên quận", "đón đầu sân bay" | Chỉ ghi khi có quyết định hoặc bản đồ công bố chính thức, ghi tên tài liệu |
| Giá ảo | Giá mồi thấp hơn thực tế để câu khách | Giá chào thật chủ đã đồng ý, ghi "thương lượng" nếu có |
| Diện tích mập mờ | "100 m²" mà không nói là đất, sàn hay thông thủy | Ghi rõ loại diện tích và nguồn |
| Pháp lý nói quá | "Sổ hồng riêng" khi chưa có sổ, "pháp lý chuẩn" | Ghi đúng tình trạng giấy tờ hiện có |
| Ảnh sai thực tế | Ảnh phối cảnh làm như ảnh thật, ảnh căn khác | Ghi "ảnh phối cảnh", "ảnh minh họa", hoặc dùng ảnh chụp thật |
| Giấu khuyết điểm lớn | Hẻm nhỏ, dính quy hoạch một phần, nhà xuống cấp | Nêu thật, chọn cách diễn đạt trung tính |
| Gây áp lực giả | "Chỉ còn 1 căn" khi còn nhiều, "giá tăng ngày mai" không có căn cứ | Chỉ nói khi đúng và có căn cứ |

## Quy trình

1. Nhận bản tin hoặc tài liệu. Đánh dấu từng câu: ✅ có nguồn, ⚠️ cần nguồn, ❌ phải bỏ.
2. Đối chiếu với phiếu căn (`bds-nhan-nguon-hang`) và kết quả `bds-kiem-tra-phap-ly`.
3. Viết lại câu ⚠️ và ❌ theo hướng nêu dữ kiện, không dự báo.
4. Kiểm tra thông tin cá nhân lộ trong ảnh hay chữ (`bds-bao-mat-khach-hang`).

## Khung kết quả

```
| Câu gốc | Vấn đề | Câu đề xuất |
|---|---|---|
Cần xác nhận trước khi đăng: <liệt kê>
Bản tin đã sửa: <toàn văn>
```

## Câu thay thế hay dùng

- Thay "sinh lời cao" bằng "đang cho thuê X đồng/tháng, hợp đồng còn đến [tháng/năm]".
- Thay "sắp có metro" bằng "cách ga [tên] khoảng X km theo bản đồ, tuyến đang [trạng thái theo nguồn]", hoặc bỏ.
- Thay "giá rẻ nhất khu" bằng "giá chào X tỷ, tương đương Y triệu/m² đất".

## Bước tiếp theo

→ `bds-noi-dung-mang-xa-hoi` để đưa tin đã duyệt lên lịch đăng. → `bds-viet-tin-dang` nếu cần viết lại từ đầu.

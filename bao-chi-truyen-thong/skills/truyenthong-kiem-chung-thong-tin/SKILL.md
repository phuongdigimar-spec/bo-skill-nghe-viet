---
name: truyenthong-kiem-chung-thong-tin
description: 'Gác cổng kiểm chứng thông tin đa nguồn cho phóng viên, biên tập viên và người làm PR: phân loại nguồn, xác nhận chéo ít nhất hai nguồn độc lập, kiểm tra ảnh, video, tài liệu, tài khoản mạng xã hội, nhận diện tin giả và tin cắt ghép. Dùng khi người dùng nói "tin này có thật không", "kiểm chứng giúp", "ảnh này có bị cắt ghép không", "nguồn này tin được không", "đăng được chưa", "trên mạng đang lan truyền", hoặc trước khi đăng bất kỳ thông tin gây tranh cãi, cáo buộc, số liệu nhạy cảm nào.'
---

# Kiểm chứng thông tin đa nguồn

Đăng nhanh mà sai thì mất uy tín lâu. Với người làm PR, phản hồi một tin đồn chưa kiểm chứng có khi còn làm tin đồn lan rộng hơn. Skill này là cổng chặn trước khi thông tin đi ra ngoài.

## Đầu vào cần có

- Thông tin cần kiểm chứng, nói thành từng mệnh đề cụ thể (ai, làm gì, khi nào, ở đâu, bao nhiêu).
- Nguồn ban đầu: người cung cấp, đường dẫn, tài liệu, ảnh, video.
- Mức độ nghiêm trọng nếu sai: ảnh hưởng danh dự cá nhân, cáo buộc pháp lý, an toàn cộng đồng.

## Bước 1: Tách mệnh đề và xếp hạng nguồn

| Cấp nguồn | Ví dụ | Dùng thế nào |
|---|---|---|
| Gốc, trực tiếp | Văn bản gốc có dấu, người trong cuộc trực tiếp, dữ liệu công khai của cơ quan có thẩm quyền | Nền chính, vẫn kiểm tra tính xác thực |
| Gián tiếp có danh tính | Người biết qua người khác, chuyên gia bình luận | Hỗ trợ, cần đối chiếu |
| Ẩn danh | Nguồn xin giấu tên | Chỉ dùng khi có lý do chính đáng và có xác nhận độc lập, xem `truyenthong-dao-duc-nghe-bao` |
| Lan truyền | Bài đăng mạng xã hội, ảnh chụp màn hình, tin nhắn chuyển tiếp | Chỉ là manh mối, không phải nguồn |

## Bước 2: Xác nhận chéo

- Mệnh đề quan trọng cần **ít nhất hai nguồn độc lập**. Hai người cùng nghe từ một người thứ ba chỉ tính là một nguồn.
- Cáo buộc nhắm vào một người hay tổ chức: **liên hệ bên bị nêu tên để họ phản hồi** trước khi đăng, ghi lại thời điểm liên hệ và câu trả lời (kể cả "từ chối bình luận").
- Số liệu: lần về đơn vị công bố đầu tiên, xem định nghĩa và kỳ báo cáo.

## Bước 3: Kiểm tra ảnh, video, tài liệu

- Tìm ảnh ngược bằng công cụ tìm kiếm hình ảnh để xem ảnh đã xuất hiện trước đó chưa.
- Đối chiếu thời tiết, biển hiệu, ngôn ngữ, bóng đổ với thời gian địa điểm được nêu.
- Tài liệu: so mẫu dấu, chữ ký, số văn bản, định dạng với văn bản thật cùng cơ quan. Hỏi thẳng cơ quan ban hành khi có thể.
- Tài khoản mạng xã hội: tuổi tài khoản, lịch sử đăng, dấu xác minh, có phải tài khoản giả mạo tên tương tự.

## Khung kết quả

```
Mệnh đề: …
Kết luận: Đã xác nhận / Xác nhận một phần / Chưa xác nhận / Sai
Nguồn 1: … (cấp, cách liên hệ, thời điểm)
Nguồn 2: …
Bên bị nêu tên đã phản hồi: Có / Chưa / Từ chối, thời điểm
Điểm còn nghi vấn: …
Đề xuất: Đăng / Đăng kèm ghi chú mức độ chắc chắn / Chưa đăng, cần thêm …
```

## Nguyên tắc

- Không xác nhận được thì nói "chưa xác nhận", không viết lửng lơ kiểu "được cho là" để né trách nhiệm.
- Claude không tự truy cập được nguồn ngoài nếu người dùng không cung cấp. Khi chỉ có một ảnh chụp màn hình, kết luận đúng là "chưa đủ căn cứ".
- Quyết định đăng thuộc về biên tập viên và tổng biên tập, hoặc lãnh đạo phê duyệt với phía PR.

## Bước tiếp theo

→ `truyenthong-dao-duc-nghe-bao` nếu bài có nguồn ẩn danh, đời tư hay người dễ bị tổn thương. → `truyenthong-viet-tin-bai` khi đã đủ xác nhận.

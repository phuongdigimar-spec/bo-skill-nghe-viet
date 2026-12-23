---
name: cntt-bao-mat-du-lieu
description: 'Bảo vệ dữ liệu cá nhân và dữ liệu nhạy cảm của khách hàng, người dùng cuối, nhân viên trong công việc IT: che thông tin trong log, ticket, ảnh chụp màn hình, bản dump cơ sở dữ liệu, dữ liệu kiểm thử; tối thiểu hóa dữ liệu; phân quyền truy cập; xử lý khi lỡ lộ. Dùng khi người dùng dán log có email, số điện thoại, muốn copy dữ liệu production về máy dev, hỏi "dùng dữ liệu thật để test được không", "gửi file này cho vendor có sao không", "lỡ commit dữ liệu khách", "che dữ liệu thế nào". Các skill cntt-* khác nên tự áp dụng.'
---

# Bảo mật dữ liệu cá nhân và nhạy cảm

Dữ liệu khách hàng thường lộ không phải do hacker, mà do một file log gửi qua chat, một bản dump để trên máy cá nhân, một ảnh chụp màn hình dán vào ticket. Pháp luật Việt Nam có quy định riêng về bảo vệ dữ liệu cá nhân, hợp đồng outsourcing thường có điều khoản bảo mật. Hỏi bộ phận pháp chế về văn bản hiện hành, skill này lo phần thực hành hằng ngày.

## Nhận diện dữ liệu cần che

| Mức | Ví dụ | Xử lý |
|---|---|---|
| Rất nhạy cảm | Số CCCD/hộ chiếu, số thẻ, tài khoản ngân hàng, dữ liệu sức khỏe, mật khẩu, token | Không đưa ra khỏi hệ thống gốc. Xóa hẳn khỏi log |
| Cá nhân | Họ tên, email, SĐT, địa chỉ, ngày sinh, IP, mã khách | Che hoặc thay bằng mã giả |
| Kinh doanh | Doanh thu khách, giá hợp đồng, mã nguồn của khách | Chỉ chia sẻ trong phạm vi NDA cho phép |

## Quy trình khi người dùng đưa dữ liệu

1. Trước khi phân tích, quét dữ liệu tìm các mẫu trên. Nếu thấy, nhắc người dùng và làm việc trên bản đã che.
2. Che nhất quán: cùng một người thì cùng một mã giả, để vẫn lần được luồng lỗi. Ví dụ `user_017`, `0912***678`, `n***@example.com`.
3. Chỉ giữ trường cần cho mục đích. Debug lỗi thanh toán không cần địa chỉ giao hàng.
4. Kết quả trả về (báo cáo, ticket, tài liệu) chỉ chứa bản đã che.

## Dữ liệu cho môi trường dev và test

- Mặc định dùng dữ liệu giả sinh ra, hoặc bản sao đã ẩn danh hóa. Không copy nguyên database production về máy dev.
- Nếu buộc phải dùng dữ liệu thật để tái hiện lỗi: cần người có thẩm quyền duyệt, giới hạn thời gian, làm trên môi trường được kiểm soát, xóa sau khi xong và ghi lại.
- Không để dữ liệu thật trong repo, file seed, ảnh tài liệu, slide demo.

## Chia sẻ với bên thứ ba và công cụ AI

- Gửi cho vendor, freelancer: kiểm tra hợp đồng và NDA cho phép gì, gửi phần tối thiểu, qua kênh công ty duyệt.
- Dán vào công cụ AI bên ngoài: tuân theo quy định công ty. Không dán dữ liệu khách chưa che, mã nguồn của khách khi hợp đồng cấm.

## Khi lỡ lộ dữ liệu

```
1. Dừng lan: thu hồi link, xóa tin nhắn, đổi quyền truy cập.
2. Ghi lại: dữ liệu gì, bao nhiêu bản ghi, lộ ở đâu, lúc nào, ai thấy được.
3. Báo ngay người phụ trách bảo mật / quản lý. Không tự im lặng xử lý.
4. Pháp chế quyết định việc thông báo cho khách hàng và cơ quan chức năng theo quy định hiện hành.
5. Sau đó: tìm nguyên nhân, sửa quy trình (xem cntt-xu-ly-su-co).
```

Nếu dữ liệu lộ qua commit Git, việc xóa commit không đủ. Xem `cntt-gac-cong-bao-mat-ma-nguon` phần xử lý secret bị lộ.

## Bước tiếp theo

→ `cntt-gac-cong-bao-mat-ma-nguon` để rà mã nguồn và cấu hình, vì dữ liệu thường lộ qua secret và lỗ hổng trong code.

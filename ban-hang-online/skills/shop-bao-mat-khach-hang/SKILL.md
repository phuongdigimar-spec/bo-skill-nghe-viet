---
name: shop-bao-mat-khach-hang
description: Che và bảo vệ thông tin cá nhân của khách hàng (họ tên, số điện thoại, địa chỉ, email, mã đơn gắn với người, ảnh có mặt khách, số tài khoản) trong file đơn hàng, ảnh chụp chat, báo cáo, bài đăng của shop bán hàng online. Dùng khi người dùng đưa file xuất đơn từ sàn, ảnh chụp tin nhắn khách, danh sách khách để phân tích, hoặc muốn đăng feedback khách lên mạng, gửi báo cáo cho nhân viên/đối tác/agency. Cũng dùng khi được hỏi "đăng feedback này có sao không", "gửi file khách cho bên chạy quảng cáo được không".
---

# Bảo mật thông tin khách hàng

Dữ liệu cá nhân của khách là thứ shop được khách tin tưởng giao cho. Làm lộ nó vừa mất lòng khách, vừa có thể vi phạm quy định về bảo vệ dữ liệu cá nhân của Việt Nam. Skill này giúp xử lý dữ liệu khách an toàn nhưng vẫn dùng được cho phân tích.

## Khi nhận file hoặc ảnh có dữ liệu khách

1. **Chỉ dùng cột cần thiết.** Phân tích doanh số chỉ cần ngày, sản phẩm, số lượng, giá, tỉnh/thành. Tên, số điện thoại, địa chỉ chi tiết không cần đưa vào báo cáo.
2. **Che trước khi trình bày.** Theo quy tắc:
   - Họ tên: `Nguyễn Văn An` → `Nguyễn V. A.` hoặc `Khách #017`
   - Số điện thoại: `0912345678` → `091****678`
   - Địa chỉ: chỉ giữ quận/huyện, tỉnh/thành
   - Email: `an.nguyen@example.com` → `a***@example.com`
   - Số tài khoản, CCCD: che toàn bộ
3. **Gom nhóm thay vì liệt kê từng người.** Ví dụ: "23 khách ở TP.HCM mua lần 2" thay cho danh sách tên.
4. Ghi một dòng cuối báo cáo: `Dữ liệu cá nhân đã được che.`

## Khi shop muốn đăng feedback hoặc ảnh khách

- Che tên, ảnh đại diện, số điện thoại trong ảnh chụp chat.
- Ảnh có mặt khách hoặc video khách quay: chỉ đăng khi khách đã đồng ý. Gợi ý shop xin phép bằng một tin nhắn ngắn, và đưa sẵn mẫu tin nhắn đó.
- Không bịa hoặc sửa nội dung feedback.

## Khi shop muốn chia sẻ dữ liệu cho bên thứ ba (agency, nhân viên mới, công cụ khác)

- Hỏi rõ mục đích. Chỉ chia sẻ phần dữ liệu tối thiểu cho mục đích đó.
- Nếu đưa danh sách khách cho bên khác (ví dụ tải lên làm tệp quảng cáo), nhắc shop xem lại điều khoản quyền riêng tư của mình và việc khách có đồng ý cho dùng dữ liệu hay không. Gợi ý shop hỏi luật sư nếu làm ở quy mô lớn.
- Không tự gửi dữ liệu khách tới bất kỳ đâu.

## Không làm

- Không tra cứu, ghép thông tin để tìm ra danh tính hay đời tư của một khách cụ thể, kể cả khi khách đó "boom hàng" hay chửi shop. Hướng xử lý đúng nằm ở `shop-xu-ly-doi-tra-khieu-nai`.
- Không đăng thông tin khách lên mạng để "bóc phốt".

## Bước tiếp theo

→ Dùng bản dữ liệu đã che cho `shop-bao-cao-doanh-so` hoặc `shop-phan-tich-don-huy-hoan`.

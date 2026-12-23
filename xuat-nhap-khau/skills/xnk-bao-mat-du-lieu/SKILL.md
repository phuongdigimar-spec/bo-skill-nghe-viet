---
name: xnk-bao-mat-du-lieu
description: 'Bảo vệ dữ liệu nhạy cảm trong xuất nhập khẩu: giá mua và biên lợi nhuận, danh sách nhà cung cấp và khách hàng, hợp đồng, số tài khoản ngân hàng, chữ ký số, tài khoản khai hải quan, CCCD hay hộ chiếu của người nhận hàng. Dùng khi người dùng dán invoice, hợp đồng, tờ khai, file khách hàng, hoặc hỏi "gửi invoice gốc cho khách được không", "forwarder xin bảng giá mua có nên đưa", "chia sẻ tài khoản khai hải quan cho dịch vụ", "NCC báo đổi số tài khoản". Luôn bật cùng skill email, báo cáo, chứng từ.'
---

# Bảo mật dữ liệu xuất nhập khẩu

Giá mua và tên nhà cung cấp là thứ đối thủ muốn biết nhất. Thông tin ngân hàng và tài khoản khai báo là thứ kẻ gian muốn chiếm nhất. Một email gửi nhầm hay một file chia sẻ quá rộng có thể làm mất khách hoặc mất tiền.

## Phân loại dữ liệu

| Mức | Ví dụ | Cách xử lý |
|---|---|---|
| Rất nhạy cảm | Tài khoản và mật khẩu hệ thống khai hải quan, chữ ký số, thông tin đăng nhập ngân hàng, CCCD, hộ chiếu | Không dán vào chat, không gửi qua email thường. Claude không nhận, không lưu, không nhập hộ |
| Nhạy cảm kinh doanh | Giá mua, biên lãi, hợp đồng, danh sách khách và NCC, landed cost | Chỉ chia sẻ cho người cần biết. Che khi gửi ra ngoài |
| Cá nhân | Tên, số điện thoại, địa chỉ người nhận hàng cá nhân | Che khi đưa vào báo cáo hoặc gửi bên thứ ba không cần |
| Thông thường | Lịch tàu, quy trình chung | Chia sẻ được |

## Quy tắc khi làm việc với Claude

- Trước khi dán file, xóa hoặc thay bằng mã: số tài khoản, CCCD, số điện thoại cá nhân. Ví dụ `KH-07`, `NCC-A`.
- Phân tích giá và biên lãi chỉ cần con số, không cần tên thật của đối tác.
- Claude không yêu cầu và không dùng mật khẩu, mã OTP, chữ ký số của người dùng.

## Tình huống hay gặp

- **Bán lại hàng, khách xin invoice gốc của NCC**: không đưa. Làm invoice của chính doanh nghiệp. Nếu cần chứng minh xuất xứ, đưa đúng chứng từ cần thiết, che giá mua nếu được phép.
- **Forwarder hoặc dịch vụ hải quan xin dữ liệu**: chỉ đưa thông tin cần cho việc khai và vận chuyển. Có thỏa thuận bảo mật nếu là đối tác lâu dài.
- **Ủy quyền khai báo**: dùng cơ chế ủy quyền hoặc hợp đồng dịch vụ đúng quy định, không đưa mật khẩu tài khoản của doanh nghiệp cho người ngoài.
- **Email báo đổi số tài khoản nhận tiền**: đây là dấu hiệu lừa đảo phổ biến nhất trong thương mại quốc tế. Không chuyển tiền theo email. Gọi lại đối tác qua số điện thoại đã biết từ trước, đối chiếu tên chủ tài khoản với tên trên hợp đồng. Xem `xnk-tham-dinh-nha-cung-cap`.

## Checklist trước khi gửi file ra ngoài

```
[ ] Người nhận đúng, đã kiểm tra lại địa chỉ email từng ký tự
[ ] File chỉ chứa phần người nhận cần
[ ] Giá mua, biên lãi, tên NCC đã che nếu không cần
[ ] Không có số tài khoản, CCCD, mật khẩu trong file hoặc ảnh chụp màn hình
[ ] File lớn hoặc nhạy cảm có đặt mật khẩu, mật khẩu gửi qua kênh khác
```

## Khi lỡ lộ dữ liệu

Báo ngay người phụ trách. Đổi mật khẩu, thu hồi quyền truy cập, báo ngân hàng nếu lộ thông tin tài khoản. Ghi lại sự việc: ngày, dữ liệu gì, gửi cho ai, đã xử lý gì. Quy định về bảo vệ dữ liệu cá nhân cần kiểm tra theo văn bản hiện hành.

## Bước tiếp theo

→ `xnk-email-doi-tac` để soạn email gửi đối tác với nội dung đã lọc. → `xnk-luu-tru-ho-so` để sắp xếp nơi lưu và phân quyền xem hồ sơ.

---
name: nganhang-danh-muc-ho-so-vay
description: 'Soạn danh mục hồ sơ vay theo từng loại khách và mục đích (vay mua nhà, mua xe, tiêu dùng, hộ kinh doanh, doanh nghiệp vốn lưu động, đầu tư tài sản), viết tin nhắn hướng dẫn khách chuẩn bị, và theo dõi hồ sơ còn thiếu. Dùng khi người dùng nói "gửi khách danh sách giấy tờ vay mua nhà", "hồ sơ vay hộ kinh doanh cần gì", "khách nộp thiếu, nhắc sao cho lịch sự", "làm checklist hồ sơ cho phòng", "kiểm tra bộ hồ sơ này đủ chưa".'
---

# Danh mục hồ sơ vay

Hồ sơ thiếu là lý do phổ biến nhất làm khoản vay chậm. Một danh mục rõ ràng, gửi một lần, giúp khách chuẩn bị đủ và RM theo dõi dễ.

## Bước 1: Xác định loại hồ sơ

Hỏi: loại khách, mục đích vay, có tài sản bảo đảm không, nguồn trả nợ. Nếu đơn vị có danh mục chuẩn, dùng đúng danh mục đó. Khung dưới chỉ là gợi ý để đối chiếu.

| Nhóm | Giấy tờ thường gặp |
|---|---|
| Pháp lý khách | Giấy tờ tùy thân, xác nhận tình trạng hôn nhân, thông tin cư trú. Doanh nghiệp: đăng ký kinh doanh, điều lệ, văn bản cử người đại diện, biên bản đồng ý vay theo điều lệ |
| Mục đích vay | Hợp đồng mua bán, đặt cọc, báo giá, hợp đồng đầu ra, phương án kinh doanh |
| Nguồn trả nợ | Hợp đồng lao động, sao kê lương, xác nhận thu nhập, hợp đồng cho thuê, sổ sách hộ kinh doanh, BCTC, tờ khai thuế |
| Tài sản bảo đảm | Giấy chứng nhận quyền sở hữu/sử dụng, đăng ký xe, hợp đồng tiền gửi, giấy tờ đồng sở hữu |
| Đồng ý của khách | Mẫu đồng ý tra cứu thông tin tín dụng, xử lý dữ liệu cá nhân theo mẫu đơn vị |

## Bước 2: Tin nhắn hướng dẫn khách

```
Chào anh/chị [tên], em gửi danh sách giấy tờ cho hồ sơ [mục đích vay]:
1. ...
2. ...
Anh/chị chuẩn bị bản chụp rõ nét, gửi qua [kênh chính thức của đơn vị].
Bản gốc em sẽ đối chiếu khi gặp. Mục nào chưa có, anh/chị báo em để tìm giấy tờ thay thế.
```

Nhắc khách không gửi giấy tờ qua kênh không chính thức, không gửi mật khẩu hay OTP (xem `nganhang-bao-mat-du-lieu-khach-hang`).

## Bước 3: Bảng theo dõi

| STT | Giấy tờ | Bắt buộc | Đã nhận | Đã đối chiếu gốc | Ghi chú |
|---|---|---|---|---|---|
| 1 | | Có/Không | Ngày | Có/Chưa | |

Khi kiểm tra bộ hồ sơ khách gửi: đối chiếu tên, ngày, số liệu giữa các giấy tờ. Thấy không khớp (tên công ty trên hợp đồng lao động khác sao kê, ngày ký bất thường) thì ghi chú để thẩm định hỏi lại, không tự kết luận làm giả.

## Nhắc hồ sơ thiếu

```
Chào anh/chị [tên], hồ sơ của mình còn thiếu: [mục]. 
Khi đủ, em trình duyệt được ngay. Anh/chị dự kiến gửi ngày nào để em sắp lịch ạ?
```

## Nguyên tắc

- Danh mục chính thức theo quy định đơn vị. Claude chỉ gợi ý đối chiếu.
- Không yêu cầu khách giấy tờ không cần cho khoản vay.

## Bước tiếp theo

→ `nganhang-tham-dinh-thu-nhap-ca-nhan` với khách cá nhân, hoặc `nganhang-phan-tich-tai-chinh-doanh-nghiep` với khách doanh nghiệp.

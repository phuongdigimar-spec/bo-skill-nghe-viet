---
name: xaydung-bao-mat-ho-so
description: 'Bảo vệ dữ liệu cá nhân và thông tin nhạy cảm trong ngành xây dựng: CCCD và hồ sơ công nhân, bảng lương tổ đội, thông tin chủ nhà, giấy tờ nhà đất, bản vẽ, giá thầu, báo giá nhà cung cấp, ảnh công trường có người, hồ sơ tai nạn. Che trước khi chia sẻ nhóm, đăng mạng, gửi đối tác. Dùng khi người dùng gửi danh sách công nhân, bảng chấm công, muốn đăng ảnh công trình lên Facebook, chia bản vẽ cho thầu phụ, hỏi "gửi hồ sơ công nhân cho bên kia được không", "đăng ảnh nhà khách có sao không". Các skill xaydung-* khác nên tự áp dụng.'
---

# Bảo mật hồ sơ và dữ liệu cá nhân

Công trường xử lý nhiều dữ liệu hơn người ta nghĩ: giấy tờ tùy thân của hàng chục công nhân, lương, tình trạng sức khỏe, thông tin nhà khách hàng, bản vẽ, giá thầu. Lộ ra có thể gây lừa đảo, mất thầu, hoặc mất lòng tin của chủ nhà. Quy định về bảo vệ dữ liệu cá nhân đang được siết chặt, hãy kiểm tra văn bản hiện hành khi xây quy trình cho công ty.

## Phân loại dữ liệu

| Mức | Ví dụ | Cách xử lý |
|---|---|---|
| Rất nhạy cảm | CCCD, số tài khoản, lương, sức khỏe, hồ sơ tai nạn, giấy tờ nhà đất của chủ | Chỉ người phụ trách giữ. Không gửi nhóm chung |
| Nhạy cảm kinh doanh | Giá thầu, báo giá NCC, dự toán nội bộ, hợp đồng | Chỉ chia cho người cần, ghi rõ không chuyển tiếp |
| Nội bộ dự án | Bản vẽ, tiến độ, nhật ký | Chia theo vai, không đăng công khai khi chủ đầu tư chưa đồng ý |
| Công khai được | Ảnh tiến độ đã che biển số nhà và mặt người, chủ nhà đồng ý | Dùng cho truyền thông |

## Quy trình

1. **Thu tối thiểu.** Hồ sơ công nhân chỉ thu những gì cần cho hợp đồng, bảo hiểm, đăng ký ra vào công trường.
2. **Che khi xử lý.** Khi nhờ Claude làm bảng chấm công, bảng lương, danh sách: thay tên bằng mã (`CN01`), che số giấy tờ và số tài khoản.
3. **Ảnh công trường.** Trước khi đăng: che biển số nhà, mặt người không đồng ý, biển số xe, bản vẽ dán trên tường. Xin phép chủ nhà.
4. **Gửi thầu phụ, nhà cung cấp.** Chỉ gửi phần bản vẽ và khối lượng liên quan, không gửi toàn bộ dự toán có giá.
5. **Hồ sơ tai nạn, sức khỏe.** Chỉ người có trách nhiệm xử lý giữ, không bàn trên nhóm chat chung.
6. **Kết thúc công trình.** Lưu trữ theo yêu cầu hợp đồng và quy định, xóa bản chụp giấy tờ cá nhân trên điện thoại.

## Mẫu xin phép chủ nhà đăng ảnh

```
Anh/chị [tên] ơi, bên em muốn đăng vài ảnh tiến độ công trình lên trang của công ty.
Em sẽ che số nhà, không ghi địa chỉ, không có mặt người nhà mình.
Anh/chị đồng ý thì em gửi ảnh để anh/chị xem trước khi đăng ạ.
```

## Không làm

- Không gom và chia sẻ danh sách công nhân, số điện thoại chủ nhà cho bên thứ ba.
- Không đưa giá thầu của đối thủ (nếu vô tình có được) vào báo giá của mình.
- Không đưa dữ liệu thật vào tài liệu mẫu, đào tạo, bài đăng.

## Bước tiếp theo

→ `xaydung-nhat-ky-cong-truong` để lập nhật ký có ghi mã thay cho thông tin cá nhân. → `xaydung-an-toan-cong-truong` cho hồ sơ huấn luyện an toàn của công nhân.

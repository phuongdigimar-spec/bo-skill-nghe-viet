---
name: bds-bao-mat-khach-hang
description: 'Bảo vệ dữ liệu cá nhân và thông tin nhạy cảm trong nghề bất động sản: ảnh sổ đỏ, sổ hồng, CCCD, hợp đồng, sao kê thu nhập, số điện thoại chủ nhà và khách, địa chỉ chính xác, tình trạng hôn nhân, nợ vay. Che trước khi đăng, chia sẻ nhóm, gửi đồng nghiệp hay đưa vào báo cáo. Dùng khi người dùng gửi ảnh sổ, CCCD, danh sách khách, muốn đăng ảnh giấy tờ lên tin, chia data khách cho đội, hỏi "đăng sổ lên có sao không", "gửi thông tin khách cho bên ngân hàng thế nào". Các skill bds-* khác nên tự áp dụng.'
---

# Bảo mật dữ liệu khách và chủ nhà

Môi giới cầm trong tay những thứ nhạy cảm nhất của một gia đình: giấy tờ nhà, giấy tờ tùy thân, thu nhập, nợ, chuyện ly hôn hay chia thừa kế. Lộ ra là có thể bị làm giả giấy tờ, lừa đảo, hoặc mất lòng tin vĩnh viễn. Quy định về bảo vệ dữ liệu cá nhân ở Việt Nam đang được siết chặt. Hãy kiểm tra văn bản hiện hành khi xây quy trình cho sàn.

## Phân loại dữ liệu

| Mức | Ví dụ | Cách xử lý |
|---|---|---|
| Rất nhạy cảm | Số CCCD, ảnh CCCD, số sổ, số thửa kèm tên chủ, sao kê, hợp đồng vay, tình trạng hôn nhân, tranh chấp | Không đăng, không gửi nhóm. Chỉ đưa cho bên cần (công chứng, ngân hàng) khi chủ đồng ý |
| Nhạy cảm | Họ tên đầy đủ, số điện thoại, địa chỉ số nhà, lý do bán gấp | Che khi chia sẻ ngoài người phụ trách |
| Công khai được | Khu vực, đường, diện tích, hướng, giá chào chủ đã đồng ý | Dùng trong tin đăng |

## Quy trình khi nhận dữ liệu

1. **Hỏi mục đích.** Cần dữ liệu này để làm gì? Chỉ giữ phần cần.
2. **Che trước khi xử lý.** Khi người dùng gửi danh sách hay ảnh giấy tờ để soạn tài liệu, thay bằng mã: `Chủ nhà A01`, `Khách K07`, `SĐT 09xx xxx 123`.
3. **Ảnh sổ trên tin đăng.** Không đăng ảnh sổ nguyên bản. Nếu cần chứng minh pháp lý, ghi "đã có sổ, xem bản gốc khi gặp trực tiếp", hoặc che số sổ, số thửa, tên chủ, mã vạch, chỉ giữ phần loại giấy và tình trạng.
4. **Chia sẻ cho đồng nghiệp.** Chỉ gửi mã căn và thông tin công khai. Thông tin chủ nhà để trong hệ thống có phân quyền.
5. **Gửi cho bên thứ ba** (ngân hàng, công chứng, thẩm định): xin đồng ý của khách, ghi lại đã gửi gì, cho ai, ngày nào.
6. **Hết giao dịch.** Nhắc người dùng xóa ảnh giấy tờ khỏi điện thoại và nhóm chat khi không còn cần.

## Mẫu xin đồng ý của khách

```
Dạ, để ngân hàng [tên] thẩm định hồ sơ vay, em cần gửi bản chụp
[liệt kê giấy tờ] của anh/chị. Em chỉ gửi đúng các giấy tờ này cho
cán bộ tín dụng [tên], không gửi nơi khác. Anh/chị đồng ý giúp em nhé.
```

## Không làm

- Không bán, đổi, gom data khách giữa các sàn hay nhóm môi giới.
- Không dùng thông tin chủ nhà (đang nợ, đang ly hôn) để ép giá hay kể với khách.
- Không đưa dữ liệu thật vào ví dụ mẫu, tài liệu đào tạo, bài đăng.
- Không tra cứu thông tin cá nhân của chủ nhà hay khách từ nguồn khác khi họ không yêu cầu.

## Bước tiếp theo

→ `bds-nhan-nguon-hang` để lập phiếu căn có phân tách rõ phần thông tin công khai và phần nội bộ.

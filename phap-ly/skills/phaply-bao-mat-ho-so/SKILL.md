---
name: phaply-bao-mat-ho-so
description: 'Bảo mật hồ sơ khách hàng và vụ việc pháp lý: che tên, CCCD, số tài khoản, địa chỉ, giá trị giao dịch, chiến lược tranh chấp trước khi chia sẻ, đưa vào AI hay làm ví dụ; phân quyền xem; giữ bí mật thông tin trao đổi với luật sư. Dùng khi người dùng nói "gửi hồ sơ này cho bên kia", "làm mẫu từ hợp đồng thật", "chia sẻ cho phòng khác xem", "lưu hồ sơ vụ việc", "có được đưa hợp đồng này lên AI không", hoặc khi tài liệu có dữ liệu cá nhân, bí mật kinh doanh.'
---

# Bảo mật hồ sơ và vụ việc

Khách hàng giao hồ sơ cho người làm pháp lý vì tin rằng nó sẽ không lọt ra ngoài. Lộ một bản hợp đồng, một email chiến lược hay số CCCD có thể gây thiệt hại thật, làm mất lợi thế trong tranh chấp, và vi phạm nghĩa vụ bảo mật của nghề cũng như quy định bảo vệ dữ liệu cá nhân hiện hành.

## Phân loại thông tin

| Mức | Ví dụ | Xử lý |
|---|---|---|
| Tối mật | Chiến lược tranh chấp, ý kiến luật sư nội bộ, đàm phán đang diễn ra, thông tin M&A | Chỉ người phụ trách vụ việc. Không đưa vào công cụ ngoài nếu chưa được phép |
| Mật | Hợp đồng, giá trị giao dịch, công nợ, hồ sơ nhân sự, bí mật kinh doanh | Theo phân quyền. Che khi gửi ra ngoài phạm vi |
| Dữ liệu cá nhân | Họ tên, CCCD, ngày sinh, địa chỉ, SĐT, email, số tài khoản, sức khỏe | Che hoặc thay mã trước khi chia sẻ, làm ví dụ, làm mẫu |
| Công khai | Văn bản pháp luật, thông tin đăng ký doanh nghiệp đã công bố | Dùng bình thường, vẫn ghi nguồn |

## Cách che

- Tên người: `Ông N.V.A` hoặc `[Bên B]`. Tên công ty: `[Công ty X]` khi làm mẫu.
- CCCD, tài khoản: giữ 3 số cuối `***456`. Địa chỉ: chỉ giữ tỉnh/thành.
- Số tiền khi làm mẫu: thay bằng `[giá trị]` hoặc số tròn minh họa có ghi rõ là minh họa.
- Ghi bảng đối chiếu mã ↔ tên thật ở file riêng, chỉ người phụ trách giữ.

## Trước khi đưa tài liệu vào AI hoặc chia sẻ

1. Hỏi: tài liệu thuộc mức nào, khách có cho phép không, chính sách nội bộ về công cụ AI thế nào.
2. Mức tối mật hoặc chưa rõ quyền: khuyên che trước, hoặc chỉ đưa phần cần thiết.
3. Gửi đối tác: kiểm tra file đính kèm, lịch sử chỉnh sửa (track changes, comment nội bộ), metadata tác giả.
4. Email: kiểm tra đúng người nhận, không "trả lời tất cả" khi có bên đối lập trong danh sách.

## Mẫu ghi chú quyền truy cập hồ sơ

```
Hồ sơ: <mã vụ việc> | Mức: <tối mật / mật>
Người được xem: <tên, vai trò> | Người được sửa: <…>
Chia sẻ ra ngoài: <ai, ngày, nội dung, đã che chưa>
Thời hạn lưu và cách hủy: <theo quy định nội bộ, cần xác nhận>
```

## Không làm

- Không dùng hợp đồng thật của khách này làm mẫu cho khách khác khi chưa che.
- Không nhắc tên khách, vụ việc trong nội dung truyền thông, bài viết, ví dụ đào tạo.
- Không tự kết luận một thông tin "được miễn bảo mật". Khi có yêu cầu cung cấp từ cơ quan nhà nước, chuyển người có thẩm quyền quyết định.

## Bước tiếp theo

→ `phaply-tiep-nhan-vu-viec` để mở hồ sơ vụ việc có mã và phân quyền ngay từ đầu.

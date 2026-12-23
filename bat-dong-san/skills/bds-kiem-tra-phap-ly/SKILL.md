---
name: bds-kiem-tra-phap-ly
description: 'Gác cổng pháp lý nhà đất: lập checklist giấy tờ cần xem trước khi nhận bán, dẫn khách, đặt cọc hay ký hợp đồng; phát hiện dấu hiệu rủi ro như sổ chung, đang thế chấp, đang tranh chấp, nằm trong quy hoạch, xây sai phép, mua bán bằng giấy tay, dự án chưa đủ điều kiện bán; chỉ ra việc phải hỏi cơ quan đăng ký đất đai, công chứng viên hay luật sư. Dùng khi người dùng hỏi "căn này pháp lý ổn không", "sổ chung có mua được không", "đang thế chấp ngân hàng thì sao", "đất có dính quy hoạch không", "dự án này bán được chưa".'
---

# Kiểm tra pháp lý nhà đất

Phần lớn rủi ro mất tiền trong mua bán nhà đất đến từ pháp lý, không phải giá. Môi giới không có thẩm quyền kết luận pháp lý, nhưng phải biết hỏi đúng câu, xem đúng giấy và dừng đúng lúc. Skill này là checklist để không bỏ sót, không phải ý kiến pháp lý.

## Đầu vào cần hỏi

- Loại sản phẩm: nhà phố, đất nền, căn hộ có sổ, căn hộ dự án hình thành trong tương lai, nhà cho thuê.
- Giấy tờ đang có (bản chụp đã che theo `bds-bao-mat-khach-hang`): loại giấy chứng nhận, trang cập nhật biến động, giấy phép xây dựng, bản vẽ hoàn công.
- Người đứng tên, có đồng sở hữu không, tình trạng hôn nhân liên quan đến tài sản.
- Giai đoạn giao dịch: mới nhận bán, sắp đặt cọc, sắp công chứng.

## Checklist theo nhóm

| Nhóm | Câu hỏi cần trả lời | Hỏi ai / xem ở đâu |
|---|---|---|
| Chủ sở hữu | Người bán có đúng là người đứng tên? Có đồng sở hữu, vợ/chồng, thừa kế chưa chia? | Giấy chứng nhận, giấy tờ nhân thân, công chứng viên |
| Thông tin thửa đất | Diện tích, mục đích sử dụng, thời hạn, hình thể có khớp thực tế? | Giấy chứng nhận, đo đạc thực tế |
| Biến động | Có đang thế chấp, đã xóa thế chấp chưa? Có chuyển nhượng dở dang? | Trang biến động, văn phòng đăng ký đất đai |
| Tranh chấp, ngăn chặn | Có đang tranh chấp, bị kê biên, có văn bản ngăn chặn giao dịch? | Văn phòng đăng ký đất đai, công chứng viên tra cứu |
| Quy hoạch | Thửa đất có nằm trong quy hoạch, lộ giới, hành lang an toàn? | Thông tin quy hoạch tra cứu chính thức tại cơ quan có thẩm quyền |
| Xây dựng | Nhà xây đúng phép? Diện tích xây thực tế khớp giấy tờ? | Giấy phép, bản vẽ hoàn công, đối chiếu thực tế |
| Dự án | Dự án đã đủ điều kiện huy động vốn, bán nhà hình thành trong tương lai chưa? Có bảo lãnh ngân hàng không? | Văn bản chủ đầu tư cung cấp, cơ quan quản lý nhà ở |
| Cho thuê | Người cho thuê có quyền cho thuê? Mục đích thuê có phù hợp? | Giấy tờ sở hữu, hợp đồng ủy quyền nếu có |

Điều kiện cụ thể của từng loại giao dịch do luật đất đai, luật nhà ở, luật kinh doanh bất động sản quy định và thay đổi theo thời gian. Không nêu điều kiện theo trí nhớ. Ghi `[cần kiểm tra văn bản hiện hành]`.

## Đèn tín hiệu

- 🔴 **Dừng, chưa nhận cọc**: người bán không phải chủ và không có ủy quyền hợp lệ; đang tranh chấp hay bị ngăn chặn; chỉ có giấy tay; dự án chưa có văn bản đủ điều kiện bán.
- 🟡 **Làm rõ trước**: đang thế chấp, sổ chung, thừa kế chưa phân chia, sai lệch diện tích, xây vượt phép, dính một phần quy hoạch.
- 🟢 **Tiếp tục, vẫn để công chứng viên kiểm tra cuối**: giấy tờ đầy đủ, khớp thực tế, không có biến động bất thường.

## Khung kết quả

```
Căn: <mã căn> | Ngày kiểm: <ngày> | Người kiểm: <tên>
Đã xem: <liệt kê giấy tờ>
Chưa xem / thiếu: <liệt kê>
Tín hiệu: 🔴 / 🟡 / 🟢 kèm lý do
Việc cần làm: <hỏi ai, xin giấy gì, trước mốc nào>
Lưu ý: checklist hỗ trợ, không thay ý kiến của công chứng viên, luật sư, cơ quan đăng ký đất đai.
```

## Không làm

Không nói "pháp lý sạch 100%", "cam kết ra sổ", "quy hoạch không sao" với khách. Không khuyên khách cọc khi còn tín hiệu 🔴.

## Bước tiếp theo

→ `bds-dinh-gia-so-sanh` nếu pháp lý ổn và cần chốt giá chào. → `bds-dam-phan-dat-coc` nếu khách đã sẵn sàng cọc.

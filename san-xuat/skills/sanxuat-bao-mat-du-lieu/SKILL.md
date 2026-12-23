---
name: sanxuat-bao-mat-du-lieu
description: 'Che và bảo vệ dữ liệu nhạy cảm trong nhà máy khi phân tích, báo cáo hoặc chia sẻ: thông tin cá nhân công nhân, hồ sơ tai nạn và sức khỏe, khám sức khỏe định kỳ, công thức pha trộn, thông số quy trình, bản vẽ, giá vốn, dữ liệu và bản vẽ của khách hàng. Dùng khi người dùng dán danh sách công nhân, biên bản tai nạn, file công thức, hoặc hỏi "gửi bản vẽ cho xưởng gia công ngoài được không", "dán dữ liệu khách vào AI có sao không", "chia sẻ biên bản tai nạn cho cả xưởng thế nào".'
---

# Bảo mật dữ liệu nhà máy

Nhà máy giữ ba loại dữ liệu nhạy cảm: dữ liệu cá nhân của người lao động, bí quyết sản xuất của chính mình, và tài liệu khách hàng giao theo thỏa thuận bảo mật. Lộ một trong ba đều gây thiệt hại thật: mất khách, mất lợi thế, hoặc xâm phạm quyền riêng tư.

## Phân loại

| Nhóm | Ví dụ | Mức |
|---|---|---|
| Cá nhân người lao động | Họ tên, CCCD, SĐT, địa chỉ, lương, chấm công, kỷ luật | Nhạy cảm |
| Sức khỏe, tai nạn | Biên bản tai nạn, chẩn đoán, khám sức khỏe, bệnh nghề nghiệp | Rất nhạy cảm |
| Bí quyết sản xuất | Công thức, thông số máy, nhiệt độ, thời gian, nhà cung cấp, giá vốn | Mật |
| Tài liệu khách hàng | Bản vẽ, mẫu, tiêu chuẩn riêng, số lượng đơn, giá bán | Mật theo hợp đồng |

## Quy trình trước khi phân tích hoặc chia sẻ

1. **Hỏi mục đích và người nhận.** Ai cần biết, cần biết tới mức nào.
2. **Tối thiểu hóa.** Chỉ giữ cột cần cho việc đang làm. Phân tích lỗi theo công đoạn thì không cần họ tên công nhân.
3. **Che hoặc mã hóa.** Họ tên thành mã `CN-017`, bỏ CCCD và SĐT, thay tên khách bằng `KH-A`, thay mã bản vẽ bằng mã nội bộ.
4. **Kiểm tra thỏa thuận bảo mật với khách** trước khi gửi bản vẽ, mẫu, tiêu chuẩn của họ cho bên thứ ba như xưởng gia công, nhà cung cấp.
5. **Ghi lại** đã gửi gì, cho ai, ngày nào, nếu là dữ liệu mật.

## Những tình huống hay gặp

- **Thông báo tai nạn cho toàn xưởng:** nêu diễn biến, nguyên nhân, bài học, biện pháp. Không nêu tên, không nêu chẩn đoán y tế, không đăng ảnh người bị nạn.
- **Bảng xếp hạng năng suất, lỗi theo người:** dán bảng tin công khai dễ thành bêu tên. Ưu tiên theo tổ hoặc theo công đoạn, góp ý riêng với từng người.
- **Dán dữ liệu vào công cụ AI:** che dữ liệu cá nhân và bí quyết trước. Công thức đầy đủ và bản vẽ khách hàng chỉ dán khi công ty cho phép.
- **Camera, chấm công khuôn mặt:** dùng đúng mục đích đã thông báo cho người lao động.

## Khung kết quả

```
Dữ liệu: <tên file>
Mục đích: <…> | Người nhận: <…>
Đã che: <cột/nội dung> | Đã bỏ: <…>
Cần phê duyệt trước khi gửi: <có/không, ai duyệt>
```

Quy định về bảo vệ dữ liệu cá nhân thay đổi theo thời gian. Kiểm tra văn bản hiện hành và quy chế nội bộ, ca khó thì hỏi pháp chế.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. Nếu đang xử lý biên bản tai nạn, tiếp tục với `sanxuat-dieu-tra-su-co-an-toan`.

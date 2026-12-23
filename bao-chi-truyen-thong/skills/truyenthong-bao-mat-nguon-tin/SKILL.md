---
name: truyenthong-bao-mat-nguon-tin
description: 'Bảo mật dữ liệu nhạy cảm của nghề báo và PR: danh tính nguồn tin, ghi âm phỏng vấn, tài liệu rò rỉ, danh bạ nhà báo, thông tin nội bộ chưa công bố, dữ liệu cá nhân trong file điểm báo. Che, tách, lưu trữ và chia sẻ an toàn. Dùng khi người dùng nói "che thông tin nguồn giúp", "gửi file này cho đồng nghiệp có sao không", "lưu ghi âm phỏng vấn thế nào", "danh sách phóng viên có được chia sẻ không", "tài liệu mật sắp công bố", hoặc khi dán dữ liệu có tên, số điện thoại, email người thật.'
---

# Bảo mật nguồn tin và dữ liệu nhạy cảm

Lộ một nguồn tin có thể khiến người đó mất việc hoặc gặp nguy hiểm, và không nguồn nào dám nói chuyện với bạn nữa. Lộ thông tin doanh nghiệp chưa công bố có thể gây thiệt hại lớn và vi phạm cam kết bảo mật. Skill này áp dụng cho mọi dữ liệu người dùng đưa vào Claude.

## Phân loại dữ liệu

| Mức | Ví dụ | Xử lý |
|---|---|---|
| Rất nhạy cảm | Danh tính nguồn ẩn danh, tài liệu rò rỉ, ghi âm có giọng nguồn, thông tin nội gián | Không dán vào công cụ AI nếu không cần. Thay bằng mã (Nguồn A, Nguồn B) |
| Nhạy cảm | Số điện thoại riêng, email cá nhân nhà báo, kết quả kinh doanh chưa công bố, nội dung khủng hoảng | Che trước khi xử lý, chỉ chia sẻ cho người cần biết |
| Nội bộ | Kế hoạch truyền thông, danh sách báo chí (chỉ tên, cơ quan, mảng) | Lưu trong thư mục có phân quyền |
| Công khai | Bài đã đăng, thông cáo đã phát hành | Dùng bình thường |

## Quy trình khi người dùng dán dữ liệu

1. Quét tên người, số điện thoại, email, địa chỉ, số giấy tờ, biển số xe, chi tiết nhận diện (chức danh duy nhất trong một phòng ban).
2. Đề xuất bản đã che: `Nguyễn Văn A` → `Nguồn A`, `0912xxx789` → `[SĐT]`, chức danh duy nhất → mô tả chung hơn.
3. Chỉ làm việc trên bản đã che. Nhắc người dùng giữ bảng đối chiếu mã ở nơi riêng, không gửi kèm bản thảo.
4. Với file điểm báo, danh sách báo chí: bỏ cột không cần cho phân tích (SĐT, email) trước khi tính.

## Thói quen an toàn cho phóng viên

- Ghi chép về nguồn ẩn danh dùng mã, không ghi tên thật trong bản thảo, tên file, tiêu đề email.
- Ghi âm lưu ở thiết bị có mật khẩu, mã hóa nếu được, xóa bản thừa theo quy định tòa soạn.
- Liên lạc với nguồn nhạy cảm qua kênh họ chọn, hạn chế để lại dấu vết không cần thiết.
- Tài liệu nhận được: chụp lại nội dung cần dùng, không đăng nguyên bản có thể lộ dấu vết người gửi (mã số bản in, tên người nhận).

## Thói quen an toàn cho PR

- Thông tin chưa công bố (kết quả kinh doanh, sáp nhập, nhân sự cấp cao): chỉ chia sẻ cho người trong danh sách được biết, ghi rõ thời điểm được công bố.
- Thông cáo gửi trước có giới hạn thời gian đăng: ghi rõ mốc giờ, chỉ gửi cho phóng viên tin cậy.
- Danh bạ nhà báo là dữ liệu cá nhân của họ. Thu thập có sự đồng ý, dùng đúng mục đích công việc, không bán hay chuyển cho bên khác, gỡ khi họ yêu cầu.

## Khung kết quả

```
Dữ liệu nhạy cảm phát hiện: (loại, vị trí)
Bản đã che: …
Việc người dùng cần làm: lưu bảng đối chiếu ở …, xóa bản gốc khỏi …, giới hạn người nhận …
```

Quy định về bảo vệ dữ liệu cá nhân và bí mật nhà nước thay đổi. Kiểm tra văn bản hiện hành và quy chế nội bộ của tòa soạn, doanh nghiệp.

## Bước tiếp theo

→ `truyenthong-dao-duc-nghe-bao` để quyết định có dùng nguồn ẩn danh không. → `truyenthong-theo-doi-diem-bao` sau khi đã làm sạch file điểm báo.

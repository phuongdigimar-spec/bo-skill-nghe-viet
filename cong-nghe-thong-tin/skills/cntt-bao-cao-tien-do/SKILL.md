---
name: cntt-bao-cao-tien-do
description: 'Soạn báo cáo tiến độ dự án phần mềm cho khách hàng, lãnh đạo hoặc PMO: trạng thái xanh vàng đỏ, việc đã xong và sắp làm, tiến độ so với kế hoạch, burndown, danh sách rủi ro vấn đề giả định phụ thuộc (RAID), việc cần khách quyết định. Cũng soạn biên bản daily, sprint review, retrospective. Dùng khi người dùng nói "viết weekly report cho khách", "báo cáo tiến độ dự án", "dự án đang trễ, báo sao cho khéo", "tóm tắt sprint review", "ghi retro", "cập nhật RAID log".'
---

# Báo cáo tiến độ dự án

Báo cáo tiến độ tốt giúp khách tin tưởng và giúp vấn đề được xử lý sớm. Báo cáo "mọi thứ đều xanh" cho đến tuần cuối rồi đỏ rực là cách nhanh nhất để mất khách.

## Đầu vào cần hỏi

- Kỳ báo cáo, người nhận (khách, sếp, PMO) và mức chi tiết họ cần.
- Dữ liệu: danh sách task từ Jira hoặc công cụ tương tự, burndown, lỗi mở, mốc kế hoạch.
- Rủi ro và vấn đề team đang gặp, việc đang chờ khách.

## Quy trình

1. Đối chiếu kế hoạch với thực tế: mốc nào đúng hạn, mốc nào trễ, trễ bao nhiêu.
2. Chấm trạng thái theo tiêu chí rõ ràng (bảng dưới), không theo cảm giác.
3. Viết phần tóm tắt 3–5 dòng ở đầu, người bận chỉ đọc phần này.
4. Cập nhật RAID: rủi ro mới, rủi ro đã thành vấn đề, giả định đã xác nhận.
5. Tách riêng mục "Cần khách/lãnh đạo quyết định", có hạn trả lời.

## Tiêu chí trạng thái

| Màu | Khi nào dùng |
|---|---|
| Xanh | Đúng kế hoạch, rủi ro đang kiểm soát |
| Vàng | Có nguy cơ trễ mốc hoặc vượt chi phí, đã có phương án, cần theo dõi |
| Đỏ | Sẽ trễ mốc hoặc vượt ngân sách nếu không có quyết định hoặc hỗ trợ từ cấp trên |

## Khung báo cáo tuần

```markdown
# Báo cáo tiến độ: <dự án> | Tuần <…> (<từ> → <đến>)
Trạng thái chung: <màu> | Phạm vi: <màu> | Tiến độ: <màu> | Chất lượng: <màu>

Tóm tắt: <3–5 dòng>

Đã hoàn thành: …
Kế hoạch tuần tới: …
Mốc chính: | Mốc | Kế hoạch | Dự báo | Trạng thái |
Chất lượng: lỗi mở theo mức độ (nguồn: <công cụ, ngày lấy>)
RAID: | Loại | Mô tả | Ảnh hưởng | Phương án | Người phụ trách | Hạn |
Cần quyết định: | Nội dung | Phương án đề xuất | Hạn trả lời |
```

## Báo tin xấu

Nêu sự thật trước, rồi nguyên nhân ngắn gọn, ảnh hưởng, các phương án kèm đánh đổi, và đề xuất của team. Không đổ lỗi cá nhân trong báo cáo gửi khách. Không giấu: khách biết sớm thì còn có lựa chọn.

## Retrospective nhanh

```
Điều làm tốt: …
Điều cần cải thiện: …
Hành động cụ thể (người phụ trách, hạn): …
Hành động retro trước: đã làm / chưa làm
```

## Nguyên tắc

- Mọi con số (phần trăm hoàn thành, số lỗi, giờ công) ghi nguồn và thời điểm lấy, theo `cntt-chong-bia-so-lieu`.
- "Hoàn thành 80%" phải dựa trên story đạt Definition of Done, không phải cảm giác của dev.
- Báo cáo gửi khách không chứa tên khách hàng cuối, dữ liệu thật hay thông tin nội bộ không cần thiết.

## Bước tiếp theo

→ `cntt-quan-ly-thay-doi` nếu nguyên nhân trễ là khách đổi hoặc thêm yêu cầu, hoặc `cntt-uoc-luong-sprint` để lập lại kế hoạch.

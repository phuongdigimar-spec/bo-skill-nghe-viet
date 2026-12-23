---
name: phaply-bao-cao-phap-che
description: 'Lập báo cáo pháp chế định kỳ tuần, tháng, quý cho ban giám đốc hoặc báo cáo tình hình vụ việc cho khách hàng của văn phòng luật: số hợp đồng đã rà, thời gian xử lý, vụ việc đang mở, tranh chấp, công nợ đang đòi, thời hạn sắp đến, rủi ro nổi bật, quyết định cần lãnh đạo. Dùng khi người dùng nói "làm báo cáo pháp chế tháng", "tổng hợp tình hình hợp đồng quý", "báo cáo vụ việc cho khách", "giám đốc hỏi phòng pháp chế đang làm gì", "chuẩn bị họp giao ban".'
---

# Báo cáo pháp chế

Lãnh đạo thường chỉ nhìn thấy pháp chế khi có sự cố. Báo cáo định kỳ ngắn, có số liệu và chỉ ra quyết định cần đưa ra giúp lãnh đạo thấy rủi ro sớm, và giúp bộ phận pháp chế được giao đủ thời gian, nguồn lực.

## Đầu vào

1. Sổ theo dõi hợp đồng, yêu cầu pháp lý trong kỳ (file người dùng đưa).
2. Kết quả `phaply-lich-thoi-han`, danh sách vụ việc, tranh chấp, công nợ.
3. Kết quả rà soát tuân thủ (nếu có).
4. Người đọc: ban giám đốc, hội đồng, hay khách hàng của văn phòng luật.

## Số liệu nên có

| Chỉ số | Cách tính | Nguồn |
|---|---|---|
| Hợp đồng đã rà/soạn | Đếm theo loại | Sổ theo dõi |
| Thời gian xử lý trung bình | Tổng ngày từ nhận đến trả ÷ số hợp đồng | Ngày nhận, ngày trả |
| Vụ việc đang mở | Đếm theo mức độ | Danh sách vụ việc |
| Công nợ đang đòi | Tổng tiền, số khoản, mức thư đã gửi | Bảng `phaply-thu-doi-no` |
| Thời hạn trong 30 ngày tới | Đếm theo trạng thái | Kết quả script lịch thời hạn |
| Vấn đề tuân thủ chưa xử lý | Đếm ❌ và ❓ | Checklist tuân thủ |

Mỗi số ghi nguồn. Không có dữ liệu thì để trống, không ước lượng (xem `phaply-chong-bia-so-lieu`).

## Khung báo cáo

```
BÁO CÁO PHÁP CHẾ <kỳ> | Người lập: … | Ngày: …

1. Tóm tắt (3 dòng): điều quan trọng nhất lãnh đạo cần biết
2. Cần lãnh đạo quyết định
   | # | Vấn đề | Phương án | Đề xuất | Hạn quyết |
3. Số liệu trong kỳ (bảng trên, so với kỳ trước nếu có)
4. Rủi ro nổi bật: | Rủi ro | Mức | Ảnh hưởng | Đang xử lý |
5. Thời hạn sắp đến: <từ lịch thời hạn>
6. Vụ việc, tranh chấp: trạng thái, bước tiếp theo
7. Văn bản pháp luật mới liên quan: <chỉ những văn bản đã kiểm tra hiệu lực>
8. Kế hoạch kỳ tới
```

## Báo cáo vụ việc cho khách (văn phòng luật)

Ngắn gọn: việc đã làm trong kỳ, kết quả, bước tiếp theo, việc khách cần cung cấp, mốc sắp tới. Không nêu dự đoán kết quả. Phí và giờ làm việc chỉ ghi theo số liệu người dùng cung cấp.

## Nguyên tắc

- Đưa phần "cần quyết định" lên đầu, đừng để lãnh đạo phải tìm.
- Viết rủi ro bằng hậu quả cụ thể, không chỉ "có rủi ro pháp lý".
- Che tên khách, đối tác khi báo cáo gửi rộng.

## Bước tiếp theo

→ `phaply-lich-thoi-han` để cập nhật lịch cho kỳ tới, hoặc `phaply-tuan-thu-noi-bo` nếu báo cáo lộ ra khoảng trống tuân thủ.

---
name: xaydung-bao-cao-tuan
description: 'Lập báo cáo tuần hoặc tháng cho chủ đầu tư, chủ nhà, ban giám đốc: tóm tắt tiến độ so với kế hoạch, giá trị thực hiện, khối lượng chính, nhân lực, vật tư, chất lượng và nghiệm thu, an toàn, phát sinh, thanh toán, vướng mắc cần quyết định, kế hoạch tuần tới; kèm bản ngắn gửi Zalo và nội dung họp giao ban. Dùng khi người dùng nói "làm báo cáo tuần gửi chủ đầu tư", "gom nhật ký tuần thành báo cáo", "chuẩn bị họp giao ban", "báo cáo tháng cho sếp", "tóm tắt tình hình công trình cho chủ nhà".'
---

# Báo cáo tuần và họp giao ban

Chủ đầu tư bận, đọc báo cáo trong vài phút. Báo cáo tốt nói ngay đang nhanh hay chậm, có gì cần họ quyết, và tuần tới làm gì. Phần chi tiết để ở phụ lục.

## Đầu vào cần có

- Nhật ký các ngày trong tuần (`xaydung-nhat-ky-cong-truong`).
- Kết quả `xaydung-gia-tri-thuc-hien` hoặc % hoàn thành theo khối lượng.
- Biên bản nghiệm thu, danh sách tồn tại, sổ phát sinh, bảng thanh toán.
- Mẫu báo cáo của chủ đầu tư nếu có.

Số nào chưa có thì để `[chưa có dữ liệu]`, không làm tròn cho đẹp.

## Khung báo cáo

```
# Báo cáo tuần <số> (<từ ngày> đến <ngày>) | Công trình: <…> | Người lập: <…>

## Tóm tắt
- Tiến độ: <nhanh/đúng/chậm … ngày so với kế hoạch>, SPI <…> (nguồn: …)
- Việc chính đã xong: <…>
- Cần chủ đầu tư quyết: <liệt kê, hạn quyết>

## Tiến độ theo hạng mục
| Hạng mục | Kế hoạch % | Thực tế % | Lệch | Ghi chú |
|---|---|---|---|---|

## Nguồn lực, chất lượng, an toàn, tiền
- Nhân lực bình quân <…> người/ngày | Thiết bị chính: <…>
- Nghiệm thu trong tuần: <…> | Tồn tại mới: <…> | Đã khắc phục: <…>
- An toàn: kiểm tra <…> | nhắc nhở <…> | sự cố <không / mô tả>
- Phát sinh mới: <số phiếu, giá trị, trạng thái> | Thanh toán: <đợt, giá trị, trạng thái>

## Vướng mắc
| Vấn đề | Ảnh hưởng | Đề xuất | Cần ai | Hạn |
|---|---|---|---|---|

## Kế hoạch tuần tới
<việc chính, mốc nghiệm thu, vật tư về>

Phụ lục: ảnh tiến độ (đã che thông tin cá nhân), bảng chi tiết
```

## Bản ngắn gửi Zalo

```
Báo cáo tuần <số> công trình <…>:
- Tiến độ: <1 dòng>
- Đã xong: <2 ý>
- Cần anh/chị quyết: <1 đến 2 ý, hạn>
- Tuần tới: <2 ý>
Báo cáo đầy đủ đính kèm.
```

## Nội dung họp giao ban

Theo thứ tự: rà việc tuần trước (xong, chưa xong, lý do), an toàn, vướng mắc cần các bên giải quyết, kế hoạch tuần tới. Biên bản họp ghi kết luận, người chịu trách nhiệm và hạn cho từng việc.

## Nguyên tắc

- Nói thật về chậm tiến độ và nguyên nhân. Báo sớm luôn tốt hơn báo muộn.
- Nguyên nhân viết dạng giả thuyết khi chưa kiểm chứng.
- Không đưa ảnh có mặt công nhân, biển số nhà khi chưa được đồng ý (`xaydung-bao-mat-ho-so`).

## Bước tiếp theo

→ `xaydung-tien-do-thi-cong` để cập nhật kế hoạch 3 tuần tới. → `xaydung-gia-tri-thuc-hien` nếu tuần sau cần số giá trị chính xác hơn.

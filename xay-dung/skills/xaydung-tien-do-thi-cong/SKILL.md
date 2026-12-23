---
name: xaydung-tien-do-thi-cong
description: 'Lập và cập nhật tiến độ thi công: chia công việc theo hạng mục và phân đoạn, thời gian từng việc từ khối lượng và năng suất tổ đội có nguồn, quan hệ trước sau, đường găng, mốc thanh toán, thời gian chờ kỹ thuật theo chỉ dẫn, kế hoạch tuần và kế hoạch 3 tuần tới, cập nhật khi chậm và đề xuất cách đuổi tiến độ an toàn. Dùng khi người dùng nói "lập tiến độ xây nhà 4 tầng", "kế hoạch tuần sau", "công trình chậm 2 tuần làm sao bù", "vẽ tiến độ dạng bảng", "cần bao nhiêu thợ để kịp Tết".'
---

# Tiến độ thi công

Tiến độ tốt là tiến độ đội thi công tin được và làm theo được. Tiến độ đẹp trên giấy mà không tính năng suất thật, thời gian chờ kỹ thuật và thời tiết thì chỉ để nộp cho có.

## Đầu vào cần hỏi

- Danh mục hạng mục và khối lượng (`xaydung-tong-hop-khoi-luong`).
- Năng suất tổ đội theo kinh nghiệm của chính đội, số tổ có thể huy động.
- Thời gian chờ kỹ thuật theo bản vẽ và chỉ dẫn kỹ thuật (bảo dưỡng, tháo cốp pha, khô lớp chống thấm). Không tự đặt số.
- Ràng buộc: ngày khởi công, ngày phải xong, mùa mưa, giờ được thi công trong khu dân cư, ngày nghỉ lễ.
- Mốc thanh toán trong hợp đồng.

## Quy trình

1. Chia công việc đủ nhỏ để theo dõi được trong tuần (ví dụ theo tầng, theo phân đoạn đổ).
2. Thời gian = khối lượng ÷ (năng suất × số người hoặc số tổ). Ghi nguồn năng suất.
3. Xác định quan hệ trước sau: việc nào phải xong mới làm được việc nào, việc nào làm song song.
4. Tìm chuỗi việc dài nhất (đường găng). Chậm ở đây là chậm cả công trình.
5. Chèn thời gian chờ kỹ thuật, nghiệm thu, dự phòng thời tiết.
6. Gắn mốc thanh toán, mốc nghiệm thu giai đoạn.

## Khung tiến độ dạng bảng

```
| Mã | Công việc | Khối lượng | Năng suất (nguồn) | Nhân lực | Thời gian (ngày) | Việc trước | Bắt đầu | Kết thúc | Găng? |
|---|---|---|---|---|---|---|---|---|---|
Mốc: <khởi công, xong móng, cất nóc, hoàn thiện, bàn giao>
Giả định: <năng suất, ngày nghỉ, thời tiết>
```

## Kế hoạch 3 tuần tới

Mỗi tuần cập nhật: việc tuần này (giao cho ai), việc 2 tuần sau cần chuẩn bị (vật tư đặt trước, bản vẽ cần hỏi, nghiệm thu cần hẹn), rủi ro.

## Khi chậm tiến độ

1. Đo đúng mức chậm bằng `xaydung-gia-tri-thuc-hien`, không đoán.
2. Tìm nguyên nhân: thiếu người, thiếu vật tư, chờ bản vẽ, thời tiết, làm lại do lỗi.
3. Phương án: tăng tổ đội cho việc găng, làm song song việc không phụ thuộc, đặt vật tư sớm hơn, thêm ca có đủ ánh sáng và giám sát.
4. **Không rút ngắn thời gian chờ kỹ thuật** dưới mức chỉ dẫn, không tháo cốp pha sớm, không bỏ qua nghiệm thu. Muốn dùng phụ gia hay giải pháp rút ngắn thì phải có ý kiến thiết kế bằng văn bản (`xaydung-ranh-gioi-trach-nhiem-ky-su`).
5. Không tăng ca kéo dài làm công nhân mệt, dễ tai nạn (`xaydung-an-toan-cong-truong`).

## Bước tiếp theo

→ `xaydung-vat-tu-dat-hang` để lên lịch đặt vật tư theo tiến độ. → `xaydung-gia-tri-thuc-hien` để đo tiến độ thực tế hằng tuần.

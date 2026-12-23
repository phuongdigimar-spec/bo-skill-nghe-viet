---
name: bds-dam-phan-dat-coc
description: 'Chuẩn bị đàm phán giá và các bước đặt cọc mua bán hoặc thuê bất động sản: xác định khoảng thương lượng của hai bên, kịch bản đàm phán, danh sách điều khoản cần thống nhất trước khi cọc (giá, tiến độ thanh toán, thuế phí, bàn giao, xử lý khi một bên vi phạm), checklist trước khi công chứng, mốc thời gian giao dịch. Dùng khi môi giới nói "khách muốn trả giá", "chuẩn bị cọc", "thỏa thuận đặt cọc cần ghi gì", "ai chịu thuế phí", "lịch thanh toán thế nào", "trước khi ra công chứng cần gì". Không thay công chứng viên, luật sư.'
---

# Đàm phán và đặt cọc

Nhiều tranh chấp bắt đầu từ một tờ giấy cọc viết vội. Thống nhất đủ điều khoản trước khi cọc và để người có chuyên môn rà văn bản sẽ bảo vệ cả khách, chủ nhà lẫn môi giới.

## Đầu vào cần hỏi

- Giá chào, giá khách muốn trả, giá chủ chấp nhận (nội bộ).
- Tình trạng pháp lý (kết quả `bds-kiem-tra-phap-ly`). Còn tín hiệu 🔴 thì dừng ở đây.
- Khách dùng vốn tự có hay vay. Nếu vay, ngân hàng đã đồng ý sơ bộ chưa.
- Mong muốn về thời điểm giao nhà, ai chịu thuế phí.

## Chuẩn bị đàm phán

```
Khoảng thương lượng: khách tối đa <…> | chủ tối thiểu <…> | vùng gặp nhau <…>
Điều khách coi trọng ngoài giá: <thời điểm nhận nhà, nội thất để lại, …>
Điều chủ coi trọng ngoài giá: <nhận tiền nhanh, thời gian dọn đi, …>
Điểm có thể đổi qua lại: <ví dụ khách nhận nhà muộn hơn để đổi lấy giá tốt hơn>
```

Môi giới truyền đạt trung thực đề nghị của hai bên. Không nói với khách giá chủ thấp hơn thực tế, không nói với chủ khách trả cao hơn thực tế.

## Điều khoản cần thống nhất trước khi cọc

| Nhóm | Nội dung |
|---|---|
| Tài sản | Mô tả theo giấy chứng nhận, tài sản gắn liền, nội thất để lại |
| Giá và thanh toán | Tổng giá, số tiền cọc, các đợt thanh toán, gắn với mốc nào (công chứng, sang tên, bàn giao) |
| Thuế phí | Bên nào nộp khoản nào, theo thỏa thuận |
| Giấy tờ | Bên bán giao giấy tờ gì, khi nào. Xử lý thế chấp nếu đang vay |
| Bàn giao | Ngày bàn giao, hiện trạng, điện nước, đồng hồ |
| Vi phạm | Hậu quả khi bên mua không mua hoặc bên bán không bán, khi giấy tờ không như cam kết |
| Khoản vay | Điều kiện nếu ngân hàng không duyệt vay |

Hậu quả pháp lý của đặt cọc, hình thức văn bản, việc có cần công chứng hay không do pháp luật dân sự và đất đai quy định. Claude soạn được bản nháp các điều khoản để hai bên trao đổi. Bản cuối cần công chứng viên hoặc luật sư rà, và kiểm tra quy định hiện hành.

## Mốc thời gian giao dịch

```
| Mốc | Việc | Ai làm | Ngày dự kiến | Giấy tờ |
|---|---|---|---|---|
| Đặt cọc | | | | |
| Ngân hàng duyệt vay (nếu có) | | | | |
| Công chứng hợp đồng | | | | |
| Nộp thuế phí, đăng ký biến động | | | | |
| Bàn giao | | | | |
```

## Không làm

- Không cầm tiền cọc hộ khi không có văn bản rõ ràng và sự đồng ý của hai bên.
- Không khuyên khách cọc lớn khi pháp lý chưa rõ.
- Không ghi giá trên hợp đồng khác giá thật để giảm thuế.

## Bước tiếp theo

→ `bds-xu-ly-khieu-nai-tranh-chap` nếu giao dịch trục trặc sau cọc. → `bds-bao-cao-hieu-suat` để cập nhật giao dịch vào báo cáo.

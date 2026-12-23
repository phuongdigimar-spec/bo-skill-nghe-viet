---
name: xaydung-phat-sinh-thay-doi
description: 'Quản lý phát sinh và thay đổi trong thi công: ghi nhận yêu cầu thay đổi của chủ nhà, chủ đầu tư hoặc do hiện trường khác hồ sơ, phân loại thay đổi có ảnh hưởng kết cấu hay không, tính khối lượng và chi phí tăng giảm, ảnh hưởng tiến độ, phiếu đề nghị phát sinh, sổ theo dõi phát sinh. Dùng khi người dùng nói "chủ nhà muốn đổi gạch lát", "thêm một phòng trên sân thượng", "đào móng gặp đất yếu", "tính phát sinh cho chủ nhà duyệt", "chủ nhà không chịu trả phát sinh", "làm sổ theo dõi thay đổi".'
---

# Phát sinh và thay đổi

Phát sinh không đáng sợ, phát sinh không được ghi nhận mới đáng sợ. Nguyên tắc vàng: thống nhất bằng văn bản về phạm vi, tiền và thời gian **trước khi làm**.

## Đầu vào cần hỏi

- Nội dung thay đổi, ai yêu cầu, ngày yêu cầu.
- Nguyên nhân: chủ nhà đổi ý, thiết kế điều chỉnh, hiện trường khác hồ sơ, thiếu sót trong báo giá.
- Hạng mục, bản vẽ liên quan.
- Đơn giá hợp đồng có sẵn cho công việc tương tự không, điều khoản xử lý phát sinh trong hợp đồng.

## Phân loại trước khi tính tiền

| Loại | Ví dụ | Cần gì trước khi làm |
|---|---|---|
| Ảnh hưởng kết cấu, giấy phép | Thêm tầng, mở lỗ sàn, đổi móng, bỏ cột | Văn bản của thiết kế, có thể phải điều chỉnh giấy phép (`xaydung-ranh-gioi-trach-nhiem-ky-su`) |
| Không ảnh hưởng kết cấu | Đổi gạch lát, thêm ổ cắm, đổi màu sơn | Chủ nhà duyệt chi phí và thời gian |
| Do hiện trường khác hồ sơ | Gặp đất yếu, công trình ngầm | Lập biên bản hiện trạng có các bên, chờ giải pháp từ thiết kế |

## Quy trình

1. Lập biên bản hoặc phiếu ghi nhận yêu cầu, có ảnh hiện trạng.
2. Tính khối lượng tăng và giảm (`xaydung-tong-hop-khoi-luong`). Phần bị bỏ đi cũng phải trừ.
3. Áp đơn giá: ưu tiên đơn giá hợp đồng. Công việc mới thì báo giá có nguồn.
4. Đánh giá ảnh hưởng tiến độ, cập nhật `xaydung-tien-do-thi-cong`.
5. Gửi phiếu đề nghị, chờ chấp thuận bằng văn bản (tin nhắn xác nhận rõ ràng còn hơn lời nói, nhưng văn bản ký vẫn tốt nhất).
6. Ghi vào sổ theo dõi, thanh toán ở đợt tương ứng.

## Phiếu đề nghị phát sinh

```
PHIẾU ĐỀ NGHỊ THAY ĐỔI SỐ <…> | Công trình: <…> | Ngày: <…>
Người yêu cầu: <…> | Nguyên nhân: <…>
Nội dung thay đổi: <mô tả, vị trí, bản vẽ>
| Hạng mục | ĐV | KL tăng | KL giảm | Đơn giá (nguồn) | Thành tiền |
|---|---|---|---|---|---|
Tổng chênh lệch: <+/−> | Ảnh hưởng tiến độ: <+ … ngày / không>
Ý kiến thiết kế (nếu ảnh hưởng kết cấu): <văn bản số …>
Chủ đầu tư/chủ nhà chấp thuận: <ký, ngày>
```

## Sổ theo dõi phát sinh

```
| Số | Ngày | Nội dung | Người yêu cầu | Giá trị | Tiến độ | Trạng thái (chờ/duyệt/từ chối/đã làm) | Đợt thanh toán |
|---|---|---|---|---|---|---|---|
```

## Không làm

- Không làm trước rồi tính tiền sau mà không có xác nhận.
- Không đẩy hạng mục bị quên trong báo giá thành phát sinh mà không nói rõ là do sót.
- Không tự thay đổi kết cấu theo yêu cầu chủ nhà khi chưa có thiết kế đồng ý.

## Bước tiếp theo

→ `xaydung-thanh-toan-quyet-toan` để đưa phát sinh đã duyệt vào đợt thanh toán. → `xaydung-hop-dong-giao-khoan` để bổ sung điều khoản xử lý phát sinh cho hợp đồng sau.

---
name: bds-tu-van-khach-mua
description: 'Tư vấn khách mua hoặc thuê bất động sản: bộ câu hỏi lọc nhu cầu (mục đích, ngân sách, khu vực, thời điểm, người quyết định), phiếu nhu cầu khách, chọn 3 đến 5 căn phù hợp từ giỏ hàng, bảng so sánh ưu nhược để khách tự chọn, tin nhắn gửi danh sách căn. Dùng khi môi giới nói "có khách hỏi mua nhà tầm 4 tỷ", "khách muốn thuê căn hộ 2 phòng ngủ", "lọc giúp căn nào hợp khách này", "so sánh 3 căn cho khách", "khách phân vân giữa hai căn", "tư vấn khách lần đầu mua nhà".'
---

# Tư vấn khách mua

Dẫn khách đi xem mười căn mà không căn nào hợp là mất thời gian của cả hai bên. Hỏi đúng ngay từ đầu giúp chọn ít căn hơn mà trúng hơn.

## Bộ câu hỏi lọc nhu cầu

Hỏi tự nhiên, không tra hỏi. Ưu tiên theo thứ tự:

1. Mua để ở, để cho thuê hay kinh doanh? Ai sẽ ở?
2. Ngân sách tổng, vốn tự có bao nhiêu, có cần vay không?
3. Khu vực mong muốn và lý do (gần chỗ làm, trường học, gia đình).
4. Loại hình và tối thiểu cần: số phòng, chỗ để xe, hẻm xe hơi, tầng.
5. Điều không chấp nhận được: hẻm nhỏ, nhà hướng tây, chung cư cũ, giấy tờ chưa hoàn chỉnh.
6. Khi nào cần nhận nhà? Đã xem căn nào, vì sao chưa chốt?
7. Ai là người quyết định cuối? Có cần vợ/chồng, bố mẹ cùng xem không?

## Phiếu nhu cầu

```markdown
# Khách <mã K..> | Ngày: <ngày> | Nguồn khách: <kênh>
- Mục đích:
- Ngân sách / vốn tự có / cần vay:
- Khu vực ưu tiên:
- Bắt buộc có:
- Không chấp nhận:
- Thời điểm:
- Người quyết định:
- Mức độ nóng: nóng / ấm / nguội, vì <lý do>
```

## Chọn căn và so sánh

1. Lọc giỏ hàng theo tiêu chí bắt buộc và không chấp nhận.
2. Chọn 3 đến 5 căn. Nếu không đủ, nói thật và hỏi khách nới tiêu chí nào.
3. Lập bảng so sánh từ phiếu căn, không thêm thông tin ngoài phiếu.

```
| Tiêu chí | Căn A | Căn B | Căn C |
|---|---|---|---|
| Giá chào | | | |
| Diện tích (loại) | | | |
| Pháp lý | | | |
| Hợp nhu cầu ở điểm | | | |
| Điểm cần cân nhắc | | | |
```

4. Nếu khách cần vay, chạy `bds-phuong-an-vay-mua-nha` cho căn đắt nhất trong danh sách.

## Tin nhắn gửi danh sách

```
Dạ chào anh/chị [tên], theo nhu cầu [tóm tắt 1 dòng], em chọn được [số] căn
sát nhất. Em gửi bảng so sánh bên dưới, mỗi căn có điểm cần cân nhắc em
ghi rõ luôn. Anh/chị thấy căn nào muốn xem, em xếp lịch [khung giờ] ạ.
```

## Nguyên tắc

- Khách đầu tư hỏi "mua có lời không": nêu dữ kiện có nguồn (giá thuê hiện tại, giao dịch so sánh), không dự báo, không hứa lợi nhuận.
- Không chê căn của đồng nghiệp hay đối thủ để đẩy căn mình.
- Nói rõ phí môi giới bên nào trả nếu khách hỏi.

## Bước tiếp theo

→ `bds-dan-khach-xem-nha` để chuẩn bị buổi xem. → `bds-xu-ly-tu-choi` nếu khách còn lấn cấn.

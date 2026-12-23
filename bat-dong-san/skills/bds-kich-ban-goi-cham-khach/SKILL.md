---
name: bds-kich-ban-goi-cham-khach
description: 'Soạn kịch bản gọi điện và nhắn tin chăm khách bất động sản: gọi khách mới để lại số, gọi lại khách đã xem nhà, đánh thức khách nguội, báo căn mới phù hợp, chúc dịp lễ; có lịch chạm khách theo mức độ nóng và mẫu ghi chú sau cuộc gọi. Dùng khi môi giới nói "khách để lại số trên tin đăng, gọi nói gì", "khách xem nhà xong im luôn", "data khách cũ cả trăm người", "nhắn Zalo hỏi thăm khách thế nào cho khỏi phiền", "lên lịch chăm khách tuần này". Tôn trọng khách từ chối và quy định về cuộc gọi quảng cáo.'
---

# Kịch bản gọi và chăm khách

Phần lớn giao dịch không chốt ở lần gọi đầu. Khách nhớ đến người hỏi đúng lúc và không làm phiền. Skill này giúp chạm khách đều đặn mà vẫn lịch sự.

## Đầu vào cần hỏi

- Loại cuộc gọi: khách mới, sau xem nhà, khách nguội, báo căn mới.
- Phiếu nhu cầu khách (`bds-tu-van-khach-mua`) nếu có, lịch sử trao đổi gần nhất.
- Căn đang muốn giới thiệu (phiếu căn công khai).
- Xưng hô và giọng theo `ho-so-bds.md`.

## Khung kịch bản gọi

1. **Chào và giới thiệu** trong một câu: tên, đơn vị, vì sao gọi (khách để lại số ở tin nào, ngày nào).
2. **Xin phép**: "Anh/chị tiện nghe máy 2 phút không ạ?" Không tiện thì hẹn giờ khác.
3. **Hỏi một đến hai câu** về nhu cầu, lắng nghe nhiều hơn nói.
4. **Đưa giá trị**: thông tin căn phù hợp, hoặc trả lời đúng điều khách hỏi.
5. **Hẹn bước nhỏ tiếp theo**: gửi ảnh, gửi bảng so sánh, hẹn xem.
6. **Chốt cuộc gọi** và cảm ơn.

## Lịch chạm khách gợi ý

| Mức độ | Nhịp chạm | Nội dung |
|---|---|---|
| Nóng (cần trong 1 tháng) | 2 đến 3 ngày một lần | Căn mới sát nhu cầu, lịch xem |
| Ấm (1 đến 6 tháng) | Mỗi tuần hoặc hai tuần | Căn mới, thông tin thị trường có nguồn |
| Nguội | Mỗi tháng hoặc theo dịp | Hỏi thăm nhu cầu còn không |

Nhịp trên chỉ để khởi đầu. Điều chỉnh theo phản hồi thật của khách.

## Mẫu tin nhắn sau xem nhà

```
Dạ cảm ơn anh/chị [tên] đã đi xem căn [mã/khu vực] hôm [ngày].
Anh/chị thấy căn này điểm nào ưng, điểm nào còn lấn cấn ạ?
Nếu chưa hợp, anh/chị cho em biết thêm để em lọc căn sát hơn.
```

## Ghi chú sau mỗi cuộc gọi

```
<ngày> | Khách <mã> | Kết quả: <nghe máy/không/hẹn lại> | Nhu cầu mới: <…>
Phản đối: <…> | Bước tiếp: <việc, ngày>
```

## Nguyên tắc

- Khách nói không muốn nhận cuộc gọi: ghi lại và dừng. Không đổi số gọi tiếp.
- Chỉ gọi khách đã để lại thông tin hoặc đồng ý được liên hệ. Không mua danh sách số điện thoại.
- Quy định về tin nhắn và cuộc gọi quảng cáo có thể giới hạn giờ gọi, tần suất. Kiểm tra văn bản hiện hành và quy định của đơn vị.
- Không tạo áp lực giả kiểu "có người sắp cọc rồi" khi không đúng.

## Bước tiếp theo

→ `bds-xu-ly-tu-choi` cho các câu từ chối hay gặp. → `bds-bao-cao-hieu-suat` để theo dõi số cuộc gọi và tỷ lệ hẹn xem.

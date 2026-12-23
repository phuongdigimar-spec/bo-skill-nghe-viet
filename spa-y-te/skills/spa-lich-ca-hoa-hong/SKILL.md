---
name: spa-lich-ca-hoa-hong
description: 'Xếp lịch ca kỹ thuật viên, lễ tân và tính hoa hồng/tiền tour cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: dự báo giờ đông khách, số KTV mỗi khung giờ, xoay ca công bằng, ngày nghỉ, cơ chế chia khách (xoay vòng hay khách chỉ định), bảng tính tour, hoa hồng bán thẻ, thưởng đánh giá tốt. Dùng khi người dùng nói "xếp lịch ca cho KTV", "cuối tuần thiếu người", "tính tiền tour tháng này", "thiết kế hoa hồng sao cho công bằng", "KTV tranh khách", "lương KTV tính thế nào".'
---

# Lịch ca và hoa hồng kỹ thuật viên

Ca xếp sai thì giờ đông khách phải chờ, giờ vắng KTV ngồi chơi mà vẫn tốn lương. Hoa hồng thiết kế sai thì KTV tranh khách, ép bán gói, hoặc chán việc. Cả hai đều chạm thẳng vào trải nghiệm khách.

## Đầu vào cần hỏi

- Giờ mở cửa, số giường, số KTV và ai làm được dịch vụ nào.
- Lịch hẹn hoặc doanh thu theo giờ/thứ trong 4–8 tuần gần nhất (để biết giờ đông).
- Cách trả lương hiện tại: lương cứng, tiền tour, hoa hồng bán, thưởng.
- Quy định nội bộ về nghỉ phép, đổi ca, giờ nghỉ giữa ca.

## Quy trình xếp ca

1. **Lập bản đồ giờ đông** từ dữ liệu: số lượt theo khung 2 giờ × thứ trong tuần.
2. **Số KTV cần** mỗi khung = lượt dự kiến × thời lượng TB ÷ 60 ÷ số giờ trong khung, cộng dự phòng 10–20%.
3. **Xếp ca** sao cho mỗi người có ngày nghỉ cố định, không ai bị dồn toàn ca tối hoặc toàn cuối tuần.
4. **Kiểm tra** giờ làm, giờ nghỉ giữa ca, làm thêm theo quy định lao động hiện hành. Nhắc người dùng đối chiếu hợp đồng lao động.

```
| KTV | T2 | T3 | T4 | T5 | T6 | T7 | CN | Tổng giờ | Dịch vụ làm được |
|---|---|---|---|---|---|---|---|---|---|
| A | S | C | OFF | S | C | C | S | | |
S: ca sáng __–__  C: ca chiều/tối __–__  OFF: nghỉ
```

## Thiết kế hoa hồng

| Thành phần | Cách tính gợi ý | Lưu ý |
|---|---|---|
| Tiền tour | Theo lượt hoặc % giá dịch vụ, khác nhau theo độ khó và thời lượng | Giờ vàng giảm giá thì tính tour trên giá gốc hay giá giảm phải nói rõ |
| Khách chỉ định | Thêm một khoản cố định | Khuyến khích tay nghề, không phải tranh khách |
| Bán thẻ/gói | % trên tiền thực thu, chia đều theo buổi khách sử dụng thay vì trả hết lúc bán | Giảm động lực ép bán, giảm rủi ro khi khách đòi hoàn |
| Chất lượng | Thưởng theo tỷ lệ khách quay lại, phản hồi tốt, không có sự cố | Không thưởng theo số review 5 sao (dễ dẫn tới xin review) |

Chia khách: xoay vòng theo thứ tự sẵn sàng là công bằng nhất. Khách chỉ định thì ưu tiên chỉ định.

## Bảng tính tour tháng

```
| KTV | Lượt (theo dịch vụ) | Tiền tour | Khách chỉ định | Hoa hồng thẻ | Thưởng | Trừ (nếu có, ghi lý do) | Tổng |
Nguồn: <file lịch hẹn/phần mềm, kỳ từ __ đến __>
```

Kiểm tra % hoa hồng với `spa-tinh-gia-dich-vu` để chắc dịch vụ vẫn có lãi.

## Nguyên tắc

- Số lượt và tiền lấy từ dữ liệu thật, ghi nguồn. Không ước lượng lương người khác.
- Cơ chế phải viết ra giấy, mọi KTV được xem, đổi thì báo trước.
- Không xếp KTV làm dịch vụ họ chưa được đào tạo hoặc không có chứng chỉ yêu cầu.
- Bảng lương là dữ liệu cá nhân, không gửi vào nhóm chung.

## Bước tiếp theo

→ `spa-dao-tao-nhan-vien-moi` nếu thiếu người làm được dịch vụ giờ đông, hoặc `spa-bao-cao-doanh-thu` để xem doanh thu theo KTV.

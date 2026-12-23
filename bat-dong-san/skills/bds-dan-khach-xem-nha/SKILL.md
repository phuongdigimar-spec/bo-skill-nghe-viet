---
name: bds-dan-khach-xem-nha
description: 'Chuẩn bị và dẫn khách đi xem nhà, xem đất, xem căn hộ mẫu: xếp lịch nhiều căn theo tuyến, tin nhắn xác nhận với khách và chủ nhà, checklist trước khi đi, những điểm nên chỉ cho khách xem (kết cấu, thấm, nứt, điện nước, hẻm, mốc ranh), câu hỏi khách hay hỏi, phiếu phản hồi sau buổi xem. Dùng khi môi giới nói "mai dẫn khách xem 3 căn", "chuẩn bị gì khi dẫn khách", "xem đất cần kiểm tra gì", "khách hỏi gì thì trả lời sao", "ghi lại phản hồi sau khi xem".'
---

# Dẫn khách xem nhà

Buổi xem nhà là lúc khách quyết định có tin môi giới hay không. Chuẩn bị kỹ và chỉ thật cả điểm tốt lẫn điểm chưa tốt sẽ giúp khách ra quyết định nhanh hơn.

## Đầu vào cần hỏi

- Danh sách căn sẽ xem (mã căn), địa chỉ khu vực, giờ chủ cho xem.
- Phiếu nhu cầu khách, người đi cùng.
- Phương tiện, thời gian khách có.

## Trước buổi xem

1. Xếp tuyến hợp lý, mỗi căn 20 đến 40 phút, căn sát nhu cầu nhất để thứ hai hoặc thứ ba.
2. Xác nhận với chủ nhà và khách trước một ngày và trước hai giờ.
3. Mang theo: phiếu căn bản in phần công khai, bảng so sánh, thước đo, đèn pin, bản đồ khu vực.
4. Ôn lại kết quả `bds-kiem-tra-phap-ly` để trả lời đúng.

```
Tin xác nhận: Dạ em xác nhận lịch xem [số] căn ngày [ngày]: [giờ] căn [khu vực 1],
[giờ] căn [khu vực 2]. Em đón/đợi anh/chị ở [điểm hẹn]. Có thay đổi gì
anh/chị báo em trước giúp nhé.
```

## Trong buổi xem: điểm nên chỉ

| Hạng mục | Nhìn gì |
|---|---|
| Đường vào | Độ rộng hẻm, xe hơi vào được không, ngập khi mưa (hỏi chủ, hỏi hàng xóm) |
| Kết cấu | Vết nứt tường, trần, dầm; độ nghiêng; dấu hiệu cải tạo |
| Thấm dột | Vết ố trần, chân tường, nhà vệ sinh, sân thượng |
| Điện nước | Đồng hồ riêng hay chung, áp lực nước, ổ cắm, tủ điện |
| Ánh sáng, thông gió | Hướng nắng, cửa sổ, mùi |
| Đất nền | Mốc ranh, hình thể so với giấy tờ, đường điện cao thế, mương, mộ |
| Căn hộ | Hướng, view, tầng, tiếng ồn, phí quản lý theo thông báo của ban quản lý |

Ghi lại điểm khách chú ý. Điều gì không biết thì nói "em sẽ hỏi lại chủ và báo anh/chị", không đoán.

## Sau buổi xem

```
Phiếu phản hồi | Khách <mã> | Ngày <ngày>
| Căn | Điểm ưng | Điểm lấn cấn | Mức quan tâm 1 đến 5 | Câu hỏi còn mở |
|---|---|---|---|---|
Bước tiếp: <xem lại / gửi thêm thông tin / thương lượng / bỏ qua>
```

Gửi phản hồi chung chung cho chủ nhà (không kèm thông tin cá nhân khách), giúp chủ điều chỉnh giá hoặc sửa chữa nhỏ.

## An toàn

Hẹn xem ở nơi vắng với khách lạ: báo đồng nghiệp lịch trình, đi cùng nếu có thể. Không để khách xem một mình khi chủ vắng nhà.

## Bước tiếp theo

→ `bds-dam-phan-dat-coc` nếu khách muốn chốt. → `bds-xu-ly-tu-choi` nếu khách còn lấn cấn. → `bds-kich-ban-goi-cham-khach` để hẹn lần chạm tiếp.

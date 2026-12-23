---
name: xaydung-thanh-toan-quyet-toan
description: 'Lập và kiểm tra hồ sơ thanh toán đợt và quyết toán: bảng khối lượng hoàn thành theo biên bản nghiệm thu, giá trị theo đơn giá hợp đồng, trừ tạm ứng, giữ lại bảo hành, cộng phát sinh đã duyệt, lũy kế các đợt, đối chiếu với hợp đồng; thanh toán cho tổ đội giao khoán; danh mục chứng từ đi kèm. Dùng khi người dùng nói "làm hồ sơ thanh toán đợt 3", "kiểm tra đề nghị thanh toán của nhà thầu", "quyết toán công trình", "trả tiền tổ thợ tuần này", "đợt này được thanh toán bao nhiêu sau khi trừ tạm ứng", "bảng lũy kế thanh toán".'
---

# Thanh toán đợt và quyết toán

Tiền là chỗ dễ va chạm nhất giữa chủ nhà, nhà thầu và tổ đội. Một bảng thanh toán có lũy kế rõ ràng, khớp biên bản nghiệm thu và hợp đồng sẽ giải quyết phần lớn tranh cãi trước khi nó xảy ra.

## Đầu vào cần có

- Hợp đồng: đơn giá, hình thức giá (trọn gói, đơn giá cố định, điều chỉnh), điều khoản tạm ứng, thu hồi tạm ứng, giữ lại bảo hành, tiến độ thanh toán.
- Biên bản nghiệm thu khối lượng hoàn thành của đợt (`xaydung-nghiem-thu`).
- Phát sinh đã được duyệt bằng văn bản (`xaydung-phat-sinh-thay-doi`).
- Hồ sơ các đợt trước.

Tỷ lệ tạm ứng, thu hồi, giữ lại bảo hành lấy đúng theo hợp đồng. Quy định chung về hợp đồng và thanh toán xây dựng có thể thay đổi, kiểm tra văn bản hiện hành, đặc biệt với dự án dùng vốn nhà nước.

## Quy trình

1. Lấy khối lượng hoàn thành theo biên bản, không theo dự toán.
2. Nhân đơn giá hợp đồng. Hạng mục trọn gói thì thanh toán theo tỷ lệ hoặc mốc hợp đồng quy định.
3. Cộng phát sinh đã duyệt, tách riêng dòng.
4. Trừ thu hồi tạm ứng, giữ lại bảo hành, các khoản khấu trừ khác theo hợp đồng.
5. Lập lũy kế: kỳ trước, kỳ này, lũy kế đến kỳ này, còn lại so với hợp đồng.
6. Kiểm tra chéo: lũy kế khối lượng không vượt khối lượng hợp đồng nếu không có phát sinh; tổng giá trị không vượt giá hợp đồng cộng phát sinh.

## Bảng thanh toán

```
ĐỀ NGHỊ THANH TOÁN ĐỢT <…> | Hợp đồng số: <…> | Kỳ: <từ … đến …>
| Hạng mục | ĐV | KL hợp đồng | Đơn giá | KL lũy kế kỳ trước | KL kỳ này | KL lũy kế | Giá trị kỳ này | Biên bản số |
|---|---|---|---|---|---|---|---|---|
Giá trị hoàn thành kỳ này: <…>
Phát sinh đã duyệt kỳ này: <…> (văn bản số …)
Thu hồi tạm ứng: <…> | Giữ lại bảo hành: <…> | Khấu trừ khác: <…>
Đề nghị thanh toán kỳ này: <…>
Lũy kế đã thanh toán: <…> | Còn lại theo hợp đồng: <…>
Chứng từ kèm: <biên bản nghiệm thu, bảng khối lượng, văn bản phát sinh, hóa đơn theo quy định>
```

## Thanh toán tổ đội giao khoán

Lập bảng theo khối lượng giao khoán đã nghiệm thu nội bộ hoặc theo ngày công đã chấm, trừ tạm ứng, ký nhận. Tên và tài khoản của thợ để ở bảng riêng do người phụ trách giữ (`xaydung-bao-mat-ho-so`). Nghĩa vụ thuế và bảo hiểm với tổ đội do kế toán xác định theo quy định hiện hành.

## Quyết toán

Tổng hợp tất cả các đợt, phát sinh, khấu trừ. Đối chiếu với hợp đồng và hồ sơ hoàn công. Liệt kê các khoản còn tranh chấp tách riêng, không gộp vào số chốt.

## Không làm

- Không đưa khối lượng chưa nghiệm thu vào thanh toán.
- Không tính phát sinh chưa có văn bản chấp thuận.
- Không làm hai bộ số liệu khác nhau cho hai bên.

## Bước tiếp theo

→ `xaydung-bao-cao-tuan` để báo cáo tình hình thanh toán. → `xaydung-xu-ly-su-co` nếu có tranh chấp về giá trị.

---
name: xaydung-nhat-ky-cong-truong
description: 'Ghi nhật ký thi công và báo cáo ngày từ ghi chú rời, tin nhắn, ảnh của kỹ sư hiện trường: thời tiết, nhân lực theo tổ, máy móc, công việc đã làm theo hạng mục và vị trí, vật liệu nhập, kiểm tra và nghiệm thu trong ngày, an toàn, sự cố, ý kiến của giám sát và chủ đầu tư, việc ngày mai. Dùng khi người dùng nói "viết nhật ký hôm nay", "tổng hợp báo cáo ngày từ mấy tin nhắn này", "ghi lại hôm nay đổ bê tông sàn", "chuyển ghi chú thành nhật ký đúng mẫu", "báo cáo ngày cho chủ nhà".'
---

# Nhật ký công trường và báo cáo ngày

Nhật ký thi công là bằng chứng quan trọng nhất khi có tranh chấp về tiến độ, khối lượng, chất lượng. Ghi đều mỗi ngày, đúng sự thật, có giờ và vị trí sẽ bảo vệ cả nhà thầu, giám sát và chủ đầu tư.

## Đầu vào cần có

- Ghi chú, tin nhắn, ảnh trong ngày (đã che thông tin cá nhân theo `xaydung-bao-mat-ho-so`).
- Mẫu nhật ký mà chủ đầu tư hoặc công ty quy định. Không có thì dùng khung dưới.
- Ngày, công trình, người ghi.

Thông tin nào thiếu (số người, giờ, vị trí) thì hỏi lại hoặc để `[cần bổ sung]`. Không đoán.

## Khung nhật ký ngày

```
NHẬT KÝ THI CÔNG | Công trình: <…> | Ngày: <…> | Người ghi: <…>
1. Thời tiết: sáng <…> | chiều <…> | ảnh hưởng thi công: <có/không, mô tả>
2. Nhân lực:
| Tổ / thầu phụ | Số người | Công việc |
|---|---|---|
3. Máy, thiết bị: <loại, số lượng, giờ hoạt động, hỏng hóc>
4. Công việc thực hiện:
| Hạng mục | Vị trí (trục, tầng, cao độ) | Khối lượng làm được | Ghi chú |
|---|---|---|---|
5. Vật liệu nhập: <loại, số lượng, nhà cung cấp, phiếu giao hàng số, đã kiểm tra/lấy mẫu chưa>
6. Kiểm tra, nghiệm thu trong ngày: <công việc, người tham gia, kết quả>
7. An toàn: <kiểm tra đầu ca, vi phạm, nhắc nhở>
8. Sự cố, vướng mắc: <mô tả khách quan, giờ, đã báo ai>
9. Ý kiến giám sát / chủ đầu tư: <ghi nguyên ý, người nêu>
10. Kế hoạch ngày mai: <…>
```

## Cách viết

- Câu ngắn, ghi sự việc, không cảm tính. Viết "13h20 xe bê tông thứ 3 đến trễ 40 phút so với hẹn" thay vì "bên bê tông giao chậm như mọi khi".
- Ghi vị trí theo trục và tầng trong bản vẽ.
- Khối lượng ghi kèm đơn vị và nguồn: đo thực tế, theo phiếu giao hàng, hay ước lượng.
- Ý kiến của giám sát, chủ đầu tư ghi đúng ý, ghi tên người nêu, không diễn giải thêm.
- Ảnh đặt tên theo `ngày_hạng mục_vị trí` để tra lại.

## Báo cáo ngày ngắn cho chủ nhà (Zalo)

```
Báo cáo ngày <…> công trình <…>:
- Đã làm: <2 đến 3 ý>
- Nhân lực: <số người>
- Vướng mắc cần anh/chị quyết: <nếu có>
- Ngày mai: <…>
Ảnh đính kèm: <số ảnh>
```

## Không làm

- Không ghi lùi ngày, không sửa nhật ký cũ để khớp tranh chấp. Sai thì ghi đính chính ở ngày hiện tại.
- Không ghi khối lượng "cho đủ" khi chưa làm.
- Không đưa họ tên đầy đủ, số giấy tờ của công nhân vào nhật ký gửi ra ngoài.

## Bước tiếp theo

→ `xaydung-bao-cao-tuan` để gom nhật ký thành báo cáo tuần. → `xaydung-nghiem-thu` nếu trong ngày có công việc cần nghiệm thu.

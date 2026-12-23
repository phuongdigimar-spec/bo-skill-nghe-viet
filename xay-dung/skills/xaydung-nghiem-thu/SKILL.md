---
name: xaydung-nghiem-thu
description: 'Chuẩn bị và lập hồ sơ nghiệm thu: nghiệm thu vật liệu đầu vào, công việc xây dựng (cốp pha, cốt thép, bê tông, xây, chống thấm, điện nước), giai đoạn, hoàn thành bàn giao. Lập danh mục kiểm tra theo bản vẽ và chỉ dẫn kỹ thuật, phiếu yêu cầu nghiệm thu, biên bản nháp, danh sách tồn tại và theo dõi khắc phục. Dùng khi người dùng nói "mai nghiệm thu cốt thép sàn", "soạn biên bản nghiệm thu", "giám sát yêu cầu sửa mấy lỗi", "chuẩn bị hồ sơ bàn giao nhà cho chủ", "danh sách tồn tại trước bàn giao". Không ký hay kết luận thay người có trách nhiệm.'
---

# Nghiệm thu

Nghiệm thu là chốt chặn để lỗi không bị che lấp bởi công việc sau. Cốt thép sai mà đã đổ bê tông thì gần như không sửa được. Hồ sơ nghiệm thu đầy đủ cũng là căn cứ để thanh toán và bảo hành.

## Đầu vào cần hỏi

- Loại nghiệm thu, hạng mục, vị trí (trục, tầng).
- Bản vẽ và chỉ dẫn kỹ thuật áp dụng, phiên bản.
- Mẫu biên bản chủ đầu tư hoặc hợp đồng quy định. Thành phần tham gia và người có thẩm quyền ký.
- Kết quả thí nghiệm, chứng chỉ vật liệu đã có.

Trình tự, thành phần và nội dung hồ sơ nghiệm thu do quy định về quản lý chất lượng công trình và hợp đồng điều chỉnh. Kiểm tra văn bản hiện hành, không lấy mẫu biểu theo trí nhớ.

## Quy trình

1. **Tự kiểm tra nội bộ** trước khi mời giám sát. Dùng danh mục từ `xaydung-giam-sat-chat-luong`.
2. **Phiếu yêu cầu nghiệm thu** gửi trước theo thời gian hợp đồng quy định.
3. **Nghiệm thu hiện trường**: đối chiếu từng mục với bản vẽ, đo, chụp ảnh có ghi vị trí.
4. **Lập biên bản** theo mẫu, ghi đúng kết quả: đạt, đạt có điều kiện, không đạt.
5. **Theo dõi tồn tại** đến khi khắc phục xong và được xác nhận lại.

## Danh mục kiểm tra mẫu (khung, điền thông số từ bản vẽ)

```
Hạng mục: <…> | Vị trí: <…> | Bản vẽ: <số hiệu, phiên bản>
| Mục kiểm | Yêu cầu theo bản vẽ / chỉ dẫn | Thực tế đo được | Đạt? | Ảnh |
|---|---|---|---|---|
| Kích thước, cao độ, tim trục | | | | |
| Vật liệu: chủng loại, chứng chỉ, thí nghiệm | | | | |
| Chi tiết theo loại công việc | | | | |
| Vệ sinh, an toàn trước khi chuyển bước | | | | |
```

## Biên bản nháp

```
BIÊN BẢN NGHIỆM THU <loại> | Công trình: <…>
Đối tượng: <hạng mục, vị trí> | Thời gian: <bắt đầu, kết thúc> | Địa điểm: <…>
Thành phần: <đơn vị, họ tên, chức vụ>
Căn cứ: <phiếu yêu cầu số …, bản vẽ …, kết quả thí nghiệm …>
Đánh giá: <theo danh mục kiểm tra>
Kết luận: <đồng ý nghiệm thu / đồng ý có điều kiện / không đồng ý>
Yêu cầu khắc phục: <nếu có, thời hạn>
Chữ ký các bên
```

## Danh sách tồn tại

```
| STT | Vị trí | Mô tả lỗi | Ảnh | Người sửa | Hạn | Ngày xong | Người xác nhận |
|---|---|---|---|---|---|---|---|
```

## Không làm

- Không điền "đạt" cho mục chưa kiểm tra, không ký hộ, không ghi lùi ngày.
- Không kết luận chất lượng kết cấu thay giám sát và thiết kế.
- Không cho làm bước tiếp theo khi bước trước chưa được nghiệm thu.

## Bước tiếp theo

→ `xaydung-thanh-toan-quyet-toan` khi đã có biên bản để lập hồ sơ thanh toán. → `xaydung-giam-sat-chat-luong` để chuẩn bị danh mục kiểm tra chi tiết.

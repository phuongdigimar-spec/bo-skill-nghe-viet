---
name: xaydung-du-toan-bao-gia
description: 'Lập dự toán sơ bộ hoặc báo giá thi công cho nhà thầu nhỏ và chủ nhà: chia hạng mục, gắn khối lượng với đơn giá có nguồn, tách vật liệu, nhân công, máy, chi phí chung, dự phòng; báo giá trọn gói hay nhân công; so sánh nhiều báo giá thầu trên cùng một mặt bằng; danh mục vật tư và thương hiệu đi kèm. Dùng khi người dùng nói "lập báo giá xây nhà 3 tầng", "dự toán sơ bộ để xin vay", "so sánh 3 báo giá thầu", "báo giá phần thô và nhân công hoàn thiện", "đơn giá trên m2 sàn có hợp lý không".'
---

# Dự toán và báo giá

Báo giá rõ ràng giúp nhà thầu không lỗ vì quên hạng mục, giúp chủ nhà so sánh công bằng và tránh cãi nhau về phát sinh. Báo giá theo m² sàn tiện để nói chuyện ban đầu, nhưng chỉ là ước lượng. Muốn chắc phải đi từ khối lượng.

## Đầu vào cần hỏi

- Hồ sơ thiết kế hiện có: chỉ có mặt bằng sơ bộ, hay đủ bản vẽ kiến trúc, kết cấu, điện nước.
- Phạm vi: phần thô, hoàn thiện, trọn gói, chỉ nhân công. Ai cung cấp vật tư nào.
- Danh mục vật tư và mức hoàn thiện mong muốn (thương hiệu, chủng loại).
- Đơn giá: báo giá nhà cung cấp, đơn giá nội bộ của nhà thầu, công bố giá địa phương người dùng đưa, kèm ngày.
- Mục đích: chào giá, xin vay ngân hàng, kiểm soát chi phí cho chủ nhà.

## Quy trình

1. Lập danh mục hạng mục theo trình tự thi công: chuẩn bị, móng, khung, xây tô, mái, chống thấm, điện nước, hoàn thiện, ngoài nhà.
2. Lấy khối lượng từ `xaydung-tong-hop-khoi-luong`. Chưa có bản vẽ thì ghi rõ là ước lượng và phương pháp ước lượng.
3. Gắn đơn giá có nguồn. Thiếu đơn giá thì để `[cần báo giá]`, không điền giá thị trường theo trí nhớ.
4. Cộng chi phí chung, lợi nhuận, dự phòng theo tỷ lệ người dùng quyết định.
5. Ghi rõ những gì không bao gồm.

## Khung báo giá

```
BÁO GIÁ <phạm vi> | Công trình: <…> | Ngày: <…> | Hiệu lực đến: <…>
| STT | Hạng mục | Đơn vị | Khối lượng | Đơn giá | Thành tiền | Nguồn đơn giá | Ghi chú |
|---|---|---|---|---|---|---|---|
Cộng trực tiếp: <…>
Chi phí chung (<…>%): <…> | Lợi nhuận (<…>%): <…> | Dự phòng (<…>%): <…>
Thuế giá trị gia tăng: <đã gồm / chưa gồm, theo quy định hiện hành>
Tổng: <…>
Danh mục vật tư: <chủng loại, thương hiệu, quy cách>
Không bao gồm: <giấy phép, điện nước thi công, nội thất rời, …>
Điều kiện: <tiến độ thanh toán, thời gian thi công dự kiến, cách xử lý phát sinh>
```

## So sánh nhiều báo giá

Đưa các báo giá về cùng danh mục hạng mục và cùng chủng loại vật tư. Lập bảng chênh lệch theo từng hạng mục, đánh dấu hạng mục bên này có mà bên kia thiếu. Báo giá thấp bất thường thường do thiếu hạng mục hoặc vật tư thấp cấp hơn. Nêu câu hỏi cần hỏi lại từng thầu, không kết luận thay chủ nhà.

## Không làm

- Không đưa "giá xây nhà khoảng X triệu một m²" theo trí nhớ.
- Không giấu hạng mục để báo giá thấp rồi tính phát sinh sau.
- Không tự hạ chủng loại thép, xi măng so với thiết kế để giảm giá (`xaydung-ranh-gioi-trach-nhiem-ky-su`).

## Bước tiếp theo

→ `xaydung-hop-dong-giao-khoan` để đưa báo giá vào hợp đồng. → `xaydung-tien-do-thi-cong` để gắn tiến độ với đợt thanh toán.

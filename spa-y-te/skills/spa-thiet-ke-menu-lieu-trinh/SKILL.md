---
name: spa-thiet-ke-menu-lieu-trinh
description: 'Thiết kế hoặc sắp xếp lại menu dịch vụ và gói liệu trình cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: nhóm dịch vụ, tên gọi dễ hiểu, thời lượng, mô tả quy trình, ai không nên dùng, gói nhiều buổi, dịch vụ kèm. Dùng khi người dùng nói "làm menu spa", "menu rối quá khách không hiểu", "thiết kế liệu trình 10 buổi", "thêm dịch vụ mới", "đặt tên dịch vụ cho hay", "bảng giá in để quầy", hoặc chuẩn bị khai trương. Kết quả là menu in được và bảng nội bộ cho lễ tân.'
---

# Thiết kế menu dịch vụ và liệu trình

Menu là người bán hàng im lặng ở quầy. Menu dài, tên khó hiểu làm khách ngại hỏi và lễ tân tư vấn lung tung. Menu gọn, rõ thời lượng và rõ ai không nên dùng giúp khách tự chọn và giảm rủi ro.

## Đầu vào cần hỏi

- Danh sách dịch vụ hiện có: tên, thời lượng, giá, vật tư/máy dùng.
- Dịch vụ bán chạy và dịch vụ ít ai làm (nếu có số liệu).
- Phạm vi giấy phép và chứng chỉ (lấy từ `ho-so-co-so.md`).
- Khách chính và nhu cầu chính của họ.
- Muốn menu in quầy, menu Zalo/Facebook hay cả hai.

## Quy trình

1. **Lọc phạm vi.** Bỏ hoặc đánh dấu dịch vụ vượt giấy phép, hoặc chưa có người đủ chứng chỉ làm. Nêu rõ cho người dùng.
2. **Gom nhóm theo nhu cầu khách**, không theo kỹ thuật. Ví dụ: Thư giãn, Chăm sóc da, Đau mỏi vai gáy lưng, Gội dưỡng sinh, Mẹ sau sinh, Khám và tư vấn (nếu là phòng khám).
3. **Mỗi nhóm 3–6 dịch vụ.** Chia mức cơ bản, tiêu chuẩn, cao cấp để khách dễ chọn.
4. **Đặt tên dễ hiểu.** Tên gợi cảm xúc được, nhưng dòng dưới phải nói rõ làm gì. Tránh tên hứa kết quả ("Trị nám thần tốc").
5. **Thiết kế gói liệu trình.** Số buổi hợp lý theo quy trình kỹ thuật, khoảng cách giữa các buổi, thời hạn dùng gói. Không thiết kế gói chỉ để bán số buổi nhiều.
6. **Thêm dịch vụ kèm** (add-on) ngắn 10–20 phút để tăng giá trị lượt mà không ép.
7. Kiểm giá bằng `spa-tinh-gia-dich-vu` trước khi in.

## Khung menu cho khách

```
## <Nhóm dịch vụ>: <một câu nói nhóm này dành cho ai>
| Dịch vụ | Thời lượng | Giá | Mô tả ngắn |
|---|---|---|---|
| <Tên> | 60' | <giá> | <các bước chính, cảm giác> |
Lưu ý: <ai nên hỏi ý kiến bác sĩ trước, ví dụ phụ nữ mang thai, người huyết áp cao>
Gói: <số buổi> buổi, dùng trong <thời hạn>, giá <giá>
```

## Khung bảng nội bộ cho lễ tân/KTV

```
| Mã | Dịch vụ | Phút làm + phút dọn | Ai được làm | Vật tư/máy | Chống chỉ định cần hỏi | Gợi ý kèm |
```

## Nguyên tắc

- Mô tả quy trình và cảm giác, không hứa kết quả. Kết quả liệu trình ghi "tùy cơ địa".
- Mỗi dịch vụ có dòng lưu ý chống chỉ định, theo `spa-gioi-han-chuyen-mon`.
- Không tự thêm công dụng thảo dược, máy móc khi người dùng chưa đưa tài liệu.
- Giá trên menu phải là giá thật đang áp dụng.

## Bước tiếp theo

→ `spa-tinh-gia-dich-vu` để kiểm tra từng dịch vụ và gói có lãi thật không.

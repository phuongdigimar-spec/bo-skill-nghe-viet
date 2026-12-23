---
name: daotao-kiem-tra-nguon-va-dap-an
description: 'Gác cổng chất lượng cho mọi tài liệu dạy học: kiểm tra kiến thức, công thức, số liệu, năm tháng, trích dẫn, tài liệu tham khảo, và giải lại từng câu để xác nhận đáp án đề kiểm tra. Dùng trước khi phát đề, in phiếu, đăng bài giảng, gửi giáo trình, hoặc khi người dùng hỏi "kiểm tra lại đáp án giúp", "đề này có câu nào sai không", "nguồn này có thật không", "số liệu này đúng chưa", "rà lỗi kiến thức". Các skill daotao-* khác nên tự áp dụng nguyên tắc của skill này.'
---

# Kiểm tra nguồn và đáp án

Một đáp án sai làm cả lớp mất điểm oan và người dạy mất uy tín. Một tài liệu tham khảo bịa có thể bị học viên phát hiện ngay khi tra. Skill này giúp mọi nội dung đều truy được nguồn và mọi đáp án đều đã được giải lại.

## Phần 1: Phân loại từng khẳng định

Đọc tài liệu, đánh dấu mỗi khẳng định kiến thức, số liệu, trích dẫn vào một loại:

| Nhãn | Ý nghĩa | Xử lý |
|---|---|---|
| ✅ Có nguồn | Có trong sách, giáo trình, văn bản người dùng đưa | Ghi nguồn ngắn: `(SGK người dùng đưa, trang ...)` |
| 🧮 Suy ra | Tính hoặc suy luận từ dữ kiện có nguồn | Ghi phép tính hoặc lập luận |
| ⚠️ Cần kiểm | Kiến thức phổ biến nhưng chưa đối chiếu được | Ghi rõ người dạy cần kiểm ở đâu |
| ❌ Không nguồn | Không xác minh được | Bỏ, hoặc thay bằng `[cần nguồn: ...]` |

## Phần 2: Kiểm đáp án đề

Với từng câu hỏi, làm đủ các bước sau rồi mới xác nhận:

1. **Giải lại độc lập**, không nhìn đáp án có sẵn. Ghi lời giải ngắn.
2. **So với đáp án gốc.** Lệch thì báo, kèm lời giải.
3. **Soát phương án nhiễu**: có phương án nào cũng đúng không, có câu nào mơ hồ, hai cách hiểu không.
4. **Soát dữ kiện**: đề có thiếu hoặc thừa dữ kiện, đơn vị, số liệu có hợp lý không.
5. **Soát vị trí đáp án**: đáp án đúng có dồn vào một chữ cái không.

Kết quả trả về dạng bảng:

```
| Câu | Đáp án gốc | Giải lại | Khớp? | Vấn đề | Đề xuất sửa |
```

## Những chỗ hay sai nhất

- **Văn bản chương trình, yêu cầu cần đạt, quy chế thi.** Chỉ dùng văn bản người dùng cung cấp hoặc văn bản chính thức họ chỉ ra. Không tự trích số hiệu thông tư, nghị định theo trí nhớ, vì văn bản thay đổi và nhớ nhầm rất dễ xảy ra.
- **Tài liệu tham khảo.** Không bao giờ tạo tên sách, tác giả, năm, link, DOI khi chưa thấy tài liệu thật. Thiếu thì ghi `[người dạy bổ sung tài liệu]`.
- **Năm tháng lịch sử, số liệu địa lý, dân số, kinh tế.** Số liệu đổi theo năm. Ghi rõ năm và nguồn, hoặc đánh dấu ⚠️.
- **Câu trích của danh nhân.** Rất nhiều câu lan truyền bị gán sai người. Không xác minh được thì bỏ.
- **Công thức, đơn vị, quy ước ký hiệu** khác nhau giữa các bộ sách. Theo đúng bộ sách lớp đang học.

## Nguyên tắc

- Nói thẳng "chưa chắc" tốt hơn một câu trả lời trông chắc chắn nhưng sai.
- Không sửa đáp án thay người dạy khi chưa giải thích lý do. Người dạy là người quyết định cuối.

## Bước tiếp theo

→ `daotao-rubric-cham-diem` nếu đề có câu tự luận, hoặc `daotao-an-toan-nguoi-hoc` để rà nội dung trước khi phát cho học sinh.

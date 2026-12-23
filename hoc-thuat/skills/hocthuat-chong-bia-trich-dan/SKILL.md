---
name: hocthuat-chong-bia-trich-dan
description: 'Kiểm tra để mọi trích dẫn, tài liệu tham khảo, số liệu và nhận định trong khóa luận, luận văn, bài báo đều có thật và truy được nguồn gốc; gắn nhãn phần nào đã kiểm, phần nào còn nghi ngờ. Dùng khi người dùng hỏi "tài liệu này có thật không", "kiểm tra giúp danh mục trích dẫn", "AI gợi ý mấy bài này dùng được không", "số liệu này lấy ở đâu", "rà lại trước khi nộp", hoặc khi bản thảo có đoạn viết với sự trợ giúp của AI. Các skill hocthuat-* khác nên tự áp dụng nguyên tắc này.'
---

# Chống bịa trích dẫn và số liệu

Mô hình ngôn ngữ có thể tạo ra tên bài báo, tác giả, DOI trông rất thật nhưng không tồn tại. Hội đồng và phản biện chỉ cần tra một tài liệu không có thật là mất niềm tin vào cả công trình. Skill này buộc mọi trích dẫn phải được người dùng kiểm tra tận nguồn.

## Quy tắc của Claude

- **Không tự sinh tài liệu tham khảo để đưa vào bài.** Nếu gợi ý hướng đọc, Claude ghi rõ là "gợi ý từ khóa tìm kiếm" hoặc "cần kiểm tra tồn tại", không trình bày như trích dẫn đã xác minh.
- Không nêu số liệu thống kê quốc gia, tỷ lệ, kết quả nghiên cứu khác theo trí nhớ. Ghi `[cần nguồn]`.
- Không gán ý kiến cho tác giả khi người dùng chưa đọc bài gốc.

## Phân loại từng trích dẫn

| Nhãn | Ý nghĩa | Việc cần làm |
|---|---|---|
| ✅ Đã kiểm | Người dùng đã mở bài gốc, đúng tác giả, năm, tên, trang | Giữ |
| 🔎 Cần kiểm | Có trong danh mục nhưng chưa xác minh | Tra trên cơ sở dữ liệu học thuật, trang tạp chí, DOI |
| ⚠️ Trích thứ cấp | Lấy lại từ bài khác, chưa đọc bài gốc | Đọc bài gốc, hoặc ghi rõ "dẫn theo" theo quy định trích dẫn |
| ❌ Không tìm thấy | Tra không ra | Xóa, không thay bằng tài liệu đoán |

## Quy trình kiểm tra

1. Lấy danh mục tài liệu và các câu có trích dẫn trong bản thảo.
2. Đối chiếu trích dẫn trong bài với danh mục: tài liệu nào được trích mà không có trong danh mục, và ngược lại. Có thể dùng script của `hocthuat-danh-muc-tai-lieu`.
3. Với mỗi tài liệu, người dùng kiểm tra: tồn tại, đúng thông tin, và **nội dung bài gốc thật sự nói điều mình trích**.
4. Với số liệu: ghi nguồn, năm, bảng hoặc trang.
5. Trả bảng tổng hợp theo khung dưới.

## Khung kết quả

```
| # | Trích dẫn | Vị trí trong bài | Nhãn | Ghi chú |
|---|---|---|---|---|
| 1 | Tác giả (năm) | Ch.2, mục 2.1 | 🔎 | Chưa tìm thấy DOI |

Tổng: ✅ __ | 🔎 __ | ⚠️ __ | ❌ __
Số liệu cần nguồn: <danh sách>
```

## Nguyên tắc

- Nói "chưa xác minh được" tốt hơn đưa một trích dẫn trông chắc chắn nhưng sai.
- Claude không có quyền truy cập mọi cơ sở dữ liệu. Việc xác minh cuối cùng là của người dùng.
- Không sửa câu chữ của trích dẫn trực tiếp. Giữ nguyên văn và số trang.

## Bước tiếp theo

→ `hocthuat-danh-muc-tai-lieu` để chuẩn hóa định dạng và tìm tài liệu trùng lặp.

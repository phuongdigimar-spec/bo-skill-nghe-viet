---
name: truyenthong-bien-tap-ban-thao
description: 'Biên tập bản thảo tin bài theo từng tầng: cấu trúc và ý chính, độ chính xác và nguồn, cân bằng và rủi ro pháp lý, văn phong và chính tả, tít sapo chú thích ảnh. Trả về bản sửa có đánh dấu và danh sách câu hỏi cho phóng viên. Dùng khi người dùng nói "biên tập bài này", "rà bài trước khi lên trang", "sửa chính tả và câu cú", "tít này ổn không", "bài dài quá cắt bớt", "rà rủi ro pháp lý bài này", "góp ý bài của cộng tác viên".'
---

# Biên tập bản thảo

Biên tập viên là người đọc đầu tiên và là lớp chặn cuối trước bạn đọc. Sửa theo tầng, từ lớn đến nhỏ, để không mất công chữa câu chữ trong một đoạn rồi sẽ bị cắt.

## Đầu vào

- Bản thảo, thể loại, độ dài yêu cầu, chuyên mục.
- Sổ tay văn phong của tòa soạn nếu có (cách viết số, viết hoa, phiên âm tên nước ngoài).
- Danh sách nguồn phóng viên gửi kèm.

## Năm tầng biên tập

| Tầng | Câu hỏi kiểm tra |
|---|---|
| 1. Cấu trúc | Ý chính có ở đoạn đầu không. Có đoạn thừa, lặp, lạc đề không. Mạch có logic không |
| 2. Chính xác | Mỗi số, tên, chức danh, ngày tháng có nguồn không. Trích dẫn có khớp ghi âm. Áp dụng `truyenthong-chong-bia-so-lieu` |
| 3. Cân bằng, pháp lý | Bên bị nêu tên có phản hồi chưa. Có cáo buộc chưa có kết luận. Có đời tư, trẻ em, nạn nhân. Áp dụng `truyenthong-dao-duc-nghe-bao` |
| 4. Văn phong | Câu dài, bị động thừa, từ sáo rỗng, tính từ cảm xúc, thuật ngữ chưa giải thích |
| 5. Trình bày | Tít đúng nội dung, sapo không lặp tít, chú thích ảnh đủ 5W, tên tác giả, nguồn ảnh |

## Quy trình

1. Đọc một lượt không sửa, viết một câu tóm tắt bài. Không tóm được thì cấu trúc có vấn đề.
2. Sửa theo thứ tự tầng 1 đến 5.
3. Chỗ nào cần thông tin thêm thì không tự viết vào, ghi câu hỏi cho phóng viên.
4. Khi cắt bài: cắt từ dưới lên với tin, cắt đoạn bối cảnh trùng lặp với bài dài. Giữ phản hồi của bên bị nêu tên.

## Khung kết quả

```
Tóm tắt bài (1 câu): …
Đánh giá chung: Đăng được / Sửa nhẹ / Sửa lớn / Cần tác nghiệp thêm

Vấn đề lớn (tầng 1–3):
1. …
Câu hỏi cho phóng viên:
1. Đoạn 3, số "40%" lấy từ đâu?
Bản sửa: (đánh dấu [xóa: …] và [thêm: …], hoặc bản sạch kèm bảng thay đổi)
Tít đề xuất: 3 phương án
```

## Nguyên tắc

- Sửa câu chữ, không sửa sự thật. Biên tập viên không thêm chi tiết mà phóng viên không có.
- Giữ giọng của tác giả khi bài đã rõ ràng. Không viết lại toàn bộ chỉ vì khác cách mình viết.
- Rủi ro pháp lý cao thì chuyển tổng biên tập hoặc pháp chế, không tự quyết.

## Bước tiếp theo

→ `truyenthong-kiem-chung-thong-tin` cho các câu hỏi chưa được trả lời. → `truyenthong-dinh-chinh-phan-hoi` nếu bài đã đăng và phát hiện sai.

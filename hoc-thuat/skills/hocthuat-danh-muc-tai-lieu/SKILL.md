---
name: hocthuat-danh-muc-tai-lieu
description: 'Kiểm tra và chuẩn hóa danh mục tài liệu tham khảo: phát hiện dòng thiếu năm, thiếu tên tác giả, sai dạng năm, tài liệu trùng lặp hoặc gần trùng, thứ tự sắp xếp chưa đúng, và đối chiếu trích dẫn trong bài với danh mục. Có script Python chạy không cần cài thư viện. Dùng khi người dùng nói "kiểm tra danh mục tài liệu tham khảo", "định dạng APA giúp em", "có tài liệu nào bị trùng không", "sắp xếp tài liệu theo ABC", "trích dẫn trong bài có khớp danh mục không", "reference list".'
---

# Danh mục tài liệu tham khảo

Hội đồng thường lật danh mục tài liệu đầu tiên. Danh mục lộn xộn, trùng lặp hay lệch với trích dẫn trong bài cho thấy sự cẩu thả, và có thể che giấu tài liệu không có thật.

## Đầu vào cần hỏi

1. Danh mục hiện tại, mỗi tài liệu một dòng, lưu file `.txt`.
2. Kiểu trích dẫn trường yêu cầu (APA, IEEE, Harvard, mẫu riêng của trường). Script kiểm tra theo kiểu tác giả, năm (gần APA). Kiểu đánh số như IEEE thì chỉ dùng phần kiểm tra trùng.
3. Quy định riêng: tách tài liệu tiếng Việt và tiếng nước ngoài, sắp tên Việt theo họ hay tên.
4. File bản thảo dạng `.txt` nếu muốn đối chiếu trích dẫn trong bài.

## Chạy script

```bash
python scripts/kiem_tra_tltk.py --tao-mau tltk_mau.txt
python scripts/kiem_tra_tltk.py tltk_mau.txt
python scripts/kiem_tra_tltk.py tltk.txt --ban-thao ban_thao.txt --nguong-trung 0.85
```

Script báo:
- Dòng không tìm thấy năm dạng `(2020)` hoặc `(n.d.)`, dòng có năm lạ.
- Dòng thiếu phần tác giả trước năm.
- Cặp tài liệu trùng hoặc gần trùng (so độ giống sau khi bỏ dấu, viết thường), có thể đổi ngưỡng.
- Vị trí đầu tiên mà danh mục không theo thứ tự ABC.
- Với `--ban-thao`: trích dẫn (Tác giả, năm) trong bài mà không thấy trong danh mục, và tài liệu trong danh mục không được trích lần nào.

## Quy trình

1. Chạy script, đưa kết quả cho người dùng.
2. Với mỗi lỗi, đề xuất cách sửa theo mẫu trích dẫn của trường. Thông tin còn thiếu (số trang, DOI, tập, số) thì người dùng tra nguồn gốc, Claude không điền đoán.
3. Với cặp nghi trùng, người dùng xác nhận giữ bản nào.
4. Chuyển sang `hocthuat-chong-bia-trich-dan` cho tài liệu chưa xác minh.

## Khung kết quả

```
Tổng số tài liệu: __
Lỗi định dạng: __ (dòng …)
Cặp nghi trùng: __ (dòng … và …, độ giống …)
Thứ tự: đúng / sai từ dòng …
Trích trong bài nhưng thiếu trong danh mục: …
Có trong danh mục nhưng không được trích: …
```

## Nguyên tắc

- Script chỉ kiểm tra hình thức. Nó không biết tài liệu có thật hay không.
- Không tự thêm DOI, số trang, tên tạp chí từ trí nhớ.
- Phần mềm quản lý tài liệu (Zotero, Mendeley, EndNote) giúp tránh lỗi từ đầu, nên gợi ý người dùng dùng nếu chưa có.

## Bước tiếp theo

→ `hocthuat-chong-bia-trich-dan` để xác minh từng tài liệu còn nghi ngờ.

---
name: hocthuat-tong-quan-tai-lieu
description: 'Hỗ trợ làm tổng quan tài liệu: lập chiến lược tìm kiếm với từ khóa và tiêu chí chọn bài, ma trận tổng hợp tài liệu, nhóm theo chủ đề, chỉ ra đồng thuận, mâu thuẫn và khoảng trống, dàn ý chương tổng quan. Dùng khi người dùng nói "viết chương tổng quan", "tìm tài liệu cho đề tài", "đọc nhiều bài quá không biết tổng hợp sao", "khoảng trống nghiên cứu là gì", "lập bảng tổng hợp các nghiên cứu trước", "literature review". Chỉ tổng hợp từ tài liệu người dùng đã có.'
---

# Tổng quan tài liệu

Chương tổng quan không phải là danh sách tóm tắt từng bài. Nó cho hội đồng thấy người viết hiểu lĩnh vực, biết ai đã nói gì, và vì sao nghiên cứu này cần thiết.

## Đầu vào cần hỏi

1. Câu hỏi nghiên cứu, các khái niệm và biến chính.
2. Tài liệu đã có: file, ghi chú, danh mục. Claude chỉ tổng hợp từ những gì người dùng đưa hoặc đã đọc.
3. Yêu cầu của trường: số lượng, tỷ lệ tài liệu nước ngoài, độ mới (nếu có quy định).

## Bước 1: Chiến lược tìm kiếm

```
Khái niệm A: từ khóa VI / EN / từ đồng nghĩa
Khái niệm B: …
Chuỗi tìm: ("A1" OR "A2") AND ("B1" OR "B2")
Nguồn tìm: cơ sở dữ liệu học thuật, tạp chí trong nước của ngành, kho luận văn của trường
Tiêu chí chọn: năm …, ngôn ngữ …, loại tài liệu (bài báo bình duyệt, sách chuyên khảo)
Tiêu chí loại: …
```

Ghi lại số bài tìm được, số bài giữ lại sau từng vòng lọc để mô tả minh bạch trong bài.

## Bước 2: Ma trận tổng hợp

```
| Tác giả (năm) | Bối cảnh | Phương pháp, mẫu | Biến / khái niệm | Kết quả chính | Hạn chế | Liên quan đề tài |
|---|---|---|---|---|---|---|
```

Mỗi dòng phải lấy từ bài người dùng đã đọc. Ô nào chưa rõ thì để trống, không điền đoán.

## Bước 3: Tổng hợp theo chủ đề

Từ ma trận, nhóm theo chủ đề hoặc trường phái, không theo từng tác giả. Với mỗi nhóm trả lời:
- Các nghiên cứu đồng thuận ở điểm nào?
- Mâu thuẫn ở đâu, có thể do bối cảnh hay phương pháp khác nhau?
- Còn thiếu gì: bối cảnh chưa ai nghiên cứu, biến chưa được xét, phương pháp chưa dùng?

## Bước 4: Dàn ý chương

```
2.1 Các khái niệm cơ bản
2.2 Cơ sở lý thuyết
2.3 Các nghiên cứu liên quan (theo chủ đề)
2.4 Khoảng trống nghiên cứu
2.5 Mô hình và giả thuyết (nếu định lượng)
```

## Nguyên tắc

- Không thêm tài liệu từ trí nhớ của Claude vào ma trận. Gợi ý từ khóa thì được.
- Trích dẫn thứ cấp phải ghi đúng kiểu "dẫn theo".
- Người dùng tự viết phần tổng hợp. Claude góp ý mạch lập luận.

## Bước tiếp theo

→ `hocthuat-chong-bia-trich-dan` để xác minh tài liệu trước khi viết, rồi `hocthuat-de-cuong-nghien-cuu`.

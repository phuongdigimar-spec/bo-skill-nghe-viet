---
name: daotao-ma-tran-de-kiem-tra
description: Lập ma trận đề, bảng đặc tả và soạn đề kiểm tra (15 phút, giữa kỳ, cuối kỳ, đầu vào, cuối khóa) cân đối theo nội dung và mức độ nhận thức, kèm đáp án, hướng dẫn chấm và thang điểm. Dùng khi người dạy nói "làm ma trận đề", "bảng đặc tả", "ra đề giữa kỳ", "đề cuối kỳ 7 điểm trắc nghiệm 3 điểm tự luận", "đề kiểm tra đầu vào", "bài test cuối khóa", "làm đề tương đương đề này". Chủ động dùng khi có phạm vi kiến thức và thời gian làm bài.
---

# Ma trận và đề kiểm tra

Ma trận giúp đề kiểm tra đúng cái đã dạy, đúng tỷ lệ khó dễ, và hai giáo viên ra hai đề vẫn tương đương nhau.

## Đầu vào

- Phạm vi: các bài, chủ đề, chương. Yêu cầu cần đạt của từng phần (từ văn bản người dùng đưa).
- Thời gian làm bài, tổng điểm, tỷ lệ trắc nghiệm và tự luận.
- **Mẫu ma trận, bảng đặc tả của trường hoặc tổ chuyên môn.** Nếu có, theo đúng mẫu và tên các mức độ trong mẫu. Không tự khẳng định tỷ lệ mức độ nào là "bắt buộc theo quy định".
- Số tiết đã dạy mỗi phần, để phân bổ điểm hợp lý.

## Quy trình

1. **Phân bổ điểm theo nội dung**, thường tỷ lệ với thời lượng đã dạy. Ghi lý do nếu lệch.
2. **Phân bổ theo mức độ** (ví dụ nhận biết, thông hiểu, vận dụng, vận dụng cao, hoặc theo thang của đơn vị). Hỏi tỷ lệ người dùng muốn.
3. **Lập bảng đặc tả**: mỗi ô ghi rõ học sinh cần làm được gì, bao nhiêu câu, dạng câu.
4. **Soạn câu hỏi** theo đúng đặc tả. Câu trắc nghiệm theo nguyên tắc ở `daotao-ngan-hang-trac-nghiem`.
5. **Ước lượng thời gian** làm từng câu, tổng phải vừa thời gian làm bài.
6. **Viết đáp án và hướng dẫn chấm**, chia nhỏ điểm từng bước cho câu tự luận.

## Khung kết quả

```
## 1. Ma trận
| Chủ đề | Mức 1 | Mức 2 | Mức 3 | Mức 4 | Tổng câu | Tổng điểm | % |
## 2. Bảng đặc tả
| Chủ đề | Yêu cầu cần đạt (nguồn) | Mức độ | Dạng câu | Số câu | Câu số |
## 3. Đề kiểm tra (trình bày sẵn để in)
## 4. Đáp án và hướng dẫn chấm
| Câu | Đáp án | Điểm | Ghi chú chấm (cách làm khác vẫn đúng) |
## 5. Kiểm tra chéo: ma trận ↔ đề (mỗi câu đúng ô đặc tả chưa)
```

## Nguyên tắc

- Mọi đề phải qua `daotao-kiem-tra-nguon-va-dap-an` trước khi phát. Người dạy nên tự làm thử đề một lần.
- Đề tương đương thì đổi số liệu, ngữ cảnh, giữ nguyên đặc tả và độ khó.
- Không ra câu đánh đố bằng câu chữ. Câu khó phải khó vì tư duy, không phải vì đọc nhầm.
- Không giúp lấy hoặc đoán đề thi thật chưa công bố của bất kỳ kỳ thi nào.

## Bước tiếp theo

→ `daotao-ngan-hang-trac-nghiem` để bổ sung câu hỏi, rồi `daotao-rubric-cham-diem` cho phần tự luận.

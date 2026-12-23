---
name: daotao-rubric-cham-diem
description: Thiết kế rubric (bảng tiêu chí chấm) cho bài tự luận, bài thuyết trình, dự án, sản phẩm, bài thực hành, kèm mô tả từng mức, thang điểm, bài mẫu minh họa và phiếu tự đánh giá cho người học; hỗ trợ chấm thử để thống nhất giữa các người chấm. Dùng khi người dạy nói "làm rubric chấm thuyết trình", "tiêu chí chấm dự án", "chấm bài luận sao cho công bằng", "hai giáo viên chấm lệch nhau", "phiếu đánh giá đồng đẳng", "thang điểm bài thực hành". Chủ động đề xuất khi có câu tự luận hoặc dự án.
---

# Rubric chấm điểm

Rubric biến "bài này được 7 điểm vì cảm thấy vậy" thành "bài này đạt mức 3 ở tiêu chí lập luận vì có hai dẫn chứng nhưng chưa phân tích". Người học biết trước mình được đánh giá thế nào, người chấm chấm nhất quán hơn.

## Đầu vào

- Bài tập hoặc đề bài cụ thể, mục tiêu bài tập muốn đo.
- Đối tượng học, thang điểm đơn vị dùng (10, 100, đạt/chưa đạt).
- Có mấy người chấm, có cần phiếu tự đánh giá hoặc đánh giá chéo không.

## Quy trình

1. **Chọn 3–5 tiêu chí** bám mục tiêu. Nhiều hơn thì khó chấm. Mỗi tiêu chí đo một thứ, không chồng lấn.
2. **Chọn 3–4 mức** (ví dụ Xuất sắc, Đạt, Đang phát triển, Chưa đạt).
3. **Mô tả mỗi mức bằng điều quan sát được**, không dùng từ cảm tính như "khá tốt", "tương đối". Mức thấp nhất vẫn mô tả điều người học đã làm.
4. **Gán trọng số** theo mức quan trọng. Tổng khớp thang điểm.
5. **Chấm thử** 2–3 bài (đã ẩn tên) để chỉnh mô tả cho rõ.

## Khung kết quả

```
## Rubric: <tên bài> (tổng <...> điểm)
| Tiêu chí (trọng số) | Mức 4 | Mức 3 | Mức 2 | Mức 1 |
|---|---|---|---|---|
| Nội dung (40%) | ... | ... | ... | ... |
## Quy đổi điểm
## Phiếu tự đánh giá cho người học (cùng tiêu chí, ngôn ngữ dễ hiểu)
## Ghi chú cho người chấm: lỗi hay gặp, trường hợp khó xếp mức
```

## Hỗ trợ chấm bài

Khi người dạy đưa bài làm để chấm thử theo rubric:
- Yêu cầu ẩn tên học sinh trước (xem `daotao-an-toan-nguoi-hoc`).
- Với mỗi tiêu chí, trích đoạn làm bằng chứng rồi mới xếp mức.
- Ghi rõ đây là gợi ý. Người dạy quyết định điểm cuối cùng.

## Nguyên tắc

- Không chấm hộ để người học tự nộp điểm. Không viết lại bài cho người học rồi coi là bài của họ.
- Phát rubric cho người học trước khi làm bài, không chỉ dùng lúc chấm.
- Lời nhận xét theo rubric dùng cách viết ở `daotao-nhan-xet-hoc-sinh`.

## Bước tiếp theo

→ `daotao-nhan-xet-hoc-sinh` để viết nhận xét từ kết quả chấm, hoặc `daotao-bai-tap-du-an` nếu đang thiết kế dự án.

---
name: daotao-ngan-hang-trac-nghiem
description: 'Xây ngân hàng câu hỏi trắc nghiệm có cấu trúc: nhiều lựa chọn, đúng/sai, ghép nối, điền khuyết, có gắn chủ đề, mức độ, đáp án, lời giải thích, phương án nhiễu dựa trên lỗi sai thật; xuất được bảng CSV để nhập vào Google Forms, Quizizz, Kahoot, LMS. Dùng khi người dạy nói "soạn 30 câu trắc nghiệm bài ...", "câu hỏi ôn tập", "quiz cuối bài học online", "nhập câu hỏi vào LMS", "sửa câu trắc nghiệm này cho hay hơn", "đáp án nhiễu". Chủ động đề xuất khi cần nhiều câu hỏi.'
---

# Ngân hàng câu hỏi trắc nghiệm

Câu trắc nghiệm tốt đo đúng điều cần đo. Phương án nhiễu tốt phản ánh lỗi sai thật của người học, nên chọn sai cũng cho người dạy biết em đang hiểu nhầm ở đâu.

## Đầu vào

- Chủ đề, bài, yêu cầu cần đạt. Tài liệu nguồn (bài giảng, sách) để câu hỏi bám đúng nội dung đã dạy.
- Số câu, tỷ lệ mức độ, dạng câu.
- Công cụ sẽ dùng (giấy, Google Forms, LMS...) để xuất đúng định dạng.

## Quy trình viết một câu

1. **Thân câu** nêu đủ vấn đề, đọc xong không cần nhìn phương án vẫn hiểu hỏi gì. Tránh phủ định kép. Nếu bắt buộc dùng "KHÔNG" thì in đậm.
2. **Đáp án đúng** duy nhất, đúng theo tài liệu nguồn.
3. **3 phương án nhiễu** từ lỗi sai phổ biến: nhầm khái niệm, nhầm đơn vị, quên một bước, áp dụng sai công thức.
4. **Các phương án cùng độ dài, cùng dạng ngữ pháp.** Hạn chế "Tất cả đều đúng".
5. **Lời giải thích ngắn** cho đáp án đúng và lý do từng phương án nhiễu sai.

## Khung kết quả

```
| Mã | Chủ đề | Mức độ | Dạng | Thân câu | A | B | C | D | Đáp án | Giải thích | Nguồn |
```

Mã câu đặt theo quy tắc dễ lọc, ví dụ `L7-C2-B3-012` (lớp, chương, bài, số thứ tự). Cuối bảng thống kê: số câu theo mức độ, phân bố đáp án A/B/C/D (nên gần đều).

Khi người dùng cần nhập vào công cụ, xuất CSV với cột đúng tên công cụ đó yêu cầu. Không rõ tên cột thì hỏi hoặc xuất bảng chung và ghi chú để người dùng đổi tên cột.

## Rà soát trước khi giao

- Không có câu nào lộ đáp án của câu khác.
- Không có hai câu trùng ý.
- Đáp án đúng không dồn vào một chữ cái, không có quy luật.
- Mọi câu đã được giải lại qua `daotao-kiem-tra-nguon-va-dap-an`.

## Nguyên tắc

- Không chép nguyên câu hỏi từ sách, đề thi có bản quyền rồi coi là câu tự soạn. Có thể soạn câu tương tự theo cùng đặc tả.
- Không trả lời hộ bài trắc nghiệm mà học sinh đang làm để nộp. Có thể giải thích khái niệm và làm câu tương tự.

## Bước tiếp theo

→ `daotao-ma-tran-de-kiem-tra` để chọn câu thành đề, hoặc `daotao-tro-choi-khoi-dong` để biến câu hỏi thành trò chơi ôn tập.

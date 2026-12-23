---
name: daotao-phieu-hoc-tap-phan-hoa
description: Thiết kế phiếu học tập, phiếu bài tập in được và bộ nhiệm vụ phân hóa theo 2–3 mức (cơ bản, vững, nâng cao) cho cùng một mục tiêu bài học, kèm đáp án và gợi ý hỗ trợ từng bước. Dùng khi giáo viên nói "làm phiếu học tập bài ...", "phiếu bài tập về nhà", "lớp em trình độ chênh nhau quá", "bài cho học sinh yếu", "bài nâng cao cho học sinh giỏi", "phiếu làm nhóm", "dạy học phân hóa". Chủ động đề xuất khi lớp có trình độ không đều.
---

# Phiếu học tập và dạy học phân hóa

Phân hóa không phải là giao bài dễ cho em yếu và bài khó cho em giỏi rồi để đó. Mọi em cùng hướng tới một mục tiêu, chỉ khác nhau ở mức hỗ trợ và độ sâu.

## Đầu vào

- Mục tiêu bài học (lấy từ `daotao-ke-hoach-bai-day` nếu đã có).
- Lớp, thời gian làm phiếu, làm cá nhân hay nhóm, in giấy hay làm trên máy.
- Mô tả trình độ lớp: tỷ lệ ước lượng các nhóm, lỗi sai hay gặp. Không cần tên học sinh.

## Quy trình

1. **Tách mục tiêu thành các bước nhỏ** học sinh phải đi qua.
2. **Thiết kế 3 mức** cho cùng mục tiêu:
   - Mức 1 (cơ bản): có ví dụ mẫu, gợi ý từng bước, câu điền khuyết.
   - Mức 2 (vững): bài tương tự, bớt gợi ý.
   - Mức 3 (nâng cao): tình huống mới, câu hỏi mở, yêu cầu giải thích hoặc tự ra đề.
3. **Thêm "thẻ gợi ý"** để học sinh tự lấy khi bí, thay vì chờ giáo viên.
4. **Cho phép di chuyển giữa các mức.** Em mức 1 làm xong có thể thử mức 2.
5. **Viết đáp án và lỗi sai dự kiến** cho giáo viên.

## Khung phiếu (mỗi mức một trang)

```
PHIẾU HỌC TẬP - <Bài> - Mức <1/2/3>      Họ tên/Nhóm: ..........
Mục tiêu: Sau phiếu này em có thể ...
Nhiệm vụ 1: ...   (Gợi ý: ...)
Nhiệm vụ 2: ...
Tự đánh giá: ☐ Em làm được một mình  ☐ Em cần gợi ý  ☐ Em còn chưa hiểu chỗ ...
---
[Trang giáo viên] Đáp án | Lỗi sai hay gặp | Câu hỏi gợi mở khi học sinh bí
```

## Nguyên tắc

- Đặt tên mức trung tính (Thử thách Xanh, Vàng, Đỏ) thay vì "Yếu, Khá, Giỏi", để học sinh không bị dán nhãn trước lớp.
- Không xếp nhóm cố định cả năm. Nhóm thay đổi theo từng bài.
- Kiến thức, số liệu trong phiếu đi qua `daotao-kiem-tra-nguon-va-dap-an`. Đáp án phải được giải lại.
- Phiếu in đen trắng vẫn đọc được. Cỡ chữ đủ lớn với học sinh tiểu học.

## Bước tiếp theo

→ `daotao-slide-tu-giao-an` để chiếu nhiệm vụ lên lớp, hoặc `daotao-rubric-cham-diem` nếu phiếu có câu mở.

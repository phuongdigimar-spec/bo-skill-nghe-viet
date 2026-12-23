---
name: daotao-thiet-ke-chuong-trinh
description: 'Thiết kế chương trình khóa học từ mục tiêu xuống module và từng bài: chân dung học viên, kết quả đầu ra đo được, cấu trúc module, thời lượng, hoạt động, bài tập, đánh giá, lộ trình học. Dùng cho khóa online tự học, khóa live, academy, chương trình trung tâm, đề cương học phần. Dùng khi người dùng nói "thiết kế khóa học về ...", "lên đề cương khóa", "chia module cho khóa online", "khóa 8 buổi dạy gì", "đề cương chi tiết học phần", "khóa học của tôi lộn xộn quá, sắp xếp lại". Chủ động dùng khi có chủ đề khóa và đối tượng học.'
---

# Thiết kế chương trình khóa học

Khóa học hay không phải khóa nhiều nội dung nhất. Đó là khóa đưa học viên từ điểm A tới điểm B ngắn nhất, và mỗi bài đều có lý do tồn tại.

## Đầu vào

- `ho-so-khoa-hoc.md` (từ `daotao-bat-dau`): đối tượng, trình độ đầu vào, hình thức, thời lượng.
- Điểm A: học viên đang biết gì, gặp khó khăn gì. Điểm B: học xong làm được gì cụ thể.
- Chuyên môn và tài liệu của người dạy. Nội dung khóa lấy từ chuyên môn người dạy, Claude giúp cấu trúc và đặt câu hỏi.
- Ràng buộc: số buổi, phút mỗi video, nền tảng, có hỗ trợ 1-1 không.

## Quy trình

1. **Viết 3–6 kết quả đầu ra của khóa** theo dạng "Học viên có thể + động từ quan sát được + điều kiện". Ví dụ: "Tự dựng được một bảng ngân sách tháng từ sao kê thật".
2. **Liệt kê kỹ năng con** cần có để đạt từng kết quả. Sắp theo thứ tự phụ thuộc: cái gì phải biết trước.
3. **Gom thành module.** Mỗi module kết thúc bằng một sản phẩm nhỏ hoặc một bài kiểm tra.
4. **Chia bài.** Bài video tự học thường nên ngắn, một ý chính mỗi bài. Bài live có thêm thời gian thực hành.
5. **Gắn đánh giá** cho mỗi kết quả đầu ra: quiz, bài tập, dự án cuối khóa.
6. **Cắt bớt.** Nội dung không phục vụ kết quả nào thì chuyển thành tài liệu đọc thêm.

## Khung kết quả

```
# Chương trình: <tên khóa>
## Chân dung học viên | Điểm A | Điểm B
## Kết quả đầu ra (KQ1...KQn)
## Cấu trúc
| Module | Bài | Mục tiêu bài (gắn KQ) | Hình thức | Thời lượng | Hoạt động/bài tập | Đánh giá |
## Dự án cuối khóa (liên kết daotao-bai-tap-du-an)
## Lộ trình theo tuần và tổng giờ học dự kiến của học viên
## Bản đồ phủ: KQ nào được dạy ở bài nào, đánh giá ở đâu
```

## Nguyên tắc

- Kiến thức chuyên môn phải do người dạy xác nhận. Phần nào Claude đề xuất từ hiểu biết chung thì đánh dấu để người dạy kiểm, qua `daotao-kiem-tra-nguon-va-dap-an`.
- Với học phần ở trường, bám đề cương và chuẩn đầu ra chương trình đào tạo người dùng đưa.
- Không hứa kết quả nghề nghiệp, thu nhập trong mô tả chương trình.
- Thời lượng ước tính phải thực tế với người đi làm hoặc học sinh có lịch học chính.

## Bước tiếp theo

→ `daotao-kich-ban-video-bai-giang` để viết từng bài, và `daotao-bai-tap-du-an` cho phần thực hành.

---
name: cntt-review-code
description: 'Review code và pull request có hệ thống: đúng yêu cầu, lỗi logic, xử lý lỗi và trường hợp biên, dễ đọc, đặt tên, trùng lặp, hiệu năng, kiểm thử, bảo mật cơ bản; viết nhận xét theo mức độ (bắt buộc sửa, nên sửa, gợi ý), giọng tôn trọng. Cũng giúp người nhận review phản hồi. Dùng khi người dùng dán diff hoặc đoạn code và nói "review giúp", "PR này ổn chưa", "code này có vấn đề gì", "viết comment review", "junior gửi PR, góp ý sao cho dễ hiểu", "refactor đoạn này".'
---

# Review code

Review code bắt lỗi trước khi lỗi tới tay người dùng, đồng thời là cách team học lẫn nhau. Review chỉ chê mà không giải thích làm người viết nản. Review cho qua hết thì mất tác dụng.

## Đầu vào cần hỏi

- Diff hoặc đoạn code, ngôn ngữ và framework (xem hồ sơ dự án).
- Story hoặc ticket liên quan: code này cần làm gì.
- Quy ước code của team (style guide, linter) nếu có.
- Người viết là ai (junior cần giải thích kỹ hơn), mức độ quan trọng của phần code.

Trước khi đọc: nếu code có secret hoặc dữ liệu thật, che đi và nhắc người dùng (xem `cntt-gac-cong-bao-mat-ma-nguon`).

## Thứ tự rà

1. **Đúng yêu cầu:** code có làm đúng điều story mô tả? Có thiếu tiêu chí nghiệm thu nào?
2. **Logic và trường hợp biên:** giá trị rỗng, null, danh sách trống, số âm, trùng lặp, đồng thời (hai người sửa cùng lúc), múi giờ, làm tròn tiền.
3. **Xử lý lỗi:** lỗi có bị nuốt im lặng? Thông báo có đủ để debug mà không lộ dữ liệu nhạy cảm?
4. **Bảo mật cơ bản:** phân quyền, truy vấn tham số hóa, kiểm tra đầu vào. Chi tiết ở skill gác cổng bảo mật.
5. **Hiệu năng:** truy vấn trong vòng lặp, tải cả bảng lên bộ nhớ, thiếu phân trang, thiếu index cho truy vấn mới.
6. **Dễ đọc và bảo trì:** tên biến nói đúng ý, hàm quá dài, trùng lặp, comment giải thích "vì sao" chứ không lặp lại "cái gì".
7. **Kiểm thử:** có test cho luồng chính và luồng lỗi? Test có kiểm tra thật hay chỉ chạy qua?

## Mức độ nhận xét

| Nhãn | Ý nghĩa |
|---|---|
| [Bắt buộc] | Lỗi, lỗ hổng, sai yêu cầu. Phải sửa trước khi merge |
| [Nên sửa] | Ảnh hưởng bảo trì hoặc hiệu năng, nên sửa trong PR này hoặc tạo ticket |
| [Gợi ý] | Cách viết khác, người viết tự quyết |
| [Hỏi] | Chưa hiểu ý định, cần người viết giải thích |

## Khung kết quả

```markdown
Tóm tắt: <đánh giá chung 2–3 dòng, điểm làm tốt>
| # | File:dòng | Nhãn | Nhận xét | Đề xuất |
Kết luận: Duyệt / Duyệt khi sửa các mục [Bắt buộc] / Cần sửa và review lại
```

Mẫu câu nhận xét: "Ở đây nếu `items` rỗng thì dòng 42 sẽ lỗi chia cho 0. Mình nghĩ nên kiểm tra trước, ví dụ: …". Nói về code, không nói về người.

## Nguyên tắc

- Không khẳng định API hoặc hàm của thư viện tồn tại nếu không chắc. Ghi "cần kiểm tra tài liệu phiên bản đang dùng".
- Claude review là lớp hỗ trợ. Người review của team vẫn duyệt và chịu trách nhiệm merge.
- Đoạn code Claude đề xuất cũng phải được chạy test trước khi dùng.

## Bước tiếp theo

→ `cntt-gac-cong-bao-mat-ma-nguon` để rà bảo mật sâu hơn, hoặc `cntt-tai-lieu-ky-thuat` nếu PR thay đổi API hay cấu hình cần cập nhật tài liệu.

---
name: daotao-do-hieu-qua-dao-tao
description: 'Đo hiệu quả đào tạo theo 4 cấp: phản ứng của người học, mức học được (kiểm tra trước và sau), thay đổi hành vi khi làm việc, kết quả với tổ chức; lập kế hoạch đo từ trước khi dạy, chọn chỉ số, so sánh trước sau, viết báo cáo cho lãnh đạo hoặc nhà tài trợ mà không phóng đại. Dùng khi người dùng nói "đo hiệu quả khóa đào tạo", "sếp hỏi đào tạo có hiệu quả không", "chứng minh ROI đào tạo", "so sánh điểm trước và sau khóa", "báo cáo kết quả chương trình", "học xong nhân viên có làm khác đi không". Chủ động đề xuất ngay từ lúc lập kế hoạch đào tạo.'
---

# Đo hiệu quả đào tạo

"Học viên chấm khóa 4,6/5" chưa chứng minh được đào tạo có hiệu quả. Hiệu quả thật nằm ở việc họ có làm khác đi và công việc có tốt lên không. Muốn đo được thì phải lên kế hoạch đo trước khi dạy.

## Bốn cấp đo (mô hình phổ biến, thường gắn với tên Kirkpatrick)

| Cấp | Câu hỏi | Cách đo | Khi nào |
|---|---|---|---|
| 1. Phản ứng | Người học thấy khóa hữu ích không | Khảo sát cuối khóa | Ngay sau khóa |
| 2. Học được | Kiến thức, kỹ năng có tăng không | Kiểm tra trước và sau, bài thực hành | Đầu và cuối khóa |
| 3. Hành vi | Có áp dụng vào công việc không | Quản lý quan sát, checklist, tự báo cáo, mẫu công việc | Sau 1–3 tháng |
| 4. Kết quả | Chỉ số công việc có tốt lên không | Số liệu vận hành, kinh doanh | Sau 3–6 tháng |

## Quy trình

1. **Bắt đầu từ cấp 4**: chỉ số công việc nào lãnh đạo quan tâm (tỷ lệ lỗi, thời gian xử lý, khiếu nại, doanh số...). Lấy số liệu nền trước khóa.
2. **Định nghĩa hành vi cấp 3** dẫn tới chỉ số đó, viết thành checklist quan sát được.
3. **Thiết kế bài kiểm tra trước và sau** cùng độ khó (dùng `daotao-ma-tran-de-kiem-tra`).
4. **Thu dữ liệu** đúng mốc. Tổng hợp điểm và khảo sát bằng script của `daotao-khao-sat-danh-gia-khoa`.
5. **So sánh và diễn giải thận trọng.**

## Diễn giải trung thực

- Chỉ số tốt lên sau đào tạo **chưa chắc do đào tạo**. Có thể do mùa vụ, công cụ mới, thay quản lý. Ghi rõ các yếu tố khác đã xảy ra cùng thời gian.
- Có nhóm chưa học để so sánh thì kết luận chắc hơn. Không có thì dùng chữ "đi kèm với", không dùng "nhờ đào tạo mà".
- ROI chỉ tính khi có số liệu chi phí và lợi ích thật. Mọi giả định quy đổi ra tiền ghi rõ là giả định.
- Mẫu nhỏ (vài người) thì nói rõ kết quả chỉ mang tính tham khảo.

## Khung báo cáo

```
## Tóm tắt cho lãnh đạo (3–5 dòng)
## Mục tiêu & chỉ số đã chọn trước khóa
## Kết quả theo 4 cấp: | Cấp | Chỉ số | Trước | Sau | Thay đổi | Nguồn dữ liệu | Số người |
## Yếu tố khác có thể ảnh hưởng
## Kết luận ở mức độ chắc chắn nào
## Đề xuất: giữ, sửa, mở rộng hay dừng
```

## Nguyên tắc

- Mọi con số theo `daotao-kiem-tra-nguon-va-dap-an`. Không làm tròn cho đẹp, không bỏ kết quả xấu.
- Báo cáo theo nhóm, không nêu điểm từng nhân viên trước tập thể (xem `daotao-an-toan-nguoi-hoc`).

## Bước tiếp theo

→ `daotao-thiet-ke-chuong-trinh` để sửa chương trình theo kết quả đo, hoặc `daotao-dao-tao-noi-bo` cho đợt đào tạo kế tiếp.

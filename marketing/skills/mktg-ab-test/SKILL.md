---
name: mktg-ab-test
description: 'Thiết kế và đọc kết quả A/B test cho marketing: mẫu quảng cáo, headline, tiêu đề email, landing page, CTA, giá/ưu đãi. Lập giả thuyết, chọn chỉ số, ước cỡ mẫu cần có, thời gian chạy, kiểm định thống kê kết quả (kèm script Python), kết luận thận trọng. Dùng khi người dùng nói "test A/B", "mẫu nào thắng", "khác biệt này có ý nghĩa không", "chạy bao lâu thì đủ", "cần bao nhiêu lượt", "so sánh hai tiêu đề email", "test creative", "phiên bản B tốt hơn không".'
---

# A/B test

Hai mẫu chênh nhau vài điểm phần trăm sau một ngày chạy thường chỉ là ngẫu nhiên. A/B test đúng cách giúp **không tắt nhầm mẫu tốt và không dồn tiền vào mẫu may mắn**.

## Đầu vào

- Thứ cần thử và mục tiêu (CTR, tỷ lệ chuyển đổi, tỷ lệ mở, tỷ lệ đăng ký).
- Tỷ lệ hiện tại lấy từ số liệu thật của thương hiệu. Không có thì chạy thử để đo trước, không lấy "trung bình ngành".
- Lưu lượng mỗi ngày (hiển thị, lượt truy cập, số email gửi) để ước thời gian chạy.

## Bước 1: Thiết kế

1. Viết giả thuyết: "Nếu đổi [X] thành [Y] thì [chỉ số] tăng, vì [lý do từ insight]".
2. Chỉ thay **một biến** mỗi lần, để biết khác biệt đến từ đâu.
3. Chọn một chỉ số chính, chốt trước khi chạy. Đổi chỉ số sau khi thấy kết quả là tự lừa mình.
4. Ước cỡ mẫu:

```bash
python scripts/ab_test.py --co-mau --ty-le-goc 2 --muc-tang 20
```

`--muc-tang` là mức tăng tương đối nhỏ nhất đáng để phát hiện. Muốn phát hiện mức tăng càng nhỏ thì cần càng nhiều lượt. Chia cỡ mẫu cho lưu lượng mỗi ngày để ra số ngày, nên chạy trọn tuần để tránh lệch giữa ngày thường và cuối tuần.

5. Chia lưu lượng ngẫu nhiên, đồng đều. Trên nền tảng quảng cáo, ưu tiên công cụ thử nghiệm có sẵn của nền tảng.

## Bước 2: Đọc kết quả

```bash
python scripts/ab_test.py --a-mau 12000 --a-dat 240 --b-mau 11800 --b-dat 295
```

Script trả tỷ lệ mỗi bên, chênh lệch, khoảng tin cậy, p-value. Thêm `--json` nếu cần. Đọc theo nguyên tắc:
- p < 0,05 và khoảng tin cậy không chứa 0: có bằng chứng khác biệt. Vẫn xem mức chênh có đáng giá về kinh doanh không.
- Ngược lại: chưa đủ bằng chứng. Không có nghĩa là hai mẫu bằng nhau.
- Không dừng test sớm chỉ vì đang thấy một bên thắng. Nhìn kết quả liên tục rồi dừng khi "đẹp" làm tăng khả năng kết luận sai.

## Kết quả trả về

```
## Giả thuyết & biến thử
## Chỉ số chính, tỷ lệ gốc (nguồn), mức tăng muốn phát hiện
## Cỡ mẫu & thời gian chạy dự kiến
## Kết quả: bảng A/B, chênh lệch, khoảng tin cậy, p-value
## Kết luận (thận trọng) & quyết định
## Bài học & test tiếp theo
```

## Nguyên tắc

- Không làm tròn hay chọn lọc số để có kết luận đẹp.
- Ghi nhật ký mọi test (kể cả test thua) để không thử lại điều đã biết.
- Test giá/ưu đãi phải minh bạch với khách, không gây hiểu nhầm về giá.

## Bước tiếp theo

→ `mktg-bao-cao-hieu-qua` để ghi kết quả vào báo cáo. → Quay lại `mktg-chien-dich-quang-cao`, `mktg-email-marketing` hoặc `mktg-landing-page` để áp dụng phiên bản thắng.

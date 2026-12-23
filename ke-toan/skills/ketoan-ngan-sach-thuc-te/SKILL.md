---
name: ketoan-ngan-sach-thuc-te
description: 'Lập ngân sách năm hoặc quý cho doanh nghiệp nhỏ (doanh thu, giá vốn, chi phí theo bộ phận và khoản mục) và so sánh thực tế với ngân sách hằng tháng: tính chênh lệch, tách nguyên nhân do sản lượng hay do giá, đánh dấu khoản vượt, đề xuất điều chỉnh. Dùng khi người dùng nói "lập ngân sách năm sau", "tháng này chi vượt kế hoạch không", "so sánh thực tế với kế hoạch", "báo cáo chênh lệch ngân sách", "kiểm soát chi phí từng phòng ban".'
---

# Ngân sách và so sánh thực tế

Ngân sách không phải để đoán đúng tương lai, mà để có mốc so sánh. Khi thực tế lệch khỏi kế hoạch, chủ doanh nghiệp biết sớm và hỏi đúng câu.

## Đầu vào cần hỏi

1. Số thực tế các kỳ trước (báo cáo kết quả kinh doanh theo tháng, chi phí theo khoản mục).
2. Mục tiêu của chủ doanh nghiệp: doanh thu, lợi nhuận, kế hoạch tuyển người, mở rộng, đầu tư.
3. Các thay đổi đã biết: tăng giá thuê, tăng lương, khách lớn mới, sản phẩm mới.
4. Cấp chi tiết cần theo dõi: theo khoản mục, bộ phận, cửa hàng, dự án.

## Bước 1: Lập ngân sách

1. **Doanh thu**: tách thành số lượng × giá, theo nhóm sản phẩm hoặc khách. Có mùa vụ thì phân bổ theo tháng dựa trên tỷ trọng các năm trước.
2. **Giá vốn**: theo biên lãi gộp thực tế các kỳ trước, điều chỉnh nếu giá nhập thay đổi.
3. **Chi phí cố định**: thuê, lương, khấu hao, phần mềm. Lấy theo hợp đồng và bảng lương.
4. **Chi phí biến đổi**: hoa hồng, vận chuyển, marketing, tính theo % doanh thu.
5. **Thuế**: dùng tỷ lệ người dùng xác nhận, không tự điền.
6. Ghi giả định cho từng dòng.

## Bước 2: So sánh hằng tháng

```
Chênh lệch = Thực tế − Ngân sách
% chênh lệch = Chênh lệch ÷ Ngân sách
Doanh thu: chênh do sản lượng = (SL thực tế − SL ngân sách) × giá ngân sách
           chênh do giá = (giá thực tế − giá ngân sách) × SL thực tế
```

Đánh dấu khoản cần giải thích theo ngưỡng người dùng chọn, ví dụ lệch trên 10% và trên một số tiền nhất định. Chỉ dùng % thì các khoản nhỏ sẽ gây nhiễu.

Chênh lệch có lợi hay bất lợi: doanh thu cao hơn là có lợi, chi phí cao hơn là bất lợi. Ghi rõ để tránh hiểu nhầm dấu.

## Khung kết quả

```
# Thực tế so với ngân sách - tháng … (lũy kế từ đầu năm)
| Khoản mục | Ngân sách | Thực tế | Chênh lệch | % | Có lợi/Bất lợi | Giải thích |
|---|---|---|---|---|---|---|
## 3 điểm chính cho chủ doanh nghiệp
## Khoản vượt cần giải thích (người phụ trách, hạn trả lời)
## Dự báo cả năm nếu xu hướng giữ nguyên
## Đề xuất điều chỉnh
```

## Nguyên tắc

- Ngân sách và thực tế phải cùng cách phân loại khoản mục, nếu không thì so sánh vô nghĩa.
- Giải thích chênh lệch phải từ số liệu và người phụ trách bộ phận. Không tự đoán lý do rồi ghi như sự thật.
- Ngân sách là công cụ quản trị nội bộ, không thay báo cáo tài chính hay tờ khai thuế.

## Bước tiếp theo

→ `ketoan-du-bao-dong-tien` để chuyển ngân sách thành kế hoạch tiền. → `ketoan-doc-bao-cao-tai-chinh` khi trình bày cho chủ doanh nghiệp.

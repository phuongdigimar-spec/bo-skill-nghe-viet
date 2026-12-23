---
name: sanxuat-ke-hoach-kiem-soat-spc
description: 'Lập kế hoạch kiểm soát chất lượng trong quá trình (đặc tính nào kiểm, ở đâu, bằng gì, bao lâu một lần, ai kiểm, xử lý khi vượt) và hướng dẫn kiểm soát quá trình bằng thống kê (SPC) cơ bản: biểu đồ kiểm soát, giới hạn kiểm soát, dấu hiệu bất thường, năng lực quá trình CP/CPK. Dùng khi người dùng nói "lập control plan", "kiểm tra trong chuyền bao lâu một lần", "vẽ biểu đồ kiểm soát", "tính CPK", "quá trình có ổn định không", "điểm nào cần kiểm soát chặt".'
---

# Kế hoạch kiểm soát và SPC cơ bản

Kiểm thành phẩm chỉ phân loại được hàng xấu, không ngăn được hàng xấu sinh ra. Kiểm soát trong quá trình phát hiện máy bắt đầu lệch trước khi làm ra hàng lỗi.

## Đầu vào cần hỏi

1. Sản phẩm, các công đoạn, đặc tính quan trọng (kích thước, lực, nhiệt độ, ngoại quan) và dung sai từ bản vẽ hoặc yêu cầu khách.
2. Đặc tính nào khách đánh dấu đặc biệt hoặc liên quan an toàn.
3. Dữ liệu đo hiện có (để tính SPC): giá trị từng mẫu, thời điểm, máy.
4. Năng lực đo: dụng cụ, độ phân giải, hiệu chuẩn.

## Kế hoạch kiểm soát

```
| Công đoạn | Đặc tính | Yêu cầu/Dung sai | Phương pháp/Dụng cụ | Cỡ mẫu | Tần suất | Người kiểm | Ghi vào | Xử lý khi vượt |
```

Ưu tiên kiểm chặt đặc tính quan trọng, đặc tính hay lỗi theo Pareto, và công đoạn sau đó khó phát hiện lỗi. Cột "Xử lý khi vượt" phải cụ thể: dừng máy, cách ly hàng từ lần kiểm đạt gần nhất, báo ai.

## SPC cơ bản

- **Giới hạn kiểm soát** tính từ dữ liệu của chính quá trình khi đang ổn định, khác với **giới hạn dung sai** trên bản vẽ. Không dùng dung sai làm giới hạn kiểm soát.
- Biểu đồ thường dùng: trung bình và độ rộng nhóm mẫu (X̄-R) cho đo kích thước theo nhóm, giá trị đơn và độ rộng di động (I-MR) khi mỗi lần chỉ đo một mẫu, biểu đồ tỷ lệ lỗi (p) cho dữ liệu đạt/không đạt.
- Hệ số tính giới hạn (A2, D3, D4, d2…) lấy từ bảng hằng số SPC trong tài liệu chuẩn công ty dùng, ghi rõ nguồn. Không đọc theo trí nhớ.
- Dấu hiệu bất thường thường dùng: điểm ngoài giới hạn, chuỗi dài điểm cùng một phía đường tâm, chuỗi điểm tăng hoặc giảm liên tục. Bộ quy tắc cụ thể theo tài liệu nội bộ.

## Năng lực quá trình

```
CP  = (USL − LSL) ÷ (6σ)
CPK = min(USL − trung bình, trung bình − LSL) ÷ (3σ)
```

Chỉ tính khi quá trình đã ổn định, dữ liệu đủ nhiều và thể hiện đúng biến động thật. CP cao mà CPK thấp nghĩa là quá trình lệch tâm, chỉnh tâm thường dễ hơn giảm phân tán. Mức CPK yêu cầu theo thỏa thuận với khách, hỏi người dùng.

## Khung kết quả

```
Kế hoạch kiểm soát: <sản phẩm> | Phiên bản: <…>
SPC <đặc tính>: n = <…> | Trung bình <…> | σ <…> | UCL/LCL <…> | Bất thường: <…>
CP <…> | CPK <…> | Nhận xét: <ổn định?, lệch tâm?, phân tán?>
```

## Nguyên tắc

Không loại điểm, không chọn đoạn dữ liệu đẹp để CPK cao hơn. Xem `sanxuat-trung-thuc-so-lieu-chat-luong`.

## Bước tiếp theo

→ `sanxuat-phan-tich-nguyen-nhan` khi biểu đồ báo bất thường. → `sanxuat-soan-sop` để đưa tần suất tự kiểm vào hướng dẫn công việc.

---
name: ketoan-bao-mat-du-lieu
description: 'Bảo vệ dữ liệu nhạy cảm trong công việc kế toán: bảng lương, số CCCD, mã số thuế cá nhân, số tài khoản ngân hàng, thông tin người phụ thuộc, mật khẩu phần mềm và chữ ký số. Dùng trước khi gửi file cho người khác, đưa dữ liệu vào báo cáo, chia sẻ cho dịch vụ kế toán, hoặc khi người dùng hỏi "gửi bảng lương cho sếp thế nào cho an toàn", "che thông tin nhân viên giúp", "có nên gửi mật khẩu thuế qua Zalo không". Các skill ketoan-* khác nên tự áp dụng.'
---

# Bảo mật dữ liệu kế toán

Kế toán nắm những dữ liệu nhạy cảm nhất của đơn vị: lương từng người, giấy tờ tùy thân, tài khoản ngân hàng, quyền ký số. Lộ ra là rủi ro cho cả người lao động lẫn doanh nghiệp. Skill này giúp chia sẻ đúng người, đúng mức.

## Phân loại dữ liệu

| Mức | Ví dụ | Cách xử lý khi chia sẻ |
|---|---|---|
| Rất nhạy cảm | Mật khẩu cổng thuế, ngân hàng điện tử, mã PIN chữ ký số | Không bao giờ dán vào chat, email, file. Không đưa cho Claude |
| Nhạy cảm cá nhân | Số CCCD, MST cá nhân, số tài khoản, lương từng người, người phụ thuộc, tình trạng sức khỏe | Che bớt, chỉ gửi người có trách nhiệm |
| Nội bộ | Doanh thu, công nợ từng khách, giá vốn | Chỉ chia sẻ trong phạm vi được phép |
| Công khai | Tên, địa chỉ, MST doanh nghiệp | Dùng bình thường |

## Cách che dữ liệu

- CCCD: giữ 3 số cuối, ví dụ `*********123`.
- Số tài khoản: giữ 4 số cuối, ví dụ `****5678`.
- Họ tên trong báo cáo tổng hợp: thay bằng mã nhân viên (NV01, NV02).
- Lương: báo cáo cho người ngoài phòng kế toán thì chỉ đưa tổng theo bộ phận, không đưa từng người, trừ khi người có thẩm quyền yêu cầu.

## Quy trình trước khi chia sẻ

1. Hỏi: file gửi cho ai, để làm gì. Người nhận có thật sự cần từng cột không.
2. Xóa hoặc che các cột không cần. Kiểm tra cả sheet ẩn, cột ẩn, ghi chú, lịch sử chỉnh sửa trong file Excel.
3. Đặt mật khẩu cho file nếu chứa dữ liệu cá nhân. Gửi mật khẩu qua kênh khác với kênh gửi file.
4. Ghi nhật ký: ngày gửi, người nhận, nội dung.

## Khi người dùng đưa dữ liệu cho Claude

- Nhắc người dùng che CCCD, số tài khoản, mật khẩu trước khi dán vào. Phân tích lương vẫn làm được với mã nhân viên thay cho họ tên.
- Nếu người dùng lỡ dán mật khẩu hay mã PIN, nhắc họ đổi ngay.
- Không đưa dữ liệu cá nhân vào kết quả nếu không cần cho việc đang làm.

## Nguyên tắc

Quy định về bảo vệ dữ liệu cá nhân có thể yêu cầu thêm các việc như xin đồng ý của người lao động, phân quyền truy cập. Người dùng nên kiểm tra quy định hiện hành và chính sách nội bộ của đơn vị. Skill này đưa thực hành tốt, không thay tư vấn pháp lý.

## Bước tiếp theo

→ `ketoan-tinh-luong-bao-hiem` nếu đang làm lương. → Quay lại skill đang dùng dở sau khi đã che dữ liệu.

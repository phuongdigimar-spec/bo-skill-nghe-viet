---
name: cntt-gac-cong-bao-mat-ma-nguon
description: 'Gác cổng bảo mật mã nguồn và cấu hình: chặn lộ secret, khóa API, mật khẩu, chuỗi kết nối, token trong code, commit, log, tài liệu; rà các lỗi bảo mật cơ bản theo nhóm OWASP (injection, xác thực, phân quyền, lộ dữ liệu, cấu hình sai, thư viện có lỗ hổng); xử lý khi secret đã lộ. Dùng khi người dùng dán code nhờ sửa, sắp merge hoặc release, hỏi "code này có an toàn không", "để key ở đâu", "lỡ push file .env", "rà bảo mật giúp", hoặc khi Claude viết code có xử lý đầu vào, đăng nhập, truy vấn dữ liệu. Luôn bật cùng skill review code và triển khai.'
---

# Gác cổng bảo mật mã nguồn

Một khóa API lộ trên repo công khai có thể bị khai thác trong vài phút. Một câu truy vấn nối chuỗi có thể làm lộ cả bảng khách hàng. Skill này là bước chặn trước khi code đi tiếp, cho cả code người dùng đưa và code Claude viết.

## 1. Secret: không bao giờ nằm trong code

Quét tìm: chuỗi giống khóa (bắt đầu bằng tiền tố của nhà cung cấp, chuỗi dài ngẫu nhiên), `password=`, `secret`, `token`, `apikey`, chuỗi kết nối có mật khẩu, khóa riêng (`BEGIN PRIVATE KEY`), file `.env`, file cấu hình cloud.

- Thấy secret trong đoạn người dùng dán: **không lặp lại giá trị** trong câu trả lời, thay bằng `***`, nhắc người dùng coi như đã lộ nếu nó từng nằm ở nơi người khác đọc được.
- Code Claude viết: đọc secret từ biến môi trường hoặc kho secret (vault, secret manager của cloud). Ví dụ dùng giá trị giả rõ ràng như `YOUR_API_KEY`.
- Repo: `.env` và file khóa nằm trong `.gitignore`; nên có công cụ quét secret ở pre-commit và CI.

## 2. Rà nhanh theo nhóm OWASP

| Nhóm | Câu hỏi kiểm tra |
|---|---|
| Phân quyền | Mỗi API có kiểm tra người gọi có quyền với đúng bản ghi đó không? Đổi ID trên URL có xem được dữ liệu người khác không? |
| Injection | Truy vấn SQL/NoSQL có dùng tham số hóa hay nối chuỗi? Có gọi lệnh hệ thống bằng dữ liệu người dùng không? |
| Xác thực | Mật khẩu có băm bằng thuật toán chuyên dụng không? Có giới hạn số lần đăng nhập sai? Session/token có hết hạn? |
| Lộ dữ liệu | Có truyền qua HTTPS? API có trả thừa trường nhạy cảm? Log có ghi mật khẩu, token, dữ liệu cá nhân? |
| Cấu hình sai | Chế độ debug có tắt trên production? Thông báo lỗi có lộ stack trace? CORS có mở `*` cho API cần đăng nhập? |
| XSS | Dữ liệu người dùng có được escape khi hiển thị? Có chèn HTML thô? |
| Thư viện | Có chạy công cụ quét dependency? Có thư viện đã hết hỗ trợ? (tra nguồn chính thức, xem `cntt-chong-bia-so-lieu`) |
| SSRF, upload | URL do người dùng nhập có bị giới hạn đích đến? File upload có kiểm tra loại, kích thước, nơi lưu? |

## 3. Khung kết quả

```
Kết quả rà bảo mật: <tên file / PR>
| # | Vị trí | Vấn đề | Mức (Cao/TB/Thấp) | Cách sửa đề xuất |
Secret phát hiện: <có/không, vị trí, đã che>
Chưa rà được: <phần ngoài phạm vi, cần công cụ hoặc người chuyên trách>
```

## 4. Khi secret đã lộ

1. **Thu hồi và tạo khóa mới ngay** tại nhà cung cấp. Đây là bước quan trọng nhất, vì xóa commit không làm khóa cũ hết hiệu lực.
2. Kiểm tra log sử dụng của khóa cũ xem có truy cập lạ không.
3. Xóa khỏi lịch sử Git bằng công cụ chuyên dụng nếu cần, phối hợp cả team vì phải ghi đè lịch sử.
4. Báo người phụ trách bảo mật, ghi vào báo cáo sự cố.

## Nguyên tắc

- Rà này là lớp cơ bản, không thay kiểm thử xâm nhập hay đánh giá bảo mật chuyên sâu khi hệ thống quan trọng.
- Không viết mã khai thác hay hướng dẫn tấn công hệ thống không thuộc quyền người dùng.

## Bước tiếp theo

→ `cntt-review-code` để rà phần còn lại của PR, hoặc `cntt-checklist-trien-khai` nếu đang chuẩn bị release.

---
name: cntt-tai-lieu-ky-thuat
description: 'Viết tài liệu kỹ thuật dễ dùng: README dự án, hướng dẫn cài đặt môi trường dev, tài liệu API (endpoint, tham số, ví dụ, mã lỗi), ghi chép quyết định kiến trúc (ADR), sơ đồ hệ thống dạng văn bản, tài liệu bàn giao cho khách hoặc đội vận hành. Dùng khi người dùng nói "viết README", "viết tài liệu API", "người mới vào mất 3 ngày mới chạy được dự án", "ghi lại vì sao chọn công nghệ này", "chuẩn bị tài liệu bàn giao", "viết hướng dẫn deploy".'
---

# Tài liệu kỹ thuật

Tài liệu tốt giảm câu hỏi lặp lại, giúp người mới vào việc nhanh và giúp dự án sống sót khi người viết code nghỉ việc. Tài liệu sai còn tệ hơn không có, vì người đọc tin nó.

## Đầu vào cần hỏi

- Loại tài liệu và người đọc: dev mới, dev bên khách, đội vận hành, người dùng tích hợp API.
- Nguồn sự thật: mã nguồn, file cấu hình mẫu, đặc tả OpenAPI, lệnh build thực tế.
- Mẫu tài liệu công ty hoặc khách yêu cầu (nếu có).

## Nguyên tắc nội dung

- **Chỉ viết những gì kiểm chứng được** từ mã nguồn hoặc người dùng cung cấp. Lệnh, biến môi trường, endpoint không có trong nguồn thì ghi `[cần xác nhận]`, không đoán (xem `cntt-chong-bia-so-lieu`).
- **Không ghi secret thật.** Dùng giá trị giả rõ ràng, chỉ chỗ lấy giá trị thật (vault, người phụ trách).
- **Không dùng dữ liệu khách thật** trong ví dụ request và response.
- Ghi phiên bản và ngày cập nhật. Tài liệu nằm cạnh code (trong repo) để sửa cùng lúc.

## Khung README

```markdown
# <Tên dự án>
Một câu mô tả dự án làm gì, cho ai.
## Yêu cầu: phiên bản ngôn ngữ, công cụ, dịch vụ phụ thuộc
## Cài đặt và chạy local: các lệnh theo thứ tự, kết quả mong đợi
## Cấu hình: bảng biến môi trường | Tên | Ý nghĩa | Ví dụ giả | Bắt buộc |
## Chạy test
## Cấu trúc thư mục: chỉ các thư mục quan trọng
## Triển khai: trỏ tới tài liệu triển khai
## Liên hệ / người phụ trách
```

## Khung một endpoint API

```markdown
### POST /api/v1/orders
Mục đích: …   Quyền cần có: …
Tham số: | Tên | Vị trí | Kiểu | Bắt buộc | Mô tả |
Ví dụ request / response (dữ liệu giả)
Mã lỗi: | Mã HTTP | Mã lỗi nội bộ | Khi nào | Người gọi nên làm gì |
Ghi chú: giới hạn tần suất, idempotency, phân trang
```

## Khung ADR

```markdown
# ADR-<số>: <Quyết định>
Ngày: … | Trạng thái: Đề xuất / Đã chấp nhận / Thay thế bởi ADR-x
Bối cảnh: vấn đề gì, ràng buộc gì
Các phương án đã xem xét: A, B, C với ưu nhược điểm
Quyết định và lý do
Hệ quả: điều tốt, điều phải chấp nhận, việc cần làm tiếp
```

## Kiểm tra trước khi giao

- Nhờ một người chưa biết dự án làm theo README trên máy sạch. Bước nào họ bị kẹt thì sửa bước đó.
- Mọi đường dẫn, lệnh, tên biến khớp với code hiện tại.
- Không còn secret, IP nội bộ nhạy cảm, tên khách hàng cuối.

## Bước tiếp theo

→ `cntt-checklist-trien-khai` để viết hướng dẫn triển khai và release note, hoặc `cntt-ho-tro-nguoi-dung` để viết hướng dẫn cho người dùng cuối.

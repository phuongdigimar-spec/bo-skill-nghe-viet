---
name: cntt-quet-log-loi
description: 'Quét file log ứng dụng hoặc máy chủ để tìm lỗi lặp lại: gom các dòng lỗi cùng loại thành nhóm dù khác ID, IP, thời gian; đếm số lần, lần đầu, lần cuối; che email, số điện thoại, IP trước khi chia sẻ; gợi ý hướng điều tra cho nhóm lỗi lớn nhất, kèm script Python. Dùng khi người dùng nói "log nhiều lỗi quá, lỗi nào nhiều nhất", "phân tích log giúp", "hệ thống chập chờn từ sáng", "tổng hợp lỗi tuần này", "lỗi này bắt đầu từ khi nào", hoặc dán một file log dài.'
---

# Quét log tìm lỗi lặp

Một file log vài chục nghìn dòng thường chỉ có vài loại lỗi thật sự, lặp đi lặp lại với ID và thời gian khác nhau. Gom chúng lại cho biết nên sửa cái gì trước, và lỗi bắt đầu từ lúc nào (thường trùng một lần deploy hay thay đổi cấu hình).

## Đầu vào cần hỏi

- File log (văn bản), khoảng thời gian quan tâm, hệ thống nào.
- Định dạng dòng log nếu đặc biệt: mức lỗi viết thế nào (ERROR, E, level=error).
- Có sự kiện gì quanh thời điểm đó: deploy, đổi cấu hình, tăng tải, sự cố nhà cung cấp.

Log thường chứa dữ liệu cá nhân và token. Chạy script trên máy hoặc server của người dùng, chỉ chia sẻ kết quả đã che (xem `cntt-bao-mat-du-lieu`).

## Bước 1: Chạy script

```bash
python scripts/quet_log.py --tao-mau app_mau.log
python scripts/quet_log.py app_mau.log
python scripts/quet_log.py app1.log app2.log --muc "ERROR|FATAL" --top 5 --json
```

- Script thay số, UUID, mã hex, email, IP, số điện thoại, chuỗi trong nháy bằng ký hiệu như `<so>`, `<email>`, nên các dòng cùng loại gộp một nhóm và kết quả không lộ dữ liệu cá nhân.
- `--muc`: các từ khóa mức lỗi cần bắt. `--top`: số nhóm hiển thị.
- Thời gian nhận dạng dạng `YYYY-MM-DD HH:MM:SS`. Log định dạng khác vẫn gom được nhóm nhưng không có lần đầu và lần cuối.

## Bước 2: Đọc kết quả và đề xuất

1. Xếp nhóm theo số lần và theo mức ảnh hưởng (FATAL, lỗi chặn thanh toán quan trọng hơn cảnh báo lặp nhiều).
2. Với mỗi nhóm lớn: lần đầu xuất hiện có trùng sự kiện nào không, lỗi đến từ thành phần nào, giả thuyết nguyên nhân, cách kiểm chứng.
3. Phân biệt triệu chứng và nguyên nhân: "pool kết nối cạn" có thể làm phát sinh hàng loạt lỗi timeout phía sau.

## Khung kết quả

```markdown
# Tổng hợp lỗi log: <hệ thống> | <khoảng thời gian>
Nguồn: <file>, <số dòng>, <số dòng lỗi>, <số nhóm>
| # | Mẫu lỗi (đã che) | Số lần | Lần đầu | Lần cuối | Giả thuyết | Cách kiểm chứng |
Ưu tiên xử lý: …
Cần thêm dữ liệu: …
```

## Nguyên tắc

- Giả thuyết là giả thuyết. Ghi rõ "cần kiểm chứng", không kết luận nguyên nhân khi chưa có bằng chứng.
- Số lần lỗi lấy từ script, không ước chừng (xem `cntt-chong-bia-so-lieu`).
- Không dán log thô chưa che vào ticket, chat nhóm hay công cụ bên ngoài.
- Hệ thống đang sập thì khôi phục dịch vụ trước, phân tích kỹ sau.

## Bước tiếp theo

→ `cntt-xu-ly-su-co` nếu lỗi đang ảnh hưởng người dùng, hoặc `cntt-bao-cao-loi` để tạo ticket cho từng nhóm lỗi.

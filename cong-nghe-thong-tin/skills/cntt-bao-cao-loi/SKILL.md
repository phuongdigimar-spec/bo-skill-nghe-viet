---
name: cntt-bao-cao-loi
description: 'Viết báo cáo lỗi (bug report) rõ ràng để dev tái hiện được ngay, phân loại mức độ nghiêm trọng và ưu tiên, triage danh sách lỗi tồn, viết lại báo cáo lỗi sơ sài từ người dùng hoặc khách, tổng hợp thống kê lỗi theo module. Dùng khi người dùng nói "viết bug cho lỗi này", "khách báo lỗi mà mô tả không rõ", "lỗi này mức độ gì", "triage backlog bug", "dev bảo không tái hiện được", "tổng hợp lỗi trước release".'
---

# Báo cáo lỗi và phân loại

Báo cáo lỗi tốt tiết kiệm hàng giờ qua lại giữa tester, dev và khách. Câu "không tái hiện được" thường do thiếu môi trường, dữ liệu, hoặc bước thao tác chính xác.

## Đầu vào cần hỏi

- Mô tả của người phát hiện (nguyên văn), ảnh chụp màn hình, video, log liên quan.
- Môi trường: production, staging, phiên bản, trình duyệt hoặc thiết bị, tài khoản test dùng.
- Tần suất: luôn luôn, thỉnh thoảng, một lần.
- Ảnh hưởng: bao nhiêu người dùng, có mất tiền hay dữ liệu không, có cách đi vòng không.

Che dữ liệu cá nhân trong ảnh và log trước khi đính kèm (xem `cntt-bao-mat-du-lieu`). Không ghi mật khẩu tài khoản test vào ticket.

## Quy trình

1. Xác nhận lại: có đúng là lỗi so với yêu cầu hay là hiểu khác (nếu khác yêu cầu đã duyệt thì chuyển `cntt-quan-ly-thay-doi`).
2. Tìm các bước tái hiện ngắn nhất.
3. Ghi kết quả thực tế và kết quả mong đợi (dẫn tiêu chí nghiệm thu hoặc mục đặc tả).
4. Chấm mức độ nghiêm trọng và đề xuất ưu tiên.
5. Kiểm tra trùng với lỗi đã có.

## Mức độ nghiêm trọng

| Mức | Ví dụ |
|---|---|
| Nghiêm trọng | Hệ thống sập, mất hoặc sai dữ liệu, sai tiền, lỗ hổng bảo mật, không có cách đi vòng |
| Cao | Tính năng chính không dùng được, có cách đi vòng khó |
| Trung bình | Tính năng phụ lỗi, có cách đi vòng dễ |
| Thấp | Giao diện, chính tả, không ảnh hưởng chức năng |

Mức độ nghiêm trọng mô tả tác động kỹ thuật. Ưu tiên do PM hoặc PO quyết định theo kinh doanh. Một lỗi chính tả trên trang chủ có thể có ưu tiên cao.

## Khung bug report

```markdown
Tiêu đề: [Module] <hiện tượng> khi <điều kiện>
Môi trường: <env, phiên bản/build, trình duyệt/thiết bị>
Điều kiện trước: <tài khoản vai trò gì, dữ liệu gì>
Các bước tái hiện:
 1. …
 2. …
Kết quả thực tế: …
Kết quả mong đợi: … (nguồn: ST-xx/AC-x hoặc mục đặc tả)
Tần suất: <x/y lần thử>
Mức độ: … | Ưu tiên đề xuất: … | Cách đi vòng: …
Đính kèm: ảnh/video/log đã che
```

## Triage danh sách lỗi

Gom theo module và mức độ, đánh dấu lỗi trùng, lỗi đã cũ không còn tái hiện, lỗi thiếu thông tin cần hỏi lại. Đầu ra là bảng đề xuất: sửa ngay, sửa trong sprint, để sau, đóng.

## Nguyên tắc

- Mô tả hiện tượng, không đoán nguyên nhân trong tiêu đề. Giả thuyết ghi ở phần ghi chú.
- Không đổ lỗi cho người. Báo cáo lỗi là về phần mềm.
- Thống kê lỗi lấy từ công cụ quản lý lỗi, ghi ngày lấy số.

## Bước tiếp theo

→ `cntt-quet-log-loi` nếu cần thêm bằng chứng từ log, hoặc `cntt-ke-hoach-kiem-thu` để bổ sung case hồi quy cho lỗi vừa sửa.

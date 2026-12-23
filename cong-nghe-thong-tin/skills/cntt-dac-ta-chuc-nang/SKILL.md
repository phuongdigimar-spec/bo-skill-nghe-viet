---
name: cntt-dac-ta-chuc-nang
description: 'Viết đặc tả chức năng và đặc tả yêu cầu phần mềm (SRS, FSD) cho tính năng phức tạp: use case, luồng chính và luồng thay thế, quy tắc nghiệp vụ, mô tả màn hình và trường dữ liệu, kiểm tra hợp lệ, phân quyền, thông báo lỗi, sơ đồ trạng thái, đặc tả API ở mức nghiệp vụ. Dùng khi người dùng nói "viết SRS", "đặc tả màn hình này", "viết use case", "mô tả luồng duyệt đơn nhiều cấp", "khách đòi tài liệu đặc tả trước khi ký", "dev hỏi hoài vì yêu cầu không rõ". Dùng cho dự án outsource cần tài liệu để nghiệm thu.'
---

# Đặc tả chức năng

User story đủ cho tính năng đơn giản. Với luồng duyệt nhiều cấp, tính toán phức tạp, tích hợp hệ thống khác, hoặc hợp đồng fixed price cần căn cứ nghiệm thu, cần đặc tả chi tiết hơn. Đặc tả tốt là tài liệu dev code theo được, tester viết test case theo được, khách ký được.

## Đầu vào cần hỏi

- Story hoặc yêu cầu nghiệp vụ liên quan.
- Mẫu tài liệu khách hoặc công ty bắt buộc (nếu có).
- Wireframe, mockup, hoặc mô tả màn hình.
- Hệ thống cần tích hợp và tài liệu API của họ (không đoán API của bên khác).

## Quy trình

1. Liệt kê use case và tác nhân.
2. Với mỗi use case: điều kiện trước, luồng chính, luồng thay thế, luồng lỗi, điều kiện sau.
3. Mô tả màn hình: từng trường, kiểu dữ liệu, bắt buộc hay không, kiểm tra hợp lệ, giá trị mặc định.
4. Ma trận phân quyền: vai trò nào làm được thao tác nào.
5. Sơ đồ trạng thái nếu đối tượng có vòng đời (đơn hàng, phiếu yêu cầu).
6. Danh sách thông báo lỗi và thông báo thành công, viết bằng lời người dùng hiểu.
7. Đánh dấu câu hỏi mở, không tự lấp chỗ trống.

## Khung một use case

```markdown
## UC-05: Duyệt đề nghị thanh toán
Tác nhân: Trưởng phòng, Kế toán trưởng
Điều kiện trước: Đề nghị ở trạng thái "Chờ duyệt cấp 1"
Luồng chính:
 1. Trưởng phòng mở danh sách chờ duyệt
 2. Chọn đề nghị, xem chi tiết và chứng từ đính kèm
 3. Bấm Duyệt → trạng thái "Chờ duyệt cấp 2", gửi thông báo cho Kế toán trưởng
Luồng thay thế:
 3a. Bấm Từ chối → bắt buộc nhập lý do → trạng thái "Bị từ chối", báo người lập
Luồng lỗi:
 E1. Đề nghị đã được người khác xử lý → báo "Đề nghị đã được cập nhật, vui lòng tải lại"
Quy tắc nghiệp vụ: BR-12 (ngưỡng số tiền cần duyệt cấp 2: [cần xác nhận])
Điều kiện sau: Lưu lịch sử duyệt gồm người, thời điểm, hành động, lý do
```

## Bảng trường dữ liệu

| Trường | Kiểu | Bắt buộc | Kiểm tra hợp lệ | Mặc định | Ghi chú |
|---|---|---|---|---|---|

## Ma trận phân quyền

| Thao tác | Nhân viên | Trưởng phòng | Kế toán trưởng | Quản trị |
|---|---|---|---|---|

## Nguyên tắc

- Một khái niệm một tên gọi trong toàn tài liệu. Có bảng thuật ngữ nếu nghiệp vụ nhiều từ chuyên môn.
- Con số ngưỡng, hạn mức, công thức do khách cung cấp và xác nhận. Chưa có thì ghi `[cần xác nhận]` (xem `cntt-chong-bia-so-lieu`).
- Ghi phiên bản và lịch sử thay đổi. Mọi thay đổi sau khi ký đi qua `cntt-quan-ly-thay-doi`.

## Bước tiếp theo

→ `cntt-uoc-luong-bao-gia` để ước lượng công sức dựa trên đặc tả, hoặc `cntt-ke-hoach-kiem-thu` để viết test case từ các luồng đã mô tả.

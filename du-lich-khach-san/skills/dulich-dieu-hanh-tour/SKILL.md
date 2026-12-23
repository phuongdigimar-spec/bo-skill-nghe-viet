---
name: dulich-dieu-hanh-tour
description: 'Hỗ trợ điều hành tour từ lúc khách cọc đến khi kết thúc: danh sách dịch vụ cần đặt, email đặt và xác nhận với khách sạn, nhà xe, nhà hàng, điểm tham quan, theo dõi tình trạng xác nhận, checklist trước khởi hành, thông báo khởi hành gửi khách, bàn giao hồ sơ cho hướng dẫn viên, quyết toán tour. Dùng khi điều hành nói "đặt dịch vụ cho đoàn 30 khách", "viết email book phòng", "nhà xe chưa xác nhận", "soạn thông báo trước ngày đi", "checklist trước khởi hành", "bàn giao đoàn cho HDV", "quyết toán chi phí tour".'
---

# Điều hành tour

Điều hành là người giữ mọi sợi dây của một tour. Một dịch vụ "tưởng đã đặt" mà thật ra chưa có xác nhận bằng văn bản là nguồn sự cố phổ biến: đoàn đến nơi không có phòng, xe đến trễ, nhà hàng không biết có khách ăn chay.

## Đầu vào cần hỏi

- Lịch trình chốt, danh sách đoàn (bản cần thiết), yêu cầu đặc biệt của khách.
- Danh sách nhà cung cấp, hợp đồng hoặc báo giá đã thỏa thuận.
- Ngày khởi hành, hạn hủy miễn phí của từng dịch vụ.

## Bảng theo dõi dịch vụ

| Dịch vụ | NCC | Ngày, giờ | Số lượng | Đã gửi đặt | Đã xác nhận bằng văn bản | Hạn hủy | Đã cọc | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Khách sạn | | | phòng đôi, đơn | | | | | ăn chay, tầng thấp |

Chỉ coi là "đã đặt" khi có xác nhận bằng văn bản. Ghi số xác nhận và người xác nhận.

## Email đặt dịch vụ mẫu

```
Tiêu đề: [Tên đơn vị] Đặt [dịch vụ] đoàn [mã đoàn] ngày [..]
Kính gửi [NCC],
[Đơn vị] xin đặt: [chi tiết số lượng, loại, ngày giờ, giá theo thỏa thuận số ..].
Yêu cầu đặc biệt: [ăn chay x khách, dị ứng.., người đi xe lăn..].
Nhờ quý bên xác nhận bằng văn bản trước [ngày]. Đầu mối: [tên, SĐT điều hành].
```

## Checklist trước khởi hành

- Tất cả dịch vụ có xác nhận, rà lại 1 đến 3 ngày trước giờ đi.
- Danh sách đoàn khớp vé, phòng, bảo hiểm. Giấy tờ khách đã nhắc mang.
- Bản tin thời tiết và tình hình điểm đến đã kiểm, rà `dulich-cam-ket-an-toan-doan`.
- Hồ sơ HDV: lịch trình chi tiết, danh sách đầu mối, tạm ứng, phiếu chi phí, danh sách khách rút gọn.
- Đầu mối trực khẩn cấp và phương án dự phòng.

## Thông báo khởi hành gửi khách

```
Kính gửi quý khách đoàn [..],
Giờ, điểm tập trung: [..] | HDV: [tên, SĐT] | Giấy tờ cần mang: [..]
Hành lý, trang phục gợi ý: [..] | Thời tiết dự báo (cập nhật ngày ..): [..]
Lưu ý: [..] | Liên hệ khẩn cấp 24/7: [..]
```

## Quyết toán

So chi phí thực tế với dự toán theo từng hạng mục, có chứng từ. Giải thích chênh lệch, ghi bài học cho tour sau.

## Nguyên tắc

- Gửi nhà cung cấp đúng phần dữ liệu khách họ cần (xem `dulich-bao-mat-du-lieu-khach`).
- Thay đổi dịch vụ so với cam kết với khách: báo khách trước, có phương án tương đương.

## Bước tiếp theo

→ `dulich-huong-dan-vien` để chuẩn bị hồ sơ cho HDV. → `dulich-xu-ly-su-co-doan` để có sẵn kịch bản khi phát sinh.

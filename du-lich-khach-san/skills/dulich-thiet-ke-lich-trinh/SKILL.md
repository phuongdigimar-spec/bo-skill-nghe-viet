---
name: dulich-thiet-ke-lich-trinh
description: 'Thiết kế lịch trình tour cho khách lẻ, đoàn công ty, học sinh, khách quốc tế: chọn điểm đến theo mục tiêu đoàn, sắp thời gian di chuyển hợp lý, nhịp nghỉ ngơi, bữa ăn, điểm dự phòng khi mưa, phiên bản cho khách lớn tuổi hoặc trẻ em, kèm phần bao gồm và không bao gồm. Dùng khi người dùng nói "lên lịch trình Đà Lạt 3 ngày 2 đêm", "tour team building 50 người", "khách Hàn muốn đi miền Tây", "lịch trình này có quá dày không", "thiết kế tour mới cho mùa hè", "sửa chương trình theo yêu cầu khách".'
---

# Thiết kế lịch trình tour

Lịch trình là sản phẩm của công ty lữ hành. Lịch trình nhồi quá nhiều điểm thì khách mệt, trễ giờ dây chuyền, dễ phát sinh sự cố. Lịch trình quá thưa thì khách thấy không đáng tiền. Lịch trình tốt có nhịp: đi, chơi, ăn, nghỉ, và luôn có phương án dự phòng.

## Đầu vào cần hỏi

- Điểm đi, điểm đến, số ngày đêm, ngày khởi hành dự kiến, mùa.
- Số khách, đối tượng (tuổi, sức khỏe, trẻ em, quốc tịch, ngôn ngữ), mục tiêu chuyến đi (nghỉ dưỡng, khám phá, team building, học tập).
- Ngân sách khoảng theo đầu khách, hạng khách sạn mong muốn, phương tiện.
- Yêu cầu đặc biệt: ăn chay, dị ứng, tôn giáo, hoạt động bắt buộc phải có.

## Quy trình

1. Chọn điểm theo mục tiêu đoàn, không theo danh sách "nổi tiếng".
2. Sắp tuyến tránh đi ngược đường. Thời gian di chuyển ghi là ước tính, có điểm dừng nghỉ. Không lấy thời gian theo trí nhớ, kiểm theo bản đồ và kinh nghiệm nhà xe (xem `dulich-chong-bia-thong-tin`).
3. Kiểm giờ mở cửa, ngày đóng cửa, mùa của từng điểm. Ghi nguồn và ngày kiểm.
4. Mỗi ngày có khoảng nghỉ. Đoàn lớn tuổi, có trẻ nhỏ thì ít điểm hơn, nhiều nghỉ hơn.
5. Ghi điểm dự phòng cho hoạt động ngoài trời khi thời tiết xấu.
6. Đánh dấu hoạt động có rủi ro để chạy `dulich-cam-ket-an-toan-doan`.

## Khung lịch trình

```
TOUR <tên> | <số> ngày <số> đêm | Khởi hành: <...> | Đối tượng: <...>
NGÀY 1: <điểm A – điểm B> | Ăn: <S/T/C>
  07:00 <hoạt động> (ước tính di chuyển: ..) 
  ...
  Dự phòng khi mưa: <...>
NGÀY 2: ...
Giá bao gồm: <xe, phòng, ăn, vé, HDV, bảo hiểm...>
Không bao gồm: <chi tiêu cá nhân, đồ uống, phụ thu phòng đơn...>
Lưu ý: chương trình có thể thay đổi thứ tự để phù hợp thời tiết và thực tế, vẫn đảm bảo đủ điểm tham quan.
Thông tin cập nhật ngày: <...>
```

## Phiên bản cho khách

Viết bản gửi khách gọn, hấp dẫn, đúng sự thật. Bản điều hành chi tiết hơn: giờ đón, đầu mối từng nhà cung cấp, ghi chú nội bộ.

## Không làm

- Không ghi điểm tham quan mà chưa kiểm tình trạng hoạt động.
- Không hứa trải nghiệm phụ thuộc thiên nhiên như điều chắc chắn.
- Không bỏ bữa hay rút ngắn nghỉ ngơi để ép thêm điểm bán thêm.

## Bước tiếp theo

→ `dulich-bao-gia-tour` để tính giá theo đầu khách. → `dulich-cam-ket-an-toan-doan` để rà rủi ro và cam kết.

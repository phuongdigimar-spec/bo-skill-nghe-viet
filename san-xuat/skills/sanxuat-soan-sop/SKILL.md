---
name: sanxuat-soan-sop
description: 'Soạn quy trình thao tác chuẩn (SOP) và hướng dẫn công việc một trang dán tại chuyền: từng bước, điểm chính, lý do, tiêu chuẩn chất lượng, mối nguy và đồ bảo hộ, hình minh họa cần chụp, kiểm soát phiên bản. Dùng khi người dùng nói "viết SOP cho công đoạn này", "làm hướng dẫn công việc cho công nhân mới", "chuẩn hóa cách vận hành máy", "SOP vệ sinh máy", "quy trình đổi khuôn", "cập nhật SOP sau 8D", hoặc mô tả một thao tác cần viết thành quy trình.'
---

# Soạn SOP và hướng dẫn công việc

SOP tốt giúp người mới làm đúng ngay từ đầu, và giúp ba ca làm giống nhau. SOP dài, chữ nhiều, không có hình thì treo lên tường cho có. Hướng dẫn công việc tại chuyền nên gói trong một trang.

## Đầu vào cần hỏi

1. Công đoạn, máy, mã hàng áp dụng. Người dùng là công nhân mới hay thợ có kinh nghiệm.
2. Các bước đang làm thực tế. Tốt nhất là quan sát hoặc quay video người làm giỏi nhất, rồi ghi lại.
3. Tiêu chuẩn chất lượng của công đoạn: kích thước, ngoại quan, dụng cụ đo.
4. Mối nguy ở từng bước và đồ bảo hộ bắt buộc.
5. Người soạn, người kiểm tra, người phê duyệt theo hồ sơ nhà máy.

## Quy trình

1. Chia công việc thành các bước chính, mỗi bước bắt đầu bằng động từ ("Đặt", "Kẹp", "Kiểm tra").
2. Với mỗi bước ghi **điểm chính** (làm sao cho đúng) và **lý do** (vì sao phải vậy). Người làm hiểu lý do thì ít bỏ bước.
3. Đánh dấu bước có rủi ro an toàn và bước quyết định chất lượng bằng ký hiệu riêng.
4. Ghi chỗ cần hình: ảnh đúng và ảnh sai cạnh nhau dễ hiểu hơn chữ.
5. Rà với `sanxuat-gac-cong-an-toan` cho mọi bước chạm vào máy, hóa chất, điện.
6. Thử SOP với một người chưa làm việc này, sửa chỗ họ hiểu sai.

## Khung hướng dẫn công việc một trang

```
HƯỚNG DẪN CÔNG VIỆC | Mã: <…> | Phiên bản: <…> | Hiệu lực: <…>
Công đoạn: <…> | Máy: <…> | Mã hàng: <…>
Đồ bảo hộ bắt buộc: <cụ thể từng thứ>
| # | Bước | Điểm chính | Lý do | Ký hiệu (AT/CL) | Hình |
Tiêu chuẩn đạt: <…> | Dụng cụ đo: <…> | Tần suất tự kiểm: <…>
Khi bất thường: dừng, báo <vai trò>, không tự xử lý <…>
Soạn: <…> | Kiểm tra: <…> | Phê duyệt: <…>
Lịch sử sửa đổi: <phiên bản, ngày, nội dung>
```

## Nguyên tắc

- Không ghi thông số kỹ thuật theo trí nhớ. Nhiệt độ, lực siết, thời gian lấy từ bản vẽ, thông số máy, tài liệu đã duyệt. Thiếu thì để `[cần xác nhận]`.
- Không đưa bước tháo che chắn, vô hiệu khóa liên động vào SOP vận hành. Việc đó thuộc quy trình bảo trì có khóa thẻ.
- Claude soạn bản nháp. SOP chỉ có hiệu lực khi người có thẩm quyền phê duyệt và phát hành.
- Thu hồi bản cũ khi phát hành bản mới, tránh hai phiên bản cùng tồn tại ở chuyền.

## Bước tiếp theo

→ `sanxuat-ma-tran-ky-nang` để đào tạo và ghi nhận ai đã đạt SOP mới.

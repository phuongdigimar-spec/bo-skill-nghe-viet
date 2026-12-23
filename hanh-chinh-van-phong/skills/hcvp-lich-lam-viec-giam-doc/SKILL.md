---
name: hcvp-lich-lam-viec-giam-doc
description: 'Quản lý lịch làm việc cho giám đốc, lãnh đạo: sắp lịch tuần, xếp ưu tiên, chèn cuộc hẹn mới, xử lý trùng lịch, chừa thời gian di chuyển và làm việc tập trung, bản tóm tắt đầu ngày, lịch tuần gửi các phòng. Dùng khi thư ký, trợ lý nói "xếp lịch tuần cho sếp", "sếp bị trùng hai cuộc họp", "có khách xin gặp chen vào", "soạn lịch công tác tuần", "tóm tắt việc hôm nay cho sếp", "từ chối lịch hẹn khéo".'
---

# Quản lý lịch làm việc lãnh đạo

Thời gian của lãnh đạo là tài nguyên đắt nhất của đơn vị. Một lịch xếp kín mít, không chừa giờ di chuyển hay giờ suy nghĩ, sẽ dẫn đến trễ họp, quyết định vội và lỡ việc quan trọng.

## Đầu vào cần hỏi

1. Lịch hiện tại (dán từ lịch điện tử, Excel, hoặc liệt kê).
2. Ưu tiên của lãnh đạo tuần này: dự án, đối tác, mục tiêu.
3. Thói quen: giờ làm việc tốt nhất, giờ không nhận họp, ngày cố định đi cơ sở.
4. Yêu cầu mới: ai xin gặp, việc gì, mức gấp, thời lượng, địa điểm.

## Quy tắc xếp lịch

| Quy tắc | Lý do |
|---|---|
| Chừa 15–30 phút giữa hai cuộc họp khác địa điểm | Tính thời gian di chuyển thật, hỏi nếu không rõ |
| Giữ ít nhất một khung làm việc tập trung mỗi ngày | Lãnh đạo cần thời gian đọc, quyết định |
| Họp nội bộ gom vào cùng buổi | Giảm chia nhỏ thời gian |
| Việc quan trọng không gấp xếp sớm trong tuần | Còn chỗ lùi nếu phát sinh |
| Không xác nhận thay lãnh đạo việc chưa được ủy quyền | Tránh hứa hẹn ngoài ý muốn |

## Xếp ưu tiên khi trùng lịch

Chấm theo: (1) liên quan mục tiêu ưu tiên, (2) có hạn cứng hay không, (3) chỉ lãnh đạo mới giải quyết được hay có thể ủy quyền, (4) đối phương là ai. Đưa ra 2 phương án kèm lý do để lãnh đạo chọn, không tự hủy lịch.

## Khung lịch tuần

```
LỊCH CÔNG TÁC TUẦN <số> (<từ ngày> – <đến ngày>)
| Thứ, ngày | Giờ | Nội dung | Địa điểm | Thành phần | Chuẩn bị | Ghi chú |
```

Bản gửi các phòng chỉ ghi lịch công khai trong nội bộ. Lịch riêng, hành trình cá nhân của lãnh đạo không đưa vào (xem `hcvp-bao-mat-thong-tin`).

## Tóm tắt đầu ngày

```
Hôm nay <thứ, ngày>
1. <giờ> <việc>, <địa điểm>. Cần: <tài liệu/quyết định>.
Việc chờ anh/chị quyết: <danh sách ngắn>
Văn bản cần ký: <số lượng, hạn gấp nhất>
Lưu ý: <thời tiết, kẹt xe, sinh nhật đối tác…>
```

## Mẫu từ chối hoặc dời lịch khéo

```
Dạ, cảm ơn anh/chị đã sắp xếp. Tuần này lịch của <chức danh> đã kín.
Em xin đề xuất <khung giờ 1> hoặc <khung giờ 2>. Nếu việc gấp, anh/chị gửi em nội dung, em trình <chức danh> trong hôm nay ạ.
```

## Bước tiếp theo

→ `hcvp-chuan-bi-cuoc-hop` cho các cuộc họp trong lịch. → `hcvp-chuyen-cong-tac` nếu có lịch đi tỉnh, đi nước ngoài.

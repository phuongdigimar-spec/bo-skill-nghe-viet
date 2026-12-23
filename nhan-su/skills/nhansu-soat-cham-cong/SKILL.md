---
name: nhansu-soat-cham-cong
description: 'Soát bảng chấm công trước khi tính lương: tìm thiếu công, quên chấm, đi muộn về sớm, trùng ca, làm thêm giờ chưa duyệt, nghỉ không phép, ngày công vượt hoặc thiếu so với lịch, sai lệch giữa máy chấm công và bảng ca. Xuất danh sách cần xác minh cho từng người. Dùng khi người dùng nói "soát giúp bảng chấm công tháng này", "file chấm công từ máy, kiểm tra lỗi", "tổng hợp công để tính lương", "nhân viên khiếu nại thiếu công", "tính giờ làm thêm", "đối chiếu ca với chấm công".'
---

# Soát bảng chấm công

Sai chấm công dẫn thẳng đến sai lương. Trả thiếu làm mất lòng tin, trả thừa thì khó thu hồi. Soát kỹ trước khi chốt lương rẻ hơn nhiều so với sửa sau.

## Đầu vào cần hỏi

1. File chấm công (xuất từ máy chấm công, app, hoặc bảng tay) và bảng phân ca/lịch làm.
2. Quy định nội bộ: giờ làm chuẩn, ca, giờ nghỉ giữa ca, cách tính đi muộn, cách duyệt làm thêm giờ, ngày nghỉ lễ của kỳ.
3. Danh sách đơn nghỉ phép, công tác, làm thêm đã duyệt.

Trước khi xử lý, áp `nhansu-bao-mat-du-lieu-nhan-su`: chỉ giữ mã nhân viên, ngày, giờ vào/ra, ca.

## Quy trình

1. Chuẩn hóa dữ liệu: một dòng = một người một ngày, có giờ vào, giờ ra, ca được xếp.
2. Chạy các phép kiểm tra trong bảng dưới.
3. Gom kết quả theo người, chia mức: **cần xác minh** và **chỉ lưu ý**.
4. Tổng hợp công sau khi đã xác minh xong, không trước.

| Kiểm tra | Dấu hiệu |
|---|---|
| Thiếu lượt chấm | Có giờ vào không có giờ ra, hoặc ngược lại |
| Không chấm mà có ca | Có ca xếp nhưng không có dữ liệu, không có đơn nghỉ |
| Chấm mà không có ca | Có dữ liệu ngày không xếp ca, không có duyệt làm thêm |
| Đi muộn / về sớm | Lệch quá ngưỡng nội bộ so với giờ ca |
| Làm thêm chưa duyệt | Giờ ra vượt ca đáng kể, không có phiếu duyệt |
| Ca quá dài, nghỉ quá ngắn | Ca liên tục bất thường, khoảng nghỉ giữa hai ca ngắn |
| Trùng lặp | Hai lượt chấm sát nhau, hai dòng cùng ngày |
| Ngày lễ, cuối tuần | Có làm việc trong ngày nghỉ, cần cách tính riêng |

Nếu dữ liệu lớn, viết và chạy script Python dùng thư viện `csv` để kiểm tra tự động, rồi trình bày kết quả.

## Khung kết quả

```
Kỳ công: <từ ngày – đến ngày>   Số NV: <n>   Số dòng lỗi: <m>
| Mã NV | Ngày | Vấn đề | Dữ liệu gốc | Cần làm |
Tổng hợp công (sau xác minh):
| Mã NV | Công chuẩn | Công thực | Nghỉ phép | Nghỉ không lương | Giờ làm thêm (đã duyệt) | Ghi chú |
```

## Nguyên tắc

- Không tự sửa dữ liệu gốc. Đề xuất sửa, để người phụ trách xác minh với nhân viên và quản lý ca.
- Cách tính làm thêm giờ, giới hạn giờ làm thêm, hệ số ngày lễ phải theo quy định pháp luật hiện hành và quy chế nội bộ. Không tự đặt hệ số. Hỏi người dùng hoặc tra qua `nhansu-tra-cuu-quy-dinh-lao-dong`.
- Phát hiện làm thêm vượt mức thường xuyên là tín hiệu cần báo quản lý, vì liên quan sức khỏe người lao động và tuân thủ.
- Không dùng dữ liệu chấm công để theo dõi đời tư.

## Bước tiếp theo

→ `nhansu-khung-luong-thuong` để tính lương thưởng từ bảng công đã chốt.

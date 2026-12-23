---
name: dulich-bao-gia-tour
description: 'Tính giá tour theo đầu khách từ bảng chi phí: tách chi phí theo khách (phòng, ăn, vé, bảo hiểm) và chi phí chia chung cả đoàn (xe, hướng dẫn viên), tính khách miễn phí, lợi nhuận mục tiêu, thuế, làm tròn, bảng giá theo nhiều quy mô đoàn, kèm script Python. Dùng khi sales hay điều hành nói "báo giá tour Hạ Long cho đoàn 20 khách", "đoàn 15 với 25 người giá chênh bao nhiêu", "tour này có lời không", "trưởng đoàn đi free thì giá thế nào", "khách ép giá, xuống được bao nhiêu", hoặc cần soạn file báo giá gửi khách.'
---

# Báo giá tour theo đầu khách

Lỗi hay gặp nhất khi báo giá đoàn là quên rằng xe và hướng dẫn viên tốn tiền như nhau dù đoàn 15 hay 25 khách. Đoàn càng nhỏ, phần chia mỗi khách càng lớn. Báo một giá cho mọi quy mô thì đoàn nhỏ lỗ. Quên khách miễn phí (trưởng đoàn, HDV đi kèm của khách) cũng làm hụt lãi.

## Bước 1: Gom chi phí

Mọi đơn giá lấy từ báo giá nhà cung cấp còn hiệu lực, ghi ngày (xem `dulich-chong-bia-thong-tin`).

| Nhóm | Ví dụ | Cách tính |
|---|---|---|
| Theo khách | Phòng (giá/khách/đêm khi ở ghép), ăn, vé, bảo hiểm, nước | `khach` |
| Chia chung | Xe, HDV, phí điều hành, thuê loa, băng rôn | `doan` |
| Phụ thu | Phòng đơn, ngày lễ, trẻ em | Báo riêng ngoài giá chính |

Hỏi thêm: số khách miễn phí, lợi nhuận mục tiêu của công ty, giá đã gồm thuế hay chưa và mức thuế kế toán xác nhận.

## Bước 2: Tính bằng script

```bash
python scripts/bao_gia_tour.py --tao-mau ha_long.csv
python scripts/bao_gia_tour.py --chi-phi ha_long.csv --so-khach 15,20,25 --loi-nhuan 15
python scripts/bao_gia_tour.py --chi-phi ha_long.csv --so-khach 20 --mien-phi 1 --vat 8
```

File mẫu là dữ liệu giả để thử, không phải giá thị trường. `--json` để lấy kết quả máy đọc.

Công thức để kiểm tra tay:

```
Tổng chi phí = chi phí theo khách × số khách + chi phí chia chung
Giá vốn mỗi khách trả tiền = tổng chi phí ÷ (số khách − khách miễn phí)
Giá trước thuế = giá vốn ÷ (1 − % lợi nhuận)
Giá báo = giá trước thuế × (1 + % thuế), làm tròn lên
```

## Bước 3: Trình bày báo giá

```
BÁO GIÁ TOUR <tên> | Hiệu lực đến: <...> | Khởi hành: <...>
| Số khách | Giá/khách |
|---|---|
| 15–19 | ... |
| 20–24 | ... |
Giá bao gồm: <...> | Không bao gồm: <...>
Phụ thu: phòng đơn <..>, trẻ em <..>, lễ Tết <..>
Chính sách cọc, hủy: <theo hồ sơ đơn vị>
Giá có thể thay đổi nếu <giá vé máy bay, nhiên liệu...> thay đổi trước khi xác nhận.
```

Bản nội bộ kèm bảng chi phí, nguồn từng đơn giá, lãi dự kiến cả đoàn, giá sàn không được xuống dưới.

## Khi khách ép giá

Không cắt bảo hiểm, an toàn, chất lượng xe để giảm giá. Thay vào đó đưa phương án: đổi hạng khách sạn, bỏ bớt điểm có vé, đổi ngày thấp điểm, tăng số khách. Giảm dưới giá sàn phải có người có thẩm quyền duyệt.

## Bước tiếp theo

→ `dulich-tu-van-chot-tour` để gửi báo giá và chốt với khách. → `dulich-cam-ket-an-toan-doan` để rà cam kết trong báo giá.

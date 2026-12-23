---
name: sanxuat-tinh-oee
description: 'Tính OEE (hiệu suất thiết bị tổng thể) từ dữ liệu ca: Availability (thời gian chạy), Performance (tốc độ), Quality (tỷ lệ hàng đạt), theo máy, ca hoặc ngày, chỉ ra thành phần kéo OEE xuống và tổn thất lớn nhất. Có script Python đọc CSV. Dùng khi người dùng nói "tính OEE giúp", "máy này hiệu suất bao nhiêu", "vì sao sản lượng thấp dù máy chạy đủ giờ", "so sánh hiệu suất các máy", "báo cáo OEE tháng", hoặc dán bảng sản lượng và thời gian dừng.'
---

# Tính OEE

OEE cho biết trong thời gian định chạy máy, bao nhiêu phần thật sự làm ra hàng tốt ở tốc độ chuẩn. Giá trị lớn nhất của nó không phải con số tổng, mà là chỉ ra tổn thất nằm ở đâu: dừng máy, chạy chậm hay làm ra hàng lỗi.

## Đầu vào cần hỏi

Mỗi dòng là một ca của một máy:

| Cột | Ý nghĩa | Nguồn |
|---|---|---|
| `ngay`, `ca`, `may` | Nhận diện dòng | Sổ ca |
| `thoi_gian_ca_phut` | Tổng thời gian ca | Lịch ca |
| `nghi_ke_hoach_phut` | Nghỉ có kế hoạch: ăn ca, họp, không có đơn | Lịch ca |
| `dung_may_phut` | Dừng ngoài kế hoạch: hư máy, chờ vật tư, chuyển đổi, chỉnh máy | Sổ dừng máy |
| `chu_ky_ly_tuong_giay` | Thời gian chu kỳ chuẩn cho 1 sản phẩm | Thông số máy hoặc định mức đã duyệt |
| `tong_san_pham`, `san_pham_loi` | Tổng làm ra và số lỗi (cả phế lẫn làm lại) | Bộ đếm, phiếu QC |

Thời gian chuyển đổi khuôn tính là dừng máy, trừ khi xưởng đã thống nhất cách khác. Ghi rõ quy ước đang dùng.

## Chạy script

```bash
python scripts/tinh_oee.py --tao-mau du_lieu_ca.csv     # tạo file mẫu để xem định dạng
python scripts/tinh_oee.py du_lieu_ca.csv --theo may    # nhóm theo máy (hoặc ca, ngay)
python scripts/tinh_oee.py du_lieu_ca.csv --json
```

Không chạy được script thì tính tay:

```
Thời gian kế hoạch = Thời gian ca − Nghỉ kế hoạch
Thời gian chạy     = Thời gian kế hoạch − Dừng máy
Availability = Thời gian chạy ÷ Thời gian kế hoạch
Performance  = (Chu kỳ lý tưởng × Tổng sản phẩm) ÷ Thời gian chạy
Quality      = (Tổng sản phẩm − Lỗi) ÷ Tổng sản phẩm
OEE = Availability × Performance × Quality
```

Khi gộp nhiều máy có chu kỳ khác nhau, script cộng dồn theo thời gian chứ không lấy trung bình các phần trăm, nên OEE tổng luôn bằng thời gian làm hàng tốt chia thời gian kế hoạch.

## Đọc kết quả

1. Bảng A, P, Q, OEE theo nhóm đã chọn.
2. Thành phần thấp nhất là chỗ nên cải tiến trước. A thấp: xem lý do dừng. P thấp: chạy chậm, dừng vặt không ghi. Q thấp: chuyển sang Pareto lỗi.
3. Performance trên 100% gần như luôn do chu kỳ lý tưởng đặt sai, phải sửa nguồn chứ không báo cáo con số đó.
4. So sánh với chính lịch sử của máy. Không so với "chuẩn ngành" nếu không có nguồn (xem `sanxuat-chong-bia-so-lieu`).

## Khung kết quả

```
OEE kỳ <…> | Nguồn: <file> | Quy ước: <chuyển đổi tính là dừng máy / khác>
| Máy | A% | P% | Q% | OEE% |
Tổn thất lớn nhất: <…> | Đề xuất: <…>
```

## Bước tiếp theo

→ `sanxuat-xu-ly-su-co-may` nếu Availability thấp. → `sanxuat-pareto-loi` nếu Quality thấp. → `sanxuat-5s-kaizen` nếu Performance thấp do dừng vặt.

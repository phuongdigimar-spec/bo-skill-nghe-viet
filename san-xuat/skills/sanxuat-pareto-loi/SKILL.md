---
name: sanxuat-pareto-loi
description: 'Lập bảng và biểu đồ Pareto lỗi từ file CSV hoặc phiếu kiểm tra: đếm theo loại lỗi, tính phần trăm và phần trăm tích lũy, chỉ ra nhóm ít loại lỗi chiếm phần lớn tổng lỗi để ưu tiên xử lý. Có script Python vẽ biểu đồ thanh chữ trên terminal. Dùng khi người dùng nói "lỗi nhiều quá, xử lý cái nào trước", "làm Pareto lỗi tháng này", "tổng hợp phiếu QC", "lỗi nào chiếm nhiều nhất", "dừng máy vì lý do gì nhiều nhất", hoặc dán danh sách lỗi cần thống kê.'
---

# Pareto lỗi

Xưởng thường có hàng chục loại lỗi nhưng chỉ vài loại chiếm phần lớn số lượng. Sửa đúng vài loại đó trước thì hiệu quả nhất. Pareto cũng dùng được cho lý do dừng máy, khiếu nại, tai nạn nhỏ.

## Đầu vào cần hỏi

1. Dữ liệu lỗi: file CSV, phiếu kiểm, bảng tay. Kỳ thống kê và phạm vi (chuyền, mã hàng).
2. Danh mục tên lỗi đang dùng. Tên phải thống nhất: "trầy", "xước", "trầy xước" là một loại thì gộp trước khi đếm, và báo người dùng đã gộp gì.
3. Đếm theo số lượng hay theo chi phí. Lỗi ít nhưng đắt (phế cả bộ phận) có thể quan trọng hơn lỗi nhiều nhưng rẻ. Nếu có giá trị thiệt hại, nên làm cả hai bản.

## Chạy script

```bash
python scripts/pareto_loi.py --tao-mau loi.csv              # tạo file mẫu
python scripts/pareto_loi.py loi.csv                        # cột mặc định loai_loi, so_luong
python scripts/pareto_loi.py loi.csv --cot-loi ten_loi --nguong 80
python scripts/pareto_loi.py loi.csv --json
```

File không có cột số lượng thì mỗi dòng được tính là 1 lỗi. Muốn Pareto theo chi phí, đưa cột thiệt hại vào `--cot-so-luong`.

Tính tay: sắp xếp loại lỗi giảm dần, `% = số lỗi loại đó ÷ tổng`, `% tích lũy` cộng dần từ trên xuống. Nhóm ưu tiên gồm các loại từ đầu cho tới loại đầu tiên làm tích lũy chạm ngưỡng (thường 80%).

## Đọc kết quả

1. Bảng loại lỗi, số lượng, %, % tích lũy, biểu đồ thanh.
2. Nhóm ưu tiên được đánh dấu `*`.
3. Nếu biểu đồ phẳng (các loại gần bằng nhau), Pareto không chỉ ra ưu tiên rõ. Khi đó thử phân tầng theo máy, ca, nhà cung cấp, mã hàng.
4. Nhóm "Khác" lớn hơn vài phần trăm là dấu hiệu danh mục lỗi chưa đủ chi tiết.

## Khung kết quả

```
Pareto lỗi <phạm vi> | Kỳ: <…> | Nguồn: <file> | Tổng: <…>
<bảng và biểu đồ>
Nhóm ưu tiên: <các loại> chiếm <…>% tổng lỗi
Đã gộp tên lỗi: <…>
Đề xuất: phân tích nguyên nhân cho <loại 1>, <loại 2>
```

## Nguyên tắc

- Đếm đủ mọi mẫu lỗi đã ghi nhận, không bỏ bớt để bảng gọn. Xem `sanxuat-trung-thuc-so-lieu-chat-luong`.
- Không gán lỗi cho cá nhân công nhân trong bảng chia sẻ rộng.

## Bước tiếp theo

→ `sanxuat-phan-tich-nguyen-nhan` cho từng loại lỗi trong nhóm ưu tiên.

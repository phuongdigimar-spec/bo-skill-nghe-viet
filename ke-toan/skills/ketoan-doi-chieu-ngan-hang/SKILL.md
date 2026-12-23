---
name: ketoan-doi-chieu-ngan-hang
description: 'Đối chiếu sao kê ngân hàng với sổ tiền gửi (TK 112) trên phần mềm kế toán hoặc Excel: khớp từng giao dịch, tìm khoản chỉ có trên sao kê (phí, lãi, khách chuyển chưa ghi), khoản chỉ có trên sổ (tiền đang chuyển, ghi trùng, sai số tiền), lập bảng điều chỉnh số dư. Có script Python khớp tự động từ 2 file CSV. Dùng khi người dùng nói "sổ ngân hàng lệch sao kê", "đối chiếu tài khoản ngân hàng tháng này", "số dư 112 không khớp", "khớp sao kê giúp mình", hoặc chuẩn bị khóa sổ cuối tháng.'
---

# Đối chiếu sao kê ngân hàng

Số dư tiền gửi trên sổ phải khớp với sao kê sau khi điều chỉnh. Lệch mà không giải thích được thường là dấu hiệu ghi sót, ghi trùng, hoặc có giao dịch bất thường. Nên làm hằng tháng, đừng dồn cuối năm.

## Đầu vào cần hỏi

1. Sao kê ngân hàng kỳ cần đối chiếu (CSV/Excel tải từ ngân hàng điện tử), mỗi tài khoản một file.
2. Sổ chi tiết TK 112 cùng kỳ, xuất từ phần mềm kế toán.
3. Số dư cuối kỳ theo sao kê và theo sổ. Số dư đầu kỳ đã khớp chưa.
4. Nhắc người dùng che bớt số tài khoản trước khi gửi (`ketoan-bao-mat-du-lieu`).

## Bước 1: Chuẩn hóa dữ liệu

- Mỗi ngân hàng đặt tên cột khác nhau. Lập bảng ánh xạ: cột ngày, nội dung, số tiền (hoặc hai cột ghi nợ/ghi có), số tham chiếu.
- Quy ước dấu: tiền vào là số dương, tiền ra là số âm, áp dụng cho cả sao kê và sổ.
- Lưu cả hai file dạng CSV UTF-8, ngày dạng dd/mm/yyyy hoặc yyyy-mm-dd.

## Bước 2: Chạy script khớp

Script chỉ dùng thư viện chuẩn của Python, không cần cài thêm:

```bash
python scripts/khop_sao_ke.py --tao-mau mau            # tạo dữ liệu mẫu để chạy thử
python scripts/khop_sao_ke.py --sao-ke sao_ke.csv --so so_112.csv --lech-ngay 3 \
    --so-du-sao-ke 152350000 --so-du-so 153300000 --xuat ket_qua.csv
```

Cách khớp: lượt 1 ghép theo số tiền và mã tham chiếu (số chứng từ nằm trong nội dung chuyển khoản). Lượt 2 ghép theo số tiền và ngày lệch không quá `--lech-ngay`, ưu tiên ngày gần nhất. Script tự nhận cột tên thường gặp. Tên cột lạ thì đổi tên cột trong file trước khi chạy.

Không chạy được script thì làm tay: sắp hai bảng theo số tiền, đánh dấu từng cặp khớp, phần còn lại là chênh lệch.

## Bước 3: Phân tích chênh lệch

| Loại | Ví dụ | Xử lý |
|---|---|---|
| Chỉ trên sao kê | Phí ngân hàng, lãi tiền gửi, khách chuyển chưa ghi, ngân hàng tự trích | Lập chứng từ, ghi sổ (xem `ketoan-goi-y-hach-toan`) |
| Chỉ trên sổ | Ủy nhiệm chi cuối tháng chưa qua ngân hàng, tiền khách báo đã chuyển nhưng chưa về | Theo dõi sang kỳ sau. Quá vài ngày chưa về thì hỏi lại |
| Khớp một phần | Cùng giao dịch nhưng lệch số tiền | Kiểm tra phí chuyển tiền bị trừ, gõ sai số |
| Ghép nhầm | Nhiều giao dịch cùng số tiền | Kiểm tra lại nội dung từng cặp script ghép |

## Khung kết quả

```
# Đối chiếu TK 112 - <ngân hàng, 4 số cuối TK> - <kỳ>
## Tóm tắt: số giao dịch, số cặp khớp, còn lệch bao nhiêu
## Bảng điều chỉnh số dư (sổ ↔ sao kê)
## Khoản cần ghi sổ bổ sung (kèm chứng từ cần lấy)
## Khoản đang chuyển cần theo dõi
## Việc cần làm, người làm, hạn
```

## Nguyên tắc

- Không tự ý "cân" số dư bằng một bút toán điều chỉnh không có chứng từ. Lệch chưa rõ thì ghi là chưa rõ.
- Bút toán bổ sung là gợi ý, cần người phụ trách kế toán duyệt trước khi ghi.

## Bước tiếp theo

→ `ketoan-goi-y-hach-toan` để ghi các khoản chỉ có trên sao kê. → `ketoan-khoa-so-cuoi-thang` khi mọi tài khoản tiền đã khớp.

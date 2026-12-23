---
name: xaydung-tong-hop-khoi-luong
description: 'Bóc tách và tổng hợp khối lượng từ bản vẽ hoặc bảng diễn giải: chuẩn hóa đơn vị, nhân số cấu kiện với kích thước, trừ lỗ cửa và phần giao, cộng theo mã hiệu, bắt lỗi đơn vị như ghi mm thay m, m2 thiếu kích thước, lẫn kg với tấn, đối chiếu với số đã tính sẵn (kèm script Python). Dùng khi QS, kỹ sư, nhà thầu nói "tổng hợp khối lượng bê tông móng", "bảng diễn giải này cộng giúp", "kiểm tra khối lượng có sai đơn vị không", "bóc khối lượng xây tường trừ cửa", "đối chiếu khối lượng thanh toán với bản vẽ".'
---

# Tổng hợp khối lượng và kiểm tra đơn vị

Khối lượng là nền của dự toán, báo giá, thanh toán và đặt vật tư. Sai một dấu phẩy hay một đơn vị có thể lệch cả trăm triệu. Skill này bóc khối lượng có diễn giải rõ ràng và để máy bắt những lỗi mắt người hay bỏ sót.

## Đầu vào cần có

- Bản vẽ đã duyệt (số hiệu, phiên bản) hoặc bảng diễn giải người dùng đã bóc.
- Danh mục mã hiệu công việc mà dự toán hoặc hợp đồng đang dùng.
- Quy tắc đo bóc riêng của hợp đồng nếu có (trừ lỗ cửa từ diện tích bao nhiêu, tính theo tim hay mép).

Kích thước lấy từ bản vẽ, không suy đoán. Bản vẽ không rõ thì ghi `[cần hỏi thiết kế]` (`xaydung-ranh-gioi-trach-nhiem-ky-su`).

## Bước 1: Lập bảng diễn giải

Mỗi dòng là một nhóm cấu kiện giống nhau. Cột: `ma_hieu, hang_muc, dien_giai, so_luong, dai, rong, cao, don_vi, khoi_luong_nhap`.

- Kích thước ghi bằng mét.
- Phần trừ (lỗ cửa, phần giao) ghi số âm ở `so_luong`.
- Đơn vị đếm hoặc khối lượng (cái, bộ, kg, tấn) ghi số vào `khoi_luong_nhap`.
- `dien_giai` ghi trục, tầng, số hiệu bản vẽ để người khác kiểm lại được.

## Bước 2: Chạy script

```bash
python scripts/khoi_luong.py --tao-mau mau_khoi_luong.csv
python scripts/khoi_luong.py bang_dien_giai.csv --xuat tong_hop.csv
```

Script chỉ dùng thư viện chuẩn. File mẫu có cài sẵn vài lỗi để thấy cách cảnh báo. Script sẽ:
- Chuẩn hóa đơn vị (m³, khối thành m3; md thành m).
- Tính khối lượng = số lượng × các kích thước, cộng theo mã hiệu và đơn vị.
- Cảnh báo: thiếu hoặc thừa kích thước so với đơn vị, kích thước lớn bất thường (nghi ghi mm hay cm), tổng âm, một mã hiệu lẫn nhiều đơn vị, số tự tính lệch số đã nhập quá 1%.
- `--json` để lấy kết quả dạng máy đọc.

Không chạy được script thì tính tay theo đúng công thức trên và tự rà các lỗi trong danh sách cảnh báo.

## Bước 3: Trình bày

```
| Mã hiệu | Hạng mục | Đơn vị | Khối lượng | Nguồn (bản vẽ) |
|---|---|---|---|---|
Cảnh báo đã xử lý: <liệt kê, cách sửa>
Cảnh báo còn mở: <cần ai xác nhận>
Quy tắc đo bóc đã áp dụng: <…>
```

## Nguyên tắc

- Hao hụt không cộng vào khối lượng thiết kế. Nếu cần cho đặt vật tư, ghi riêng ở `xaydung-vat-tu-dat-hang` với tỷ lệ có nguồn.
- Khối lượng thanh toán theo khối lượng thực tế được nghiệm thu, không theo khối lượng dự toán.
- Giữ bảng diễn giải cùng bảng tổng hợp, để kiểm toán và giám sát kiểm lại.

## Bước tiếp theo

→ `xaydung-du-toan-bao-gia` để gắn đơn giá. → `xaydung-thanh-toan-quyet-toan` nếu đang lập hồ sơ thanh toán đợt.

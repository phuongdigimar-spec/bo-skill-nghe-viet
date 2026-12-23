---
name: xaydung-gia-tri-thuc-hien
description: 'Đo tiến độ và chi phí bằng giá trị thực hiện theo từng hạng mục: giá trị kế hoạch, giá trị làm được, chi phí thực tế, độ lệch tiến độ và chi phí, chỉ số SPI, CPI, phần trăm hoàn thành theo giá trị (kèm script Python đọc CSV). Dùng khi chỉ huy trưởng, QS, giám sát, chủ đầu tư nói "công trình đang chậm hay nhanh", "làm được bao nhiêu phần trăm giá trị", "đã chi vượt chưa", "tính giá trị thực hiện tháng này", "báo cáo tiến độ bằng số cho chủ đầu tư", "SPI CPI là gì".'
---

# Giá trị thực hiện

"Xong khoảng 60%" là cảm giác. Giá trị thực hiện đổi tiến độ thành tiền để so được với kế hoạch và với tiền đã chi, giúp phát hiện sớm hạng mục đang chậm hoặc đang lỗ.

## Khái niệm

| Ký hiệu | Ý nghĩa | Cách tính |
|---|---|---|
| BAC | Giá trị dự toán hoặc hợp đồng của hạng mục | Từ dự toán |
| PV | Giá trị kế hoạch đến ngày báo cáo | BAC × % kế hoạch |
| EV | Giá trị đã làm được | BAC × % hoàn thành thực tế |
| AC | Chi phí thực tế đã chi | Từ sổ chi phí |
| SV, SPI | Lệch tiến độ | SV = EV − PV, SPI = EV ÷ PV |
| CV, CPI | Lệch chi phí | CV = EV − AC, CPI = EV ÷ AC |

SPI dưới 1 là chậm so với kế hoạch. CPI dưới 1 là chi nhiều hơn giá trị làm được.

## Đầu vào cần có

- Danh mục hạng mục và giá trị dự toán (`xaydung-du-toan-bao-gia`).
- % kế hoạch đến ngày báo cáo, lấy từ `xaydung-tien-do-thi-cong`.
- % hoàn thành thực tế **đo theo khối lượng** đã làm (`xaydung-tong-hop-khoi-luong`), không theo cảm giác.
- Chi phí thực tế theo hạng mục nếu có theo dõi. Không có thì chỉ tính phần tiến độ.

## Chạy script

```bash
python scripts/gia_tri_thuc_hien.py --tao-mau mau_gtth.csv
python scripts/gia_tri_thuc_hien.py theo_doi_thang_11.csv
```

File CSV có cột `hang_muc, gia_tri_du_toan, ke_hoach_pct, thuc_hien_pct, chi_phi_thuc_te`. Script chỉ dùng thư viện chuẩn, in bảng PV, EV, AC, SPI, CPI theo hạng mục và tổng, cảnh báo % ngoài 0 đến 100 hoặc thiếu chi phí. `--json` cho kết quả máy đọc. CPI tổng chỉ tính trên hạng mục có chi phí thực tế, để không bị méo.

## Khung kết quả

```
Ngày báo cáo: <…> | Nguồn: <file tiến độ, biên bản khối lượng, sổ chi phí>
| Hạng mục | PV | EV | AC | SPI | CPI | Nhận xét |
|---|---|---|---|---|---|---|
Tổng: hoàn thành theo giá trị <…>% | SPI <…> | CPI <…>
3 hạng mục cần chú ý: <SPI hoặc CPI thấp nhất, kèm nguyên nhân giả thuyết>
Đề xuất: <hành động, người làm>
```

## Nguyên tắc

- Hạng mục nhỏ hoặc mới bắt đầu có chỉ số dao động mạnh, đừng kết luận vội.
- AC phải cùng phạm vi với EV (ví dụ đã gồm vật tư tồn kho chưa dùng thì CPI sẽ thấp giả).
- Số liệu là để ra quyết định, không để đổ lỗi. Nêu nguyên nhân dưới dạng giả thuyết cần kiểm chứng.

## Bước tiếp theo

→ `xaydung-bao-cao-tuan` để đưa kết quả vào báo cáo. → `xaydung-tien-do-thi-cong` nếu cần lập phương án đuổi tiến độ.

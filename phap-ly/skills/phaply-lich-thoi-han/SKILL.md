---
name: phaply-lich-thoi-han
description: 'Lập và theo dõi lịch thời hạn pháp lý: hợp đồng sắp hết hạn, hạn thông báo gia hạn hoặc chấm dứt, giấy phép cần gia hạn, hạn phản hồi khiếu nại, hạn trong vụ việc. Có script Python đọc CSV, cảnh báo mục quá hạn, lỡ hạn báo, gấp, sắp đến. Dùng khi người dùng nói "hợp đồng nào sắp hết hạn", "lập sổ theo dõi hợp đồng", "nhắc hạn gia hạn giấy phép", "tháng này có hạn gì", "đừng để hợp đồng tự gia hạn", hoặc sau khi ký một hợp đồng mới.'
---

# Lịch thời hạn pháp lý

Lỡ một thời hạn thường không sửa được: hợp đồng tự động gia hạn thêm một năm vì quên báo, giấy phép hết hạn khi đang hoạt động, quyền khiếu nại mất vì quá hạn. Một sổ theo dõi đơn giản, xem mỗi tuần, ngăn được phần lớn các sự cố này.

## Bước 1: Gom dữ liệu

Mỗi dòng là một mốc. Lấy từ hợp đồng đã ký, giấy phép, thông báo, không lấy theo trí nhớ. Các cột:

| Cột | Ý nghĩa |
|---|---|
| `ma`, `ten`, `loai` | Mã, tên, loại (hop_dong, nda, giay_phep, vu_viec, khac) |
| `doi_tac` | Đối tác hoặc cơ quan liên quan |
| `ngay_het_han` | Ngày hết hạn hoặc ngày phải hoàn thành (dd/mm/yyyy) |
| `bao_truoc_ngay` | Số ngày phải thông báo trước theo hợp đồng, để trống nếu không có |
| `phu_trach`, `ghi_chu` | Người chịu trách nhiệm, ghi chú |

Thời hạn theo luật (thời hiệu, hạn khiếu nại, hạn nộp hồ sơ) không tự tính. Ghi `[cần luật sư xác định]` cho đến khi có người có chuyên môn xác nhận.

## Bước 2: Chạy script

```bash
python scripts/lich_thoi_han.py --tao-mau mau_thoi_han.csv
python scripts/lich_thoi_han.py mau_thoi_han.csv --hom-nay 04/11/2026 --trong 60
python scripts/lich_thoi_han.py thoi_han.csv --trong 30 --xuat canh_bao.csv
```

- Hạn thông báo = ngày hết hạn trừ số ngày báo trước.
- Trạng thái: 🔴 quá hạn, 🔴 lỡ hạn thông báo, 🟠 gấp (còn 7 ngày trở xuống), 🟡 sắp đến (trong cửa sổ `--trong`), 🟢 còn xa (ẩn, thêm `--tat-ca` để xem).
- `--xuat` ghi CSV để dán vào báo cáo, `--json` cho máy đọc.

## Bước 3: Bảng hành động

```
Lịch thời hạn tuần <…> | Ngày tính: <…>
| Trạng thái | Mã | Việc | Hạn | Còn | Việc cần làm | Phụ trách | Hạn xử lý |
Quyết định cần lãnh đạo: <gia hạn / chấm dứt / đàm phán lại>
```

Với mỗi mục 🔴 hoặc 🟠, đề xuất việc cụ thể: soạn thông báo chấm dứt, đàm phán phụ lục gia hạn, nộp hồ sơ gia hạn giấy phép, trả lời khiếu nại.

## Nguyên tắc

- Ngày tháng lấy từ văn bản gốc, ghi nguồn (HĐ số, điều) trong cột ghi chú.
- Cách tính "ngày" hay "ngày làm việc", ngày bắt đầu tính: theo đúng câu chữ hợp đồng, chưa rõ thì ghi cần xác nhận.
- Thông báo gia hạn, chấm dứt nên gửi sớm hơn hạn, bằng cách có bằng chứng đã gửi đúng quy định hợp đồng.

## Bước tiếp theo

→ `phaply-bao-cao-phap-che` để đưa lịch này vào báo cáo định kỳ, hoặc `phaply-soan-hop-dong` để soạn phụ lục gia hạn.

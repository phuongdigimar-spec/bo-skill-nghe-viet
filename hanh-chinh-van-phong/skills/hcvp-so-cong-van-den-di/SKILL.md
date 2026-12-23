---
name: hcvp-so-cong-van-den-di
description: 'Lập và theo dõi sổ công văn đến, công văn đi: vào sổ, phân loại, chuyển xử lý, nhắc hạn, cảnh báo văn bản quá hạn hoặc sắp đến hạn, thống kê theo người xử lý từ file CSV hoặc Excel (kèm script Python). Dùng khi văn thư nói "vào sổ công văn", "văn bản nào sắp hết hạn trả lời", "ai đang ôm văn bản quá hạn", "lập sổ theo dõi công văn", "nhắc việc cho các phòng", hoặc đưa file danh sách văn bản đến.'
---

# Sổ công văn đến và đi

Văn bản đến bị quên trong ngăn kéo là nguồn rủi ro lớn của văn phòng: lỡ hạn trả lời cơ quan nhà nước, lỡ hạn đối chiếu công nợ, lỡ giấy mời. Một sổ theo dõi có hạn xử lý và cảnh báo tự động giải quyết phần lớn chuyện này.

## Bước 1: Thống nhất cột của sổ

Dùng file CSV hoặc Excel với các cột sau. Excel thì lưu thành CSV UTF-8 trước khi chạy script.

| Cột | Ghi gì |
|---|---|
| `loai` | `den` hoặc `di` |
| `so_ky_hieu` | Số, ký hiệu văn bản |
| `ngay` | Ngày đến hoặc ngày ban hành |
| `noi_gui_nhan` | Nơi gửi (đến) hoặc nơi nhận (đi) |
| `trich_yeu` | Nội dung tóm tắt |
| `nguoi_xu_ly` | Người được giao |
| `han_xu_ly` | Hạn, để trống nếu không có |
| `trang_thai` | `chua_xu_ly`, `dang_xu_ly`, `da_xong` |
| `ngay_xong` | Ngày hoàn thành |

Hạn xử lý lấy từ chính văn bản hoặc ý kiến chỉ đạo của lãnh đạo. Không tự đặt hạn khi văn bản không ghi, trừ khi đơn vị có quy chế nội bộ về thời hạn.

## Bước 2: Chạy cảnh báo

```bash
python scripts/so_cong_van.py --tao-mau so-cong-van-mau.csv
python scripts/so_cong_van.py so-cong-van.csv --trong 3
python scripts/so_cong_van.py so-cong-van.csv --hom-nay 04/11/2026 --json
```

Script chia văn bản thành: quá hạn, sắp đến hạn (trong N ngày), xong nhưng trễ, còn hạn, không có hạn, xong đúng hạn. Kèm thống kê theo người xử lý. Ngày nhận dạng dd/mm/yyyy hoặc yyyy-mm-dd.

Không chạy được script thì lọc tay: `han_xu_ly` nhỏ hơn hôm nay và `trang_thai` khác `da_xong` là quá hạn.

## Bước 3: Trình bày và nhắc việc

1. **Bảng cảnh báo** quá hạn và sắp đến hạn, sắp theo số ngày.
2. **Tin nhắc** cho từng người xử lý, giọng lịch sự, có số văn bản và hạn:

```
Chào anh/chị <tên>, văn thư nhắc: văn bản <số> V/v <trích yếu> có hạn xử lý <ngày> (<còn n ngày / đã quá n ngày>).
Anh/chị cập nhật giúp tình trạng trước <giờ> hôm nay để em báo lãnh đạo. Cảm ơn anh/chị.
```

3. **Tóm tắt cho lãnh đạo**: số quá hạn theo người, văn bản quan trọng cần chỉ đạo.

## Nguyên tắc

- Sổ là dữ liệu nội bộ. Trích yếu văn bản mật không ghi chi tiết vào sổ dùng chung (xem `hcvp-bao-mat-thong-tin`).
- Số liệu trong báo cáo lấy đúng từ kết quả script, không làm tròn hay bỏ bớt dòng.
- Nhắc việc là nhắc, không thay lãnh đạo phê bình người chậm.

## Bước tiếp theo

→ `hcvp-luu-tru-ho-so` để lập hồ sơ cho văn bản đã xử lý xong. → `hcvp-bao-cao-hanh-chinh` để đưa số liệu vào báo cáo tuần.

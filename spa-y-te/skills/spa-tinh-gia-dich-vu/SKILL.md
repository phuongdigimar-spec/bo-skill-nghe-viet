---
name: spa-tinh-gia-dich-vu
description: Tính giá vốn và giá bán có lãi cho dịch vụ spa, thẩm mỹ, phòng khám, YHCT/dưỡng sinh, cộng đủ nhân công theo phút, vật tư, khấu hao máy, giường, mặt bằng và chi phí chung theo giờ, hoa hồng KTV, phí cà thẻ, thuế. Tính được giá hòa vốn, giá theo % lãi mong muốn, lãi sau giảm giá, lãi của gói liệu trình và thẻ trả trước có tặng buổi. Dùng khi hỏi "dịch vụ này bán bao nhiêu thì lời", "gói 10 tặng 2 có lỗ không", "giảm 30% còn lãi không", "giá vốn 1 lượt massage là bao nhiêu", "máy 300 triệu bao lâu hoàn vốn".
---

# Tính giá dịch vụ có lãi

Nhiều cơ sở đặt giá bằng cách nhìn đối thủ, rồi bán gói tặng buổi tới mức lỗ mà không biết. Lý do là chi phí lớn nhất trong ngành dịch vụ không nằm ở vật tư, mà ở **thời gian**: phút của KTV, giờ của giường, giờ của máy. Skill này quy hết về một lượt dịch vụ.

## Bước 1: Gom chi phí

Hỏi những khoản còn thiếu. Khoản nào người dùng không biết thì ghi giả định rõ ràng (xem `spa-chong-bia-thong-tin`).

| Nhóm | Khoản | Đơn vị |
|---|---|---|
| Thời gian | Phút làm dịch vụ, phút chuẩn bị + dọn giường + vệ sinh | phút/lượt |
| Nhân công | Lương cứng + phụ cấp + bảo hiểm của KTV, số giờ công được trả | đ/tháng, giờ/tháng |
| Vật tư | Mỹ phẩm, tinh dầu, thảo dược, khăn (tiền giặt), đồ dùng một lần | đ/lượt |
| Máy | Giá máy, số tháng khấu hao, bảo trì/đầu tip mỗi tháng, giờ máy chạy mỗi tháng | đ, tháng, giờ |
| Mặt bằng & chung | Thuê nhà, điện nước, lương lễ tân/quản lý, phần mềm, marketing cố định | đ/tháng |
| Giường | Giá giường + trang bị phòng, số tháng khấu hao, số giường | đ, tháng |
| Công suất | Giờ mở cửa/tháng, % giờ giường có khách | giờ, % |
| Theo % giá | Hoa hồng tour/tư vấn, phí cà thẻ, thuế theo doanh thu (hỏi cơ sở đang áp dụng mức nào) | % |

## Bước 2: Tính bằng script

Script chỉ dùng thư viện chuẩn của Python:

```bash
python scripts/tinh_gia_dich_vu.py --phut 60 --phut-chuan-bi 15 --luong-ktv 9000000 --gio-cong 200 --vat-tu 45000 --mat-bang 30000000 --so-giuong 5 --gio-mo-cua 330 --cong-suat 55 --hoa-hong 10 --phi-the 1.5 --lai-muc-tieu 35
```

- `--lai-muc-tieu`: tính giá cần đặt. `--gia-ban`: tính lãi của một mức giá. `--giam-gia`: lãi sau giảm.
- Gói/thẻ trả trước: thêm `--gia-ban <giá lẻ> --goi-so-buoi 10 --goi-giam 20 --goi-tang 1`.
- Dịch vụ có máy: thêm `--may-gia --may-thang --may-bao-tri --may-gio-thang`.
- `--json` để lấy kết quả dạng máy đọc.

Công thức tính tay nếu không chạy được script:
```
Nhân công/lượt = Lương tháng ÷ giờ công × (phút làm + phút dọn) ÷ 60
Máy/lượt = (Giá máy ÷ tháng khấu hao + bảo trì tháng) ÷ giờ máy chạy × phút làm ÷ 60
Chung/lượt = (Mặt bằng tháng + khấu hao giường) ÷ (giờ mở cửa × số giường × công suất) × phút chiếm giường ÷ 60
Giá vốn = Nhân công + Vật tư + Máy + Chung
Giá hòa vốn = Giá vốn ÷ (1 − % hoa hồng − % phí thẻ − % thuế)
Giá đề xuất = Giá vốn ÷ (1 − tổng % trên − % lãi mục tiêu)
```

## Bước 3: Trình bày

1. **Bảng giá vốn** từng khoản, ghi nguồn hoặc nhãn giả định.
2. **Ba mức giá**: hòa vốn, đề xuất, giá niêm yết gợi ý.
3. **Gói/thẻ**: giá thực mỗi buổi, lãi cả gói, cảnh báo nếu lỗ.
4. **Độ nhạy**: lãi thay đổi ra sao nếu công suất giường giảm còn 35%, hoặc hoa hồng tăng 5%.

## Lưu ý về thẻ trả trước

Tiền thẻ thu trước là **khoản nợ dịch vụ** với khách, chưa phải lãi. Nhắc người dùng theo dõi số buổi còn lại, đặt thời hạn và chính sách bảo lưu rõ ràng, ghi trên hợp đồng/phiếu. Không nâng giá lẻ khống để gói trông giảm sâu.

## Bước tiếp theo

→ `spa-khuyen-mai-the-thanh-vien` để thiết kế ưu đãi trong biên lãi vừa tính, hoặc `spa-thiet-ke-menu-lieu-trinh` để cập nhật menu.

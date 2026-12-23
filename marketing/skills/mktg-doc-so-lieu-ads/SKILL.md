---
name: mktg-doc-so-lieu-ads
description: 'Đọc và chẩn đoán số liệu quảng cáo từ file xuất hoặc ảnh chụp Ads Manager (Meta, TikTok, Google…): tính CPM, CTR, CPC, CVR, CPA, ROAS, tần suất, ngưỡng ROAS/CPA hòa vốn (kèm script Python), tìm điểm nghẽn trong phễu, đề xuất tắt/giữ/tăng ngân sách. So với ngưỡng hòa vốn và lịch sử của chính tài khoản, không bịa benchmark ngành. Dùng khi người dùng nói "ads đắt quá", "chạy không ra đơn", "đọc số liệu quảng cáo", "ROAS thế này ổn không", "nên tắt nhóm nào", "CPM tăng", "phân tích file ads".'
---

# Đọc số liệu quảng cáo

Câu hỏi đúng không phải "CTR này cao hay thấp so với ngành", mà là **"chiến dịch này có lãi không, và nghẽn ở khâu nào"**. Vì vậy mọi đánh giá so với ngưỡng hòa vốn và số liệu lịch sử của chính tài khoản.

## Bước 1: Đọc và chuẩn hóa dữ liệu

- Hỏi kỳ báo cáo, nền tảng, cấp dữ liệu (chiến dịch, nhóm, quảng cáo), loại chuyển đổi đang đếm, cửa sổ ghi nhận.
- Lập bảng ánh xạ cột từ file xuất sang tên chuẩn: `ten, chi_phi, hien_thi, click, chuyen_doi, doanh_thu, tiep_can`. Ghi rõ "click" là loại nào (click liên kết hay mọi click), vì CTR và CPC thay đổi theo định nghĩa.
- Hỏi biên lợi nhuận gộp trước chi phí ads (%). Không có thì không kết luận lãi/lỗ, chỉ mô tả chỉ số.

## Bước 2: Tính chỉ số

```bash
python scripts/chi_so_ads.py --csv ads.csv --bien-loi-nhuan 35
python scripts/chi_so_ads.py --chi-phi 5000000 --hien-thi 420000 --click 6300 --chuyen-doi 95 --doanh-thu 31000000 --bien-loi-nhuan 35
```

Thêm `--json` để lấy kết quả máy đọc. Công thức: CPM = chi phí × 1000 ÷ hiển thị; CTR = click ÷ hiển thị; CPC = chi phí ÷ click; CVR = chuyển đổi ÷ click; CPA = chi phí ÷ chuyển đổi; ROAS = doanh thu ÷ chi phí; ROAS hòa vốn = 1 ÷ biên lợi nhuận; CPA hòa vốn = giá trị đơn × biên lợi nhuận.

## Bước 3: Chẩn đoán theo phễu

| Dấu hiệu (so với kỳ trước hoặc nhóm khác) | Thường nghẽn ở | Hướng kiểm tra |
|---|---|---|
| CPM tăng, CTR không đổi | Phân phối, cạnh tranh, tệp hẹp | Mở rộng tệp, thời điểm mùa cao điểm |
| CTR thấp | Creative, thông điệp, sai tệp | Thử hook/góc mới |
| CTR ổn, CVR thấp | Trang đích, ưu đãi, giá, tốc độ tải, đo lường | `mktg-landing-page`, kiểm tra sự kiện chuyển đổi |
| Tần suất cao, CTR giảm dần | Mỏi quảng cáo | Thay creative, mở rộng tệp |
| ROAS nền tảng khác xa doanh thu thực | Cách ghi nhận khác nhau | Đối chiếu với đơn hàng thực tế, UTM |

Nhóm có ít chuyển đổi (vài đơn) thì kết luận rất dễ sai. Nói rõ dữ liệu chưa đủ, đề xuất chạy thêm thay vì tắt vội.

## Kết quả trả về

```
## Phạm vi dữ liệu & định nghĩa (kỳ, cấp, loại click, loại chuyển đổi)
## Tổng quan: chi phí, doanh thu, ROAS so với ROAS hòa vốn
## Bảng chỉ số theo chiến dịch/nhóm/quảng cáo
## Điểm nghẽn chính (mỗi ý kèm số liệu)
## Đề xuất: Tắt / Giữ / Tăng ngân sách / Thử mới (lý do, mức thay đổi)
## Ghi chú dữ liệu & giả định
```

## Nguyên tắc

- Không bịa benchmark. Người dùng hỏi "ngành trung bình bao nhiêu" thì giải thích vì sao không nên dựa vào đó, và chỉ đưa con số khi họ cung cấp nguồn.
- Tách rõ số nền tảng báo cáo với số đơn thực tế.

## Bước tiếp theo

→ `mktg-ab-test` để kiểm định khác biệt giữa các mẫu. → `mktg-chien-dich-quang-cao` để làm creative mới. → `mktg-bao-cao-hieu-qua` để đưa vào báo cáo tháng.

---
name: baohiem-phan-tich-nhu-cau-bao-ve
description: 'Phân tích nhu cầu bảo vệ và khoảng trống tài chính của khách theo các giả định khách đồng ý: chi tiêu gia đình cần duy trì, nợ, học phí con, tài sản sẵn có, bảo hiểm đang có, chi phí điều trị bệnh hiểm nghèo, phí so với thu nhập. Có script Python tính tự động. Dùng khi người dùng nói "khách nên mua mệnh giá bao nhiêu", "tính khoảng trống bảo vệ", "gia đình này cần bảo hiểm bao nhiêu là đủ", "khách có 2 con, nợ nhà 1 tỷ", "phí 30 triệu một năm có quá sức không".'
---

# Phân tích nhu cầu bảo vệ

Bán theo mệnh giá "cho đẹp" hoặc theo số phí khách muốn bỏ ra thường dẫn tới hai cái sai: bảo vệ quá ít so với rủi ro thật, hoặc phí quá sức nên khách bỏ giữa chừng. Phân tích khoảng trống giúp khách tự thấy con số, rồi tự quyết.

## Bước 1: Hỏi đầu vào

Mọi con số do khách đưa hoặc khách đồng ý. Con số nào là ước tính thì ghi rõ (xem `baohiem-chong-bia-so-lieu`).

| Nhóm | Câu hỏi |
|---|---|
| Thu nhập | Thu nhập năm của người trụ cột, có ổn định không |
| Chi tiêu | Chi tiêu gia đình mỗi năm cần giữ, cần giữ bao nhiêu năm (đến khi con tự lập?) |
| Nợ | Dư nợ nhà, xe, vay kinh doanh còn lại |
| Mục tiêu | Học phí con dự kiến, phụng dưỡng cha mẹ, chi phí hậu sự |
| Đã có | Tiết kiệm, tài sản gia đình sẽ dùng được, bảo hiểm đang có (kể cả bảo hiểm nhóm của công ty) |
| Sức khỏe | Chi phí điều trị bệnh hiểm nghèo khách muốn dự phòng, số năm có thể phải nghỉ làm |
| Ngân sách | Phí khách sẵn sàng đóng mỗi năm, ngưỡng % thu nhập khách tự thấy thoải mái |

Lạm phát và lãi suất chiết khấu: để 0 nếu khách muốn đơn giản. Nếu dùng, ghi là giả định và chạy thêm phương án khác để khách thấy độ nhạy.

## Bước 2: Tính bằng script

```bash
python scripts/khoang_trong.py --mau
python scripts/khoang_trong.py --thu-nhap-nam 360000000 --chi-tieu-nam 180000000 --so-nam 15 --no-con-lai 800000000 --quy-hoc-phi 600000000 --tai-san-san-co 300000000 --bh-tu-vong-hien-co 500000000 --chi-phi-dieu-tri 500000000 --so-nam-nghi-benh 2 --phi-du-kien 30000000 --nguong-phi-pct 10
```

Thêm `--json` khi cần dữ liệu máy đọc. Không chạy được script thì tính tay:

```
Nhu cầu tử vong/TTTBVV = chi tiêu năm × số năm + nợ + học phí + chi phí khác
Khoảng trống = nhu cầu − tài sản sẵn có − bảo hiểm đang có
Nhu cầu bệnh hiểm nghèo = chi phí điều trị + thu nhập năm × số năm nghỉ
Phí/thu nhập = phí năm ÷ thu nhập năm × 100%
```

## Bước 3: Trình bày cho khách

```markdown
## Bức tranh bảo vệ của gia đình anh/chị <tên viết tắt>
| Rủi ro | Cần có | Đã có | Khoảng trống |
|---|---|---|---|
| Tử vong / thương tật toàn bộ | | | |
| Bệnh hiểm nghèo | | | |
Giả định đã dùng: ...
Ngân sách phí: ... (= ...% thu nhập)
Thứ tự ưu tiên gợi ý: ...
```

## Nguyên tắc

- Khoảng trống là con số tham khảo, không phải mệnh giá bắt buộc phải mua. Khách có thể lấp dần.
- Ưu tiên bảo vệ người trụ cột trước, rồi mới đến sản phẩm tích lũy.
- Ngân sách phí phải bền vững trong cả thời hạn đóng phí. Phí vượt ngưỡng khách đặt thì giảm mệnh giá hoặc chọn phương án khác, không ép.
- Không gắn kết quả với một sản phẩm cụ thể ở bước này.

## Bước tiếp theo

→ `baohiem-so-sanh-phuong-an` để đưa ra 2–3 phương án lấp khoảng trống trong danh mục được phép tư vấn.

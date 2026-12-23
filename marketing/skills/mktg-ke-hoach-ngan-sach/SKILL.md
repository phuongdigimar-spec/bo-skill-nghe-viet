---
name: mktg-ke-hoach-ngan-sach
description: 'Lập kế hoạch marketing và ngân sách cho tháng, quý, chiến dịch hoặc ra mắt sản phẩm: mục tiêu đo được, phễu, kênh, thông điệp, mốc thời gian, phân bổ ngân sách, tính ngược từ doanh thu mục tiêu ra số đơn, click và tiền quảng cáo (kèm script Python, có 3 kịch bản). Dùng khi người dùng nói "lên kế hoạch marketing", "plan quý sau", "chiến dịch ra mắt", "có 50 triệu nên chia thế nào", "muốn đạt doanh thu X cần chạy bao nhiêu tiền ads", "làm proposal cho khách", "phân bổ ngân sách kênh".'
---

# Kế hoạch và ngân sách marketing

Một kế hoạch tốt trả lời được: **đạt gì, cho ai, nói gì, ở đâu, tốn bao nhiêu, đo thế nào**. Ngân sách nên được tính từ mục tiêu và số liệu thật, không chia theo cảm tính.

## Đầu vào

- `ho-so-thuong-hieu.md`, kết quả nghiên cứu khách hàng/đối thủ nếu có.
- Mục tiêu kinh doanh của kỳ (doanh thu, số khách mới, số lead, nhận biết) và thời gian.
- Ngân sách trần (nếu có), nhân lực, tài sản đang có.
- Số liệu lịch sử: giá trị đơn trung bình, tỷ lệ chuyển đổi, CPC/CPM, biên lợi nhuận. Thiếu số nào thì dùng giả định và ghi rõ, đề xuất chạy thử nhỏ để lấy số thật trước khi dồn tiền.

## Bước 1: Chốt mục tiêu và phễu

Chuyển mục tiêu kinh doanh thành mục tiêu marketing đo được cho từng tầng phễu: nhận biết, cân nhắc, chuyển đổi, giữ chân. Mỗi tầng chọn 1–2 chỉ số chính.

## Bước 2: Tính ngược ngân sách

Dùng script đi kèm (chỉ cần Python, không cài thêm gì):

```bash
python scripts/ngan_sach.py --doanh-thu-muc-tieu 300000000 --gia-tri-don 450000 --cvr 1.8 --cpc 3500 --ty-le-tu-ads 60 --bien-loi-nhuan 40 --so-ngay 30
```

- Dùng `--cpm` và `--ctr` thay cho `--cpc` nếu tính theo hiển thị.
- `--bien-dong 30` (mặc định) tạo kịch bản xấu/tốt với CVR lệch 30%.
- `--json` để lấy kết quả dạng máy đọc.

Công thức tính tay: Đơn cần = Doanh thu từ ads ÷ Giá trị đơn. Click cần = Đơn ÷ CVR. Ngân sách = Click × CPC. ROAS hòa vốn = 1 ÷ biên lợi nhuận. Nếu kịch bản cơ sở đã lỗ, nói thẳng: mục tiêu chưa khả thi với giả định này, rồi nêu cách xử lý (tăng giá trị đơn, cải thiện CVR qua landing page, tăng tỷ lệ mua lại, giảm mục tiêu).

## Bước 3: Phân bổ kênh và lịch

Phân bổ ngân sách theo vai trò kênh trong phễu, chừa 10–20% để thử nghiệm và dự phòng. Tỷ lệ này là gợi ý xuất phát, điều chỉnh theo số liệu thật sau 1–2 tuần. Lên mốc thời gian ngược từ ngày ra mắt hoặc ngày cao điểm.

## Kết quả trả về

```
# Kế hoạch marketing <kỳ/chiến dịch>
## Mục tiêu (kinh doanh → marketing, đo bằng gì)
## Khách hàng mục tiêu & insight chính
## Thông điệp chính và ưu đãi
## Kênh & vai trò trong phễu
| Kênh | Tầng phễu | Nội dung chính | Ngân sách | Chỉ số theo dõi |
## Tính ngược ngân sách (3 kịch bản, ghi rõ giả định)
## Lịch triển khai (tuần/mốc, ai phụ trách)
## Rủi ro & phương án dự phòng
## Giả định cần xác nhận
```

## Nguyên tắc

- Không lấy CPC, CVR, ROAS "trung bình ngành" theo trí nhớ để lập kế hoạch. Dùng số của chính thương hiệu, hoặc ghi rõ giả định và kế hoạch đo lại.
- Không hứa doanh thu. Trình bày theo khoảng kịch bản.
- Proposal cho khách agency: tách rõ phí dịch vụ và ngân sách quảng cáo.

## Bước tiếp theo

→ `mktg-lich-noi-dung` để triển khai nội dung. → `mktg-chien-dich-quang-cao` để dựng cấu trúc ads. → `mktg-landing-page` nếu chưa có trang đích.

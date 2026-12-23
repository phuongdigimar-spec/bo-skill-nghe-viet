# Bộ skill Du lịch - Khách sạn (tiếng Việt)

18 skill cho Claude, dùng cho công ty lữ hành, hướng dẫn viên, khách sạn, homestay, resort. Phủ các vị trí sales tour, điều hành, hướng dẫn viên, lễ tân, buồng phòng và quản lý doanh thu phòng. Không gắn với phần mềm, OTA hay điểm đến cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `dulich-bat-dau` | Lập hồ sơ đơn vị một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `dulich-chong-bia-thong-tin` | Giá, giờ, visa, thông tin điểm đến có nguồn và ngày kiểm |
| | `dulich-bao-mat-du-lieu-khach` | Hộ chiếu, danh sách đoàn, số phòng, thông tin sức khỏe |
| | `dulich-cam-ket-an-toan-doan` | Gác cổng: chỉ hứa điều đã xác nhận, rà rủi ro an toàn đoàn |
| Lữ hành | `dulich-thiet-ke-lich-trinh` | Lịch trình có nhịp, dự phòng thời tiết, bao gồm và không bao gồm |
| | `dulich-bao-gia-tour` | Giá theo đầu khách, khách miễn phí, nhiều quy mô đoàn (kèm script Python) |
| | `dulich-tu-van-chot-tour` | Khai thác nhu cầu, xử lý phản đối, follow-up, xác nhận đặt chỗ |
| | `dulich-dieu-hanh-tour` | Đặt dịch vụ, theo dõi xác nhận, checklist khởi hành, quyết toán |
| | `dulich-huong-dan-vien` | Bài thuyết minh có nguồn, chào đoàn, điểm danh, nhật ký tour |
| | `dulich-xu-ly-su-co-doan` | Hủy chuyến, ốm, lạc đoàn, mất giấy tờ, overbook, thời tiết |
| Lưu trú | `dulich-le-tan-dat-phong` | Đặt phòng, email xác nhận, nhận và trả phòng, giao ca |
| | `dulich-buong-phong` | Checklist dọn phòng, tình trạng phòng, đồ thất lạc, đồ vải |
| | `dulich-doanh-thu-phong` | Công suất, ADR, RevPAR, kịch bản giá (kèm script Python) |
| | `dulich-kenh-ota` | Mô tả đúng sự thật, chính sách hủy, đồng bộ kênh, tiền thực nhận |
| Khách hàng | `dulich-tra-loi-danh-gia` | Trả lời review đa ngôn ngữ, phân tích review hàng loạt |
| | `dulich-khieu-nai-hoan-tien` | Đối chiếu cam kết, tính tiền hoàn, thư trả lời |
| | `dulich-noi-dung-quang-ba` | Lịch đăng theo mùa, video ngắn, email khách cũ, viết đúng sự thật |
| Số liệu | `dulich-bao-cao-van-hanh` | Báo cáo tour và lưu trú, kênh, review, việc kỳ tới |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-du-lich-khach-san --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/dulich-bao-gia-tour/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Script đi kèm

Chỉ cần Python 3, không cài thêm thư viện. File mẫu là dữ liệu giả để thử, không phải giá thị trường.

```bash
# Báo giá tour
python dulich-bao-gia-tour/scripts/bao_gia_tour.py --tao-mau ha_long.csv
python dulich-bao-gia-tour/scripts/bao_gia_tour.py --chi-phi ha_long.csv --so-khach 15,20,25 --loi-nhuan 15

# Công suất phòng, ADR, RevPAR
python dulich-doanh-thu-phong/scripts/chi_so_phong.py --tao-mau tuan.csv
python dulich-doanh-thu-phong/scripts/chi_so_phong.py --file tuan.csv --thu-gia 950000 --thu-cong-suat 70
```

Thêm `--help` để xem đủ tùy chọn.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Lên lịch trình Đà Lạt 3 ngày 2 đêm cho đoàn công ty 40 người, có vài người lớn tuổi"
- "Báo giá tour Hạ Long 2 ngày cho đoàn 15, 20 và 25 khách, trưởng đoàn đi miễn phí"
- "Đây là file doanh thu phòng tháng 10, tính công suất, ADR, RevPAR giúp mình"
- "Khách review 2 sao vì phòng có mùi ẩm, trả lời bằng tiếng Anh"
- "Chuyến bay của đoàn bị hủy, giờ làm gì trước?"
- "Rà lại chương trình tour này trước khi gửi khách"

Lần đầu nên nói "bắt đầu với bộ skill du lịch" để Claude lập `ho-so-don-vi.md`. Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa giá dịch vụ, giờ bay, quy định visa, hạng sao, review. Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Chỉ hứa với khách điều đã có xác nhận của nhà cung cấp. An toàn đoàn khách đi trước lịch trình.
- Quy định về lữ hành, lưu trú, nhập cảnh, thuế chỉ nêu chung, luôn nhắc kiểm tra văn bản hiện hành.
- Bảo vệ giấy tờ và dữ liệu cá nhân của khách.

> Các skill hỗ trợ soạn thảo, tính toán và phân tích, không thay thế luật sư, kế toán, cơ quan lãnh sự, cơ quan y tế hay lực lượng cứu hộ. Người điều hành, quản lý khách sạn chịu trách nhiệm quyết định cuối cùng. Quy định và thông tin điểm đến thay đổi theo thời gian, hãy kiểm tra thông tin hiện hành trước khi áp dụng.

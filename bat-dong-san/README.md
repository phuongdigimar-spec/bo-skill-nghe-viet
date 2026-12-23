# Bộ skill Bất động sản (tiếng Việt)

19 skill cho Claude, dùng cho môi giới tự do, nhân viên sàn giao dịch, sales dự án và chủ nhà cho thuê. Không gắn với sàn, dự án hay nền tảng đăng tin cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `bds-bat-dau` | Lập hồ sơ làm việc một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `bds-chong-bia-so-lieu` | Giá, diện tích, quy hoạch, lãi suất đều có nguồn, giả định ghi rõ |
| | `bds-bao-mat-khach-hang` | Che CCCD, sổ, số điện thoại, thông tin tài chính của chủ nhà và khách |
| Gác cổng | `bds-kiem-tra-phap-ly` | Checklist pháp lý nhà đất, đèn tín hiệu dừng/làm rõ/tiếp tục |
| | `bds-tin-dang-trung-thuc` | Rà tin đăng: không hứa lợi nhuận, quy hoạch phải có nguồn |
| Nguồn hàng | `bds-nhan-nguon-hang` | Gặp chủ nhà, phiếu căn tách phần công khai và nội bộ, thỏa thuận môi giới |
| | `bds-dinh-gia-so-sanh` | Khoảng giá chào hoặc giá thuê từ căn so sánh, có lập luận |
| | `bds-viet-tin-dang` | Tin đăng theo từng kênh, gợi ý ảnh cần chụp |
| Khách hàng | `bds-tu-van-khach-mua` | Lọc nhu cầu, chọn 3 đến 5 căn, bảng so sánh |
| | `bds-phuong-an-vay-mua-nha` | Lịch trả nợ dư nợ giảm dần, lãi thả nổi theo kịch bản (kèm script Python) |
| | `bds-kich-ban-goi-cham-khach` | Kịch bản gọi, tin nhắn, lịch chạm khách theo mức độ nóng |
| | `bds-xu-ly-tu-choi` | Trả lời các phản đối thường gặp bằng dữ kiện |
| | `bds-dan-khach-xem-nha` | Lịch xem, điểm cần chỉ, phiếu phản hồi sau xem |
| Giao dịch | `bds-dam-phan-dat-coc` | Khoảng thương lượng, điều khoản trước khi cọc, mốc giao dịch |
| | `bds-xu-ly-khieu-nai-tranh-chap` | Dòng thời gian, chứng cứ, phương án, thư phản hồi |
| Cho thuê | `bds-cho-thue-van-hanh` | Hợp đồng thuê, bàn giao, thu tiền, trả phòng, hoàn cọc |
| Dự án | `bds-sales-du-an` | Một trang dự án, tính giá theo chính sách, FAQ có nguồn |
| Nội dung & số liệu | `bds-noi-dung-mang-xa-hoi` | Lịch đăng, kịch bản video tour căn, bài kiến thức |
| | `bds-bao-cao-hieu-suat` | Phễu khách, giỏ hàng, kênh, tỷ lệ lấp đầy |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-bat-dong-san --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/bds-kiem-tra-phap-ly/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Script `bds-phuong-an-vay-mua-nha/scripts/vay_mua_nha.py` chỉ cần Python 3, không cài thêm thư viện. Chạy `python vay_mua_nha.py --mau` để xem lệnh mẫu.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Vừa nhận căn nhà phố 4x16 hẻm xe hơi, lập phiếu căn và viết tin đăng giúp"
- "Sổ đang thế chấp ngân hàng thì có nhận cọc được không, cần kiểm tra gì"
- "Khách vay 2,5 tỷ trong 20 năm, ưu đãi 2 năm, hết ưu đãi lãi lên thì mỗi tháng trả bao nhiêu"
- "Tin này ghi sắp có metro, sinh lời cao, sửa lại cho đúng"
- "Có dãy trọ 12 phòng, soạn biên bản bàn giao và bảng theo dõi tiền nhà"

Lần đầu nên nói "bắt đầu với bộ skill bất động sản" để Claude lập `ho-so-bds.md` (vai trò, khu vực, loại sản phẩm, khách chính, giọng văn). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa giá, diện tích, quy hoạch, tiến độ, lãi suất. Thiếu thì hỏi lại hoặc ghi cần xác nhận.
- Không hứa lợi nhuận, không cam kết tăng giá, không tung tin quy hoạch không có nguồn chính thức.
- Bảo vệ giấy tờ và thông tin cá nhân của chủ nhà, khách hàng, người thuê.
- Quy định pháp luật chỉ nêu ở mức chung, luôn nhắc kiểm tra văn bản hiện hành.

> Các skill hỗ trợ soạn thảo, tính toán và rà soát. Không thay thế công chứng viên, luật sư, thẩm định viên về giá, cán bộ tín dụng hay cơ quan đăng ký đất đai. Không phải tư vấn đầu tư hay tư vấn tài chính. Người dùng và các bên giao dịch tự quyết định và chịu trách nhiệm cuối cùng.

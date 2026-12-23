# Bộ skill Marketing - Content (tiếng Việt)

20 skill cho Claude, dùng cho người làm marketing in-house, agency, freelancer và chủ doanh nghiệp nhỏ tự làm marketing. Không gắn với ngành hay thương hiệu nào: bán lẻ, F&B, dịch vụ, giáo dục, B2B, mỹ phẩm, bất động sản…

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `mktg-bat-dau` | Lập hồ sơ thương hiệu một lần, chọn chuỗi skill phù hợp |
| Nền (dùng chung) | `mktg-chong-bia-so-lieu` | Mọi con số, benchmark, lời khen đều có nguồn, giả định ghi rõ |
| | `mktg-soat-noi-dung-quang-cao` | Soát claim, so sánh, ngành có điều kiện, bản quyền hình/nhạc, KOL ghi rõ hợp tác |
| Hiểu thị trường | `mktg-nghien-cuu-khach-hang` | Chân dung khách, insight, ngôn ngữ khách, bộ câu hỏi khảo sát |
| | `mktg-phan-tich-doi-thu` | Bảng so sánh, thông điệp, quảng cáo đối thủ, khoảng trống |
| | `mktg-lang-nghe-mang-xa-hoi` | Phân loại bình luận/review, cảm xúc, cảnh báo sớm, mẫu phản hồi |
| Chiến lược | `mktg-giong-thuong-hieu` | Brand voice, thông điệp cốt lõi, câu mẫu đúng/sai |
| | `mktg-ke-hoach-ngan-sach` | Kế hoạch marketing, phân bổ kênh, tính ngược ngân sách (kèm script Python) |
| Nội dung | `mktg-lich-noi-dung` | Lịch đăng đa kênh theo trụ cột và năng lực sản xuất |
| | `mktg-bai-mang-xa-hoi` | Bài Facebook, Instagram, TikTok, LinkedIn, Zalo OA, carousel |
| | `mktg-kich-ban-video` | Kịch bản video ngắn, quảng cáo, talking-head, hook, phân cảnh |
| | `mktg-bai-seo` | Ý định tìm kiếm, dàn ý, bài blog, meta, liên kết nội bộ |
| | `mktg-email-marketing` | Email đơn lẻ và chuỗi tự động, tiêu đề, phân nhóm |
| Quảng cáo & chuyển đổi | `mktg-chien-dich-quang-cao` | Cấu trúc chiến dịch, tệp, kế hoạch thử nghiệm, copy theo góc |
| | `mktg-doc-so-lieu-ads` | CPM, CTR, CPC, CVR, CPA, ROAS, ngưỡng hòa vốn (kèm script Python) |
| | `mktg-landing-page` | Bố cục và nội dung trang đích, rà soát trang không chuyển đổi |
| | `mktg-ab-test` | Giả thuyết, cỡ mẫu, kiểm định kết quả (kèm script Python) |
| Phối hợp | `mktg-brief-kol-koc` | Chọn KOL/KOC, brief, quyền sử dụng, đo hiệu quả |
| | `mktg-brief-thiet-ke` | Brief cho designer, editor, quay chụp, cách góp ý |
| Đo lường | `mktg-bao-cao-hieu-qua` | Báo cáo tuần/tháng/chiến dịch cho sếp hoặc khách agency |

## Script đi kèm

Chỉ cần Python 3.8 trở lên, không cài thêm thư viện:

- `mktg-ke-hoach-ngan-sach/scripts/ngan_sach.py`: từ doanh thu mục tiêu ra số đơn, click, ngân sách, 3 kịch bản.
- `mktg-doc-so-lieu-ads/scripts/chi_so_ads.py`: chỉ số quảng cáo từ một dòng hoặc file CSV, so với ROAS/CPA hòa vốn.
- `mktg-ab-test/scripts/ab_test.py`: ước cỡ mẫu và kiểm định kết quả A/B cho tỷ lệ.

Chạy với `--help` để xem đầy đủ tham số.

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-marketing --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng có dạng `.claude/skills/mktg-bat-dau/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Tháng 12 có 60 triệu, muốn đạt 400 triệu doanh thu, giá trị đơn khoảng 550k, chạy ads cần bao nhiêu?"
- "Lên lịch nội dung tháng này cho fanpage và TikTok của quán cà phê"
- "Đây là file xuất Ads Manager tuần trước, nhóm nào nên tắt?"
- "Viết brief cho 5 KOC review khóa học tiếng Anh"
- "Soát giúp bài quảng cáo serum này trước khi chạy"

Lần đầu nên nói "bắt đầu với bộ skill marketing" để Claude lập `ho-so-thuong-hieu.md`. Làm agency có nhiều khách thì mỗi khách một file `ho-so-thuong-hieu-<ten-khach>.md`. Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa số liệu, benchmark ngành, review hay lời chứng thực. Thiếu thì hỏi lại, hoặc ghi rõ là giả định.
- Không hứa kết quả: lượt xem, doanh số, thứ hạng tìm kiếm.
- Quy định pháp luật chỉ nêu ở mức chung. Luôn kiểm tra văn bản hiện hành và chính sách nền tảng.
- Bảo vệ dữ liệu cá nhân của khách hàng, người tham gia khảo sát, KOL.
- Tôn trọng bản quyền hình ảnh, nhạc, font và nội dung của người khác.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế tư vấn pháp lý. Chính sách nền tảng quảng cáo và quy định pháp luật thay đổi theo thời gian. Hãy kiểm tra thông tin hiện hành trước khi áp dụng.

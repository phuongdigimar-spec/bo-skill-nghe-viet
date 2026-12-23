# Bộ skill Bán hàng online (tiếng Việt)

18 skill cho Claude, dùng được cho mọi shop bán online ở mọi ngành hàng (thời trang, mỹ phẩm, gia dụng, điện thoại, thực phẩm, handmade…), trên mọi kênh (Shopee, TikTok Shop, Lazada, Facebook, Zalo, website).

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `shop-bat-dau` | Lập hồ sơ shop một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `shop-chong-bia-so-lieu` | Mọi con số đều có nguồn, giả định ghi rõ |
| | `shop-bao-mat-khach-hang` | Che SĐT, địa chỉ, tên khách. Đăng feedback an toàn |
| Sản phẩm & giá | `shop-nghien-cuu-doi-thu` | Bảng đối thủ, khách khen/chê, khoảng giá, hướng khác biệt |
| | `shop-tinh-gia-ban` | Giá hòa vốn, giá đề xuất, lãi sau giảm giá (kèm script Python) |
| | `shop-viet-listing` | Tiêu đề SEO, mô tả, FAQ, gợi ý ảnh, theo từng kênh |
| | `shop-soat-noi-dung-quang-cao` | Rà từ ngữ dễ vi phạm, đề xuất câu thay thế |
| | `shop-thiet-ke-khuyen-mai` | Voucher, combo, flash sale có tính lãi |
| Nội dung & bán | `shop-ke-hoach-noi-dung` | Lịch đăng tuần/tháng theo dịp bán |
| | `shop-kich-ban-video-ngan` | Kịch bản 15–60s, hook, phân cảnh |
| | `shop-kich-ban-livestream` | Dòng thời gian live, thứ tự sản phẩm, trả lời bình luận |
| | `shop-chot-don-inbox` | Tư vấn, xử lý phản đối, chốt đơn, follow-up |
| Khách hàng | `shop-tra-loi-danh-gia` | Trả lời review tốt/xấu, xử lý hàng loạt |
| | `shop-cham-soc-sau-ban` | Chuỗi chăm sóc, xin đánh giá, nhắc mua lại |
| | `shop-xu-ly-doi-tra-khieu-nai` | Đổi trả, hoàn tiền, bom hàng, khiếu nại lên sàn |
| Vận hành & số liệu | `shop-bao-cao-doanh-so` | Báo cáo tuần/tháng từ file xuất đơn |
| | `shop-phan-tich-don-huy-hoan` | Tìm nguyên nhân hủy/hoàn, tính tiền mất |
| | `shop-ke-hoach-nhap-hang` | Tốc độ bán, điểm đặt lại, lượng nên nhập |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-ban-hang-online --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/shop-tinh-gia-ban/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), tải lên từng file `.skill` trong thư mục `dong-goi/`, hoặc nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Shop mình bán son, giá nhập 85k, phí sàn khoảng 15%, bán bao nhiêu thì lãi 20%?"
- "Viết listing Shopee cho bình giữ nhiệt 500ml inox 304"
- "Đây là file đơn hàng tháng 10, làm báo cáo giúp mình"
- "Khách đánh giá 1 sao vì giao thiếu hàng, trả lời sao?"

Lần đầu nên nói "bắt đầu với bộ skill bán hàng" để Claude lập `ho-so-shop.md` (sản phẩm, khách hàng, giọng văn, chính sách). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa số liệu, phí sàn, review. Thiếu thì hỏi lại, hoặc ghi rõ là giả định.
- Không hứa thay shop những chính sách mà shop không có.
- Bảo vệ thông tin cá nhân của khách.
- Viết đúng sự thật mà vẫn bán được hàng.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế tư vấn pháp lý hay thuế. Phí sàn, chính sách sàn và quy định quảng cáo thay đổi theo thời gian. Hãy kiểm tra thông tin hiện hành trước khi áp dụng.

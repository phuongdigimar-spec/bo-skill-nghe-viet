# Bộ skill Spa - Thẩm mỹ - Phòng khám - Dưỡng sinh (tiếng Việt)

19 skill cho Claude, dùng cho chủ spa, quản lý, lễ tân, kỹ thuật viên, phòng khám tư, phòng khám y học cổ truyền và cơ sở dưỡng sinh. Không gắn với thương hiệu nào, dùng được cho mọi quy mô.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `spa-bat-dau` | Lập hồ sơ cơ sở một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `spa-gioi-han-chuyen-mon` | Không chẩn đoán, không kê đơn, biết khi nào chuyển khám |
| | `spa-bao-mat-khach-hang` | Dữ liệu sức khỏe là dữ liệu nhạy cảm. Ảnh trước/sau phải có đồng ý |
| | `spa-chong-bia-thong-tin` | Không bịa số liệu, công dụng, đánh giá, danh xưng |
| Dịch vụ & giá | `spa-thiet-ke-menu-lieu-trinh` | Menu dễ hiểu, gói liệu trình hợp lý, bảng nội bộ cho lễ tân |
| | `spa-tinh-gia-dich-vu` | Giá vốn theo phút, giá có lãi, lãi gói và thẻ (kèm script Python) |
| | `spa-khuyen-mai-the-thanh-vien` | Khuyến mãi, thẻ trả trước, hạng thành viên có tính lãi |
| Đón & phục vụ khách | `spa-kich-ban-le-tan-tu-van` | Nghe máy, inbox, tư vấn tại quầy, không ép bán |
| | `spa-phieu-thong-tin-khach` | Phiếu tiền sử, cờ đỏ, đồng ý dịch vụ và chụp ảnh |
| | `spa-sop-ky-thuat-ve-sinh` | SOP từng dịch vụ, checklist vệ sinh và khử khuẩn |
| | `spa-cham-soc-sau-lieu-trinh` | Nhắc lịch, dặn dò, hỏi thăm, kéo khách cũ quay lại |
| Khiếu nại & uy tín | `spa-xu-ly-khieu-nai-su-co` | Xử lý sự cố, biên bản, phương án, phòng ngừa |
| | `spa-tra-loi-danh-gia` | Trả lời đánh giá Google/Facebook, giữ kín thông tin khách |
| Nội dung | `spa-noi-dung-suc-khoe-duong-sinh` | Bài và video giáo dục sức khỏe, dưỡng sinh an toàn |
| | `spa-soat-quang-cao-dich-vu` | Soát cam kết, ảnh trước/sau, danh xưng, phạm vi giấy phép |
| Nhân sự | `spa-lich-ca-hoa-hong` | Xếp ca theo giờ đông, tính tour và hoa hồng công bằng |
| | `spa-dao-tao-nhan-vien-moi` | Lộ trình 30 ngày, bài kiểm tra lý thuyết và tay nghề |
| Vận hành & số liệu | `spa-quan-ly-vat-tu` | Định mức, kiểm kho, hạn dùng, hao hụt, đặt hàng |
| | `spa-bao-cao-doanh-thu` | Doanh thu, công suất giường, tỷ lệ quay lại, số dư thẻ |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-spa-y-te --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/spa-tinh-gia-dich-vu/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Massage body 60 phút, vật tư khoảng 40k, KTV lương 8 triệu, bán 350k có lời không?"
- "Gói 10 buổi gội dưỡng sinh tặng 2 buổi thì có lỗ không?"
- "Khách nhắn đang bầu 4 tháng, hỏi có massage được không, trả lời sao?"
- "Làm phiếu hỏi tiền sử trước khi giác hơi"
- "Khách đánh giá 1 sao vì bị bầm sau khi cạo gió"
- "Đây là file lịch hẹn tháng 10, xem khách có quay lại không"

Lần đầu nên nói "bắt đầu với bộ skill spa" để Claude lập `ho-so-co-so.md` (loại hình, giấy phép, dịch vụ, giá, giờ, chính sách, giọng văn). Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- An toàn của khách và người bệnh trên hết. Nghi ngờ thì dừng và hỏi người có chuyên môn.
- Không chẩn đoán, không kê đơn, không thay bác sĩ. YHCT và dưỡng sinh được mô tả là hỗ trợ, không thay điều trị.
- Không bịa số liệu, công dụng, đánh giá, danh xưng.
- Bảo vệ dữ liệu sức khỏe và hình ảnh của khách.
- Tư vấn trung thực, không ép bán.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế tư vấn y khoa, pháp lý hay thuế. Quy định về hành nghề, quảng cáo dịch vụ y tế và thẩm mỹ, bảo vệ dữ liệu cá nhân thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành và hỏi cơ quan quản lý hoặc luật sư trước khi áp dụng.

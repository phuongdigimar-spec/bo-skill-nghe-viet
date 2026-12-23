# Bộ skill Bảo hiểm (tiếng Việt)

18 skill cho Claude, dùng cho tư vấn viên và đại lý bảo hiểm nhân thọ, phi nhân thọ, sức khỏe, trưởng nhóm kinh doanh và nhân viên hỗ trợ bồi thường. Không gắn với doanh nghiệp bảo hiểm nào, dùng được ở kênh đại lý, bancassurance, môi giới hay trực tuyến.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `baohiem-bat-dau` | Lập hồ sơ tư vấn viên một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `baohiem-tuan-thu-tu-van` | Không hứa ngoài điều khoản, giải thích loại trừ, không tư vấn sai để bán |
| | `baohiem-chong-bia-so-lieu` | Phí, quyền lợi, lãi minh họa đều có nguồn chính thức, giả định ghi rõ |
| | `baohiem-bao-mat-thong-tin-khach-hang` | Thông tin sức khỏe, giấy tờ, tài chính của khách là dữ liệu nhạy cảm |
| Tư vấn | `baohiem-kich-ban-tu-van` | Hẹn gặp, khai thác nhu cầu, xử lý từ chối không ép |
| | `baohiem-phan-tich-nhu-cau-bao-ve` | Tính khoảng trống tài chính theo giả định khách nhập (kèm script Python) |
| | `baohiem-so-sanh-phuong-an` | Bảng 2–3 phương án cùng tiêu chí, có cả nhược điểm |
| | `baohiem-thu-de-xuat` | Thư và tin nhắn đề xuất sau buổi tư vấn |
| | `baohiem-giai-thich-dieu-khoan-loai-tru` | Điều khoản, loại trừ, thời gian chờ bằng lời dễ hiểu |
| | `baohiem-ke-khai-suc-khoe` | Kê khai trung thực, giấy tờ y tế, giải thích kết quả thẩm định |
| Phi nhân thọ | `baohiem-phi-nhan-tho-khai-thac` | Xe, nhà, tài sản, du lịch, sức khỏe nhóm: thu thập rủi ro, số tiền bảo hiểm, checklist |
| Bồi thường | `baohiem-ho-tro-boi-thuong` | Việc làm ngay, checklist giấy tờ, theo dõi hồ sơ |
| | `baohiem-xu-ly-tu-choi-boi-thuong` | Đọc thư từ chối, đối chiếu điều khoản, đơn đề nghị xem xét lại |
| Sau bán | `baohiem-cham-soc-hop-dong` | Nhắc phí, chậm phí, khôi phục hiệu lực, tái tục, gặp định kỳ |
| | `baohiem-ra-soat-hop-dong-hien-co` | Tổng hợp hợp đồng khách đang có, chồng chéo, khoảng trống, thiệt hại nếu hủy |
| Nội dung | `baohiem-noi-dung-mang-xa-hoi` | Bài và video giáo dục tài chính, soát câu chữ trước khi đăng |
| Trưởng nhóm | `baohiem-huan-luyen-nhom` | Phiếu chấm buổi tư vấn, đóng vai, lộ trình 90 ngày, 1:1 |
| | `baohiem-bao-cao-kinh-doanh-nhom` | Phễu bán hàng, so chỉ tiêu, tỷ lệ duy trì, khiếu nại |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-bao-hiem --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/baohiem-phan-tich-nhu-cau-bao-ve/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Script đi kèm chỉ cần Python 3, không cài thêm thư viện. Thử nhanh: `python scripts/khoang_trong.py --mau` trong thư mục `baohiem-phan-tich-nhu-cau-bao-ve`.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Khách 35 tuổi, thu nhập 30 triệu/tháng, chi tiêu nhà 15 triệu, nợ nhà 800 triệu, 2 con nhỏ, nên bảo vệ bao nhiêu?"
- "Giải thích điều khoản loại trừ của gói sức khỏe này cho khách lớn tuổi dễ hiểu"
- "Khách từng mổ sỏi thận 3 năm trước, có phải khai không?"
- "Xe khách bị va chạm, hồ sơ bồi thường cần gì?"
- "Khách bị từ chối bồi thường vì bệnh có sẵn, giờ làm sao?"
- "Đây là file kết quả tháng 10 của nhóm, làm báo cáo họp đầu tuần"

Lần đầu nên nói "bắt đầu với bộ skill bảo hiểm" để Claude lập `ho-so-tu-van-vien.md` (vai trò, doanh nghiệp, sản phẩm được tư vấn, chứng chỉ, nhóm khách, giọng văn). Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Quyền lợi chỉ nói theo quy tắc, điều khoản. Luôn giải thích loại trừ.
- Không bịa phí, quyền lợi, lãi suất, tỷ lệ bồi thường. Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Không gợi ý kê khai sai, không khuyên hủy hợp đồng cũ khi khách thiệt.
- Bảo vệ thông tin sức khỏe và tài chính của khách.
- Khách là người quyết định.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế quyết định thẩm định, giải quyết bồi thường của doanh nghiệp bảo hiểm, không thay tư vấn pháp lý hay y khoa. Quy định về kinh doanh bảo hiểm, đại lý, bảo vệ dữ liệu cá nhân thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành, quy tắc sản phẩm và quy định của doanh nghiệp trước khi áp dụng.

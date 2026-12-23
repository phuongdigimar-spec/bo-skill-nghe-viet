# Bộ skill Tài chính - Ngân hàng (tiếng Việt)

19 skill cho Claude, dùng cho chuyên viên quan hệ khách hàng (RM) cá nhân và doanh nghiệp, chuyên viên thẩm định tín dụng, tư vấn tài chính cá nhân tại ngân hàng và công ty tài chính. Không gắn với tổ chức nào, đọc chính sách nội bộ do người dùng cung cấp.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `nganhang-bat-dau` | Lập hồ sơ đơn vị một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `nganhang-chong-bia-so-lieu` | Lãi suất, phí, số liệu khách, ngưỡng chính sách đều có nguồn |
| | `nganhang-bao-mat-du-lieu-khach-hang` | Che CCCD, số tài khoản, sao kê. Không bao giờ hỏi OTP, mật khẩu |
| | `nganhang-tuan-thu-tu-van-va-aml` | Tư vấn đúng thẩm quyền, nhận diện dấu hiệu rửa tiền, báo cáo nội bộ |
| Tiếp nhận & hồ sơ | `nganhang-tiep-nhan-nhu-cau-vay` | Phỏng vấn ban đầu, sàng lọc nhanh, phiếu tiếp nhận |
| | `nganhang-danh-muc-ho-so-vay` | Danh mục giấy tờ theo loại vay, tin nhắn hướng dẫn, theo dõi hồ sơ thiếu |
| Thẩm định | `nganhang-tham-dinh-thu-nhap-ca-nhan` | Thu nhập ổn định từ sao kê, hợp đồng, hộ kinh doanh |
| | `nganhang-phan-tich-tai-chinh-doanh-nghiep` | Chỉ tiêu BCTC, nhu cầu vốn lưu động, dòng tiền trả nợ, điểm bất thường |
| | `nganhang-tai-san-bao-dam` | Pháp lý tài sản, tỷ lệ cho vay theo chính sách nội bộ |
| | `nganhang-lich-tra-no` | Lịch gốc đều / niên kim, DTI, DSCR (kèm script Python) |
| | `nganhang-to-trinh-tin-dung` | Soạn và rà tờ trình cấp tín dụng |
| Sau giải ngân | `nganhang-giam-sat-sau-giai-ngan` | Kiểm tra sử dụng vốn, cảnh báo sớm, biên bản |
| | `nganhang-nhac-no-qua-han` | Nhắc nợ theo giai đoạn, lịch sự và đúng pháp luật |
| Tư vấn khách | `nganhang-ke-hoach-tai-chinh-ca-nhan` | Dòng tiền, quỹ dự phòng, mục tiêu tích lũy |
| | `nganhang-so-sanh-san-pham` | So sánh minh bạch gói vay, tiền gửi, thẻ theo chi phí thực |
| | `nganhang-kich-ban-tu-van-khach` | Kịch bản gọi, tin nhắn, xử lý từ chối, câu nên tránh |
| Khách hàng & kinh doanh | `nganhang-cham-soc-danh-muc-khach-hang` | Phân nhóm khách, mốc đáo hạn, lịch chăm sóc tuần |
| | `nganhang-xu-ly-khieu-nai` | Phản hồi, đối chiếu, thư trả lời, phòng ngừa |
| | `nganhang-bao-cao-kinh-doanh-rm` | Báo cáo tuần/tháng, phễu hồ sơ, so chỉ tiêu |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-tai-chinh-ngan-hang --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/nganhang-lich-tra-no/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Khách vay 1,5 tỷ mua nhà 20 năm, lãi 9,5%, lương 45 triệu, đang trả góp 3 triệu, DTI bao nhiêu?"
- "Gốc đều với trả đều mỗi tháng, cái nào khách trả ít lãi hơn?"
- "Đây là BCTC 3 năm của công ty, phân tích giúp để viết tờ trình"
- "Khách nộp tiền mặt 5 lần trong tuần, mỗi lần gần bằng nhau, xử lý sao?"
- "Khách trễ hạn 7 ngày, soạn tin nhắn nhắc nợ lịch sự"
- "Lập lịch chăm sóc các khách sắp đáo hạn tiết kiệm tháng này"

Lần đầu nên nói "bắt đầu với bộ skill ngân hàng" để Claude lập `ho-so-don-vi.md` (sản phẩm, chính sách nội bộ, mẫu biểu, đầu mối tuân thủ). Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa lãi suất, phí, ngưỡng DTI, DSCR, tỷ lệ cho vay. Các ngưỡng là của chính sách nội bộ người dùng nhập.
- Claude soạn và tính. Quyết định cấp tín dụng, phê duyệt ngoại lệ, báo cáo giao dịch đáng ngờ do người có thẩm quyền thực hiện.
- Không tư vấn đầu tư cá nhân hóa vượt thẩm quyền, không hứa lợi nhuận.
- Bảo vệ dữ liệu và bí mật thông tin khách hàng.
- Trung thực về chi phí và rủi ro, không ép bán.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế thẩm định viên, cấp phê duyệt, bộ phận tuân thủ, pháp chế hay luật sư. Quy định về tín dụng, phòng chống rửa tiền, bảo vệ người tiêu dùng và dữ liệu cá nhân thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành và quy trình nội bộ trước khi áp dụng.

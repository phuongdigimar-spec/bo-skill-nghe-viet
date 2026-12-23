# Bộ skill Công nghệ thông tin (tiếng Việt)

19 skill cho Claude, dùng cho BA, PM, dev, tester, DevOps và IT helpdesk ở công ty phần mềm, công ty outsourcing hoặc phòng IT của doanh nghiệp. Phủ vòng đời sản phẩm phần mềm: lấy yêu cầu, ước lượng, phát triển, kiểm thử, triển khai, vận hành, hỗ trợ người dùng.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `cntt-bat-dau` | Lập hồ sơ dự án một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `cntt-chong-bia-so-lieu` | Số liệu, phiên bản, API, CVE, chi phí đều có nguồn |
| | `cntt-bao-mat-du-lieu` | Che dữ liệu cá nhân trong log, ticket, dữ liệu test. Xử lý khi lộ |
| | `cntt-gac-cong-bao-mat-ma-nguon` | Chặn lộ secret, khóa API. Rà lỗi bảo mật cơ bản theo OWASP |
| Yêu cầu & kế hoạch | `cntt-thu-thap-yeu-cau` | Câu hỏi phỏng vấn, tìm chỗ mơ hồ, tài liệu yêu cầu nghiệp vụ |
| | `cntt-viet-user-story` | User story, tiêu chí Given/When/Then, chia story to |
| | `cntt-dac-ta-chuc-nang` | Use case, màn hình, trường dữ liệu, phân quyền, trạng thái |
| | `cntt-uoc-luong-bao-gia` | WBS, ước lượng ba điểm, báo giá có giả định và phạm vi ngoài |
| | `cntt-uoc-luong-sprint` | Velocity, năng lực sprint, số sprint còn lại (kèm script Python) |
| Quản lý dự án | `cntt-bao-cao-tien-do` | Báo cáo tuần, trạng thái xanh vàng đỏ, RAID, retro |
| | `cntt-quan-ly-thay-doi` | Change request, phân tích ảnh hưởng, trả lời khách |
| Phát triển | `cntt-review-code` | Review PR theo thứ tự, nhận xét theo mức độ |
| | `cntt-tai-lieu-ky-thuat` | README, tài liệu API, ADR, tài liệu bàn giao |
| Kiểm thử | `cntt-ke-hoach-kiem-thu` | Test plan, test case theo giá trị biên, bảng quyết định, UAT |
| | `cntt-bao-cao-loi` | Bug report tái hiện được, mức độ, triage |
| Vận hành | `cntt-quet-log-loi` | Gom lỗi lặp trong log, che dữ liệu cá nhân (kèm script Python) |
| | `cntt-xu-ly-su-co` | Điều phối sự cố, thông báo, postmortem không đổ lỗi |
| | `cntt-checklist-trien-khai` | Checklist deploy, rollback, migration, release note |
| | `cntt-ho-tro-nguoi-dung` | Ticket helpdesk, trả lời người dùng, FAQ, xác minh trước khi reset |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-cong-nghe-thong-tin --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/cntt-uoc-luong-sprint/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill (ví dụ `cntt-quet-log-loi`) thành file `.zip` rồi tải lên.

Script Python chỉ dùng thư viện chuẩn, chạy được với Python 3.8 trở lên, không cần cài thêm gì. Mỗi script có `--help` và `--tao-mau` để tạo dữ liệu mẫu.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Khách gửi yêu cầu làm app đặt lịch spa, chuẩn bị giúp bộ câu hỏi cho buổi họp đầu"
- "Velocity 5 sprint gần nhất là 21, 18, 24, 20, 17, sprint tới có 2 người nghỉ 3 ngày, nhận bao nhiêu điểm?"
- "Review giúp PR này, chú ý bảo mật"
- "Đây là file log sáng nay, lỗi nào lặp nhiều nhất?"
- "Hệ thống thanh toán sập 40 phút tối qua, viết postmortem"
- "Nhân viên báo không vào được VPN, trả lời ticket giúp"

Lần đầu nên nói "bắt đầu với bộ skill công nghệ thông tin" để Claude lập `ho-so-du-an.md` (stack, quy trình, vai trò, ràng buộc bảo mật). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa API, phiên bản, số liệu hiệu năng, chi phí, mã lỗ hổng. Thiếu thì hỏi lại, hoặc ghi rõ là giả định.
- Không để lộ secret, khóa API, mật khẩu. Không dùng dữ liệu khách thật khi không cần.
- Tôn trọng NDA và quy định công ty về dùng AI với mã nguồn và dữ liệu.
- Con người review và chịu trách nhiệm với code, cấu hình, lệnh chạy trên production.

> Các skill hỗ trợ soạn thảo, phân tích và rà soát, không thay thế kỹ sư bảo mật, kiểm thử xâm nhập, người phụ trách hạ tầng hay tư vấn pháp lý về hợp đồng và bảo vệ dữ liệu cá nhân. Quy định pháp luật, tài liệu công nghệ và bảng giá dịch vụ thay đổi theo thời gian. Hãy kiểm tra thông tin hiện hành trước khi áp dụng.

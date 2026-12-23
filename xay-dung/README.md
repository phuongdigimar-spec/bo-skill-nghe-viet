# Bộ skill Xây dựng (tiếng Việt)

19 skill cho Claude, dùng cho kỹ sư công trường, chỉ huy trưởng, QS và dự toán, tư vấn giám sát, nhà thầu nhỏ và chủ nhà tự xây. Phù hợp nhất với công trình dân dụng và công nghiệp quy mô vừa và nhỏ. Không gắn với công ty, phần mềm dự toán hay bộ mẫu biểu cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `xaydung-bat-dau` | Lập hồ sơ công trình một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `xaydung-chong-bia-so-lieu` | Khối lượng, đơn giá, định mức, tiêu chuẩn đều có nguồn |
| | `xaydung-bao-mat-ho-so` | Bảo vệ hồ sơ công nhân, thông tin chủ nhà, giá thầu, bản vẽ |
| Gác cổng | `xaydung-an-toan-cong-truong` | Mối nguy theo công việc, checklist đầu ca, quyền dừng việc, xử lý tai nạn |
| | `xaydung-ranh-gioi-trach-nhiem-ky-su` | Không thay thiết kế, không tự tính kết cấu, hỏi đúng người có thẩm quyền |
| Khối lượng & chi phí | `xaydung-tong-hop-khoi-luong` | Bảng diễn giải, tổng hợp khối lượng, bắt lỗi đơn vị (kèm script Python) |
| | `xaydung-du-toan-bao-gia` | Dự toán, báo giá, so sánh báo giá thầu cùng mặt bằng |
| | `xaydung-vat-tu-dat-hang` | Nhu cầu vật tư, lịch đặt hàng, kiểm tra nhận hàng, nhập xuất tồn |
| Tiến độ | `xaydung-tien-do-thi-cong` | Tiến độ có năng suất thật, đường găng, kế hoạch 3 tuần, đuổi tiến độ an toàn |
| | `xaydung-gia-tri-thuc-hien` | PV, EV, AC, SPI, CPI theo hạng mục (kèm script Python) |
| Hiện trường | `xaydung-nhat-ky-cong-truong` | Nhật ký thi công và báo cáo ngày từ ghi chú rời |
| | `xaydung-giam-sat-chat-luong` | Danh mục kiểm tra theo công việc, ghi nhận lỗi |
| | `xaydung-nghiem-thu` | Phiếu yêu cầu, biên bản nháp, danh sách tồn tại |
| Hợp đồng & tiền | `xaydung-hop-dong-giao-khoan` | Khung hợp đồng thi công và giao khoán, rà điều khoản mập mờ |
| | `xaydung-phat-sinh-thay-doi` | Phiếu đề nghị phát sinh, sổ theo dõi thay đổi |
| | `xaydung-thanh-toan-quyet-toan` | Hồ sơ thanh toán đợt có lũy kế, quyết toán |
| Chủ nhà | `xaydung-chu-nha-tu-xay` | Các bước tự xây, chọn thầu, những mốc phải có mặt |
| Sự cố & báo cáo | `xaydung-xu-ly-su-co` | Phân loại nguy hiểm, ghi nhận hiện trạng, tranh chấp |
| | `xaydung-bao-cao-tuan` | Báo cáo tuần cho chủ đầu tư, bản Zalo, họp giao ban |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-xay-dung --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/xaydung-tong-hop-khoi-luong/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Hai script `khoi_luong.py` và `gia_tri_thuc_hien.py` chỉ cần Python 3, không cài thêm thư viện. Mỗi script có `--tao-mau` để tạo file CSV mẫu và chạy thử ngay.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Đây là bảng diễn giải khối lượng móng và cột, tổng hợp và kiểm tra đơn vị giúp"
- "Mai đổ sàn tầng 3, lập checklist an toàn và checklist kiểm tra cốt thép"
- "Gom 6 nhật ký tuần này thành báo cáo gửi chủ đầu tư"
- "Chủ nhà muốn thêm một phòng trên sân thượng, làm phiếu phát sinh"
- "Tôi sắp tự xây nhà 3 tầng lần đầu, nên bắt đầu từ đâu"

Lần đầu nên nói "bắt đầu với bộ skill xây dựng" để Claude lập `ho-so-cong-trinh.md` (vai trò, quy mô, các bên, hồ sơ đang có, mốc tiến độ). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa khối lượng, đơn giá, định mức, thông số kỹ thuật. Thiếu thì hỏi lại hoặc ghi cần xác nhận.
- An toàn lao động đi trước tiến độ. Không đề xuất cách làm nào bỏ qua an toàn.
- Không thay thiết kế, không tự tính hay sửa kết cấu thay người có chứng chỉ và chữ ký.
- Quy chuẩn, tiêu chuẩn, quy định pháp luật chỉ nêu ở mức chung, luôn nhắc kiểm tra văn bản hiện hành.
- Bảo vệ hồ sơ cá nhân của công nhân, chủ nhà và thông tin kinh doanh.

> Các skill hỗ trợ soạn thảo, tính toán, lập checklist và rà soát. Không thay thế kỹ sư thiết kế, kỹ sư kết cấu, tư vấn giám sát, chỉ huy trưởng, cán bộ an toàn, luật sư hay cơ quan quản lý xây dựng. Người có chứng chỉ hành nghề và trách nhiệm pháp lý ra quyết định cuối cùng.

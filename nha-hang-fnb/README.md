# Bộ skill Nhà hàng - F&B (tiếng Việt)

18 skill cho Claude, dùng cho nhà hàng, quán cà phê, quán ăn, bếp trung tâm, quán đồ uống mang đi. Người dùng chính là chủ quán, quản lý và bếp trưởng. Không gắn với phần mềm bán hàng hay app giao đồ ăn cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `fnb-bat-dau` | Lập hồ sơ quán một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `fnb-chong-bia-so-lieu` | Mọi con số có nguồn, giả định ghi rõ |
| | `fnb-bao-mat-du-lieu` | Che dữ liệu khách đặt bàn, nhân viên, camera, ghi chú dị ứng |
| | `fnb-an-toan-thuc-pham-di-ung` | Gác cổng: bảng dị ứng theo món, nhận đơn khách dị ứng, nhiệt độ, nghi ngộ độc |
| Món và giá | `fnb-cong-thuc-dinh-luong` | Recipe card chuẩn: định lượng, thu hồi, bước làm, điểm kiểm soát |
| | `fnb-tinh-food-cost` | Giá vốn món, food cost %, giá bán tại quán và trên app (kèm script Python) |
| | `fnb-thiet-ke-menu` | Phân loại món theo bán chạy và lãi gộp, bố cục, mô tả món |
| Kho và mua hàng | `fnb-nhap-hang-ton-kho` | Lượng đặt hàng, kiểm kê, đối chiếu hao hụt |
| | `fnb-kiem-soat-nha-cung-cap` | So báo giá cùng quy cách, checklist nhận hàng, khiếu nại NCC |
| Vận hành và con người | `fnb-sop-van-hanh-ca` | Checklist mở, giao, đóng ca, vệ sinh, kiểm két |
| | `fnb-xep-ca-chi-phi-lao-dong` | Lịch ca theo lượng khách, chi phí lao động |
| | `fnb-dao-tao-nhan-vien` | Lộ trình hội nhập, bài kiểm tra menu và dị ứng |
| Bán hàng và khách | `fnb-dat-ban-tiec` | Phiếu tiệc, báo giá set menu, tin xác nhận, chuẩn bị ngày tiệc |
| | `fnb-kenh-giao-hang` | Giá trên app, đóng gói, gian hàng, khuyến mãi app |
| | `fnb-tra-loi-danh-gia` | Trả lời review tốt, xấu, phân tích review hàng loạt |
| | `fnb-xu-ly-su-co-khach` | Món lỗi, dị vật, nghi ngộ độc, khách gây rối, biên bản |
| | `fnb-noi-dung-quang-ba` | Lịch đăng, video ngắn, khuyến mãi có tính lãi, khách quen |
| Số liệu | `fnb-bao-cao-doanh-thu` | Báo cáo ca, tuần, tháng, food cost thực tế, prime cost |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-nha-hang-fnb --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/fnb-tinh-food-cost/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Script đi kèm

`fnb-tinh-food-cost/scripts/tinh_food_cost.py` chỉ cần Python 3, không cài thêm thư viện:

```bash
python tinh_food_cost.py --tao-mau pho_bo.csv
python tinh_food_cost.py --cong-thuc pho_bo.csv --food-cost-muc-tieu 32 --phi-kenh 25
python tinh_food_cost.py --help
```

File mẫu là dữ liệu giả để thử, không phải giá thị trường.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Tô phở bò 80g thăn, thịt mua 280k/kg, lọc còn 90%, bán 95k thì food cost bao nhiêu?"
- "Viết recipe card cho ly cà phê muối của quán"
- "Khách nói dị ứng tôm, món nào trong menu an toàn?"
- "Đây là file doanh thu tháng 10, làm báo cáo giúp mình"
- "Khách review 1 sao vì chờ 40 phút, trả lời sao?"
- "Báo giá tiệc công ty 50 người, ngân sách khoảng 300k một khách"

Lần đầu nên nói "bắt đầu với bộ skill nhà hàng" để Claude lập `ho-so-quan.md`. Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa giá nguyên liệu, giá thị trường, tỷ lệ chuẩn ngành, phí app, review. Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Thành phần món và thông tin dị ứng không bao giờ được đoán.
- Quy định an toàn thực phẩm, lao động, thuế chỉ nêu chung, luôn nhắc kiểm tra văn bản hiện hành.
- Bảo vệ dữ liệu khách và nhân viên.

> Các skill hỗ trợ soạn thảo, tính toán và phân tích, không thay thế chuyên gia an toàn thực phẩm, bác sĩ, kế toán, luật sư hay cơ quan quản lý. Chủ quán và bếp trưởng chịu trách nhiệm quyết định cuối cùng. Quy định thay đổi theo thời gian, hãy kiểm tra thông tin hiện hành trước khi áp dụng.

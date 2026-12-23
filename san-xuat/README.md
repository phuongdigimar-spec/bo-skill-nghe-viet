# Bộ skill Sản xuất (tiếng Việt)

20 skill cho Claude, dùng cho quản đốc, kỹ sư sản xuất, QA/QC, kế hoạch sản xuất, bảo trì và an toàn nhà xưởng. Dùng được cho nhiều loại xưởng (cơ khí, nhựa, may mặc, điện tử, thực phẩm, bao bì, gỗ…), không gắn với nhà máy cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `sanxuat-bat-dau` | Lập hồ sơ nhà máy một lần, chọn luồng việc phù hợp |
| Gác cổng (dùng chung) | `sanxuat-chong-bia-so-lieu` | Mọi con số có nguồn, giả định ghi rõ, tiêu chuẩn tra văn bản hiện hành |
| | `sanxuat-trung-thuc-so-lieu-chat-luong` | Không sửa số QC, không bỏ mẫu lỗi, không làm COA cho hàng chưa kiểm |
| | `sanxuat-gac-cong-an-toan` | LOTO, che chắn, hóa chất, dừng việc khi nguy hiểm, không phê duyệt thay |
| | `sanxuat-bao-mat-du-lieu` | Che dữ liệu công nhân, tai nạn, sức khỏe, công thức, tài liệu khách |
| Kế hoạch & năng suất | `sanxuat-ke-hoach-san-xuat` | So tải với năng lực, xếp đơn, cảnh báo trễ giao |
| | `sanxuat-can-bang-chuyen` | Takt time, điểm nghẽn, số người cần, hiệu suất cân bằng |
| | `sanxuat-bao-cao-ca` | Báo cáo ca, ngày, tuần và bàn giao ca |
| | `sanxuat-tinh-oee` | OEE theo máy, ca, ngày từ CSV (kèm script Python) |
| | `sanxuat-5s-kaizen` | Phiếu chấm 5S, 7 lãng phí, phiếu đề xuất cải tiến |
| Chất lượng | `sanxuat-kiem-tra-dau-vao` | Phiếu IQC, lấy mẫu, báo lỗi nhà cung cấp |
| | `sanxuat-ke-hoach-kiem-soat-spc` | Kế hoạch kiểm soát, biểu đồ kiểm soát, CP/CPK |
| | `sanxuat-pareto-loi` | Bảng và biểu đồ Pareto lỗi từ CSV (kèm script Python) |
| | `sanxuat-phan-tich-nguyen-nhan` | 5 Why, xương cá, báo cáo 8D |
| | `sanxuat-khieu-nai-khach-hang` | Phản hồi, khoanh vùng, truy xuất lô, thư trả lời khách |
| Bảo trì | `sanxuat-bao-tri-phong-ngua` | Lịch bảo trì, checklist đầu ca, phụ tùng, MTBF/MTTR |
| | `sanxuat-xu-ly-su-co-may` | Khoanh vùng sự cố có hệ thống, phiếu sửa chữa |
| Con người & an toàn | `sanxuat-soan-sop` | SOP và hướng dẫn công việc một trang |
| | `sanxuat-ma-tran-ky-nang` | Ai làm được gì, đào tạo chéo, đánh giá tay nghề |
| | `sanxuat-dieu-tra-su-co-an-toan` | Tai nạn, near miss, nguyên nhân hệ thống, bài học |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-san-xuat --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/sanxuat-tinh-oee/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Script đi kèm

Chỉ cần Python 3, không cài thêm thư viện:

```bash
python skills/sanxuat-tinh-oee/scripts/tinh_oee.py --tao-mau ca.csv
python skills/sanxuat-tinh-oee/scripts/tinh_oee.py ca.csv --theo may
python skills/sanxuat-pareto-loi/scripts/pareto_loi.py --tao-mau loi.csv
python skills/sanxuat-pareto-loi/scripts/pareto_loi.py loi.csv
```

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Đây là sổ ca tuần này của 3 máy ép, tính OEE giúp và chỉ ra máy nào tệ nhất"
- "Tháng 10 lỗi ba via với trầy xước nhiều quá, làm Pareto rồi phân tích 5 Why"
- "Khách báo lô hàng 2410 bị sai kích thước, soạn thư phản hồi ban đầu"
- "Viết hướng dẫn công việc đổi khuôn máy ép cho công nhân mới"
- "Hôm qua có bạn suýt bị kẹp tay ở máy dập, ghi nhận và phân tích giúp"

Lần đầu nên nói "bắt đầu với bộ skill sản xuất" để Claude lập `ho-so-nha-may.md` (sản phẩm, chuyền, ca, tiêu chuẩn, mối nguy, người có thẩm quyền). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- An toàn đi trước năng suất. Claude không hướng dẫn vô hiệu hóa thiết bị an toàn, không phê duyệt giấy phép làm việc.
- Số liệu chất lượng ghi đúng như đo, không làm đẹp.
- Không bịa thời gian chu kỳ, "chuẩn ngành", thông số kỹ thuật, quy định. Thiếu nguồn thì ghi là giả định hoặc cần kiểm tra.
- Không trích số hiệu văn bản pháp luật theo trí nhớ. Luôn kiểm tra văn bản hiện hành.
- Bảo vệ dữ liệu người lao động, hồ sơ sức khỏe, bí quyết sản xuất và tài liệu khách hàng.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế kỹ sư, cán bộ an toàn, người phụ trách chất lượng hay người có thẩm quyền ký duyệt. Quy định an toàn lao động, kiểm định thiết bị và tiêu chuẩn kỹ thuật thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành trước khi áp dụng.

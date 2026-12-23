# Bộ skill Xuất nhập khẩu (tiếng Việt)

19 skill cho Claude, dùng cho nhân viên xuất nhập khẩu, nhân viên chứng từ, người khai báo hải quan, logistics và forwarder, chủ doanh nghiệp tự nhập hàng. Dùng được cho mọi mặt hàng và mọi phương thức vận tải, không gắn với công ty cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `xnk-bat-dau` | Lập hồ sơ XNK một lần, chọn luồng việc phù hợp |
| Gác cổng (dùng chung) | `xnk-chong-bia-so-lieu` | Mọi số, mã HS, thuế suất, thời hạn đều có nguồn |
| | `xnk-gac-cong-khai-bao-hai-quan` | Mã HS, xuất xứ, thuế suất, trị giá phải tra nguồn chính thức, người có thẩm quyền chốt, không giúp khai sai |
| | `xnk-bao-mat-du-lieu` | Bảo vệ giá mua, đối tác, tài khoản ngân hàng, tài khoản khai báo. Chống lừa đổi tài khoản |
| Hàng hóa & chính sách | `xnk-tra-cuu-ma-hs` | Mô tả hàng đủ, đi theo quy tắc phân loại, hồ sơ mã ứng viên |
| | `xnk-xuat-xu-co` | Tiêu chí xuất xứ, đối chiếu C/O, hưởng ưu đãi hiệp định |
| | `xnk-tra-cuu-giay-phep-kiem-tra` | Hàng cấm, giấy phép, kiểm tra chuyên ngành, nhãn hàng hóa |
| Giá & hợp đồng | `xnk-landed-cost` | Giá vốn về kho, phân bổ theo mặt hàng (kèm script Python) |
| | `xnk-bao-gia-incoterms` | Chọn Incoterms, lập báo giá xuất khẩu |
| | `xnk-ra-soat-hop-dong` | Rà hợp đồng, PO, PI trước khi ký |
| | `xnk-thanh-toan-quoc-te` | T/T, nhờ thu, L/C, rà nháp L/C, xử lý bất hợp lệ |
| | `xnk-tham-dinh-nha-cung-cap` | Kiểm tra pháp nhân, năng lực, dấu hiệu lừa đảo, chấm điểm NCC |
| Chứng từ & vận chuyển | `xnk-soat-bo-chung-tu` | Đối chiếu chéo invoice, packing list, vận đơn, C/O, bảo hiểm |
| | `xnk-booking-van-chuyen` | So báo giá cước cùng mặt bằng, CBM, booking, SI |
| | `xnk-theo-doi-lo-hang` | Bảng theo dõi mốc và hạn, cập nhật cho khách và sếp |
| | `xnk-email-doi-tac` | Email tiếng Anh kèm bản tiếng Việt cho NCC, khách, forwarder |
| Sự cố & quản lý | `xnk-xu-ly-su-co-lo-hang` | Hàng hư, thiếu, trễ, lưu container, hồ sơ khiếu nại |
| | `xnk-bao-cao-chi-phi-logistics` | Báo cáo tháng, chi phí mỗi đơn vị, phí phát sinh, so forwarder |
| | `xnk-luu-tru-ho-so` | Thư mục theo lô, danh mục chứng từ, sẵn sàng kiểm tra sau thông quan |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-xuat-nhap-khau --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/xnk-landed-cost/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Lô hàng 3 mã, giá FOB, cước 1.200 USD, tính giá vốn về kho từng mã giúp mình"
- "NCC gửi PI và hợp đồng, xem giúp có điều khoản nào bất lợi"
- "Kiểm tra invoice, packing list và vận đơn nháp này có khớp nhau không"
- "Máy ép nhựa đã qua sử dụng thì cần tra những gì trước khi nhập?"
- "Có 3 báo giá forwarder cho 8 khối hàng đi Busan, so sánh giúp"
- "Hàng về bị móp vỡ 20 thùng, giờ phải làm gì?"

Lần đầu nên nói "bắt đầu với bộ skill xuất nhập khẩu" để Claude lập `ho-so-xnk.md` (vai trò, mặt hàng, tuyến, Incoterms, đối tác, mã HS đã xác nhận). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Script đi kèm

`xnk-landed-cost/scripts/landed_cost.py` chỉ dùng thư viện chuẩn Python:

```bash
python landed_cost.py --tao-mau hang.csv
python landed_cost.py hang.csv --ty-gia 25000 --dieu-kien FOB --cuoc 1200 --bao-hiem 150 --phi-noi-dia 18000000
```

Thuế suất, tỷ giá, cước, phí đều do người dùng nhập. Script không tự biết mã HS hay thuế suất.

## Nguyên tắc chung của bộ skill

- Mã HS, thuế suất, xuất xứ, chính sách mặt hàng luôn tra nguồn chính thức hiện hành. Claude chỉ đề xuất và đối chiếu.
- Người khai hải quan và doanh nghiệp chịu trách nhiệm tờ khai. Claude không nhập liệu vào hệ thống khai báo, không giúp khai thấp giá hay đổi mã để giảm thuế.
- Không bịa cước, phí, thời hạn, tỷ giá. Thiếu thì ghi `[cần xác nhận]`.
- Không trích số hiệu văn bản pháp luật theo trí nhớ. Luôn nhắc kiểm tra hiệu lực.
- Bảo mật giá mua, đối tác, tài khoản ngân hàng. Không chuyển tiền theo email đổi tài khoản chưa xác minh.

> Các skill hỗ trợ soạn thảo, đối chiếu và tính toán, không thay thế người khai hải quan có kinh nghiệm, chuyên gia tư vấn hải quan, luật sư hay ngân hàng. Biểu thuế, danh mục hàng hóa và thủ tục hải quan thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành và hỏi cơ quan hải quan với các trường hợp chưa rõ.

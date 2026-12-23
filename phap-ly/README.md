# Bộ skill Pháp lý (tiếng Việt)

18 skill cho Claude, dùng cho pháp chế doanh nghiệp, luật sư và chuyên viên văn phòng luật, chủ doanh nghiệp cần tự rà hợp đồng trước khi ký. Dùng được ở mọi ngành, không gắn với công ty cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `phaply-bat-dau` | Lập hồ sơ pháp lý một lần, chọn luồng việc phù hợp |
| Gác cổng (dùng chung) | `phaply-chong-bia-so-lieu` | Mọi số tiền, ngày, căn cứ đều có nguồn, giả định ghi rõ |
| | `phaply-kiem-tra-hieu-luc-van-ban` | Kiểm tra căn cứ có thật, còn hiệu lực, áp dụng đúng thời điểm. Không thay ý kiến luật sư |
| | `phaply-bao-mat-ho-so` | Che dữ liệu khách và vụ việc, phân quyền, bảo mật trao đổi với luật sư |
| Tiếp nhận & tư vấn | `phaply-tiep-nhan-vu-viec` | Phiếu tiếp nhận, kiểm tra xung đột lợi ích, tài liệu cần thu, hạn gấp |
| | `phaply-ghi-nho-tu-van` | Memo và thư tư vấn: sự việc, căn cứ, phân tích, phương án, khuyến nghị |
| | `phaply-tom-tat-van-ban-phap-luat` | Tóm tắt văn bản người dùng đưa: ai phải làm gì, từ bao giờ |
| Hợp đồng | `phaply-ra-soat-hop-dong` | Rà từng nhóm điều khoản, chấm mức rủi ro, đề xuất câu sửa |
| | `phaply-dieu-khoan-rui-ro` | Ba mức lập trường đàm phán cho điều khoản rủi ro cao |
| | `phaply-soan-hop-dong` | Soạn hợp đồng, phụ lục, biên bản thanh lý từ dữ liệu giao dịch |
| | `phaply-so-sanh-phien-ban-hop-dong` | Tìm mọi chỗ thêm, xóa, sửa giữa hai bản (kèm script Python) |
| | `phaply-nda-bao-mat` | Soạn và rà nhanh thỏa thuận bảo mật |
| Thời hạn & tranh chấp | `phaply-lich-thoi-han` | Cảnh báo hợp đồng, giấy phép sắp hết hạn, lỡ hạn báo (kèm script Python) |
| | `phaply-thu-doi-no` | Bốn mức thư nhắc nợ, tính nợ gốc, phạt, lãi theo hợp đồng |
| | `phaply-ho-so-tranh-chap` | Dòng thời gian, bảng chứng cứ, lập luận hai phía, phương án giải quyết |
| Doanh nghiệp & quản trị | `phaply-quan-tri-doanh-nghiep` | Biên bản họp, nghị quyết, giấy ủy quyền, đối chiếu điều lệ |
| | `phaply-tuan-thu-noi-bo` | Checklist tuân thủ theo mảng, người phụ trách, bằng chứng |
| | `phaply-bao-cao-phap-che` | Báo cáo định kỳ cho ban giám đốc hoặc báo cáo vụ việc cho khách |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-phap-ly --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/phaply-ra-soat-hop-dong/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Hai script Python chỉ dùng thư viện chuẩn, không cần cài thêm:

```bash
python skills/phaply-lich-thoi-han/scripts/lich_thoi_han.py --tao-mau mau.csv
python skills/phaply-lich-thoi-han/scripts/lich_thoi_han.py mau.csv --trong 60
python skills/phaply-so-sanh-phien-ban-hop-dong/scripts/diff_hop_dong.py --tao-mau ./mau
python skills/phaply-so-sanh-phien-ban-hop-dong/scripts/diff_hop_dong.py mau/ban_cu.txt mau/ban_moi.txt
```

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Nhà cung cấp gửi hợp đồng dịch vụ IT, rà giúp có bẫy gì không, mình là bên thuê"
- "Bên kia gửi lại bản sửa, so với bản mình gửi hôm thứ Hai xem họ đổi những gì"
- "Đây là file theo dõi hợp đồng, hợp đồng nào sắp hết hạn trong 60 ngày?"
- "Khách nợ 3 hóa đơn quá hạn 45 ngày, soạn thư yêu cầu thanh toán chính thức"
- "Soạn biên bản họp hội đồng thành viên bổ nhiệm giám đốc mới, đây là điều lệ"
- "Tóm tắt văn bản mới này cho ban giám đốc, công ty cần làm gì"

Lần đầu nên nói "bắt đầu với bộ skill pháp lý" để Claude lập `ho-so-phap-ly.md` (pháp nhân, người ký, quy trình duyệt, lằn ranh đỏ, luật sư hợp tác). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không thay luật sư. Kết quả là bản nháp và phân tích hỗ trợ. Ý kiến pháp lý chính thức, đại diện, chữ ký và trách nhiệm nghề nghiệp thuộc người có thẩm quyền.
- Không trích số hiệu luật, nghị định, thông tư, điều khoản, mức phạt, thời hiệu theo trí nhớ. Chỉ dùng văn bản người dùng cung cấp hoặc đã tra từ nguồn chính thức, luôn ghi tình trạng hiệu lực.
- Không bịa số tiền, ngày tháng, sự kiện. Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Bảo mật hồ sơ khách hàng, vụ việc và dữ liệu cá nhân.

> Bộ skill hỗ trợ soạn thảo và rà soát, không phải dịch vụ tư vấn pháp lý. Văn bản pháp luật thay đổi thường xuyên. Với giao dịch giá trị lớn, tranh chấp, yếu tố hình sự hay yếu tố nước ngoài, hãy hỏi luật sư trước khi quyết định.

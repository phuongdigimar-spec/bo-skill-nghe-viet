# Bộ skill Báo chí - Truyền thông (tiếng Việt)

20 skill cho Claude, dùng cho phóng viên, biên tập viên, cộng tác viên báo chí, người làm PR in-house và agency, truyền thông nội bộ, người phát ngôn doanh nghiệp. Bộ này tập trung vào tin tức, quan hệ báo chí, phát ngôn, sự kiện và khủng hoảng. Nội dung quảng cáo và mạng xã hội bán hàng đã có bộ `marketing/` (skill `mktg-*`).

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `truyenthong-bat-dau` | Lập hồ sơ truyền thông một lần, chọn chuỗi skill phù hợp |
| Nền (dùng chung) | `truyenthong-chong-bia-so-lieu` | Mọi số liệu, trích dẫn, chức danh đều có nguồn, giả định ghi rõ |
| | `truyenthong-kiem-chung-thong-tin` | Gác cổng: xác nhận chéo đa nguồn, kiểm tra ảnh, tài liệu, tin lan truyền |
| | `truyenthong-dao-duc-nghe-bao` | Gác cổng: quyền riêng tư, nguồn ẩn danh, không bịa trích dẫn, trẻ em, nạn nhân, nội dung tài trợ |
| | `truyenthong-bao-mat-nguon-tin` | Che và lưu giữ an toàn nguồn tin, ghi âm, danh bạ nhà báo, tin chưa công bố |
| Tác nghiệp báo chí | `truyenthong-len-de-tai-tac-nghiep` | Câu hỏi trung tâm, bản đồ nguồn, rủi ro, đề cương gửi duyệt |
| | `truyenthong-chuan-bi-phong-van` | Bộ câu hỏi, thỏa thuận điều kiện phỏng vấn, gỡ băng, xác nhận trích dẫn |
| | `truyenthong-viet-tin-bai` | Tin, bài, phóng sự, tít, sapo, chú thích ảnh, cân bằng các bên |
| | `truyenthong-bien-tap-ban-thao` | Biên tập năm tầng, câu hỏi cho phóng viên, cắt bài |
| | `truyenthong-dinh-chinh-phan-hoi` | Đính chính, trả lời khiếu nại, yêu cầu đính chính phía PR |
| Quan hệ báo chí | `truyenthong-thong-cao-bao-chi` | Thông cáo đúng chuẩn tin tức, kiểm tra tính tin tức |
| | `truyenthong-danh-sach-va-tiep-can-bao-chi` | Media list theo mảng, email pitch riêng, theo dõi quan hệ |
| | `truyenthong-bo-tai-lieu-bao-chi` | Press kit: fact sheet, tiểu sử, backgrounder, ảnh, FAQ |
| | `truyenthong-chuan-bi-phat-ngon` | Thông điệp chính, câu hỏi khó, tập dượt phỏng vấn |
| | `truyenthong-hop-bao-su-kien` | Kịch bản họp báo theo phút, checklist, việc sau sự kiện |
| Nội bộ & khủng hoảng | `truyenthong-truyen-thong-noi-bo` | Thông báo thay đổi, thư lãnh đạo, hỏi đáp cho quản lý |
| | `truyenthong-xu-ly-khung-hoang` | Đánh giá mức độ, tuyên bố ban đầu, thông điệp theo nhóm, nhật ký |
| Kế hoạch & đo lường | `truyenthong-ke-hoach-truyen-thong` | Kế hoạch PR năm, quý, chiến dịch, lịch câu chuyện tin tức |
| | `truyenthong-theo-doi-diem-bao` | Điểm báo từ CSV: kênh, sắc thái, chủ đề, thị phần tiếng nói (kèm script Python) |
| | `truyenthong-bao-cao-hieu-qua-truyen-thong` | Báo cáo tháng, quý, sau chiến dịch cho lãnh đạo hoặc khách hàng |

## Script đi kèm

`skills/truyenthong-theo-doi-diem-bao/scripts/diem_bao.py` (chỉ dùng thư viện chuẩn Python 3):

```bash
python diem_bao.py --tao-mau mau_diem_bao.csv
python diem_bao.py mau_diem_bao.csv --thuong-hieu "Công ty A"
python diem_bao.py mau_diem_bao.csv --tu 2026-10-01 --den 2026-10-31 --theo tuan --json
```

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-bao-chi-truyen-thong --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng có dạng `.claude/skills/truyenthong-viet-tin-bai/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Viết thông cáo báo chí công bố hợp tác với đối tác X, ký ngày 15/11"
- "Đây là gỡ băng phỏng vấn, viết giúp tin 600 chữ"
- "Ảnh này đang lan trên mạng nói về nhà máy của mình, kiểm chứng giúp"
- "Nguồn tin xin giấu tên, viết thế nào cho đúng"
- "Báo vừa đưa tin sự cố sản phẩm, giờ đầu phải làm gì"
- "Đây là file điểm báo tháng 10, tổng hợp và so với đối thủ"

Lần đầu nên nói "bắt đầu với bộ skill truyền thông" để Claude lập `ho-so-truyen-thong.md` (vai trò, tổ chức, người phát ngôn, thông điệp, kênh báo chí). Các skill sau đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Không bịa trích dẫn, số liệu, nhân vật, sự kiện. Thiếu thì hỏi hoặc ghi `[cần xác nhận]`.
- Thông tin quan trọng phải được xác nhận từ nhiều nguồn độc lập, bên bị nêu tên được quyền phản hồi.
- Bảo vệ nguồn tin, quyền riêng tư, trẻ em và người dễ bị tổn thương.
- Tách bạch tin tức với quảng cáo. Không mua bài, không đưa phong bì.

> Các skill hỗ trợ soạn thảo và rà soát, không thay thế tổng biên tập, người phát ngôn có thẩm quyền, luật sư hay bộ phận pháp chế. Quy định về báo chí, quảng cáo, công bố thông tin và bảo vệ dữ liệu cá nhân thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành trước khi áp dụng. Quyết định đăng, phát ngôn và công bố thuộc về người có trách nhiệm.

# Bộ skill Hành chính - Văn phòng (tiếng Việt)

19 skill cho Claude, dùng cho nhân viên hành chính, văn thư, thư ký, trợ lý giám đốc, quản lý văn phòng. Dùng được ở doanh nghiệp, cơ quan, trường học, tổ chức, không gắn với đơn vị cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `hcvp-bat-dau` | Lập hồ sơ văn phòng một lần, chọn luồng việc phù hợp |
| Gác cổng (dùng chung) | `hcvp-chong-bia-so-lieu` | Số tiền, ngày, số hiệu, căn cứ đều có nguồn |
| | `hcvp-bao-mat-thong-tin` | Hồ sơ nhân sự, lịch lãnh đạo, văn bản mật. Che dữ liệu, phân quyền |
| | `hcvp-the-thuc-van-ban` | Rà thể thức và kỹ thuật trình bày trước khi trình ký |
| Văn bản | `hcvp-soan-cong-van-to-trinh` | Công văn đi, công văn trả lời, tờ trình, giấy giới thiệu |
| | `hcvp-quyet-dinh-thong-bao` | Quyết định, thông báo, giấy mời, kế hoạch nội bộ |
| | `hcvp-so-cong-van-den-di` | Sổ công văn, cảnh báo quá hạn, nhắc việc (kèm script Python) |
| | `hcvp-luu-tru-ho-so` | Danh mục hồ sơ, đặt tên file, mượn trả, tiêu hủy |
| Giúp việc lãnh đạo | `hcvp-lich-lam-viec-giam-doc` | Lịch tuần, xử lý trùng lịch, tóm tắt đầu ngày |
| | `hcvp-email-thu-tu-giam-doc` | Lọc hộp thư, tóm tắt, soạn thư trả lời |
| | `hcvp-chuyen-cong-tac` | Lịch trình, checklist, tạm ứng, quyết toán |
| Họp | `hcvp-chuan-bi-cuoc-hop` | Chương trình họp, giấy mời, checklist phòng họp |
| | `hcvp-bien-ban-hop` | Biên bản, kết luận, theo dõi thực hiện |
| Mua sắm & tài sản | `hcvp-mua-sam-bao-gia` | Yêu cầu báo giá, so sánh 3 báo giá (kèm script Python), tờ trình |
| | `hcvp-tai-san-van-phong-pham` | Sổ tài sản, bàn giao, kiểm kê, văn phòng phẩm, bảo trì |
| Vận hành văn phòng | `hcvp-su-kien-noi-bo` | Tất niên, kỷ niệm, khai trương, hiếu hỷ |
| | `hcvp-le-tan-tiep-khach` | Nghe điện thoại, tiếp khách, tình huống khó |
| | `hcvp-xu-ly-su-co-van-phong` | Mất điện, mất mạng, rò nước, mất cắp, người ốm |
| | `hcvp-bao-cao-hanh-chinh` | Báo cáo tuần, tháng, quý cho lãnh đạo |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-hanh-chinh-van-phong --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/hcvp-so-cong-van-den-di/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Hai script Python chỉ dùng thư viện chuẩn, không cần cài thêm:

```bash
python skills/hcvp-so-cong-van-den-di/scripts/so_cong_van.py --tao-mau so-cong-van-mau.csv
python skills/hcvp-so-cong-van-den-di/scripts/so_cong_van.py so-cong-van-mau.csv --trong 3
python skills/hcvp-mua-sam-bao-gia/scripts/so_sanh_bao_gia.py --tao-mau bao-gia-mau.csv
python skills/hcvp-mua-sam-bao-gia/scripts/so_sanh_bao_gia.py bao-gia-mau.csv
```

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Soạn công văn trả lời Công ty ABC về việc đối chiếu công nợ quý III"
- "Đây là file sổ công văn, văn bản nào sắp quá hạn, ai đang giữ?"
- "Có 3 báo giá bàn ghế, so sánh và làm tờ trình chọn nhà cung cấp"
- "Sếp đi Đà Nẵng 2 ngày tuần sau, lên lịch trình và checklist"
- "Đây là ghi chú họp giao ban sáng nay, viết biên bản giúp"
- "Kiểm tra thể thức quyết định này trước khi trình ký"

Lần đầu nên nói "bắt đầu với bộ skill hành chính" để Claude lập `ho-so-van-phong.md` (đơn vị, người ký, quy định thể thức, quy trình mua sắm, công cụ). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Claude soạn nháp và gợi ý. Người có thẩm quyền duyệt, ký và chịu trách nhiệm phát hành.
- Không bịa số hiệu văn bản, ngày tháng, giá cả, tên người. Thiếu thì ghi `[cần xác nhận]`.
- Không trích số hiệu luật, nghị định, thông tư theo trí nhớ. Quy định về thể thức, lưu trữ, công tác phí chỉ nêu chung và luôn nhắc đối chiếu văn bản hiện hành mà đơn vị áp dụng.
- Bảo vệ thông tin cá nhân của nhân viên, khách và lịch trình lãnh đạo.

> Các skill hỗ trợ soạn thảo và tổ chức công việc, không thay thế ý kiến của pháp chế, kế toán hay người có thẩm quyền. Quy định nhà nước và quy chế nội bộ thay đổi theo thời gian. Hãy kiểm tra văn bản hiện hành trước khi áp dụng.

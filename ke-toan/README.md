# Bộ skill Kế toán - Thuế cho doanh nghiệp nhỏ và hộ kinh doanh (tiếng Việt)

20 skill cho Claude, dùng cho kế toán nội bộ, kế toán dịch vụ nhận làm cho nhiều khách, và chủ hộ kinh doanh hay chủ doanh nghiệp nhỏ tự làm sổ sách. Không gắn với công ty hay phần mềm cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `ketoan-bat-dau` | Lập hồ sơ đơn vị một lần, chọn luồng việc phù hợp |
| Nền (dùng chung) | `ketoan-chong-bia-so-lieu` | Mọi số có chứng từ, mọi quy định tra văn bản hiện hành, ghi hiệu lực |
| | `ketoan-bao-mat-du-lieu` | Che lương, CCCD, số tài khoản. Không chia sẻ mật khẩu, chữ ký số |
| Việc hằng tháng | `ketoan-soat-hoa-don-dau-vao` | Checklist hóa đơn mua vào, người bán rủi ro, chứng từ thanh toán |
| | `ketoan-goi-y-hach-toan` | Bút toán gợi ý theo chế độ người dùng xác nhận, chờ duyệt |
| | `ketoan-doi-chieu-ngan-hang` | Khớp sao kê với sổ 112, bảng điều chỉnh số dư (kèm script Python) |
| | `ketoan-doi-chieu-cong-no` | Tuổi nợ, chênh lệch, biên bản đối chiếu công nợ |
| | `ketoan-khoa-so-cuoi-thang` | Checklist khóa sổ theo thứ tự, kiểm tra chéo |
| Thuế | `ketoan-lich-han-nop` | Lịch hạn nộp theo kỳ khai, có cột nguồn, nhắc tra lịch chính thức |
| | `ketoan-chuan-bi-to-khai` | Số nháp tờ khai GTGT, TNCN, TNDN, đối chiếu chéo |
| | `ketoan-chi-phi-duoc-tru` | Rà chi phí có nguy cơ không được trừ khi tính thuế TNDN |
| | `ketoan-giai-trinh-co-quan-thue` | Khung công văn giải trình, danh mục tài liệu chứng minh |
| | `ketoan-ho-kinh-doanh` | Sổ ghi chép tối thiểu, số liệu kê khai cho hộ kinh doanh |
| Lương & tài sản | `ketoan-tinh-luong-bao-hiem` | Bảng lương, bảo hiểm, thuế TNCN, tỷ lệ do người dùng xác nhận |
| | `ketoan-tai-san-khau-hao` | Phân loại tài sản, sổ theo dõi, khấu hao, thanh lý |
| | `ketoan-kiem-ke-kho` | Kế hoạch kiểm kê, xử lý chênh lệch, tồn kho âm |
| Quản trị cho chủ DN | `ketoan-du-bao-dong-tien` | Dòng tiền 13 tuần, tuần thiếu tiền, phương án |
| | `ketoan-thu-hoi-no` | Phân nhóm nợ quá hạn, chuỗi nhắc nợ, mẫu email |
| | `ketoan-doc-bao-cao-tai-chinh` | Giải thích báo cáo tài chính và chỉ số bằng lời dễ hiểu |
| | `ketoan-ngan-sach-thuc-te` | Lập ngân sách, so sánh thực tế, phân tích chênh lệch |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-ke-toan --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/ketoan-doi-chieu-ngan-hang/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

Script `ketoan-doi-chieu-ngan-hang/scripts/khop_sao_ke.py` chỉ cần Python 3, không cài thêm thư viện. Chạy thử: `python khop_sao_ke.py --tao-mau mau` rồi làm theo dòng hướng dẫn script in ra.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Đây là sao kê ngân hàng và sổ 112 tháng 10, khớp giúp mình"
- "Mua máy lạnh 18 triệu cho văn phòng thì hạch toán thế nào?"
- "Thuế gửi thông báo hỏi vì sao doanh thu quý 3 lệch hóa đơn, viết công văn giúp"
- "Tháng 12 có đủ tiền trả lương và thưởng Tết không?"

Lần đầu nên nói "bắt đầu với bộ skill kế toán" để Claude lập `ho-so-don-vi.md` (loại hình, chế độ kế toán, phương pháp thuế GTGT, kỳ khai, phần mềm). Các skill sau đọc hồ sơ này, không hỏi lại. Kế toán dịch vụ nên để mỗi khách một thư mục riêng.

## Nguyên tắc chung của bộ skill

- Không bịa số liệu. Mọi số phải truy được về chứng từ.
- Không nêu thuế suất, tỷ lệ bảo hiểm, mức giảm trừ, ngưỡng, hạn nộp theo trí nhớ. Người dùng xác nhận theo văn bản hiện hành, ghi rõ nguồn và hiệu lực.
- Không tự trích số hiệu văn bản pháp luật nếu không chắc chắn. Kể cả khi chắc, vẫn nhắc kiểm tra hiệu lực.
- Bút toán, tờ khai, công văn đều là bản nháp chờ người có trách nhiệm duyệt.
- Bảo vệ dữ liệu lương, CCCD, tài khoản ngân hàng, mật khẩu, chữ ký số.

> Các skill hỗ trợ soạn thảo, đối chiếu và phân tích. Chúng không thay chữ ký, trách nhiệm của kế toán, kế toán trưởng, người đại diện theo pháp luật, cũng không thay tư vấn thuế hay tư vấn pháp lý. Quy định thuế, kế toán, bảo hiểm thay đổi thường xuyên. Hãy kiểm tra văn bản hiện hành trước khi áp dụng.

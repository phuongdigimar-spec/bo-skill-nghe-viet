# Bộ skill Nhân sự - Tuyển dụng (tiếng Việt)

20 skill cho Claude, dùng cho HR doanh nghiệp, chủ doanh nghiệp nhỏ hoặc cửa hàng tự tuyển người, trưởng nhóm. Dùng được ở mọi ngành (bán lẻ, F&B, sản xuất, văn phòng, dịch vụ, công nghệ…), không gắn với công ty cụ thể nào.

## Danh sách skill

| Nhóm | Skill | Làm gì |
|---|---|---|
| Bắt đầu | `nhansu-bat-dau` | Lập hồ sơ tổ chức một lần, chọn luồng việc phù hợp |
| Gác cổng (dùng chung) | `nhansu-bao-mat-du-lieu-nhan-su` | Che CV, lương, CCCD, số tài khoản. Phân quyền xem |
| | `nhansu-chong-thien-kien` | Rà tin tuyển, câu hỏi, đánh giá để không phân biệt giới, tuổi, vùng miền, hôn nhân |
| Tuyển dụng | `nhansu-viet-jd` | Mô tả công việc rõ trách nhiệm, kết quả, yêu cầu bắt buộc/ưu tiên |
| | `nhansu-dang-tin-tuyen-dung` | Tin tuyển cho từng kênh, lịch đăng, đo kênh hiệu quả |
| | `nhansu-sang-loc-cv` | Bảng tiêu chí có trọng số, chấm điểm hàng loạt (kèm script Python) |
| | `nhansu-cau-hoi-phong-van` | Câu hỏi STAR theo năng lực, phiếu chấm hội đồng |
| | `nhansu-thu-ung-vien` | Thư mời, từ chối, offer, trả lời mặc cả lương |
| Hội nhập & phát triển | `nhansu-onboarding-thu-viec` | Kế hoạch 30-60-90 ngày, đánh giá kết thúc thử việc |
| | `nhansu-kpi-okr-vi-tri` | KPI/OKR theo vị trí, công thức, nguồn dữ liệu, trọng số |
| | `nhansu-danh-gia-hieu-suat` | Tự đánh giá, phiếu quản lý, buổi 1-1, kế hoạch cải thiện |
| | `nhansu-ke-hoach-dao-tao` | Phân tích nhu cầu, ma trận kỹ năng, giáo án, đo hiệu quả |
| | `nhansu-khao-sat-gan-ket` | Khảo sát ẩn danh, eNPS, kế hoạch hành động |
| Lương & vận hành | `nhansu-soat-cham-cong` | Tìm lỗi chấm công trước khi tính lương |
| | `nhansu-khung-luong-thuong` | Khung lương theo ngạch, quy chế thưởng, tính thưởng |
| | `nhansu-so-tay-noi-quy` | Sổ tay nhân viên, nội quy, bản rút gọn một trang |
| | `nhansu-thong-bao-noi-bo` | Thông báo đa kênh, cả tin khó |
| Quan hệ lao động | `nhansu-quy-trinh-ky-luat` | Xử lý vi phạm theo bậc, hồ sơ, thư nhắc nhở |
| | `nhansu-thoi-viec-giu-nguoi` | Trò chuyện giữ người, phỏng vấn thôi việc, bàn giao, tỷ lệ nghỉ |
| | `nhansu-tra-cuu-quy-dinh-lao-dong` | Tra quy định có nguồn chính thức, ghi hiệu lực, biết khi nào hỏi luật sư |

## Cài đặt

**Cài nhanh trong Claude Code** (bản 2.1.275 trở lên):

```
/plugin install nghe-nhan-su --marketplace phuongdigimar-spec/bo-skill-nghe-viet
```

Hoặc cài tay theo các cách dưới đây.

**Claude Code** (Windows / macOS / Linux): copy từng thư mục trong `skills/` vào thư mục skill cá nhân.

- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Kết quả đúng sẽ có dạng `.claude/skills/nhansu-sang-loc-cv/SKILL.md`. Mở lại Claude Code là dùng được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities (Skills), nén từng thư mục skill thành `.zip` rồi tải lên.

## Cách dùng

Cứ nói việc bình thường, Claude sẽ tự chọn skill. Ví dụ:

- "Cửa hàng mình cần tuyển 2 bạn thu ngân ca tối, viết JD và tin đăng Facebook giúp"
- "Có 40 CV nhân viên kinh doanh, lập tiêu chí và chấm điểm giúp mình"
- "Mai phỏng vấn kế toán tổng hợp, soạn câu hỏi STAR và phiếu chấm"
- "Bạn mới sắp hết thử việc, đánh giá thế nào cho công bằng?"
- "Đây là file chấm công tháng 10, soát lỗi trước khi tính lương"

Lần đầu nên nói "bắt đầu với bộ skill nhân sự" để Claude lập `ho-so-to-chuc.md` (quy mô, cơ cấu, chính sách lương thưởng phúc lợi, văn hóa, giọng văn). Các skill sau sẽ đọc hồ sơ này, không hỏi lại.

## Nguyên tắc chung của bộ skill

- Con người ra quyết định tuyển, cho nghỉ, kỷ luật, tăng lương. AI chỉ soạn thảo, chấm sơ bộ và gợi ý.
- Không bịa mức lương thị trường, tỷ lệ bảo hiểm, thời hạn luật định. Thiếu nguồn thì ghi rõ là giả định hoặc cần kiểm tra.
- Không trích số hiệu văn bản luật theo trí nhớ. Luôn dẫn nguồn chính thức và ghi hiệu lực.
- Bảo mật CV, lương, CCCD, kết quả đánh giá, hồ sơ kỷ luật.
- Không phân biệt đối xử theo giới tính, tuổi, vùng miền, tình trạng hôn nhân, ngoại hình.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế tư vấn pháp lý. Quy định lao động, mức lương tối thiểu và tỷ lệ bảo hiểm thay đổi theo thời gian. Hãy kiểm tra quy định hiện hành và hỏi luật sư với các ca phức tạp.

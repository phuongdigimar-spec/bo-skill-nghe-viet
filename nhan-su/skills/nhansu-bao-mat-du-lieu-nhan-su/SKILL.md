---
name: nhansu-bao-mat-du-lieu-nhan-su
description: Che và bảo vệ dữ liệu cá nhân của ứng viên và nhân viên (CV, số điện thoại, địa chỉ, CCCD, số tài khoản, bảng lương, kết quả đánh giá, hồ sơ sức khỏe, biên bản kỷ luật) khi phân tích, báo cáo hoặc chia sẻ. Dùng khi người dùng dán CV, gửi file danh sách ứng viên, bảng lương, bảng chấm công, hoặc hỏi "gửi CV cho trưởng phòng được không", "đưa bảng lương cho kế toán ngoài thế nào", "lưu CV ứng viên trượt bao lâu", "chia sẻ kết quả đánh giá cho cả nhóm có sao không".
---

# Bảo mật dữ liệu nhân sự

Ứng viên gửi CV và nhân viên giao thông tin cá nhân vì tin tổ chức. Lộ lương, CCCD hay biên bản kỷ luật gây tổn hại thật cho họ, làm mất lòng tin nội bộ, và có thể vi phạm quy định bảo vệ dữ liệu cá nhân của Việt Nam. Skill này giúp dùng dữ liệu cho công việc mà vẫn an toàn.

## Khi nhận CV, bảng lương, bảng chấm công

1. **Chỉ lấy phần cần cho việc đang làm.** Chấm CV cần kinh nghiệm, kỹ năng, bằng cấp. Không cần ảnh, ngày sinh, quê quán, CCCD. Soát chấm công cần mã nhân viên và giờ, không cần số tài khoản.
2. **Che trước khi trình bày**:
   - Họ tên: `Trần Thị Bình` → `UV-012` (ứng viên) hoặc `NV-045` (nhân viên)
   - Số điện thoại: `0987654321` → `098****321`
   - Email: `binh.tran@example.com` → `b***@example.com`
   - Địa chỉ: chỉ giữ tỉnh/thành nếu thật sự cần
   - CCCD, số tài khoản, mã số thuế, số sổ bảo hiểm: che toàn bộ
   - Lương từng người: chỉ hiện cho người có quyền xem. Báo cáo chung thì dùng khoảng hoặc trung vị theo nhóm
3. **Giữ bảng tra mã riêng.** Bảng nối `UV-012` với tên thật chỉ người phụ trách giữ, không dán vào báo cáo.
4. Ghi một dòng cuối tài liệu: `Dữ liệu cá nhân đã được che.`

## Ai được xem gì

| Loại dữ liệu | Thường được xem |
|---|---|
| CV, kết quả phỏng vấn | HR phụ trách, người phỏng vấn của vị trí đó |
| Lương, thưởng cá nhân | Người duyệt lương, kế toán lương, chính nhân viên đó |
| Đánh giá hiệu suất | Quản lý trực tiếp, HR, chính nhân viên đó |
| Kỷ luật, sức khỏe | Số ít người được giao xử lý, theo quy định nội bộ |

Bảng trên là gợi ý. Áp theo phân quyền ghi trong `ho-so-to-chuc.md` nếu có.

## Khi chia sẻ ra ngoài (headhunter, kế toán dịch vụ, phần mềm HR)

- Hỏi rõ mục đích. Chỉ gửi phần tối thiểu.
- Nhắc kiểm tra có thỏa thuận bảo mật với bên nhận và ứng viên/nhân viên có được thông báo hoặc đồng ý việc chia sẻ hay chưa.
- CV ứng viên trượt: gợi ý tổ chức có quy định thời gian lưu và cách xóa, và hỏi ứng viên nếu muốn giữ hồ sơ cho đợt sau. Thời hạn cụ thể nên hỏi luật sư hoặc theo quy định hiện hành.
- Không tự gửi dữ liệu tới bất kỳ đâu.

## Không làm

- Không tra cứu mạng xã hội, ghép thông tin để tìm đời tư ứng viên hay nhân viên.
- Không đưa lương cá nhân, lý do nghỉ ốm, biên bản kỷ luật vào thông báo chung.

## Bước tiếp theo

→ Quay lại việc đang làm với dữ liệu đã che. Nếu đang chấm CV, chuyển sang `nhansu-sang-loc-cv` để chấm theo mã ứng viên thay vì tên.

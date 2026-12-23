---
name: fnb-xep-ca-chi-phi-lao-dong
description: 'Xếp lịch ca làm cho nhân viên quán ăn, nhà hàng, quán cà phê theo lượng khách từng khung giờ, tính chi phí lao động theo ca và theo doanh thu, cân đối nhân viên toàn thời gian và bán thời gian, xử lý đổi ca, nghỉ đột xuất. Dùng khi quản lý nói "xếp lịch tuần sau", "giờ trưa thiếu người tối thì dư", "chi phí lương cao quá", "nhân viên xin đổi ca", "cần thêm mấy người cho cuối tuần", "tính giờ công part-time", hoặc gửi file chấm công, file doanh thu theo giờ.'
---

# Xếp ca và chi phí lao động

Chi phí nhân sự thường là khoản lớn thứ hai sau nguyên liệu. Thiếu người giờ cao điểm thì khách chờ, review xấu. Dư người giờ vắng thì tiền lương chảy đi. Xếp ca theo dữ liệu khách từng khung giờ giúp cân bằng hai chuyện này.

## Đầu vào cần hỏi

- Doanh thu hoặc số đơn theo khung giờ, theo thứ trong tuần (từ phần mềm bán hàng).
- Danh sách nhân viên: vị trí, kỹ năng (bếp, pha chế, phục vụ, thu ngân), loại hợp đồng, giờ có thể làm, mức lương hoặc đơn giá giờ.
- Định mức do quán chọn: một phục vụ lo được khoảng bao nhiêu bàn, một bếp ra được bao nhiêu món mỗi giờ. Chưa có thì đề nghị đo trong tuần, không tự đưa con số.
- Quy định nội bộ về ca, giờ nghỉ, làm thêm giờ.

## Quy trình

1. Vẽ đường cầu: số đơn trung bình theo từng giờ, từng thứ.
2. Quy ra số người cần theo vị trí dựa trên định mức của quán.
3. Xếp ca phủ đường cầu. Người toàn thời gian giữ khung nền, bán thời gian phủ giờ cao điểm.
4. Kiểm tra: mỗi ca có người đủ kỹ năng mở hoặc đóng, có trưởng ca, không ai vượt giờ quy định.
5. Tính chi phí: tổng giờ × đơn giá, cộng phụ cấp. So với doanh thu dự kiến.

```
Chi phí lao động % = tổng chi phí lương kỳ ÷ doanh thu cùng kỳ
Doanh thu mỗi giờ công = doanh thu ÷ tổng giờ công
```

## Khung lịch

```
LỊCH CA TUẦN <từ ngày – đến ngày>
| Nhân viên | Vị trí | T2 | T3 | T4 | T5 | T6 | T7 | CN | Tổng giờ |
|---|---|---|---|---|---|---|---|---|---|
| A. | Bếp | 9–14 | 9–14 | nghỉ | ... | | | | |
Giờ cao điểm thiếu người: <...> | Giờ dư người: <...>
Chi phí dự kiến: ... | Doanh thu dự kiến: ... [nguồn] | Tỷ lệ: ...%
```

## Đổi ca và nghỉ đột xuất

- Đổi ca phải cùng kỹ năng, quản lý duyệt, ghi lại.
- Danh sách người có thể gọi thêm khi có người nghỉ, xếp theo kỹ năng.

## Nguyên tắc

- Giờ làm tối đa, làm thêm giờ, ca đêm, nghỉ lễ, đóng bảo hiểm: theo pháp luật lao động hiện hành và hợp đồng. Không nêu con số theo trí nhớ, nhắc kiểm tra văn bản hoặc hỏi kế toán, nhân sự.
- Lương từng người là thông tin riêng, không đưa lên lịch dán chung (xem `fnb-bao-mat-du-lieu`).
- Quản lý quyết định lịch cuối cùng, có tính tới hoàn cảnh nhân viên.

## Bước tiếp theo

→ `fnb-dao-tao-nhan-vien` nếu thiếu người đa kỹ năng. → `fnb-bao-cao-doanh-thu` để theo dõi chi phí lao động theo tháng.

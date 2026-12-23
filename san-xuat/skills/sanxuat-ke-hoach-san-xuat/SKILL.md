---
name: sanxuat-ke-hoach-san-xuat
description: 'Lập kế hoạch sản xuất tuần hoặc tháng từ đơn hàng, tồn kho, năng lực máy và nhân lực: tính tải so với năng lực, xếp thứ tự đơn theo ngày giao, chỉ ra đơn có nguy cơ trễ, đề xuất tăng ca hay dời đơn. Dùng khi người dùng nói "lên kế hoạch sản xuất tuần sau", "đơn này có kịp giao không", "xưởng có nhận thêm đơn được không", "xếp lịch chạy máy", "chuyền nào đang quá tải", "khách gấp, chen đơn được không", hoặc khi có đơn mới cần báo ngày giao.'
---

# Kế hoạch sản xuất

Kế hoạch sai thì hoặc trễ giao, hoặc máy và người ngồi chờ. Hứa ngày giao mà không tính năng lực là nguồn gốc của tăng ca liên miên và khiếu nại. Skill này so tải với năng lực trước khi hứa.

## Đầu vào cần hỏi

1. Danh sách đơn: mã hàng, số lượng, ngày giao, mức ưu tiên.
2. Tồn kho thành phẩm và bán thành phẩm (nếu có).
3. Năng lực: chuyền/máy nào làm được mã nào, sản lượng thực tế mỗi giờ (lấy từ báo cáo ca, không lấy công suất trên catalogue).
4. Thời gian làm việc: số ca, giờ mỗi ca, ngày nghỉ, lịch bảo trì đã lên.
5. Thời gian chuyển đổi khuôn/mã hàng.
6. Vật tư: đã đủ chưa, ngày về của vật tư còn thiếu.

## Quy trình

1. **Tính nhu cầu thực**: số lượng đơn trừ tồn kho, cộng tỷ lệ hao hụt mà xưởng đã đo được.
2. **Tính giờ cần**: nhu cầu chia sản lượng thực tế mỗi giờ, cộng thời gian chuyển đổi.
3. **So tải với năng lực** theo từng chuyền, từng tuần. Tải trên 100% là quá tải. Nên chừa khoảng trống cho sự cố, mức chừa do xưởng tự quyết dựa trên lịch sử dừng máy.
4. **Xếp thứ tự**: ngày giao sớm trước, gom mã giống nhau để giảm chuyển đổi, đơn chờ vật tư xếp sau ngày vật tư về.
5. **Chỉ ra rủi ro**: đơn trễ, chuyền quá tải, vật tư chưa có.
6. **Đề xuất xử lý**, để người phụ trách chọn: tăng ca, chuyển chuyền, giao từng phần, xin dời ngày, gia công ngoài.

## Khung kết quả

```
Kế hoạch tuần <…> | Lập ngày: <…>
| Chuyền | Giờ có | Giờ cần | Tải % | Ghi chú |
| Thứ tự | Mã hàng | SL | Chuyền | Bắt đầu | Kết thúc | Ngày giao | Trạng thái |
Đơn có nguy cơ trễ: <mã, lý do, số ngày trễ dự kiến>
Phương án: <A/B/C kèm chi phí, tác động>
Giả định: <sản lượng/giờ lấy từ đâu, tỷ lệ hao hụt>
```

## Nguyên tắc

- Sản lượng mỗi giờ phải là số thực tế đã đạt, không lấy con số mong muốn. Xem `sanxuat-chong-bia-so-lieu`.
- Tăng ca phải nằm trong giới hạn giờ làm thêm theo quy định hiện hành và nội quy công ty. Không xếp kế hoạch dựa trên làm thêm vượt mức.
- Không cắt lịch bảo trì phòng ngừa để chạy hàng mà không báo người phụ trách bảo trì.
- Kế hoạch là đề xuất. Người phụ trách kế hoạch hoặc giám đốc sản xuất chốt và báo ngày giao cho khách.

## Bước tiếp theo

→ `sanxuat-can-bang-chuyen` nếu một chuyền quá tải do điểm nghẽn. → `sanxuat-bao-tri-phong-ngua` để khớp lịch bảo trì với kế hoạch.

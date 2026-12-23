---
name: cntt-uoc-luong-bao-gia
description: 'Ước lượng công sức và lập báo giá dự án phần mềm, nhất là dự án outsourcing: chia WBS, ước lượng ba điểm (lạc quan, khả dĩ, bi quan), cộng các phần hay quên (quản lý dự án, kiểm thử, triển khai, bảo hành, họp), quy ra ngày công và chi phí theo đơn giá công ty, ghi giả định và phạm vi ngoài. Dùng khi người dùng nói "báo giá app này bao nhiêu", "ước lượng dự án", "khách hỏi làm mất bao lâu", "lập proposal", "fixed price hay T&M", "estimate lại sau khi khách đổi yêu cầu".'
---

# Ước lượng công sức và báo giá

Báo giá thấp thì lỗ, báo giá cao thì mất hợp đồng, báo giá mơ hồ thì cãi nhau lúc nghiệm thu. Ước lượng tốt không phải đoán đúng con số, mà là con số có căn cứ, có khoảng dao động và có giả định rõ ràng.

## Đầu vào cần hỏi

- Tài liệu yêu cầu hoặc đặc tả. Thiếu thì ước lượng ở mức thô và ghi rõ độ tin cậy thấp.
- Mô hình hợp đồng: fixed price, time and material, hay đội riêng theo tháng.
- Đơn giá ngày công theo vai trò của công ty. **Không tự lấy giá thị trường**, hỏi người dùng.
- Dữ liệu dự án tương tự đã làm (nếu có), velocity của team.
- Hạn khách mong muốn, số người có thể bố trí.

## Quy trình

1. **Chia WBS** đến mức mỗi đầu việc khoảng 0,5–5 ngày công.
2. **Ước lượng ba điểm** cho từng đầu việc: O (lạc quan), M (khả dĩ), P (bi quan). Kỳ vọng E = (O + 4M + P) ÷ 6.
3. **Cộng phần hay quên**, tính theo tỷ lệ công ty thường dùng (hỏi người dùng, không tự đặt): quản lý dự án, BA, kiểm thử, sửa lỗi, review code, triển khai, tài liệu, họp với khách, bảo hành.
4. **Cộng dự phòng rủi ro** cho phần mơ hồ hoặc công nghệ mới, ghi lý do.
5. **Quy ra chi phí:** ngày công từng vai trò × đơn giá.
6. **Lịch:** chia cho số người thực tế, tính cả nghỉ lễ và thời gian chờ khách phản hồi.

## Khung báo giá

```markdown
# Báo giá: <dự án> | Phiên bản <x> | Ngày <…> | Hiệu lực đến <…>
1. Phạm vi công việc (dẫn mã yêu cầu)
2. Bảng ước lượng
| Hạng mục | O | M | P | E (ngày công) | Vai trò |
3. Phần bổ sung: PM … | QA … | Triển khai … | Bảo hành … (tỷ lệ do công ty xác nhận)
4. Dự phòng rủi ro: … ngày công, lý do …
5. Tổng ngày công và chi phí theo vai trò
6. Lịch dự kiến và các mốc thanh toán đề xuất
7. Giả định (khách cung cấp gì, khi nào, ai duyệt trong bao lâu)
8. Ngoài phạm vi
9. Điều kiện thay đổi phạm vi (dẫn quy trình cntt-quan-ly-thay-doi)
```

## Nguyên tắc

- Ước lượng do người sẽ làm hoặc người có kinh nghiệm xác nhận. Claude gợi ý cấu trúc và phát hiện chỗ thiếu, không chốt con số thay team.
- Luôn trình bày khoảng (E và mức bi quan), tránh một con số duy nhất tạo kỳ vọng sai.
- Thuế, điều khoản thanh toán, phạt chậm tiến độ trong hợp đồng: để bộ phận pháp chế và kế toán xử lý theo quy định hiện hành.
- Mọi đơn giá và tỷ lệ phải có nguồn từ công ty (xem `cntt-chong-bia-so-lieu`).

## Bước tiếp theo

→ `cntt-uoc-luong-sprint` để chuyển ước lượng thành kế hoạch sprint, hoặc `cntt-bao-cao-tien-do` khi dự án bắt đầu chạy.

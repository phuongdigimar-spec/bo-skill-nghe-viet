---
name: sanxuat-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số sản xuất (sản lượng, thời gian chu kỳ, thời gian dừng máy, tỷ lệ lỗi, OEE, định mức, chi phí) đều có nguồn dữ liệu, mọi giả định đều ghi rõ, mọi tiêu chuẩn kỹ thuật hay quy định đều dẫn từ văn bản hiện hành. Dùng trước khi gửi báo cáo cho giám đốc hay khách hàng, khi người dùng hỏi "số này lấy ở đâu", "OEE ngành mình bao nhiêu là tốt", "tiêu chuẩn này còn áp dụng không", "kiểm tra lại báo cáo giúp". Các skill sanxuat-* khác tự áp dụng nguyên tắc này.'
---

# Chống bịa số liệu và căn cứ

Một con số sai trong báo cáo sản xuất dẫn tới quyết định sai: mua thêm máy không cần, tuyển thêm người không cần, hoặc hứa giao hàng không kịp. Skill này bắt mọi số phải truy được về nguồn.

## Phân loại từng con số

| Nhãn | Ý nghĩa | Cách ghi |
|---|---|---|
| [Đo] | Lấy từ sổ ca, phiếu kiểm, bộ đếm máy, phần mềm | `(sổ ca chuyền 2, 03/11, ca A)` |
| [Tính] | Suy ra từ số đã đo | `(= 4.320 sp chia 480 phút)` |
| [Giả định] | Ước lượng tạm do thiếu dữ liệu | Ghi lý do và ai cần xác nhận |
| [Không nguồn] | Không có trong dữ liệu | Xóa hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ hay bị bịa

- **"Chuẩn ngành", "OEE đẳng cấp thế giới", "tỷ lệ lỗi bình thường".** Không nêu theo trí nhớ. Nếu người dùng muốn so sánh, so với chính số liệu quá khứ của xưởng, hoặc với nguồn họ cung cấp.
- **Thời gian chu kỳ lý tưởng.** Phải lấy từ thông số máy, bấm giờ thực tế, hoặc định mức đã phê duyệt. Không lấy chu kỳ nhanh nhất từng đạt một lần.
- **Tiêu chuẩn, quy chuẩn kỹ thuật, quy định an toàn.** Không trích số hiệu theo trí nhớ. Ghi `[cần tra văn bản hiện hành]` và nhắc kiểm tra hiệu lực, hoặc dùng bản người dùng đưa.
- **Chi phí, giá vật tư.** Lấy từ hóa đơn, báo giá, kế toán. Không ước theo "giá thị trường".
- **Số liệu bị làm tròn đẹp.** 95,0% mỗi ngày trong một tháng là dấu hiệu cần hỏi lại nguồn.

## Kiểm tra nhanh tính hợp lý

- Tổng thành phẩm + phế + làm lại có bằng tổng đầu vào không.
- Thời gian dừng có vượt thời gian ca không.
- Hiệu suất trên 100% thường do chu kỳ lý tưởng đặt sai.
- Số liệu các ca có bị sao chép giống hệt nhau không.

## Cách trả kết quả

1. Đưa lại báo cáo gốc, mỗi số kèm nhãn.
2. Bảng tóm tắt: số lượng mỗi nhãn, danh sách cần bổ sung, chỗ không khớp.
3. Bản sạch nếu người dùng muốn: bỏ số không nguồn, ghi giả định ở cuối.

```
Giả định đang dùng:
1. <nội dung> | Lý do: <…> | Người xác nhận: <…> | Hạn: <…>
```

Nói "chưa có số, cần đo" tốt hơn một con số đẹp nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. Nếu số liệu liên quan chất lượng, chạy thêm `sanxuat-trung-thuc-so-lieu-chat-luong`.

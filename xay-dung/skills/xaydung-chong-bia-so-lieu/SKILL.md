---
name: xaydung-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số và căn cứ kỹ thuật trong hồ sơ xây dựng đều truy được về nguồn: khối lượng từ bản vẽ, đơn giá từ báo giá hoặc công bố giá, định mức, mác vật liệu, dung sai, thời gian chờ, quy chuẩn tiêu chuẩn; giả định ghi rõ, thiếu thì đánh dấu cần xác nhận. Dùng trước khi gửi dự toán, báo giá, hồ sơ thanh toán, báo cáo, hoặc khi người dùng hỏi "đơn giá này lấy ở đâu", "định mức bao nhiêu", "tiêu chuẩn quy định thế nào", "kiểm tra lại giúp số liệu". Các skill xaydung-* khác nên tự áp dụng.'
---

# Chống bịa số liệu và căn cứ kỹ thuật

Trong xây dựng, một con số sai có thể làm hụt tiền, đổ nhầm khối lượng hoặc sai kỹ thuật. Một tiêu chuẩn nhớ sai có thể dẫn tới nghiệm thu sai. Skill này bắt mọi số và mọi căn cứ phải truy được về nguồn.

## Phân loại từng con số

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Lấy từ bản vẽ đã duyệt, hợp đồng, báo giá, biên bản, file người dùng đưa | `(KC-03, trục A-B)`, `(báo giá NCC ngày 02/11)` |
| 🧮 Tính ra | Suy từ số có nguồn | `(= 6 × 1,4 × 1,4 × 0,4)` |
| ⚠️ Giả định | Ước lượng tạm do thiếu dữ liệu | `giả định: hao hụt …% theo kinh nghiệm đội, cần xác nhận` |
| ❌ Không nguồn | Theo trí nhớ, nghe nói | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ dễ bịa nhất

- **Đơn giá vật liệu, nhân công, ca máy.** Giá đổi theo thời điểm và địa phương. Lấy từ báo giá nhà cung cấp, hợp đồng, hoặc công bố giá của địa phương mà người dùng đưa, ghi ngày.
- **Định mức, hao hụt.** Lấy theo bộ định mức người dùng đang áp dụng hoặc số đội thi công xác nhận. Không tự đặt.
- **Thông số kỹ thuật**: mác bê tông, cường độ thép, chiều dày lớp bảo vệ, thời gian tháo cốp pha, dung sai. Lấy theo bản vẽ và chỉ dẫn kỹ thuật của công trình.
- **Quy chuẩn, tiêu chuẩn.** Không trích số hiệu hay điều khoản khi không chắc chắn tuyệt đối. Kể cả khi chắc, nhắc kiểm tra phiên bản hiện hành và yêu cầu riêng của hợp đồng.
- **Thủ tục pháp lý**: giấy phép, thông báo khởi công, điều kiện năng lực. Chỉ nêu chung, nhắc hỏi cơ quan quản lý xây dựng địa phương.

## Kiểm tra đơn vị

Lỗi đơn vị rất hay gặp: mm lẫn m, m² lẫn m³, kg lẫn tấn, cái lẫn bộ. Với bảng khối lượng dài, chạy script của `xaydung-tong-hop-khoi-luong` để bắt lỗi tự động.

## Mẫu ghi chú nguồn

```
Nguồn và giả định
- Khối lượng: <bản vẽ số, phiên bản, ngày>
- Đơn giá: <báo giá / hợp đồng / công bố giá, ngày>
- Định mức, hao hụt: <bộ định mức hoặc số đội xác nhận>
- Thông số kỹ thuật: <bản vẽ, chỉ dẫn kỹ thuật>
- Giả định: <liệt kê, ai cần xác nhận>
```

## Cách trả kết quả

1. Đưa lại bảng gốc, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung.
3. Nếu người dùng muốn, viết bản sạch có mục giả định ở cuối.

Nói "chưa có căn cứ, cần hỏi thiết kế" tốt hơn đưa một con số trông chắc chắn nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. → `xaydung-ranh-gioi-trach-nhiem-ky-su` nếu câu hỏi chạm tới tính toán kết cấu hay thay đổi thiết kế.

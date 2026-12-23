---
name: fnb-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số trong vận hành quán ăn, nhà hàng, quán cà phê đều có nguồn: giá nguyên liệu, food cost, doanh thu, hao hụt, lương, tỷ lệ so sánh. Giả định phải ghi rõ, không nói theo trí nhớ. Dùng trước khi chốt giá bán, gửi báo cáo cho chủ quán hay nhà đầu tư, đàm phán với nhà cung cấp, hoặc khi người dùng hỏi "số này lấy đâu ra", "food cost chuẩn ngành bao nhiêu", "giá thịt bò giờ bao nhiêu", "kiểm tra lại giúp". Các skill fnb-* khác nên tự áp dụng nguyên tắc này.'
---

# Chống bịa số liệu

Ngành F&B lãi mỏng. Một giá nguyên liệu nhớ sai vài nghìn đồng, nhân với hàng trăm suất mỗi ngày, đủ làm sai cả kế hoạch giá. Một "tỷ lệ chuẩn ngành" nghe ở đâu đó có thể không hợp với mô hình của quán. Skill này bắt mọi con số truy được về nguồn.

## Phân loại từng con số

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Hóa đơn nhập, báo giá NCC, file phần mềm bán hàng, sổ kiểm kê, bảng lương | `(HĐ NCC A ngày 02/11)`, `(xuất POS tháng 10)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức: `(= 80g ÷ 90% × 280.000đ/kg)` |
| ⚠️ Giả định | Ước lượng tạm khi thiếu dữ liệu | Ghi `giả định`, lý do, ai cần xác nhận |
| ❌ Không nguồn | Không có trong dữ liệu | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ hay bị bịa

- **Giá nguyên liệu, giá thị trường.** Giá đổi theo mùa, vùng, nhà cung cấp. Luôn lấy từ hóa đơn hoặc báo giá gần nhất của quán, ghi ngày.
- **"Food cost chuẩn 30%", "chi phí nhân sự nên dưới X%".** Không đưa như sự thật. Hỏi mục tiêu do chính chủ quán đặt, ghi rõ đó là mục tiêu của quán.
- **Tỷ lệ thu hồi (yield) và hao hụt.** Phải cân đo thật tại bếp. Chưa đo thì ghi giả định và đề nghị đo trong tuần.
- **Lượng khách, doanh thu dự kiến.** Tách rõ số thực tế và số kỳ vọng.
- **Phí, thuế, quy định.** Không nêu mức hoa hồng app, thuế suất, mức phạt theo trí nhớ. Hỏi con số trên hợp đồng hoặc ghi `[cần tra văn bản hiện hành]`.
- **Đánh giá của khách.** Chỉ dùng review có thật, không viết review giả.

## Cách trả kết quả

1. Đưa lại bảng hoặc văn bản, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung, ai bổ sung, trước ngày nào.
3. Khi người dùng muốn, viết bản sạch: bỏ số ❌, gom giả định xuống cuối.

```
Giả định đang dùng:
1. <nội dung> | Lý do: <...> | Người xác nhận: <bếp trưởng/kế toán> | Hạn: <ngày>
```

Nói "chưa chắc, cần kiểm" tốt hơn một con số trông chắc chắn nhưng sai. Người chốt giá và ký báo cáo vẫn chịu trách nhiệm cuối cùng.

## Bước tiếp theo

→ Quay lại skill đang làm dở. → `fnb-tinh-food-cost` nếu số cần kiểm là giá vốn món.

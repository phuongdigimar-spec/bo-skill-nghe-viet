---
name: ketoan-chong-bia-so-lieu
description: Kiểm tra để mọi con số kế toán đều có chứng từ gốc và mọi quy định thuế đều dẫn từ văn bản hiện hành, có ghi hiệu lực, không nói theo trí nhớ. Dùng trước khi nộp tờ khai, gửi báo cáo cho chủ doanh nghiệp, gửi giải trình cho cơ quan thuế, hoặc khi người dùng hỏi "số này lấy ở đâu", "thuế suất này còn đúng không", "kiểm tra lại giúp có chỗ nào sai", "quy định này áp dụng từ bao giờ". Các skill ketoan-* khác nên tự áp dụng nguyên tắc của skill này.
---

# Chống bịa số liệu và quy định

Trong kế toán, một con số không có chứng từ là rủi ro bị loại chi phí hoặc bị phạt. Một thuế suất nhớ sai có thể làm sai cả tờ khai. Skill này bắt mọi số và mọi quy định phải truy được về nguồn.

## Phân loại từng con số

| Loại | Ý nghĩa | Cách xử lý |
|---|---|---|
| ✅ Có chứng từ | Lấy từ hóa đơn, sao kê, hợp đồng, sổ, file người dùng đưa | Ghi nguồn: `(HĐ số 0001234 ngày 05/10, NCC A)` hoặc `(sao kê T10, dòng 37)` |
| 🧮 Tính ra | Suy từ số có chứng từ | Ghi công thức: `(= 120.000.000 × tỷ lệ người dùng xác nhận)` |
| ⚠️ Giả định | Ước lượng tạm do thiếu dữ liệu | Ghi `giả định`, lý do, ai cần xác nhận |
| ❌ Không nguồn | Không có trong dữ liệu | Xóa, hoặc thay bằng `[cần chứng từ: …]` |

## Quy định thuế, bảo hiểm, lao động

Đây là chỗ dễ sai nhất, vì văn bản sửa đổi thường xuyên và có giai đoạn chuyển tiếp.

- **Không nêu thuế suất, tỷ lệ đóng bảo hiểm, mức giảm trừ gia cảnh, ngưỡng doanh thu, hạn nộp theo trí nhớ.** Hỏi người dùng con số đang áp dụng, hoặc ghi `[cần tra văn bản hiện hành]`.
- **Không tự trích số hiệu luật, nghị định, thông tư** nếu không chắc chắn tuyệt đối. Kể cả khi chắc, vẫn nhắc người dùng kiểm tra văn bản còn hiệu lực và có văn bản sửa đổi nào không.
- Khi người dùng đưa văn bản, ghi rõ: tên văn bản, ngày hiệu lực, điều khoản áp dụng, phạm vi đối tượng. Kiểm tra kỳ đang xử lý có nằm trong thời gian hiệu lực không.
- Nguồn nên tra: cổng thông tin của cơ quan thuế, cơ sở dữ liệu văn bản pháp luật chính thức, thông báo của cơ quan thuế quản lý trực tiếp, cơ quan bảo hiểm xã hội.

Mẫu ghi chú khi dùng một quy định:

```
Quy định áp dụng: <nội dung ngắn>
Nguồn: <văn bản người dùng cung cấp / chưa có>
Hiệu lực: <từ ngày … đến …> | Trạng thái: đã kiểm tra / cần kiểm tra
```

## Cách trả kết quả

1. Đưa lại văn bản hoặc bảng gốc, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung, danh sách quy định cần tra.
3. Nếu người dùng muốn, viết bản sạch: bỏ số ❌, ghi giả định ở cuối.

Nói thẳng "chưa chắc, cần kiểm tra" tốt hơn đưa một con số trông chắc chắn nhưng sai. Kết quả của skill là hỗ trợ rà soát, người ký tờ khai và báo cáo vẫn chịu trách nhiệm cuối cùng.

## Bước tiếp theo

→ Quay lại skill đang dùng dở để hoàn thiện số liệu. → `ketoan-chuan-bi-to-khai` nếu đang rà số trước khi khai thuế.

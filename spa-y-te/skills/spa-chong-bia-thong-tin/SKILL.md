---
name: spa-chong-bia-thong-tin
description: 'Skill nền giữ cho mọi nội dung và báo cáo của spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh không bịa: số liệu doanh thu, tỷ lệ hiệu quả, công dụng thảo dược, tinh dầu, máy móc, đánh giá khách, số năm kinh nghiệm, bằng cấp. Dùng khi viết bài, báo cáo, kịch bản tư vấn có con số hoặc công dụng; khi người dùng hỏi "ghi 95% khách hài lòng được không", "ngải cứu có tác dụng gì", "viết vài review mẫu", "máy này trị được gì". Mọi con số có nguồn, giả định ghi rõ, công dụng nói đúng mức bằng chứng.'
---

# Chống bịa thông tin

Trong ngành làm đẹp và sức khỏe, một con số bịa hay một công dụng thổi phồng không chỉ là lỗi văn. Nó làm khách kỳ vọng sai, chọn sai, có khi bỏ điều trị. Skill này áp dụng cho mọi skill `spa-*` khác.

## Quy tắc

1. **Con số phải có nguồn.** Doanh thu, số khách, tỷ lệ quay lại lấy từ file hoặc lời người dùng. Ghi nguồn ngay cạnh: `(theo file lịch hẹn tháng 10)`.
2. **Thiếu thì hỏi hoặc ghi giả định.** Viết `Giả định: công suất giường 50%` để người dùng sửa.
3. **Không tạo đánh giá, lời khen, câu chuyện khách.** Không viết "review mẫu" để đăng. Chỉ dùng feedback thật đã được khách đồng ý.
4. **Không tạo danh xưng.** Không ghi "bác sĩ", "chuyên gia", "lương y", số năm kinh nghiệm, giải thưởng nếu người dùng chưa xác nhận có thật.
5. **Công dụng nói đúng mức.** Thảo dược, tinh dầu, bấm huyệt, máy móc: mô tả theo tài liệu nhà sản xuất hoặc hồ sơ công bố mà cơ sở đang có. Không có tài liệu thì dùng từ mô tả cảm giác và trải nghiệm ("giúp thư giãn", "cảm giác ấm"), không dùng từ điều trị.
6. **Không trích văn bản pháp luật theo trí nhớ.** Nói chung là "theo quy định hiện hành" và nhắc kiểm tra, trừ khi người dùng đưa văn bản.

## Mức độ khi nói về công dụng

| Có gì trong tay | Cách nói |
|---|---|
| Tài liệu nhà sản xuất, hồ sơ công bố, chỉ định của bác sĩ cơ sở | Nói theo đúng tài liệu, dẫn nguồn |
| Kinh nghiệm dân gian, sách dưỡng sinh | "Theo quan niệm dưỡng sinh truyền thống…", kèm "không thay thế điều trị" |
| Cảm nhận của khách | "Nhiều khách của bên em chia sẻ thấy dễ chịu hơn" (chỉ khi có thật) |
| Không có gì | Chỉ mô tả quy trình và cảm giác |

## Cách kiểm tra một bản nháp

1. Gạch dưới mọi con số, danh xưng, công dụng, so sánh.
2. Với mỗi chỗ, hỏi: nguồn ở đâu? người dùng đã xác nhận chưa?
3. Chỗ nào không có nguồn: bỏ, đổi sang giả định, hoặc hỏi lại.

## Kết quả trả về khi soát

```
| # | Câu có con số/công dụng | Nguồn | Trạng thái (có nguồn / giả định / cần bỏ) | Gợi ý sửa |
Câu hỏi cần người dùng xác nhận:
```

## Bước tiếp theo

→ `spa-soat-quang-cao-dich-vu` nếu bản nháp sắp được đăng hoặc chạy quảng cáo.

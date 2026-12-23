---
name: phaply-tom-tat-van-ban-phap-luat
description: 'Tóm tắt văn bản pháp luật, dự thảo, công văn hướng dẫn mà người dùng cung cấp thành bản dễ đọc cho lãnh đạo và các phòng ban: phạm vi, đối tượng, điểm mới so với trước, nghĩa vụ phải làm, mốc hiệu lực, việc doanh nghiệp cần chuẩn bị. Chỉ tóm tắt từ văn bản gốc, không thêm theo trí nhớ. Dùng khi người dùng nói "tóm tắt nghị định này", "luật mới ảnh hưởng gì tới công ty", "viết bản tin pháp luật tháng", "giải thích công văn này cho phòng kế toán", "điểm mới của văn bản sửa đổi".'
---

# Tóm tắt văn bản pháp luật

Lãnh đạo và các phòng ban không có thời gian đọc văn bản dài vài chục trang. Họ cần biết: có liên quan đến mình không, phải làm gì, từ bao giờ. Bản tóm tắt tốt trả lời đúng ba câu đó, và cho biết mỗi ý nằm ở điều nào để tra lại khi cần.

## Đầu vào

1. Văn bản gốc đầy đủ (file hoặc nội dung dán vào). Không có văn bản gốc thì không tóm tắt.
2. Kết quả kiểm tra hiệu lực từ `phaply-kiem-tra-hieu-luc-van-ban` (hoặc làm luôn trước khi tóm tắt).
3. Người đọc là ai: ban giám đốc, kế toán, nhân sự, kinh doanh, toàn công ty.
4. Ngành nghề, hoạt động của đơn vị trong `ho-so-phap-ly.md`, để chọn điểm liên quan.

## Quy trình

1. Đọc phần phạm vi điều chỉnh, đối tượng áp dụng trước, kết luận văn bản có liên quan không.
2. Đọc điều khoản hiệu lực và chuyển tiếp, ghi các mốc.
3. Lọc các điều tạo nghĩa vụ, quyền, thủ tục, chế tài với đơn vị.
4. Nếu người dùng đưa cả văn bản cũ, so sánh điểm khác. Không đưa văn bản cũ thì không nói "điểm mới so với trước".
5. Gắn số điều cho từng ý.

## Khung kết quả

```
TÓM TẮT: <tên văn bản do người dùng cung cấp>
Cơ quan ban hành: … | Ngày hiệu lực: … | Tình trạng: <theo phiếu kiểm tra>
Liên quan đến đơn vị: Có / Không / Một phần, vì …

1. Văn bản này nói về gì (3 câu)
2. Ai phải thực hiện: …
3. Nội dung chính liên quan
   | # | Nội dung | Điều | Phòng ban liên quan |
4. Điểm mới so với văn bản trước (nếu có bản cũ để so)
5. Mốc thời gian: …
6. Việc cần làm: | Việc | Phụ trách | Hạn |
7. Câu hỏi còn mở, cần luật sư hoặc cơ quan quản lý hướng dẫn: …
```

## Bản tin ngắn cho toàn công ty

Tối đa nửa trang, ngôn ngữ đời thường, không thuật ngữ khó. Kết bằng "ai cần hỏi thêm liên hệ …".

## Nguyên tắc

- Tóm tắt là diễn giải. Đoạn nào quan trọng, trích nguyên văn trong ngoặc kép kèm số điều.
- Không suy diễn ngoài văn bản. Chỗ văn bản chưa rõ, ghi là chưa rõ.
- Dự thảo chưa ban hành phải ghi rõ "dự thảo, chưa có hiệu lực".
- Nhắc người đọc: bản tóm tắt không thay văn bản gốc, không phải ý kiến pháp lý.

## Bước tiếp theo

→ `phaply-tuan-thu-noi-bo` để chuyển các việc cần làm thành checklist tuân thủ có người phụ trách.

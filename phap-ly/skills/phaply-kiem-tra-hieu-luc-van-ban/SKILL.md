---
name: phaply-kiem-tra-hieu-luc-van-ban
description: 'Gác cổng căn cứ pháp lý: trước khi dùng bất kỳ văn bản pháp luật nào trong hợp đồng, thư tư vấn, công văn, kiểm tra văn bản có thật, còn hiệu lực, đã bị sửa đổi, thay thế hay chưa, áp dụng cho thời điểm và đối tượng nào. Không trích số hiệu theo trí nhớ, không thay ý kiến luật sư. Dùng khi người dùng hỏi "luật này còn hiệu lực không", "căn cứ điều nào", "quy định mới thay đổi gì", "dẫn luật vào hợp đồng giúp", hoặc khi bất kỳ skill phaply-* nào sắp nêu một căn cứ.'
---

# Kiểm tra căn cứ và hiệu lực văn bản

Văn bản pháp luật Việt Nam được sửa đổi, bổ sung, thay thế thường xuyên, nhiều văn bản có giai đoạn chuyển tiếp. Dẫn một văn bản đã hết hiệu lực làm lập luận yếu đi, có khi sai hoàn toàn. AI lại có thể "nhớ" ra số hiệu và nội dung không có thật. Vì vậy mọi căn cứ phải đi qua cổng này.

## Quy trình 5 bước

1. **Xác định câu hỏi pháp lý cụ thể.** Không tra "luật hợp đồng" chung chung, mà "điều kiện để phạt vi phạm hợp đồng thương mại".
2. **Lấy văn bản gốc.** Từ người dùng, hoặc người dùng tự tra trên cơ sở dữ liệu văn bản pháp luật chính thức, công báo, cổng thông tin của cơ quan ban hành. Claude không tự điền số hiệu.
3. **Kiểm tra tình trạng.** Ngày ban hành, ngày có hiệu lực, còn hay hết hiệu lực, có văn bản sửa đổi, bổ sung, hướng dẫn thi hành nào không.
4. **Kiểm tra phạm vi.** Đối tượng áp dụng, lĩnh vực, thời điểm xảy ra sự việc nằm trong thời gian hiệu lực nào, quy định chuyển tiếp.
5. **Kiểm tra thứ bậc.** Luật chung hay luật chuyên ngành, văn bản cấp trên hay cấp dưới, có mâu thuẫn không. Mâu thuẫn hoặc chưa rõ thì ghi để luật sư quyết định.

## Phiếu kiểm tra căn cứ

```
Câu hỏi pháp lý: …
Văn bản: <tên, số hiệu do người dùng cung cấp> | Cơ quan ban hành: …
Điều, khoản liên quan: … (trích nguyên văn đoạn cần dùng)
Ngày có hiệu lực: … | Tình trạng: còn / hết / sửa đổi một phần / chưa kiểm tra
Văn bản sửa đổi, hướng dẫn: …
Áp dụng cho sự việc ngày …: có / không / cần luật sư xác định
Nguồn tra: … | Người tra: … | Ngày tra: …
```

## Khi chưa có văn bản gốc

Viết nội dung chung, không số hiệu, kèm nhãn:

> "Theo quy định pháp luật hiện hành về [lĩnh vực] [cần tra văn bản hiện hành và kiểm tra hiệu lực]."

Không viết kiểu "Theo Điều X Luật Y" khi chưa có văn bản để đối chiếu, kể cả khi người dùng nói "chắc là điều đó".

## Ranh giới với ý kiến luật sư

| Skill làm được | Thuộc về luật sư, người có thẩm quyền |
|---|---|
| Lập phiếu kiểm tra, tóm tắt nội dung văn bản người dùng đưa | Kết luận văn bản nào áp dụng khi có xung đột |
| Chỉ ra điểm có thể đã thay đổi cần tra lại | Ý kiến pháp lý chính thức, đánh giá khả năng thắng kiện |
| Liệt kê câu hỏi cần hỏi luật sư | Đại diện, ký văn bản, chịu trách nhiệm nghề nghiệp |

Gặp vấn đề có giá trị lớn, có yếu tố hình sự, tranh chấp đang diễn ra, yếu tố nước ngoài hoặc thời hạn sắp hết: khuyên chuyển luật sư ngay, ghi rõ trong kết quả.

## Bước tiếp theo

→ `phaply-tom-tat-van-ban-phap-luat` để tóm tắt văn bản vừa kiểm tra, hoặc quay lại `phaply-soan-hop-dong` để chèn căn cứ đã xác nhận.

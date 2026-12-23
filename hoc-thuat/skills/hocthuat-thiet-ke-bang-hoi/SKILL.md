---
name: hocthuat-thiet-ke-bang-hoi
description: 'Thiết kế bảng hỏi khảo sát cho nghiên cứu định lượng: chuyển khái niệm thành biến và thang đo, kế thừa thang đo có nguồn, dịch và điều chỉnh thang đo nước ngoài, viết câu hỏi tránh dẫn dắt, mã hóa biến, khảo sát thử. Dùng khi người dùng nói "làm bảng câu hỏi khảo sát", "thang đo Likert 5 mức", "dịch thang đo tiếng Anh sang tiếng Việt", "câu hỏi này có bị dẫn dắt không", "mã hóa biến để chạy SPSS", "bao nhiêu câu là đủ". Chủ động dùng trước khi phát phiếu.'
---

# Thiết kế bảng hỏi

Dữ liệu chỉ tốt bằng bảng hỏi. Câu hỏi mơ hồ hay dẫn dắt thì không kiểm định nào cứu được. Sửa trước khi phát phiếu rẻ hơn rất nhiều so với thu lại.

## Đầu vào cần hỏi

1. Mô hình nghiên cứu: các khái niệm (biến độc lập, phụ thuộc, trung gian, kiểm soát).
2. Thang đo dự định kế thừa: tác giả, năm, ngôn ngữ gốc. Người dùng phải có bài gốc.
3. Đối tượng trả lời, cách phát phiếu (trực tiếp, online), thời gian trả lời mong muốn.

## Quy trình

1. **Bảng thao tác hóa:** mỗi khái niệm có mã, số câu, nguồn thang đo. Claude không bịa câu hỏi rồi gán cho tác giả.
2. **Dịch và điều chỉnh:** dịch xuôi, nhờ người khác dịch ngược, so sánh, chỉnh từ ngữ cho hợp bối cảnh. Ghi lại mọi chỉnh sửa để mô tả trong phần phương pháp.
3. **Viết câu hỏi** theo nguyên tắc dưới.
4. **Sắp xếp:** giới thiệu và đồng thuận, câu hỏi sàng lọc, câu chính, thông tin nhân khẩu ở cuối.
5. **Khảo sát thử** với một nhóm nhỏ, hỏi chỗ nào khó hiểu, đo thời gian, chạy `hocthuat-thong-ke-khao-sat` để xem Cronbach alpha sơ bộ.

## Khung bảng thao tác hóa

```
| Khái niệm | Mã | Câu hỏi (đã dịch) | Nguồn gốc | Thang | Đảo chiều? |
|---|---|---|---|---|---|
| Sự hài lòng | HL1 | … | Tác giả (năm), đã chỉnh | Likert 1–5 | Không |
```

## Nguyên tắc viết câu hỏi

- Mỗi câu một ý. Tránh câu kép kiểu "giảng viên nhiệt tình và đúng giờ".
- Tránh dẫn dắt ("Bạn có đồng ý rằng chính sách tốt này…").
- Tránh từ chuyên môn đối tượng không hiểu, tránh phủ định kép.
- Thang Likert ghi rõ nghĩa từng mức. Thống nhất số mức trong toàn bảng.
- Câu đảo chiều (nếu có) đánh dấu để mã hóa ngược khi phân tích.
- Câu nhạy cảm (thu nhập, sức khỏe) cho phép "không muốn trả lời" và hỏi theo khoảng.
- Không thu thập thông tin định danh nếu không cần (xem `hocthuat-bao-mat-du-lieu-nghien-cuu`).

## Mã hóa để phân tích

Mỗi câu một cột, tên cột ngắn trùng mã (HL1, HL2…), giá trị là số. Ghi một bảng từ điển biến: mã, nội dung, giá trị, mã cho dữ liệu thiếu.

## Cỡ mẫu

Không đưa con số "đủ" theo trí nhớ. Cỡ mẫu phụ thuộc phương pháp phân tích. Hỏi người dùng quy tắc mà người hướng dẫn hoặc tài liệu phương pháp họ dùng, rồi ghi rõ nguồn.

## Bước tiếp theo

→ `hocthuat-bao-mat-du-lieu-nghien-cuu` để soạn phiếu đồng thuận, rồi `hocthuat-thong-ke-khao-sat` khi có dữ liệu.

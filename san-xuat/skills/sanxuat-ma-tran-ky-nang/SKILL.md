---
name: sanxuat-ma-tran-ky-nang
description: 'Lập ma trận kỹ năng cho tổ, chuyền, xưởng: ai làm được công đoạn nào, ở mức nào, ai được phép vận hành máy nguy hiểm, chỗ nào chỉ có một người biết làm, kế hoạch đào tạo chéo, phiếu đánh giá tay nghề sau đào tạo. Dùng khi người dùng nói "lập ma trận kỹ năng", "ai thay được nếu bạn này nghỉ", "kế hoạch đào tạo công nhân mới", "đào tạo đa kỹ năng", "đánh giá tay nghề", "chuẩn bị nhân sự cho mã hàng mới", hoặc khi audit hỏi bằng chứng đào tạo.'
---

# Ma trận kỹ năng và đào tạo tay nghề

Khi chỉ một người biết vận hành một máy, người đó nghỉ là chuyền dừng. Người chưa được đào tạo mà phải đứng máy là nguy cơ tai nạn và lỗi. Ma trận kỹ năng cho thấy hai rủi ro này trên một trang.

## Đầu vào cần hỏi

1. Danh sách người (dùng mã nếu chia sẻ rộng) và danh sách công đoạn, máy.
2. Mức hiện tại của từng người ở từng công đoạn, theo đánh giá của tổ trưởng hoặc kết quả kiểm tra.
3. Công đoạn nào yêu cầu chứng chỉ, giấy phép hoặc đào tạo an toàn riêng (xe nâng, cầu trục, điện, hóa chất, nồi hơi…). Yêu cầu cụ thể tra theo quy định hiện hành và quy định nội bộ.
4. Mục tiêu: mỗi công đoạn cần tối thiểu bao nhiêu người đạt mức làm độc lập.

## Thang mức đề xuất

| Mức | Ý nghĩa |
|---|---|
| 0 | Chưa đào tạo |
| 1 | Đang học, chỉ làm khi có người kèm |
| 2 | Làm độc lập, đạt năng suất và chất lượng |
| 3 | Làm tốt, xử lý được bất thường thường gặp |
| 4 | Đào tạo được người khác |

Xưởng có thang riêng thì dùng thang của xưởng.

## Quy trình

1. Lập ma trận người × công đoạn, điền mức.
2. Đánh dấu rủi ro: công đoạn có dưới mục tiêu số người đạt mức 2, người đứng máy cần chứng chỉ mà chưa có hoặc đã hết hạn.
3. Lập kế hoạch đào tạo chéo: ai học gì, ai kèm, bao lâu, dựa trên SOP.
4. Đánh giá sau đào tạo bằng quan sát thực tế theo SOP và kết quả sản phẩm, không chỉ bằng chữ ký đã học.

## Khung kết quả

```
MA TRẬN KỸ NĂNG | Tổ/Chuyền: <…> | Cập nhật: <…>
| Mã người | CĐ1 | CĐ2 | CĐ3 | Máy X (cần chứng chỉ) | Hạn chứng chỉ |
Rủi ro: <công đoạn chỉ có 1 người mức 2+> | <chứng chỉ sắp hết hạn>
| Người học | Công đoạn | Người kèm | Từ ngày | Đến ngày | Cách đánh giá |
```

Phiếu đánh giá tay nghề: các bước chính của SOP, đạt hay chưa từng bước, năng suất và lỗi trong lần làm thử, người đánh giá ký.

## Nguyên tắc

- Người chưa đạt yêu cầu đào tạo an toàn thì không xếp vận hành máy nguy hiểm, kể cả khi thiếu người. Xem `sanxuat-gac-cong-an-toan`.
- Ma trận dán chuyền chỉ ghi mức kỹ năng, không ghi lương, kỷ luật, đánh giá cá nhân. Xem `sanxuat-bao-mat-du-lieu`.

## Bước tiếp theo

→ `sanxuat-soan-sop` nếu công đoạn chưa có tài liệu để đào tạo. → `sanxuat-can-bang-chuyen` để bố trí người theo kỹ năng.

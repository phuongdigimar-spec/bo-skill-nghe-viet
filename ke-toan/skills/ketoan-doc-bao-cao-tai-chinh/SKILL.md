---
name: ketoan-doc-bao-cao-tai-chinh
description: 'Giải thích báo cáo tài chính bằng ngôn ngữ dễ hiểu cho chủ doanh nghiệp nhỏ: bảng cân đối kế toán, báo cáo kết quả kinh doanh, lưu chuyển tiền tệ, các chỉ số cơ bản (biên lãi gộp, vòng quay hàng tồn, số ngày thu tiền, khả năng thanh toán), so sánh giữa các kỳ, chỉ ra điểm bất thường và câu hỏi nên đặt cho kế toán. Dùng khi chủ doanh nghiệp nói "đọc giúp báo cáo tài chính", "lãi mà sao không có tiền", "công ty đang khỏe hay yếu", "giải thích bảng cân đối", "ngân hàng hỏi về báo cáo, tôi nên hiểu gì".'
---

# Đọc báo cáo tài chính cho chủ doanh nghiệp

Chủ doanh nghiệp không cần thuộc tên tài khoản. Họ cần biết ba điều: **làm ăn có lãi không, tiền đi đâu, và có rủi ro gì sắp tới**. Skill này dịch báo cáo sang những câu trả lời đó.

## Đầu vào cần hỏi

1. Báo cáo tài chính kỳ cần đọc, nên có thêm kỳ trước để so sánh. Báo cáo nội bộ hay đã nộp, đã kiểm toán chưa.
2. Chủ doanh nghiệp đang lo điều gì cụ thể: tiền, lãi, vay ngân hàng, chuẩn bị gọi vốn.
3. Bối cảnh ngành: có tồn kho không, bán chịu hay thu ngay, mùa vụ.

## Quy trình

1. **Kiểm tra nhanh tính nhất quán**: tổng tài sản bằng tổng nguồn vốn, lợi nhuận sau thuế khớp phần thay đổi lợi nhuận chưa phân phối (nếu không chia lãi), tiền cuối kỳ trên lưu chuyển tiền tệ khớp bảng cân đối. Lệch thì báo ngay, chưa diễn giải.
2. **Kết quả kinh doanh**: doanh thu tăng giảm, biên lãi gộp, chi phí bán hàng và quản lý so với doanh thu, lợi nhuận.
3. **Tiền**: tiền từ hoạt động kinh doanh dương hay âm. Lãi mà tiền âm thì xem phải thu và hàng tồn tăng.
4. **Sức khỏe tài sản và nợ**: phải thu, tồn kho, nợ vay ngắn hạn so với tài sản ngắn hạn.
5. **Điểm bất thường**: khoản mục tăng giảm mạnh, số dư lớn ở các khoản "phải thu khác", "tạm ứng", "vay cá nhân".

## Chỉ số cơ bản

| Chỉ số | Công thức | Ý nghĩa đơn giản |
|---|---|---|
| Biên lãi gộp | Lãi gộp ÷ doanh thu thuần | 100 đồng bán ra còn bao nhiêu sau giá vốn |
| Số ngày thu tiền | Phải thu bình quân ÷ doanh thu × số ngày kỳ | Khách mất bao lâu mới trả |
| Số ngày tồn kho | Tồn kho bình quân ÷ giá vốn × số ngày kỳ | Hàng nằm kho bao lâu |
| Khả năng thanh toán ngắn hạn | Tài sản ngắn hạn ÷ nợ ngắn hạn | Có đủ tài sản ngắn hạn trả nợ ngắn hạn không |
| Nợ vay trên vốn chủ | Vay ÷ vốn chủ sở hữu | Mức độ dựa vào tiền vay |

Không so với "mức chuẩn ngành" nếu không có nguồn số liệu ngành cụ thể. So với chính doanh nghiệp các kỳ trước là đủ hữu ích.

## Khung kết quả

```
# Đọc báo cáo tài chính <kỳ> - <đơn vị>
## 3 dòng tóm tắt cho chủ doanh nghiệp
## Lãi lỗ: chuyện gì xảy ra (số liệu so kỳ trước)
## Tiền: vì sao tăng/giảm
## Tài sản và nợ: điểm cần để ý
## Chỉ số (bảng, kèm cách tính)
## Điểm bất thường và câu hỏi nên hỏi kế toán
## Ghi chú: số đã kiểm tra nhất quán chưa, giả định
```

## Nguyên tắc

- Mọi nhận định kèm con số từ báo cáo (`ketoan-chong-bia-so-lieu`). Phỏng đoán nguyên nhân thì ghi "có thể do…, cần kiểm tra".
- Không đánh giá doanh nghiệp có đủ điều kiện vay hay không, không tư vấn đầu tư. Chỉ giúp chủ doanh nghiệp hiểu số để làm việc với ngân hàng, nhà đầu tư.
- Viết bằng từ thường, giải thích thuật ngữ ngay lần đầu dùng.

## Bước tiếp theo

→ `ketoan-ngan-sach-thuc-te` để đặt mục tiêu cho kỳ tới. → `ketoan-du-bao-dong-tien` nếu tiền đang là điểm yếu.

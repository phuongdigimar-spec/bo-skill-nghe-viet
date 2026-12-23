---
name: mktg-lang-nghe-mang-xa-hoi
description: 'Lắng nghe mạng xã hội (social listening) từ dữ liệu người dùng đưa vào: bình luận, inbox, review, bài nhắc tên thương hiệu, file xuất từ công cụ listening. Phân loại chủ đề, cảm xúc tích cực/tiêu cực, vấn đề nổi lên, dấu hiệu khủng hoảng, ý tưởng nội dung, và soạn mẫu phản hồi. Dùng khi người dùng nói "khách đang nói gì về mình", "phân tích bình luận", "có ai chê không", "dư luận về chiến dịch thế nào", "bài bị bóc phốt", "tổng hợp feedback tuần", "theo dõi nhắc tên thương hiệu".'
---

# Lắng nghe mạng xã hội

Khách đã nói sẵn điều họ thích, điều họ bực và điều họ cần. Việc của marketing là đọc có hệ thống, phát hiện sớm vấn đề và biến ý kiến thành hành động.

## Đầu vào

- Dữ liệu: file bình luận/review/tin nhắn, ảnh chụp, hoặc file xuất từ công cụ listening. Ghi rõ nguồn, kênh, khoảng thời gian.
- Từ khóa theo dõi: tên thương hiệu (cả viết sai, viết tắt), tên sản phẩm, tên chiến dịch, hashtag, đối thủ.
- Mục đích: báo cáo định kỳ, đánh giá một chiến dịch, hay xử lý sự cố đang diễn ra.

## Quy trình

1. **Làm sạch và ẩn danh.** Bỏ spam, trùng lặp. Thay tên, số điện thoại, đường dẫn trang cá nhân bằng nhãn như "Khách 1". Không lưu thêm thông tin cá nhân ngoài phạm vi cần phân tích.
2. **Gắn nhãn** mỗi ý kiến: chủ đề (sản phẩm, giá, giao hàng, dịch vụ, nội dung quảng cáo…), cảm xúc (tích cực, trung tính, tiêu cực), loại (hỏi, khen, chê, góp ý, so sánh).
3. **Đếm và so sánh.** Tỷ lệ mỗi chủ đề và cảm xúc, so với kỳ trước nếu có dữ liệu. Với mẫu nhỏ thì nói rõ là mẫu nhỏ.
4. **Tìm tín hiệu.** Vấn đề lặp lại nhiều lần, chủ đề tăng đột ngột, bài chia sẻ tiêu cực đang lan, người có ảnh hưởng nhắc tới thương hiệu.
5. **Phân mức cảnh báo.** Bình thường; Cần theo dõi (phàn nàn lặp lại); Khẩn (cáo buộc an toàn, pháp lý, lan nhanh). Mức khẩn thì báo ngay người có thẩm quyền, không tự đăng phản hồi chính thức thay thương hiệu.
6. **Chuyển thành hành động:** việc cần sửa, câu hỏi cần thêm vào FAQ, ý tưởng nội dung, mẫu trả lời.

## Kết quả trả về

```
## Phạm vi: nguồn, kênh, thời gian, số ý kiến sau làm sạch
## Tóm tắt 3 dòng + mức cảnh báo
## Cảm xúc tổng thể (bảng %, so với kỳ trước nếu có)
## Chủ đề nổi bật
| Chủ đề | Số ý kiến | Tích cực | Tiêu cực | Trích dẫn tiêu biểu (đã ẩn danh) |
## Vấn đề cần xử lý (ai, việc gì, hạn)
## Ý tưởng nội dung từ ý kiến khách
## Mẫu phản hồi cho 3–5 tình huống hay gặp
```

## Nguyên tắc

- Không tự tạo bình luận ảo, không gợi ý thuê seeding giả danh khách hàng.
- Mẫu phản hồi phải đúng sự thật: không hứa đền bù hay chính sách mà thương hiệu chưa duyệt.
- Phản hồi khiếu nại thì xin lỗi đúng mức, mời chuyển sang kênh riêng để xử lý thông tin cá nhân.

## Bước tiếp theo

→ `mktg-giong-thuong-hieu` để thống nhất cách phản hồi. → `mktg-lich-noi-dung` để đưa ý tưởng nội dung vào lịch.

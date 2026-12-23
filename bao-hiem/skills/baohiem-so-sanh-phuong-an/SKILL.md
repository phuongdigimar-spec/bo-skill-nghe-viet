---
name: baohiem-so-sanh-phuong-an
description: 'Lập bảng so sánh 2–3 phương án bảo hiểm trong danh mục được phép tư vấn để khách tự chọn: mức bảo vệ, phí, thời hạn đóng phí, quyền lợi chính, loại trừ quan trọng, phần đảm bảo và không đảm bảo, ưu nhược điểm theo nhu cầu của khách. Dùng khi người dùng nói "so sánh gói A và gói B", "khách phân vân giữa bảo hiểm thuần bảo vệ và liên kết đầu tư", "đưa khách vài phương án", "khách chỉ có 15 triệu một năm nên chọn gì", hoặc khi khách đưa sản phẩm của nơi khác ra so.'
---

# So sánh phương án

Khách dễ chọn khi thấy các phương án đặt cạnh nhau trên cùng tiêu chí. Tư vấn viên cũng tránh được cảm giác "chỉ bán cái lợi cho mình". Bảng so sánh tốt luôn có cả nhược điểm.

## Đầu vào

- Kết quả `baohiem-phan-tich-nhu-cau-bao-ve`: khoảng trống, ngân sách phí, thứ tự ưu tiên.
- Tài liệu chính thức của từng phương án: điều khoản, bảng minh họa, báo giá đúng tuổi, giới tính, nghề của khách.
- Nếu khách đưa sản phẩm nơi khác: tài liệu khách có. Không có tài liệu thì không so.

## Quy trình

1. Chọn 2–3 phương án hợp ngân sách. Có ít nhất một phương án ưu tiên bảo vệ thuần, phí thấp.
2. Điền bảng theo cùng tiêu chí. Mỗi ô ghi nguồn. Ô không có dữ liệu ghi "[chưa có tài liệu]".
3. Viết ưu nhược điểm theo nhu cầu của chính khách, không theo hoa hồng.
4. Nêu rõ điều kiện để mỗi phương án phù hợp, để khách tự đối chiếu.

## Khung bảng

```markdown
| Tiêu chí | Phương án 1 | Phương án 2 | Phương án 3 |
|---|---|---|---|
| Loại sản phẩm | | | |
| Số tiền bảo hiểm chính | | | |
| Quyền lợi bổ trợ | | | |
| Phí năm / thời hạn đóng | | | |
| Tổng phí dự kiến | | | |
| Lấp khoảng trống bao nhiêu % | | | |
| Phần đảm bảo | | | |
| Phần không đảm bảo | | | |
| Phí hủy sớm, giá trị hoàn lại những năm đầu | | | |
| Loại trừ cần lưu ý | | | |
| Phù hợp khi | | | |
| Không phù hợp khi | | | |
Nguồn: ... | Phí theo báo giá ngày ... | Phần không đảm bảo có thể thấp hơn minh họa.
```

## Khi so với sản phẩm của doanh nghiệp khác

- So sự thật trên giấy tờ, không bình luận về uy tín, khả năng chi trả của doanh nghiệp khác.
- Không nói "bên kia hay từ chối bồi thường" khi không có nguồn công bố.
- Nếu sản phẩm khách đang có đã đủ tốt cho nhu cầu, nói thật.

## Nguyên tắc

- Sản phẩm liên kết đầu tư: tách rõ phần bảo vệ và phần đầu tư, nói phí, rủi ro, không gọi là tiết kiệm. Chỉ tư vấn nếu có chứng chỉ phù hợp (xem `baohiem-tuan-thu-tu-van`).
- Tổng phí cả thời hạn phải trong khả năng của khách. Phương án đẹp mà khách bỏ năm thứ hai là phương án sai.
- Khách là người chọn. Tư vấn viên có thể nói mình nghiêng về phương án nào và vì sao.

## Bước tiếp theo

→ `baohiem-thu-de-xuat` để gửi khách bản đề xuất gọn gàng sau buổi tư vấn.

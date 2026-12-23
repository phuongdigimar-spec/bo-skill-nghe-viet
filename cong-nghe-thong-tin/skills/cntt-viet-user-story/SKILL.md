---
name: cntt-viet-user-story
description: 'Viết và chia nhỏ user story cho backlog: cấu trúc "là… tôi muốn… để…", tiêu chí nghiệm thu dạng Given/When/Then, chia epic thành story đủ nhỏ cho một sprint, kiểm tra theo INVEST, ghi chú kỹ thuật và phụ thuộc. Dùng khi người dùng nói "viết user story cho tính năng đăng nhập", "chia epic này ra", "story này to quá", "viết acceptance criteria", "chuẩn bị backlog grooming", "đưa yêu cầu lên Jira". Chủ động dùng sau khi đã có tài liệu yêu cầu nghiệp vụ.'
---

# Viết user story và tiêu chí nghiệm thu

Story tốt giúp dev hiểu cần làm gì, tester biết cần kiểm gì, khách biết khi nào là xong. Story tồi dẫn tới câu "tôi tưởng ý anh là…" ở buổi demo.

## Đầu vào cần hỏi

- Tài liệu yêu cầu (từ `cntt-thu-thap-yeu-cau`) hoặc mô tả tính năng.
- Vai trò người dùng trong hệ thống.
- Định dạng công cụ đang dùng (Jira, Azure DevOps, Trello, file).

## Quy trình

1. Xác định epic và vai trò người dùng.
2. Viết story theo mẫu, mỗi story mang lại giá trị nhìn thấy được cho một vai trò.
3. Viết tiêu chí nghiệm thu, gồm cả luồng lỗi và trường hợp biên.
4. Kiểm tra INVEST. Story không đạt thì chia tiếp.
5. Ghi phụ thuộc, câu hỏi mở, ghi chú kỹ thuật (nếu dev đã góp ý).

## Cách chia story to

| Cách chia | Ví dụ |
|---|---|
| Theo luồng | Đặt hàng: luồng chuẩn trước, thanh toán lỗi sau |
| Theo quy tắc nghiệp vụ | Giảm giá: theo %, theo số tiền, theo hạng thành viên |
| Theo dữ liệu | Nhập khách hàng: thủ công trước, nhập từ Excel sau |
| Theo giao diện | Web trước, mobile sau |
| Theo mức hoàn thiện | Bản tối thiểu chạy được, rồi thêm lọc, sắp xếp, xuất file |

Tránh chia theo tầng kỹ thuật (story "làm API", story "làm giao diện"), vì từng phần riêng lẻ không demo được cho khách.

## Khung kết quả

```markdown
### [Mã] <Tên ngắn>
Là <vai trò>, tôi muốn <hành động>, để <lợi ích>.

Tiêu chí nghiệm thu:
- AC1: Given <bối cảnh> When <hành động> Then <kết quả>
- AC2 (lỗi): Given … When … Then <thông báo / hành vi>
- AC3 (biên): …

Ngoài phạm vi story: …
Phụ thuộc: …   Câu hỏi mở: …   Nguồn yêu cầu: BR-xx
```

## Kiểm tra INVEST nhanh

- Độc lập: làm được mà không chờ story khác? Nếu không, ghi phụ thuộc.
- Thương lượng được: mô tả mục tiêu, không áp sẵn giải pháp kỹ thuật.
- Có giá trị: người dùng hoặc khách thấy được lợi ích.
- Ước lượng được: team đủ thông tin để ước lượng.
- Nhỏ: làm xong trong một sprint, tốt nhất vài ngày.
- Kiểm thử được: mọi tiêu chí đều kiểm được, không có chữ "nhanh", "đẹp" mà không định lượng.

## Nguyên tắc

- Mỗi story truy được về một yêu cầu gốc (BR-xx), để khi khách hỏi "cái này ở đâu ra" thì trả lời được.
- Không tự thêm tính năng khách không yêu cầu. Ý tưởng hay thì ghi vào mục đề xuất riêng.

## Bước tiếp theo

→ `cntt-uoc-luong-sprint` để ước lượng và xếp story vào sprint, hoặc `cntt-dac-ta-chuc-nang` nếu tính năng phức tạp cần đặc tả chi tiết hơn.

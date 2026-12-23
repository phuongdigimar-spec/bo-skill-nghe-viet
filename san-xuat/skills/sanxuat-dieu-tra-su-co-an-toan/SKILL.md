---
name: sanxuat-dieu-tra-su-co-an-toan
description: 'Hỗ trợ ghi nhận và điều tra tai nạn lao động, sự cố suýt xảy ra (near miss), tình trạng không an toàn trong nhà máy: phiếu báo nhanh, mốc thời gian, phân tích nguyên nhân hệ thống không đổ lỗi cá nhân, biện pháp khắc phục theo thứ bậc kiểm soát, thông báo bài học cho toàn xưởng. Dùng khi người dùng nói "vừa có tai nạn ở xưởng", "công nhân suýt bị kẹp tay", "viết biên bản sự cố", "phân tích nguyên nhân tai nạn", "thông báo bài học an toàn", "thống kê sự cố an toàn tháng".'
---

# Điều tra sự cố an toàn

Mỗi tai nạn nặng thường có nhiều lần suýt xảy ra trước đó mà không ai báo. Báo cáo near miss và điều tra không đổ lỗi là cách rẻ nhất để chặn tai nạn tiếp theo.

## Ưu tiên ngay khi vừa xảy ra

1. Sơ cứu, gọi cấp cứu 115 nếu cần. Con người trước, sản xuất sau.
2. Cô lập khu vực, dừng thiết bị liên quan, giữ nguyên hiện trường nếu an toàn.
3. Báo người phụ trách an toàn và lãnh đạo theo quy trình nội bộ.
4. Việc khai báo với cơ quan nhà nước, thời hạn, thành phần đoàn điều tra theo quy định hiện hành. Claude không nêu theo trí nhớ, người dùng cần tra văn bản và hỏi cán bộ an toàn hoặc pháp chế.

## Đầu vào cần hỏi

1. Loại sự việc: tai nạn có thương tích, near miss, tình trạng không an toàn, sự cố hóa chất, cháy.
2. Thời gian, địa điểm, thiết bị, công việc đang làm.
3. Diễn biến theo lời người chứng kiến (ghi riêng từng người, đúng lời họ).
4. Điều kiện lúc đó: SOP có không, đã được đào tạo chưa, đồ bảo hộ, che chắn, khóa thẻ, ánh sáng, áp lực sản lượng.
5. Ảnh hiện trường, nhật ký máy, báo cáo ca.

## Phân tích

- Lập **mốc thời gian** trước, trong, sau sự việc.
- Hỏi "vì sao" cho cả điều kiện kỹ thuật lẫn tổ chức: vì sao máy cho phép đưa tay vào, vì sao người làm chọn cách đó, vì sao giám sát không phát hiện.
- Dừng ở nguyên nhân hệ thống. "Công nhân bất cẩn" không phải nguyên nhân gốc.
- Biện pháp theo thứ bậc: loại bỏ, thay thế, kỹ thuật, hành chính, bảo hộ cá nhân.

## Khung báo cáo nội bộ

```
BÁO CÁO SỰ CỐ AN TOÀN | Số: <…> | Loại: <…> | Mức độ: <…>
Thời gian/Địa điểm/Thiết bị: <…>
Người liên quan: <mã CN, không ghi tên trong bản phổ biến>
Diễn biến (mốc thời gian): <…>
Nguyên nhân trực tiếp: <…> | Nguyên nhân hệ thống: <…>
| Biện pháp | Bậc kiểm soát | Người | Hạn | Kiểm chứng |
Người điều tra: <…> | Người phê duyệt: <…>
```

Bản thông báo bài học cho toàn xưởng: chuyện gì đã xảy ra, vì sao, từ nay làm khác thế nào, một hình minh họa. Không nêu tên, không nêu thông tin y tế.

## Nguyên tắc

- Bảo vệ người báo cáo near miss, không phạt vì đã báo. Không thì sẽ không ai báo nữa.
- Không viết kết luận trách nhiệm pháp lý hay mức bồi thường. Việc đó thuộc người có thẩm quyền và luật sư.
- Hồ sơ y tế và thương tích là dữ liệu rất nhạy cảm, xử lý theo `sanxuat-bao-mat-du-lieu`.

## Bước tiếp theo

→ `sanxuat-soan-sop` để sửa quy trình. → `sanxuat-ma-tran-ky-nang` để đào tạo lại và ghi nhận. → `sanxuat-pareto-loi` để thống kê loại sự cố theo tháng.

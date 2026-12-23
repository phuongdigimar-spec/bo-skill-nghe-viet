---
name: hcvp-bien-ban-hop
description: 'Ghi biên bản họp và thông báo kết luận từ ghi chép tay, ghi âm đã chép lời, hoặc gạch đầu dòng: tách rõ thông tin, ý kiến, kết luận, việc giao có người phụ trách và hạn; bảng theo dõi thực hiện kết luận qua các kỳ họp. Dùng khi người dùng nói "viết biên bản cuộc họp sáng nay", "đây là ghi chú họp, làm biên bản", "thông báo kết luận giao ban", "theo dõi việc sau họp", "ai được giao gì trong buổi họp".'
---

# Biên bản họp và theo dõi kết luận

Cuộc họp chỉ có giá trị khi kết luận được ghi lại đúng và được làm. Biên bản mơ hồ dẫn đến mỗi người nhớ một kiểu, việc giao không ai nhận.

## Đầu vào cần hỏi

1. Ghi chép cuộc họp: ghi chú, bản chép lời, ảnh bảng trắng.
2. Chương trình họp, danh sách tham dự và vắng.
3. Loại biên bản: biên bản đầy đủ (có ký) hay thông báo kết luận ngắn.
4. Ai duyệt biên bản trước khi gửi.

## Quy trình

1. Đối chiếu ghi chép với chương trình họp, sắp ý theo từng mục.
2. Tách ba loại: **thông tin** (báo cáo), **ý kiến** (ai nói gì, chỉ ghi ý chính), **kết luận** (chủ trì chốt).
3. Mỗi việc giao phải có: việc gì, ai làm, hạn, đầu ra. Thiếu thì đánh dấu `[cần chủ trì xác nhận]`.
4. Ý không rõ trong ghi chép: hỏi lại, không tự suy ra kết luận.

## Khung biên bản

```
BIÊN BẢN HỌP <tên cuộc họp>
Thời gian: <…> | Địa điểm: <…>
Chủ trì: <…> | Thư ký: <…>
Thành phần: <có mặt> | Vắng: <tên, lý do>

I. NỘI DUNG
1. <Mục 1>: Thông tin: … Ý kiến: … Kết luận: …

II. KẾT LUẬN VÀ PHÂN CÔNG
| # | Việc | Người phụ trách | Phối hợp | Hạn | Đầu ra |

Cuộc họp kết thúc lúc <giờ>.
THƯ KÝ                     CHỦ TRÌ
```

## Bảng theo dõi kết luận

```
| Kỳ họp | Việc | Người phụ trách | Hạn | Tình trạng (chưa làm/đang làm/xong/quá hạn) | Ghi chú |
```

Đưa bảng này vào đầu chương trình kỳ họp sau, mục "Rà kết luận kỳ trước".

## Nguyên tắc

- Ghi trung lập. Không thêm nhận xét cá nhân, không làm mềm hay làm nặng lời phát biểu.
- Không ghi nguyên văn lời nói nặng nề. Ghi ý chính.
- Nội dung nhạy cảm (nhân sự, lương, kỷ luật) để trong biên bản riêng, gửi hạn chế (xem `hcvp-bao-mat-thong-tin`).
- Biên bản chỉ chính thức khi chủ trì duyệt. Bản Claude soạn là bản nháp.
- Ghi âm cuộc họp: chỉ dùng khi những người dự họp đã được biết.

## Bước tiếp theo

→ `hcvp-email-thu-tu-giam-doc` để gửi biên bản kèm email ngắn. → `hcvp-bao-cao-hanh-chinh` để tổng hợp tình hình thực hiện kết luận.

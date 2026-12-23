---
name: phaply-tiep-nhan-vu-viec
description: 'Tiếp nhận vụ việc hoặc yêu cầu pháp lý mới: phiếu ghi nhận sự việc, danh mục tài liệu cần thu, kiểm tra xung đột lợi ích, xác định thời hạn gấp, phân loại mức độ và người phụ trách. Dùng cho văn phòng luật nhận khách mới và pháp chế nhận yêu cầu từ các phòng ban. Kích hoạt khi người dùng nói "có khách mới cần tư vấn", "phòng kinh doanh gửi yêu cầu rà hợp đồng", "ghi nhận vụ việc", "kiểm tra xung đột lợi ích", "khách kể chuyện thế này thì cần hỏi thêm gì".'
---

# Tiếp nhận vụ việc

Buổi tiếp nhận quyết định chất lượng cả vụ việc. Bỏ sót một tài liệu, một mốc thời gian hay một bên liên quan thì phân tích sau đó dễ sai hướng. Với văn phòng luật, nhận khách khi đang đại diện cho bên đối lập là vi phạm đạo đức nghề nghiệp, nên kiểm tra xung đột lợi ích phải làm trước khi nghe chi tiết.

## Bước 1: Kiểm tra xung đột lợi ích (văn phòng luật)

Hỏi tên tất cả các bên: khách, bên đối lập, bên liên quan (công ty mẹ, người bảo lãnh). Đối chiếu với danh sách khách hiện tại và trước đây do người dùng cung cấp. Có trùng hoặc nghi trùng thì dừng, báo luật sư phụ trách quyết định. Claude không tự kết luận "không xung đột".

## Bước 2: Phiếu tiếp nhận

```
Mã vụ việc: <năm-số thứ tự> | Ngày nhận: … | Người nhận: …
Khách / phòng yêu cầu: … | Người liên hệ: …
Các bên liên quan: …
Loại việc: hợp đồng / công nợ / lao động / doanh nghiệp / tranh chấp / khác
Tóm tắt sự việc (theo lời khách, chưa đánh giá): …
Mốc thời gian chính: <ngày – sự kiện – tài liệu chứng minh>
Khách muốn đạt được gì: …
Thời hạn gấp: <ngày> – <lý do> [cần xác nhận]
Mức độ: gấp / thường / theo dõi | Người phụ trách: …
```

## Bước 3: Câu hỏi bổ sung theo loại việc

- **Hợp đồng:** bản đã ký hay dự thảo, phụ lục, email trao đổi, ai ký, có đóng dấu không.
- **Công nợ:** hóa đơn, biên bản giao nhận, đối chiếu công nợ, lần nhắc nợ gần nhất.
- **Tranh chấp:** sự việc xảy ra ngày nào, đã có thông báo, khiếu nại, thư từ luật sư bên kia chưa.
- **Doanh nghiệp:** điều lệ, giấy đăng ký, nghị quyết liên quan.

## Bước 4: Danh mục tài liệu cần thu

Lập bảng: tài liệu, đã có/chưa, bản gốc hay bản sao, ai giữ. Ghi chú tài liệu nào dễ mất (tin nhắn, email cá nhân) để hướng dẫn khách lưu giữ ngay.

## Thời hạn gấp

Hỏi rõ có mốc nào sắp đến: hạn phản hồi thông báo, hạn khiếu nại, hạn thanh toán, hạn nộp hồ sơ. Không tự tính thời hiệu theo trí nhớ. Ghi `[cần luật sư xác định thời hiệu]` và đưa vào `phaply-lich-thoi-han` ngay.

## Không làm

- Không đánh giá đúng sai, không hứa kết quả trong buổi tiếp nhận.
- Không nêu phí dịch vụ nếu người dùng chưa cung cấp biểu phí.
- Không ghi dữ liệu cá nhân quá mức cần thiết cho vụ việc.

## Bước tiếp theo

→ `phaply-bao-mat-ho-so` để phân quyền hồ sơ, rồi `phaply-ghi-nho-tu-van` để phân tích vấn đề.

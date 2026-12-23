---
name: bds-sales-du-an
description: 'Hỗ trợ sales dự án bất động sản: tóm tắt tài liệu dự án thành một trang dễ nhớ, đọc bảng hàng và chính sách bán hàng, tính giá sau chiết khấu theo từng phương thức thanh toán, bộ câu hỏi đáp về pháp lý, tiến độ, bàn giao chỉ dựa trên văn bản chủ đầu tư, kịch bản tư vấn tại nhà mẫu, chuẩn bị cho đợt mở bán. Dùng khi người dùng nói "mới nhận dự án", "tóm tắt dự án cho đội sales", "tính giá căn này sau chiết khấu", "soạn FAQ dự án", "khách hỏi pháp lý dự án trả lời sao", "chuẩn bị sự kiện mở bán".'
---

# Sales dự án

Sales dự án nói thay chủ đầu tư trước khách. Mọi thông tin về pháp lý, tiến độ, cam kết phải đúng văn bản chủ đầu tư đã phát hành, vì khách sẽ giữ lại lời hứa của sales làm bằng chứng.

## Đầu vào cần có

- Tài liệu chính thức: brochure, bảng hàng, chính sách bán hàng có ngày hiệu lực, văn bản pháp lý dự án chủ đầu tư cho phép công bố, mẫu hợp đồng, tiến độ thanh toán.
- Danh sách nội dung được phép và không được phép nói của chủ đầu tư hoặc sàn.
- Đối tượng khách chính của dự án.

Thiếu văn bản nào thì phần đó để `[chờ tài liệu CĐT]`, không điền theo lời đồn.

## Một trang dự án

```
Dự án: <tên> | Chủ đầu tư: <tên> | Vị trí: <mô tả theo tài liệu>
Quy mô, loại sản phẩm: <…> | Diện tích căn: <khoảng, loại diện tích>
Pháp lý đã công bố: <liệt kê văn bản, ngày> | Nguồn: <tài liệu CĐT, ngày>
Tiến độ hiện tại: <theo văn bản ngày …> | Dự kiến bàn giao: <theo hợp đồng mẫu>
Chính sách bán hàng hiện hành: <tóm tắt, hiệu lực từ … đến …>
3 điểm khác biệt có nguồn: <…>
Điều chưa có thông tin chính thức: <…>
```

## Tính giá theo chính sách

Lập bảng cho từng phương thức thanh toán trong chính sách: giá niêm yết, các khoản chiết khấu theo đúng thứ tự áp dụng mà chính sách quy định (chiết khấu cộng dồn hay tính lũy kế trên giá đã giảm khác nhau nhiều), giá sau chiết khấu, đã gồm thuế giá trị gia tăng và phí bảo trì hay chưa. Ghi số hiệu và ngày của chính sách bên dưới bảng. Cần vay thì chạy `bds-phuong-an-vay-mua-nha`.

## FAQ dự án

Mỗi câu trả lời kèm nguồn. Câu nào chưa có văn bản thì trả lời: "Em xin ghi nhận và hỏi lại chủ đầu tư, có văn bản em gửi anh/chị". Nhóm câu hỏi nên chuẩn bị: pháp lý, tiến độ, bảo lãnh, bàn giao và tiêu chuẩn hoàn thiện, phí quản lý, thời điểm cấp giấy chứng nhận, chính sách cho thuê lại hay cam kết nếu có.

## Kịch bản nhà mẫu

1. Hỏi nhu cầu trước khi giới thiệu (dùng câu hỏi của `bds-tu-van-khach-mua`).
2. Đi theo luồng: phối cảnh tổng thể, tiện ích, căn mẫu, bảng hàng.
3. Nói rõ căn mẫu khác căn bàn giao ở đâu (theo danh mục vật liệu bàn giao).
4. Chốt bằng bước nhỏ: giữ chỗ theo đúng quy định của dự án, hoặc hẹn quay lại.

## Không làm

- Không cam kết lợi nhuận, tăng giá, thuê lại nếu chủ đầu tư không có văn bản. Có văn bản thì nói rõ bên cam kết và điều kiện.
- Không nhận tiền giữ chỗ hay cọc khi dự án chưa đủ điều kiện theo văn bản. Điều kiện này do pháp luật quy định, kiểm tra văn bản hiện hành.
- Không nói xấu dự án khác.

## Bước tiếp theo

→ `bds-tin-dang-trung-thuc` để rà tài liệu trước khi gửi khách. → `bds-noi-dung-mang-xa-hoi` để lên lịch nội dung cho đợt mở bán.

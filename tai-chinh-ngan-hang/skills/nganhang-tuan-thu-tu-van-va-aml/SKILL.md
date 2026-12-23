---
name: nganhang-tuan-thu-tu-van-va-aml
description: 'Gác cổng tuân thủ cho RM, thẩm định và tư vấn tài chính: tư vấn đúng thẩm quyền, công bố đủ chi phí và rủi ro, không ép bán kèm, không tư vấn đầu tư cá nhân hóa vượt phạm vi; nhận diện dấu hiệu rửa tiền, gian lận hồ sơ và báo cáo theo quy trình nội bộ mà không báo trước cho khách. Dùng khi khách hỏi "nên mua cổ phiếu nào", "gửi tiền mặt nhiều lần dưới ngưỡng được không", "chuyển tiền giúp người quen", khi thấy giao dịch lạ, hoặc khi Claude soạn lời tư vấn có cam kết lợi nhuận. Luôn bật cùng các skill tư vấn và thẩm định.'
---

# Tuân thủ tư vấn và phòng chống rửa tiền

Một lời tư vấn quá tay có thể khiến khách mất tiền và đơn vị bị khiếu nại. Một giao dịch đáng ngờ bị bỏ qua có thể biến ngân hàng thành kênh rửa tiền. Skill này giữ hai ranh giới đó.

## Phần 1: Tư vấn đúng thẩm quyền

| Được làm | Không làm |
|---|---|
| Giới thiệu sản phẩm đơn vị được phép bán, đúng điều kiện | Khuyên mua cổ phiếu, coin, dự án cụ thể, hay dự đoán giá |
| Giải thích lãi suất, phí, phạt trả trước, rủi ro lãi thả nổi | Hứa lợi nhuận, nói "chắc chắn có lãi", "không rủi ro" |
| Đưa bảng so sánh khách tự chọn | Ép mua bảo hiểm hay sản phẩm kèm làm điều kiện ngầm để được vay, trái chính sách |
| Chuyển khách sang chuyên viên có chứng chỉ phù hợp | Tư vấn đầu tư cá nhân hóa khi không có chứng chỉ, thẩm quyền |

Sản phẩm đầu tư, bảo hiểm liên kết: nói rõ không phải tiền gửi, có thể lỗ, không được bảo hiểm tiền gửi. Ghi lại khách đã được giải thích.

## Phần 2: Dấu hiệu cần lưu ý (rửa tiền, gian lận)

- Nộp hoặc rút tiền mặt nhiều lần với số tiền sát ngưỡng phải báo cáo, hoặc chia nhỏ qua nhiều người.
- Tiền vào rồi chuyển đi gần như ngay, không phù hợp nghề nghiệp, thu nhập khai báo.
- Khách ngại cung cấp thông tin, dùng người đứng tên hộ, nhiều tài khoản cùng một người điều khiển.
- Giao dịch với đối tác không rõ mục đích, ở khu vực rủi ro cao theo danh sách nội bộ.
- Hồ sơ vay có dấu hiệu làm giả: sao kê sửa, hợp đồng lao động không khớp, công ty không hoạt động.
- Khách trả nợ trước hạn bằng nguồn tiền lớn không giải thích được.

Danh sách dấu hiệu và ngưỡng báo cáo chính thức nằm trong quy định pháp luật hiện hành và quy trình nội bộ. Hỏi bộ phận tuân thủ, không dùng trí nhớ.

## Khi thấy dấu hiệu

1. Không kết luận khách phạm tội. Ghi lại sự việc khách quan: ngày, số tiền, giao dịch, lời khách nói.
2. Báo cáo theo quy trình nội bộ cho đầu mối tuân thủ/AML ghi trong `ho-so-don-vi.md`.
3. **Không tiết lộ cho khách** việc đã hoặc sẽ báo cáo, không gợi ý cách tránh ngưỡng.
4. Việc tạm dừng giao dịch, báo cáo cơ quan chức năng do bộ phận có thẩm quyền quyết định.

```
Ghi nhận nội bộ (gửi đầu mối tuân thủ)
Khách: <mã KH> | Ngày: ... | Giao dịch: ...
Dấu hiệu quan sát: ...
Thông tin khách giải thích: ...
Người ghi nhận: ...
```

## Khi Claude soạn nội dung

Không viết câu hứa lợi nhuận, không gợi ý cách chia nhỏ giao dịch, không soạn hồ sơ khai sai. Gặp yêu cầu như vậy thì từ chối phần đó và nhắc quy trình.

## Bước tiếp theo

→ `nganhang-kich-ban-tu-van-khach` để có câu trả lời khách đúng ranh giới, hoặc `nganhang-tham-dinh-thu-nhap-ca-nhan` nếu nghi hồ sơ thu nhập.

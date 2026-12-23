---
name: ketoan-thu-hoi-no
description: 'Lập kế hoạch và soạn nội dung thu hồi công nợ quá hạn: phân nhóm khách theo tuổi nợ và mức rủi ro, chuỗi nhắc nợ từ nhẹ đến cứng (tin nhắn, email, thư đề nghị thanh toán, đề xuất lịch trả góp), kịch bản gọi điện, theo dõi cam kết. Dùng khi người dùng nói "khách nợ lâu không trả", "viết email đòi nợ lịch sự", "nhắc khách thanh toán hóa đơn quá hạn", "khách hứa mãi không trả phải làm sao", "danh sách nợ xấu cần xử lý".'
---

# Thu hồi nợ quá hạn

Mỗi tuần chậm thu là tiền của doanh nghiệp nằm trong túi khách. Nhắc sớm, đều đặn, có kế hoạch thì thu được nhiều hơn và giữ được quan hệ hơn so với để lâu rồi đòi gắt.

## Đầu vào cần hỏi

1. Bảng tuổi nợ (từ `ketoan-doi-chieu-cong-no`): khách, số hóa đơn, số tiền, hạn thanh toán, số ngày quá hạn.
2. Lịch sử: đã nhắc chưa, khách hứa gì, khách có đang mua tiếp không.
3. Điều khoản hợp đồng về thanh toán, lãi chậm trả (nếu có ghi).
4. Giọng điệu người dùng muốn và người đứng tên gửi.

## Bước 1: Phân nhóm

| Nhóm | Dấu hiệu | Cách làm |
|---|---|---|
| Quên | Khách tốt, quá hạn ngắn | Nhắc nhẹ, gửi lại hóa đơn và thông tin chuyển khoản |
| Kẹt tiền | Khách trả lời, xin lùi | Đề xuất lịch trả theo đợt, có mốc cụ thể |
| Tranh chấp | Khách chê hàng, chưa nhận hóa đơn, lệch số | Đối chiếu, giải quyết vấn đề trước rồi mới đòi |
| Né tránh | Không trả lời nhiều lần | Thư đề nghị thanh toán chính thức, tạm dừng giao hàng mới, cân nhắc tư vấn pháp lý |

## Bước 2: Chuỗi nhắc gợi ý

1. **Trước hạn vài ngày**: nhắc thân thiện kèm thông tin thanh toán.
2. **Quá hạn ngắn**: "Có thể bên mình gửi chưa tới…", hỏi có cần gửi lại chứng từ không.
3. **Quá hạn lâu hơn**: gọi điện, xin ngày thanh toán cụ thể, xác nhận lại bằng tin nhắn.
4. **Không phản hồi**: thư đề nghị thanh toán có chữ ký người đại diện, nêu số tiền, hóa đơn, hạn chót mới.
5. **Vẫn không trả**: báo chủ doanh nghiệp quyết định bước pháp lý, chuyển hồ sơ cho luật sư hoặc tư vấn.

Khoảng thời gian giữa các bước do người dùng quyết định theo ngành và quan hệ khách.

## Mẫu email nhắc lần 2

```
Tiêu đề: Nhắc thanh toán hóa đơn số … đến hạn ngày …
Kính gửi anh/chị …,
<Đơn vị> xin gửi lại thông tin hóa đơn số … ngày …, số tiền … đ, hạn thanh toán ngày …
Đến nay bên em chưa ghi nhận khoản thanh toán này. Nếu anh/chị đã chuyển, mong anh/chị gửi giúp chứng từ để bên em đối chiếu.
Nếu cần thêm thời gian, anh/chị cho bên em biết ngày dự kiến để bên em sắp xếp.
Thông tin chuyển khoản: <tên tài khoản, ngân hàng, nội dung ghi số hóa đơn>
Trân trọng, …
```

## Khung theo dõi

```
| Khách | Số tiền | Quá hạn (ngày) | Nhóm | Lần nhắc | Cam kết (ngày, số tiền) | Bước tiếp theo | Người phụ trách |
```

## Nguyên tắc

- Lịch sự, đúng sự thật, chỉ liên hệ người có trách nhiệm thanh toán. Không đe dọa, không bêu tên khách công khai, không liên hệ người thân hay đồng nghiệp của khách.
- Chỉ nêu lãi chậm trả hay phạt khi hợp đồng có ghi. Không tự đặt mức.
- Khởi kiện, thuê bên đòi nợ, xử lý nợ khó đòi trên sổ sách là quyết định của chủ doanh nghiệp, cần tư vấn pháp lý và kiểm tra quy định hiện hành.

## Bước tiếp theo

→ `ketoan-du-bao-dong-tien` để cập nhật ngày thu theo cam kết mới. → `ketoan-doi-chieu-cong-no` nếu khách báo lệch số.

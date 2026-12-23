---
name: nganhang-so-sanh-san-pham
description: 'Lập bảng so sánh minh bạch giữa các sản phẩm ngân hàng cho khách tự chọn: các gói vay (lãi cố định, ưu đãi rồi thả nổi), tiền gửi theo kỳ hạn, thẻ tín dụng, gói tài khoản, tính chi phí thực gồm lãi, phí, phạt trả trước, phí thường niên. Dùng khi khách hỏi "gói vay nào lợi hơn", "lãi ưu đãi 12 tháng rồi thả nổi có nên không", "gửi 6 tháng hay 12 tháng", "thẻ nào hợp với tôi", "so sánh hai phương án vay", hoặc RM cần bảng so sánh gửi khách.'
---

# So sánh sản phẩm cho khách

Lãi suất quảng cáo thấp chưa chắc là rẻ nhất. Phí trả nợ trước hạn, phí bảo hiểm bắt buộc theo chính sách, biên độ thả nổi có thể làm tổng chi phí cao hơn. Bảng so sánh trung thực giúp khách chọn đúng và ít khiếu nại về sau.

## Đầu vào

- Danh sách sản phẩm cần so, kèm biểu lãi suất, biểu phí, điều kiện đang hiệu lực (ngày). Không lấy theo trí nhớ, xem `nganhang-chong-bia-so-lieu`.
- Nhu cầu khách: số tiền, thời hạn, dự định trả trước hạn không, mức chịu được khi lãi tăng.

## Cách so sánh

**Gói vay**
| Tiêu chí | Gói A | Gói B |
|---|---|---|
| Lãi ưu đãi, thời gian ưu đãi | | |
| Cách tính lãi sau ưu đãi (cơ sở + biên độ) | | |
| Phí trả nợ trước hạn theo năm | | |
| Phí khác (thẩm định, công chứng, bảo hiểm nếu là điều kiện) | | |
| Trả tháng đầu / sau ưu đãi (kịch bản giả định) | | |
| Tổng chi phí ước tính theo kịch bản | | |

Dùng `nganhang-lich-tra-no` để tính số trả mỗi kỳ cho từng kịch bản lãi. Ghi rõ lãi sau ưu đãi là giả định.

**Tiền gửi**: lãi suất theo kỳ hạn, cách trả lãi (cuối kỳ, hằng tháng), điều kiện rút trước hạn và lãi áp dụng khi rút trước.

**Thẻ tín dụng**: phí thường niên, điều kiện miễn phí, thời gian miễn lãi, lãi khi trả thiếu, phí rút tiền mặt, phí chuyển đổi ngoại tệ. Nhắc khách: chỉ trả tối thiểu sẽ phát sinh lãi trên dư nợ.

## Trình bày cho khách

1. Bảng so sánh với số liệu có nguồn và ngày hiệu lực.
2. Ba câu tóm tắt: gói nào phù hợp nếu khách định trả sớm, nếu khách muốn ổn định số trả, nếu khách ưu tiên chi phí thấp nhất ban đầu.
3. Rủi ro chính của từng gói, nói bằng lời dễ hiểu.
4. Để khách tự quyết định, ghi nhận lựa chọn của khách.

## Nguyên tắc

- So với sản phẩm đơn vị khác chỉ khi khách đưa thông tin, và không chê bai.
- Không giấu phí, không nói sản phẩm kèm là bắt buộc nếu chính sách không quy định.
- Sản phẩm đầu tư, bảo hiểm liên kết: nêu rõ không phải tiền gửi, có thể mất vốn.

## Bước tiếp theo

→ `nganhang-kich-ban-tu-van-khach` để giải thích bảng so sánh cho khách qua điện thoại hoặc gặp trực tiếp.

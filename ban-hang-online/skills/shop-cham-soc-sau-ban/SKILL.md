---
name: shop-cham-soc-sau-ban
description: Thiết kế chuỗi chăm sóc khách sau khi mua cho shop bán hàng online, gồm tin xác nhận đơn, báo giao hàng, hướng dẫn dùng, hỏi thăm trải nghiệm, xin đánh giá đúng cách, nhắc mua lại theo chu kỳ dùng hết, ưu đãi khách cũ, phân nhóm khách để chăm sóc. Dùng khi người bán nói "chăm sóc khách sau bán", "làm sao khách quay lại mua", "xin review thế nào", "nhắn gì sau khi khách nhận hàng", "tệp khách cũ bỏ phí", hoặc có danh sách khách cũ muốn kích hoạt lại.
---

# Chăm sóc sau bán

Giữ một khách cũ thường rẻ hơn nhiều so với tìm một khách mới. Chăm sóc sau bán tốt giúp giảm hoàn hàng, tăng đánh giá tốt và tăng số lần mua lại.

## Đầu vào

- Sản phẩm và **chu kỳ dùng** (bao lâu thì dùng hết hoặc cần thay mới). Hỏi người bán, không tự đoán.
- Kênh liên lạc được phép dùng: Zalo OA, Messenger, chat sàn, SMS, email. Mỗi kênh có quy định riêng về việc nhắn tin chủ động. Nhắc người bán tuân thủ, và chỉ nhắn cho khách đã đồng ý nhận tin.
- Chính sách đổi trả, bảo hành, ưu đãi khách cũ (`ho-so-shop.md`).

## Chuỗi chạm gợi ý (điều chỉnh theo sản phẩm)

| Thời điểm | Mục tiêu | Nội dung |
|---|---|---|
| Ngay khi đặt | Yên tâm | Cảm ơn, xác nhận đơn, thời gian giao dự kiến |
| Khi giao | Giảm hoàn/hủy | Báo đơn sắp tới, nhắc để ý điện thoại, chuẩn bị tiền nếu COD |
| 1–2 ngày sau khi nhận | Dùng đúng cách | Hướng dẫn dùng/bảo quản, mẹo để có kết quả tốt, hỏi có cần hỗ trợ gì không |
| ~1 tuần | Trải nghiệm + đánh giá | Hỏi thăm. Nếu khách hài lòng thì mời đánh giá. Nếu chưa hài lòng thì xử lý trước |
| Gần hết chu kỳ dùng | Mua lại | Nhắc nhẹ, gợi ý sản phẩm bổ trợ, ưu đãi khách cũ (nếu có) |
| Dịp đặc biệt | Gắn bó | Sinh nhật (nếu khách đã cung cấp), sale lớn, sản phẩm mới phù hợp |

Mỗi điểm chạm viết 2 mẫu tin (ngắn / thân mật), đúng giọng shop.

## Xin đánh giá đúng cách

- Hỏi thăm trải nghiệm trước. Khách chưa hài lòng thì giải quyết trước khi xin đánh giá.
- Lời mời đánh giá trung tính, không yêu cầu "5 sao". Không đổi quà lấy đánh giá nếu chính sách sàn cấm.

## Phân nhóm khách (khi có dữ liệu đơn hàng)

Chia theo lần mua gần nhất, số lần mua, tổng chi tiêu. Ví dụ:
- **Khách trung thành** (mua nhiều, gần đây): ưu tiên sản phẩm mới, ưu đãi riêng.
- **Khách mới** (mua 1 lần, gần đây): chuỗi hướng dẫn dùng và chăm sóc.
- **Khách sắp rời** (lâu rồi chưa mua lại): tin gợi nhớ kèm lý do quay lại.

Khi làm việc với danh sách khách, áp dụng `shop-bao-mat-khach-hang`. Báo cáo chỉ cần số liệu theo nhóm, không liệt kê tên.

## Kết quả trả về

Bảng chuỗi chạm (thời điểm, kênh, mục tiêu, mẫu tin), quy tắc phân nhóm, và các chỉ số cần theo dõi: tỷ lệ mua lại, tỷ lệ đánh giá, tỷ lệ hoàn hàng.

## Bước tiếp theo

→ `shop-tra-loi-danh-gia` khi đánh giá bắt đầu về.

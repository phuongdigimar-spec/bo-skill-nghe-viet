---
name: shop-kich-ban-livestream
description: Lên kịch bản livestream bán hàng (TikTok Live, Shopee Live, Facebook Live) theo dòng thời gian, gồm mở màn giữ người xem, thứ tự lên sản phẩm, lời giới thiệu từng sản phẩm, mini game, chốt deal giới hạn, xử lý câu hỏi và phản đối trong bình luận, phân vai host/trợ live/người lên đơn, checklist kỹ thuật, các chỉ số cần xem sau live. Dùng khi người bán nói "kịch bản live", "live bán hàng không ai xem", "chuẩn bị phiên live sale", "nói gì khi live", "lên đơn trong live".
---

# Kịch bản livestream bán hàng

Một phiên live hiệu quả cần ba thứ: **giữ được người xem, kể sản phẩm hấp dẫn, và tạo lý do để khách mua ngay trong live**. Ba thứ này phải được chuẩn bị trước, không nên trông chờ vào ứng biến.

## Đầu vào

- Danh sách sản phẩm sẽ lên live, kèm giá thường, giá deal trong live, số lượng deal, quà tặng (lấy từ `shop-thiet-ke-khuyen-mai` nếu đã có). Không có deal thì hỏi người bán, không tự đặt ra.
- Thời lượng live, khung giờ, nền tảng, nhân sự (host, trợ live, người chốt đơn).
- Đối tượng khách và giọng thương hiệu (`ho-so-shop.md`).

## Sắp xếp sản phẩm

- **Mồi** (giá rất tốt, số lượng ít): đầu live và lặp lại định kỳ để kéo người xem.
- **Chủ lực** (bán chính, lãi tốt): giữa live, giới thiệu kỹ.
- **Combo / nâng đơn**: sau chủ lực, gợi ý mua kèm.
- **Chốt cuối**: deal giới hạn cuối phiên.

## Khung dòng thời gian (ví dụ phiên 60 phút, co giãn theo thời lượng)

| Phút | Phần | Nội dung | Lời mẫu/ý chính | Ai làm |
|---|---|---|---|---|
| 0–5 | Mở màn | Chào, báo deal của phiên, mời thả tim/theo dõi, game nhỏ | | Host |
| 5–15 | Mồi #1 | Deal mồi giới hạn, đếm ngược | | Host + trợ live |
| 15–35 | Chủ lực | Mỗi sản phẩm 5–8 phút: vấn đề → demo → lợi ích → bằng chứng → giá → CTA | | Host |
| 35–40 | Tương tác | Trả lời bình luận, mini game | | Trợ live |
| 40–50 | Combo | Gợi ý mua kèm, ngưỡng freeship/quà | | Host |
| 50–60 | Chốt | Nhắc lại deal tốt nhất, deal cuối, hẹn phiên sau | | Host |

## Khung giới thiệu một sản phẩm (lặp lại cho từng sản phẩm)

1. Gọi tên vấn đề của khách ("Ai hay bị … thì nghe kỹ nha").
2. Demo trực tiếp: cầm, mặc, dùng, cận cảnh.
3. 3 lợi ích chính, chỉ nói điều có thật.
4. Bằng chứng: feedback thật, lượt bán thật, chứng nhận (nếu có).
5. Giá và deal trong live, điều kiện rõ ràng, số lượng thật.
6. CTA: "bấm giỏ hàng số X", hoặc "comment 'chốt' + màu + size".

## Câu trả lời mẫu cho bình luận thường gặp

Chuẩn bị sẵn 8–12 câu, dựa trên điều khách hay hỏi: giá, ship, đổi trả, size, chính hãng không, bao giờ nhận hàng, có COD không. Câu trả lời phải đúng chính sách trong hồ sơ shop. Gặp bình luận tiêu cực thì trả lời bình tĩnh và mời khách nhắn riêng.

## Checklist trước live

- Kỹ thuật: mạng, đèn, micro, pin, góc máy, nền.
- Sản phẩm: mẫu demo đầy đủ, xếp theo thứ tự lên live.
- Hệ thống: đã cài sẵn giá deal, voucher, giỏ hàng, số lượng tồn trên nền tảng.
- Quy trình ghi đơn từ bình luận (nếu chốt qua comment). Thông tin khách xử lý theo `shop-bao-mat-khach-hang`.

## Sau live

Ghi lại: số người xem cao nhất, thời gian xem trung bình, số đơn, doanh thu, sản phẩm bán chạy, câu hỏi khách hỏi nhiều. Ghi chỗ nào làm tốt để giữ, chỗ nào cần sửa cho phiên sau.

## Nguyên tắc

Không tạo khan hiếm giả (kiểu "chỉ còn 3 cái" khi kho còn nhiều), không bịa số người đã mua, không hứa công dụng sai sự thật. Phần nói về sản phẩm có thể đem qua `shop-soat-noi-dung-quang-cao` trước.

## Bước tiếp theo

→ `shop-chot-don-inbox` để xử lý khách nhắn tin sau live.

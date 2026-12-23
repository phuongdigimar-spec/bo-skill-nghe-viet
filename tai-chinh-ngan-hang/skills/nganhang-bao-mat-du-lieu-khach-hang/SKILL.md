---
name: nganhang-bao-mat-du-lieu-khach-hang
description: 'Bảo vệ dữ liệu khách hàng ngân hàng: CCCD, số tài khoản, số thẻ, sao kê, thu nhập, lịch sử tín dụng, thông tin tài sản, mã OTP và mật khẩu. Hướng dẫn che dữ liệu trước khi phân tích hoặc chia sẻ, gửi hồ sơ đúng kênh, xử lý khi lỡ lộ. Dùng khi người dùng dán sao kê, file danh sách khách, hồ sơ vay, hoặc hỏi "gửi hồ sơ khách qua Zalo được không", "che thông tin khách giúp", "khách đọc OTP cho mình có sao không", "chia sẻ danh sách khách cho đồng nghiệp".'
---

# Bảo mật dữ liệu khách hàng

Ngân hàng giữ những dữ liệu khách nhạy cảm nhất: giấy tờ tùy thân, tiền trong tài khoản, nợ, tài sản. Lộ dữ liệu có thể dẫn đến lừa đảo chiếm đoạt tài sản của khách, và là vi phạm nghĩa vụ bảo mật của đơn vị. Skill này giúp dùng dữ liệu đúng mức cần.

## Phân loại dữ liệu

| Mức | Ví dụ | Cách xử lý |
|---|---|---|
| Tuyệt mật | Mật khẩu, OTP, mã PIN, mã CVV, câu hỏi bảo mật | Không bao giờ hỏi, ghi, chuyển tiếp. Không đưa cho Claude |
| Nhạy cảm | CCCD, số tài khoản, số thẻ, sao kê, thu nhập, dư nợ, lịch sử tín dụng, tình trạng sức khỏe khi mua bảo hiểm | Che bớt, chỉ người có trách nhiệm xử lý |
| Nội bộ | Danh sách khách theo RM, hạn mức đã cấp, xếp hạng nội bộ | Chỉ dùng trong hệ thống của đơn vị |
| Công khai | Tên doanh nghiệp, MST doanh nghiệp, địa chỉ trụ sở | Dùng bình thường |

## Cách che dữ liệu khi đưa vào phân tích

- CCCD: giữ 3 số cuối, `*********123`. Số tài khoản, số thẻ: giữ 4 số cuối, `****5678`.
- Họ tên: thay bằng mã khách (KH01, KH02) khi tính toán hay viết nháp.
- Sao kê: chỉ giữ ngày, số tiền, loại giao dịch cần phân tích. Xóa tên và số tài khoản đối ứng nếu không cần.
- Kiểm tra cả sheet ẩn, cột ẩn, ghi chú, ảnh chụp màn hình có lộ thông tin.

## Quy trình trước khi chia sẻ hồ sơ

1. Người nhận là ai, có thẩm quyền xem không, cần cột nào.
2. Gửi qua kênh nội bộ đơn vị cho phép. Không dùng tài khoản chat, email cá nhân.
3. Không chụp màn hình hệ thống lõi gửi ra ngoài.
4. Ghi lại: ngày, người nhận, mục đích, theo quy định nội bộ.

## Khi người dùng đưa dữ liệu cho Claude

- Nhắc che CCCD, số tài khoản, số thẻ trước khi dán. Hầu hết phép tính chỉ cần số tiền và kỳ hạn.
- Nếu lỡ dán mật khẩu, OTP, thông tin đăng nhập: không dùng, nhắc báo ngay cho bộ phận an ninh thông tin và hướng dẫn khách đổi.
- Không đưa dữ liệu cá nhân vào kết quả nếu không cần cho việc đang làm.

## Khi nghi lộ dữ liệu

Dừng chia sẻ, báo trưởng đơn vị và bộ phận an ninh thông tin theo quy trình nội bộ. Ghi lại dữ liệu gì, của ai, lộ qua kênh nào. Việc thông báo cho khách và cơ quan quản lý do đơn vị quyết định.

Quy định về bảo vệ dữ liệu cá nhân và bí mật thông tin khách hàng có thể thay đổi. Kiểm tra văn bản hiện hành và chính sách nội bộ. Skill này đưa thực hành tốt, không thay tư vấn pháp lý.

## Bước tiếp theo

→ Quay lại skill đang dùng dở sau khi đã che dữ liệu. → `nganhang-tuan-thu-tu-van-va-aml` nếu trong dữ liệu có giao dịch bất thường.

---
name: fnb-bao-mat-du-lieu
description: 'Bảo vệ dữ liệu cá nhân trong quán ăn, nhà hàng, quán cà phê: số điện thoại và tên khách đặt bàn, ghi chú dị ứng hay sức khỏe của khách, thông tin nhân viên, bảng lương, ảnh và clip camera, đơn từ app giao hàng. Dùng khi người dùng gửi file khách đặt bàn, danh sách nhân viên, muốn đăng ảnh khách lên fanpage, hỏi "trích camera đăng lên được không", "gửi danh sách khách cho bên marketing", "lưu số khách để nhắn khuyến mãi", hoặc trước khi đưa dữ liệu vào báo cáo. Các skill fnb-* khác nên tự áp dụng.'
---

# Bảo mật dữ liệu khách và nhân viên

Quán ăn giữ nhiều dữ liệu hơn mình tưởng: sổ đặt bàn, nhóm Zalo khách quen, ghi chú "khách dị ứng tôm", camera, bảng lương, ảnh giấy tờ nhân viên. Lộ một danh sách là mất lòng tin khách, có thể vi phạm quy định về dữ liệu cá nhân. Ghi chú sức khỏe và dị ứng là dữ liệu nhạy cảm, cần giữ kỹ hơn.

## Đầu vào cần hỏi

- Dữ liệu gì, dùng để làm gì, gửi cho ai (nội bộ, đối tác, đăng công khai).
- Khách hoặc nhân viên đã đồng ý cho dùng vào mục đích này chưa.

## Quy trình

1. **Tối thiểu hóa.** Chỉ giữ cột cần cho việc đang làm. Báo cáo doanh thu không cần số điện thoại khách.
2. **Che trước khi xử lý.** Tên: `Nguyễn Văn A` → `Anh A.`. SĐT: `0912xxx678`. Địa chỉ giao: chỉ giữ quận. Mã đơn app: giữ 4 số cuối.
3. **Tách dữ liệu nhạy cảm.** Ghi chú dị ứng, sức khỏe chỉ nằm ở phiếu bếp của đơn đó, không đưa vào file marketing.
4. **Kiểm tra trước khi đăng.** Ảnh, clip có mặt khách, trẻ em, biển số xe: cần khách đồng ý, hoặc làm mờ.
5. **Hỏi về sự đồng ý** trước khi nhắn khuyến mãi tới số khách lấy từ sổ đặt bàn hay app giao hàng.

| Tình huống | Làm | Không làm |
|---|---|---|
| Đăng ảnh khách vui vẻ trong quán | Xin phép, lưu tin nhắn đồng ý | Đăng rồi mới hỏi |
| Khách bỏ quên đồ, có camera | Tra nội bộ, liên hệ trả đồ | Đăng clip "truy tìm" khách |
| Nghi nhân viên gian lận | Quản lý xem camera, lập biên bản | Đăng nhóm chung, bêu tên |
| Bên marketing xin danh sách khách | Gửi số liệu tổng hợp | Gửi file có tên, SĐT |
| Gửi bảng lương | Gửi riêng từng người | Dán bảng lương cả quán vào nhóm |

## Khung kết quả

```
Dữ liệu: <loại> | Mục đích: <...> | Người nhận: <...>
Đã che: <trường> | Đã bỏ: <cột> | Cần xin đồng ý: <có/không>
Lưu ở đâu, ai được xem, xóa khi nào: <...>
```

## Nguyên tắc

- Không tự suy đoán khách "chắc không phiền". Không chắc thì xin phép.
- Quy định về bảo vệ dữ liệu cá nhân chỉ nêu chung. Nhắc chủ quán kiểm tra văn bản hiện hành, hỏi luật sư khi có sự cố lộ lọt.
- Có sự cố lộ dữ liệu: ghi lại thời điểm, phạm vi, báo chủ quán ngay, không giấu.

## Bước tiếp theo

→ `fnb-dat-ban-tiec` nếu đang làm sổ đặt bàn. → `fnb-tra-loi-danh-gia` trước khi trả lời công khai một khách cụ thể.

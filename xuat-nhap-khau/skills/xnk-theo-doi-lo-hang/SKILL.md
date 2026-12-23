---
name: xnk-theo-doi-lo-hang
description: 'Lập bảng theo dõi lô hàng từ đặt hàng tới khi về kho hoặc giao cho khách: mốc thời gian, chứng từ, thanh toán, thủ tục, người phụ trách, cảnh báo sắp trễ hạn như cut-off, hạn L/C, hạn miễn lưu container. Soạn cập nhật tình trạng cho sếp hoặc khách. Dùng khi người dùng nói "lập bảng theo dõi các lô đang chạy", "lô nào sắp về", "tàu đổi lịch phải báo khách thế nào", "container sắp hết hạn lưu miễn phí", "tổng hợp tình trạng lô hàng tuần này", "khách hỏi hàng tới đâu rồi".'
---

# Theo dõi lô hàng

Một nhân viên XNK thường chạy nhiều lô cùng lúc. Lỡ một mốc như cut-off, hạn xuất trình L/C hay hạn miễn lưu container là phát sinh chi phí ngay. Bảng theo dõi tốt giúp nhìn thấy rủi ro trước vài ngày.

## Đầu vào cần hỏi

- Danh sách lô đang chạy: số lô hoặc số PO, đối tác (dùng mã), mặt hàng, phương thức vận tải.
- Thông tin có sẵn: số booking, số vận đơn, số container, tàu và chuyến, ETD, ETA.
- Các hạn đã biết: cut-off, hạn L/C, hạn giao hàng theo hợp đồng, số ngày miễn lưu container và lưu bãi theo báo giá.
- Ai cần nhận cập nhật và bao lâu một lần.

## Mốc của một lô hàng nhập (ví dụ)

1. Ký hợp đồng, thanh toán đặt cọc hoặc mở L/C.
2. Hàng sẵn sàng, booking, nhận chứng từ nháp và soát.
3. Tàu chạy (ETD), nhận vận đơn, C/O, chứng từ gốc.
4. Thông báo hàng đến, đăng ký kiểm tra chuyên ngành nếu có.
5. Khai hải quan, nộp thuế, thông quan.
6. Lấy hàng, trả container rỗng, hàng về kho.
7. Thanh toán phần còn lại, lưu hồ sơ.

Lô xuất làm tương tự theo chiều ngược lại.

## Bảng theo dõi

| Lô | Đối tác | Hàng | Booking / B/L | Container | ETD | ETA | Bước hiện tại | Hạn gần nhất | Còn bao nhiêu ngày | Vướng mắc | Người phụ trách |
|---|---|---|---|---|---|---|---|---|---|---|---|

Quy tắc màu gợi ý: đỏ khi hạn gần nhất còn dưới 3 ngày hoặc đã quá, vàng khi còn 3 đến 7 ngày, xanh khi còn hơn 7 ngày. Người dùng có thể đổi ngưỡng.

Chỉ dùng ngày từ thông báo của hãng tàu, forwarder, trang tra cứu chính thức. ETA thay đổi thì ghi ngày cập nhật và nguồn.

## Mẫu cập nhật cho khách hoặc sếp

```
Cập nhật lô <số lô>, ngày <ngày>
Tình trạng: <bước hiện tại>
Thay đổi so với lần trước: <ví dụ tàu lùi lịch từ ... sang ..., theo thông báo của ... ngày ...>
Ảnh hưởng: <ngày giao dự kiến mới, chi phí phát sinh nếu có>
Việc đang làm: ...
Cần anh/chị quyết định: ... (nếu có)
```

Báo tin xấu sớm, nói rõ nguyên nhân đã biết và chưa biết, không hứa ngày khi chưa có xác nhận.

## Bước tiếp theo

→ `xnk-xu-ly-su-co-lo-hang` khi có lô bị trễ, hư hỏng, thiếu hàng. → `xnk-bao-cao-chi-phi-logistics` để tổng hợp cuối tháng.

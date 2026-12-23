---
name: sanxuat-khieu-nai-khach-hang
description: 'Xử lý khiếu nại chất lượng từ khách hàng doanh nghiệp: xác nhận thông tin, phản hồi ban đầu, khoanh vùng lô hàng nghi ngờ, truy xuất nguồn gốc, phối hợp phân tích nguyên nhân, soạn thư trả lời và báo cáo 8D, theo dõi chi phí và tỷ lệ khiếu nại. Dùng khi người dùng nói "khách báo hàng lỗi", "khách trả hàng", "trả lời email khiếu nại của khách", "khách đòi báo cáo 8D trong 24 giờ", "truy xuất lô này", "khách đòi bồi thường", "thống kê khiếu nại năm".'
---

# Khiếu nại khách hàng

Khách không bỏ đi vì một lần lỗi, họ bỏ đi vì cách xử lý chậm, đổ lỗi hoặc lặp lại. Phản hồi nhanh, khoanh vùng chắc, nguyên nhân có bằng chứng là thứ giữ khách.

## Đầu vào cần hỏi

1. Thông tin khách đưa: mã hàng, số lô, số lượng lỗi, mô tả, ảnh, mẫu, nơi phát hiện (nhận hàng, lắp ráp, người dùng cuối).
2. Yêu cầu và thời hạn của khách: phản hồi ban đầu, 8D, đổi hàng, phân loại tại chỗ.
3. Hồ sơ nội bộ của lô: ngày sản xuất, máy, ca, phiếu kiểm, kết quả xuất hàng.
4. Hàng tồn cùng lô hoặc lô lân cận: trong kho, đang trên đường, tại khách.

## Quy trình

1. **Ghi nhận và xác nhận đã nhận** trong ngày, nêu người phụ trách và mốc phản hồi tiếp theo.
2. **Xác minh**: lỗi có đúng là của mình không, có vượt tiêu chuẩn đã thỏa thuận không. Xin mẫu nếu chưa có. Chưa xác minh thì không nhận lỗi và cũng không chối.
3. **Khoanh vùng**: truy xuất lô, cách ly hàng nghi ngờ ở mọi nơi, đề xuất phân loại.
4. **Phân tích nguyên nhân** theo `sanxuat-phan-tich-nguyen-nhan`, cả nguyên nhân phát sinh và lọt lưới.
5. **Trả lời khách** với hành động tạm thời, nguyên nhân, biện pháp lâu dài, ngày hiệu lực.
6. **Theo dõi**: lô sau có tái diễn không, chi phí khiếu nại, cập nhật kế hoạch kiểm soát.

## Khung thư phản hồi ban đầu

```
Kính gửi <tên, công ty khách>,
Chúng tôi đã nhận thông tin về <mã hàng, lô, mô tả lỗi> ngày <…>.
Hành động ngay: <cách ly X sp tại kho, kiểm 100% hàng sắp giao, đề nghị phân loại tại khách>.
Người phụ trách: <tên, chức vụ, liên lạc>.
Chúng tôi sẽ gửi phân tích nguyên nhân và biện pháp trước <ngày>.
```

Theo dõi khiếu nại: bảng số khiếu nại, mã hàng, loại lỗi, ngày đóng, chi phí. Pareto loại lỗi bằng `sanxuat-pareto-loi`.

## Nguyên tắc

- Không hứa bồi thường, mức giảm giá, cam kết hợp đồng thay lãnh đạo. Soạn phương án để người có thẩm quyền quyết.
- Không đưa nguyên nhân chưa kiểm chứng vào thư cho khách. Ghi "đang điều tra, cập nhật trước ngày …".
- Số liệu trong 8D gửi khách phải đúng dữ liệu gốc. Xem `sanxuat-trung-thuc-so-lieu-chat-luong`.
- Thông tin khách và mẫu khách gửi giữ theo thỏa thuận bảo mật, xem `sanxuat-bao-mat-du-lieu`.

## Bước tiếp theo

→ `sanxuat-phan-tich-nguyen-nhan` để làm 8D. → `sanxuat-ke-hoach-kiem-soat-spc` để bổ sung điểm kiểm soát.

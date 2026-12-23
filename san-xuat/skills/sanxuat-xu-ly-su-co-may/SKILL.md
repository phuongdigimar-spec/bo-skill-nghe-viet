---
name: sanxuat-xu-ly-su-co-may
description: 'Hỗ trợ xử lý sự cố máy móc tại xưởng một cách có hệ thống: thu thập triệu chứng, khoanh vùng nguyên nhân theo thứ tự từ dễ kiểm tra tới khó, ghi phiếu sửa chữa, quyết định chạy lại, và tổng kết để không lặp lại. Dùng khi người dùng nói "máy báo lỗi này là sao", "máy kêu lạ", "máy dừng giữa chừng", "sản phẩm ra bị lỗi sau khi sửa máy", "viết phiếu sửa chữa", "máy này tháng hư mấy lần rồi", hoặc mô tả triệu chứng máy cần tìm hướng xử lý.'
---

# Xử lý sự cố máy

Sửa máy vội thường đổi phụ tùng theo cảm tính, mất tiền mà không hết bệnh. Đi từ triệu chứng, kiểm từ cái dễ tới cái khó, ghi lại để lần sau nhanh hơn.

## An toàn trước

Trước mọi bước chạm vào máy: dừng máy, cô lập mọi nguồn năng lượng (điện, khí nén, thủy lực, nhiệt, lò xo), khóa và treo thẻ, xác nhận năng lượng đã về không. Chỉ người được đào tạo và phân công mới sửa. Xem `sanxuat-gac-cong-an-toan`. Claude không hướng dẫn nối tắt cảm biến hay khóa liên động để "chạy tạm".

## Đầu vào cần hỏi

1. Máy, model, mã lỗi trên màn hình (nếu có).
2. Triệu chứng cụ thể: khi nào xảy ra, liên tục hay thỉnh thoảng, tiếng, mùi, nhiệt, rung, sản phẩm lỗi ra sao.
3. Điều gì vừa thay đổi: đổi khuôn, đổi vật liệu, vừa bảo trì, đổi thông số, người vận hành mới.
4. Tài liệu máy: sổ tay hướng dẫn, bảng mã lỗi của nhà sản xuất. Ý nghĩa mã lỗi phải tra trong tài liệu này, không đoán theo trí nhớ.
5. Lịch sử sửa chữa máy này.

## Thứ tự khoanh vùng

1. Kiểm tra cơ bản: nguồn, áp khí, mức dầu, vật liệu, kẹt vật lạ, cảm biến bẩn.
2. Đối chiếu mã lỗi với tài liệu nhà sản xuất.
3. Thay đổi gần nhất: quay lại trạng thái trước thay đổi để thử.
4. Kiểm bộ phận theo khả năng hư cao và dễ kiểm trước.
5. Vượt khả năng thợ trong xưởng hoặc liên quan điện áp cao, hệ thống điều khiển: gọi kỹ thuật hãng.

## Khung phiếu sửa chữa

```
PHIẾU SỬA CHỮA | Số: <…> | Máy: <…> | Báo lúc: <…> | Bắt đầu sửa: <…> | Xong: <…>
Triệu chứng: <…> | Mã lỗi: <…>
Đã khóa thẻ: có | Người sửa: <…>
Nguyên nhân tìm được: <…> | Bằng chứng: <…>
Đã làm: <…> | Phụ tùng thay: <mã, SL>
Chạy thử: <kết quả> | Sản phẩm đầu tiên đã QC kiểm: <đạt/không>
Bàn giao cho sản xuất: <người nhận, giờ>
Đề xuất phòng ngừa: <…>
```

## Nguyên tắc

- Sau sửa, sản phẩm đầu tiên phải được kiểm trước khi chạy hàng loạt, vì sửa máy hay làm lệch thông số.
- Hàng làm ra trong lúc máy có vấn đề cần được QA đánh giá, không trộn lẫn vào hàng đạt.
- Cùng một lỗi lặp lại từ ba lần trở lên thì không sửa tiếp kiểu cũ, chuyển sang phân tích nguyên nhân gốc.

## Bước tiếp theo

→ `sanxuat-phan-tich-nguyen-nhan` khi sự cố lặp lại. → `sanxuat-bao-tri-phong-ngua` để thêm hạng mục phòng ngừa.

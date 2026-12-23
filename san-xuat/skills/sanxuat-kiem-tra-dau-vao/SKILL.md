---
name: sanxuat-kiem-tra-dau-vao
description: 'Kiểm tra nguyên vật liệu và linh kiện đầu vào (IQC): lập kế hoạch lấy mẫu, phiếu kiểm theo tiêu chí kỹ thuật, quyết định nhận, trả hay chờ xử lý, phiếu báo không phù hợp gửi nhà cung cấp, theo dõi chất lượng nhà cung cấp theo thời gian. Dùng khi người dùng nói "lô hàng mới về kiểm sao", "lập phiếu IQC", "lấy bao nhiêu mẫu", "báo lỗi cho nhà cung cấp", "nhà cung cấp nào hay giao hàng lỗi", "chứng nhận chất lượng (COA) của nhà cung cấp có tin được không".'
---

# Kiểm tra đầu vào

Nguyên liệu lỗi đi vào chuyền thì cả công lao động phía sau cũng thành phế. Chặn ở cửa kho rẻ hơn nhiều so với phân loại thành phẩm hay xử lý khiếu nại.

## Đầu vào cần hỏi

1. Vật tư, mã, nhà cung cấp, số lô, số lượng giao.
2. Tiêu chí kỹ thuật: bản vẽ, thông số, tiêu chuẩn đã thỏa thuận với nhà cung cấp. Không có thì phải hỏi kỹ thuật trước khi kiểm.
3. Phương án lấy mẫu công ty đang dùng (bảng lấy mẫu theo tiêu chuẩn, mức AQL đã thỏa thuận, hay kiểm 100%).
4. Dụng cụ đo và tình trạng hiệu chuẩn.
5. Lịch sử chất lượng của nhà cung cấp này.

## Quy trình

1. **Kiểm hồ sơ**: phiếu giao hàng, COA hoặc chứng nhận đi kèm, nhãn, hạn dùng, số lô khớp nhau.
2. **Lấy mẫu** theo phương án đã chọn. Số mẫu và mức chấp nhận lấy đúng từ bảng tiêu chuẩn công ty đang dùng, không ước lượng. Lấy mẫu ngẫu nhiên từ nhiều thùng, không chỉ lấy thùng trên cùng.
3. **Kiểm** từng tiêu chí, ghi giá trị đo thật (không chỉ ghi "OK").
4. **Kết luận**: nhận, trả, hoặc chờ xử lý (cần kỹ thuật quyết định nhân nhượng). Gắn thẻ trạng thái lên hàng.
5. **Báo nhà cung cấp** nếu không đạt, kèm bằng chứng.
6. **Cập nhật theo dõi nhà cung cấp**: tỷ lệ lô đạt, loại lỗi lặp lại.

## Khung phiếu kiểm

```
PHIẾU KIỂM TRA ĐẦU VÀO | Số: <…> | Ngày: <…>
Vật tư: <…> | NCC: <…> | Lô: <…> | SL giao: <…>
Hồ sơ: COA <có/không> | Nhãn <đúng/sai> | Hạn dùng <…>
Phương án lấy mẫu: <…> | Số mẫu: <…> | Chấp nhận/Loại: <…/…>
| Tiêu chí | Yêu cầu | Dụng cụ | Kết quả đo | Đạt? |
Kết luận: Nhận / Trả / Chờ xử lý | Người kiểm: <…> | Người duyệt: <…>
```

Phiếu báo không phù hợp cho nhà cung cấp: mô tả lỗi, số lượng, ảnh, yêu cầu (đổi hàng, phân loại tại chỗ, báo cáo 8D), hạn phản hồi.

## Nguyên tắc

- COA của nhà cung cấp là thông tin họ tự công bố. Định kỳ đối chiếu bằng kiểm tra của mình.
- Không cho hàng "tạm dùng" khi chưa có quyết định bằng văn bản của người có thẩm quyền.
- Ghi đúng kết quả, kể cả khi sản xuất đang chờ gấp. Xem `sanxuat-trung-thuc-so-lieu-chat-luong`.
- Vật tư là hóa chất: kiểm thêm SDS và nhãn cảnh báo theo `sanxuat-gac-cong-an-toan`.

## Bước tiếp theo

→ `sanxuat-pareto-loi` để thống kê lỗi theo nhà cung cấp. → `sanxuat-phan-tich-nguyen-nhan` khi cần yêu cầu nhà cung cấp làm 8D.

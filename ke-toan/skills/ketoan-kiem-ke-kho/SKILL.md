---
name: ketoan-kiem-ke-kho
description: 'Tổ chức kiểm kê hàng tồn kho và đối chiếu với sổ kế toán: lập kế hoạch kiểm kê, phiếu đếm, biên bản kiểm kê, xử lý chênh lệch thừa thiếu, hàng hỏng, hàng chậm luân chuyển, kiểm tra tồn kho âm và giá xuất kho. Dùng khi người dùng nói "cuối năm kiểm kê kho", "tồn kho thực tế lệch phần mềm", "kho bị âm", "làm biên bản kiểm kê", "hàng hỏng hàng hết hạn xử lý thế nào", "giá vốn tháng này bất thường".'
---

# Kiểm kê kho

Tồn kho sai làm giá vốn sai, lãi lỗ sai, và có thể gây rủi ro khi cơ quan thuế đối chiếu hàng mua vào với hàng bán ra. Kiểm kê định kỳ và xử lý chênh lệch có chứng từ giúp sổ khớp thực tế.

## Đầu vào cần hỏi

1. Báo cáo nhập xuất tồn từ phần mềm tại ngày kiểm kê (mã hàng, tên, đơn vị tính, số lượng, giá trị).
2. Phương pháp tính giá xuất kho đơn vị đang dùng (bình quân, nhập trước xuất trước…).
3. Số kho, số người tham gia, thời điểm có thể dừng nhập xuất.
4. Danh sách hàng gửi bán, hàng giữ hộ, hàng đang đi đường.

## Bước 1: Kế hoạch kiểm kê

- Chọn ngày, dừng nhập xuất hoặc ghi rõ chứng từ phát sinh trong lúc đếm.
- Chia tổ: một người đếm, một người ghi, có người không phụ trách kho tham gia.
- In phiếu đếm theo vị trí kệ, **không in sẵn số lượng sổ sách** để tránh đếm theo số có sẵn.
- Hàng của người khác để riêng, dán nhãn.

## Bước 2: Đối chiếu

| Mã hàng | Tên | ĐVT | SL sổ | SL thực tế | Chênh lệch | Đơn giá | Giá trị chênh | Nguyên nhân | Đề xuất xử lý |
|---|---|---|---|---|---|---|---|---|---|

Ưu tiên tìm nguyên nhân cho các dòng chênh lớn về giá trị. Nguyên nhân hay gặp: xuất hàng chưa lập phiếu, nhập sai mã, sai đơn vị tính (thùng hay cái), hàng khuyến mại, hàng mẫu, hao hụt, mất mát.

## Bước 3: Các kiểm tra khác

- **Tồn kho âm** trên sổ: thường do xuất trước nhập sau trên phần mềm, hoặc thiếu hóa đơn đầu vào. Cần xử lý trước khi tính giá vốn.
- **Hàng chậm luân chuyển**: không xuất trong thời gian dài, hỏi người dùng ngưỡng.
- **Hàng hỏng, hết hạn**: lập biên bản, chụp ảnh, xin ý kiến xử lý. Việc tính vào chi phí hay trích dự phòng có điều kiện riêng, người dùng cần kiểm tra quy định hiện hành.
- **Giá xuất kho bất thường**: đơn giá bình quân nhảy mạnh do nhập sai giá hoặc sai số lượng.

## Khung biên bản kiểm kê

```
BIÊN BẢN KIỂM KÊ HÀNG TỒN KHO
Thời điểm kiểm kê: … giờ, ngày …   Kho: …
Thành phần: (họ tên, chức vụ, vai trò)
Kết quả: bảng chi tiết đính kèm. Tổng chênh lệch thừa … đ, thiếu … đ
Nguyên nhân và ý kiến xử lý: …
Chữ ký các thành viên, thủ kho, kế toán, người phê duyệt
```

## Nguyên tắc

- Ghi nhận chênh lệch chỉ sau khi có biên bản và người có thẩm quyền quyết định xử lý. Không tự điều chỉnh tồn kho cho khớp.
- Không kết luận hàng thiếu là do ai làm mất. Chỉ ghi sự việc.
- Bút toán xử lý chênh lệch chuyển sang `ketoan-goi-y-hach-toan`, chờ duyệt.

## Bước tiếp theo

→ `ketoan-goi-y-hach-toan` để ghi nhận kết quả xử lý. → `ketoan-khoa-so-cuoi-thang` để chốt giá vốn kỳ.

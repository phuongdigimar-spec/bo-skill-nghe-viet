---
name: xaydung-vat-tu-dat-hang
description: 'Lập kế hoạch vật tư và đặt hàng cho công trường: bóc nhu cầu vật tư từ khối lượng và định mức có nguồn, cộng hao hụt đã thống nhất, lịch đặt hàng theo tiến độ và thời gian giao hàng, so sánh báo giá nhà cung cấp, đơn đặt hàng, kiểm tra khi nhận hàng, theo dõi nhập xuất tồn và đối chiếu hao hụt. Dùng khi người dùng nói "tuần sau đổ sàn cần đặt bao nhiêu thép xi măng", "lên kế hoạch vật tư tháng", "so sánh báo giá 3 cửa hàng vật liệu", "kiểm tra hàng giao thiếu", "vật tư hao hụt nhiều quá", "lập phiếu nhập xuất kho công trường".'
---

# Vật tư và đặt hàng

Thiếu vật tư là dừng công trường, thừa vật tư là đọng tiền và hao hụt. Đặt đúng lượng, đúng lúc và kiểm tra kỹ khi nhận giúp giữ cả tiến độ lẫn chi phí.

## Đầu vào cần hỏi

- Khối lượng công việc sắp làm (`xaydung-tong-hop-khoi-luong`).
- Định mức vật tư người dùng áp dụng (bộ định mức, hoặc kinh nghiệm đội) và tỷ lệ hao hụt đã thống nhất. Không tự đặt.
- Chủng loại, quy cách theo bản vẽ và danh mục vật tư trong hợp đồng.
- Thời gian giao hàng của nhà cung cấp, chỗ chứa tại công trường.
- Tồn kho hiện tại.

## Quy trình

1. Nhu cầu = khối lượng × định mức × (1 + hao hụt). Ghi nguồn từng hệ số.
2. Trừ tồn kho, ra lượng cần đặt.
3. Ngày đặt = ngày cần dùng − thời gian giao − dự phòng. Gắn với `xaydung-tien-do-thi-cong`.
4. Hỏi ít nhất hai đến ba báo giá cho vật tư lớn, so cùng quy cách và điều kiện giao.
5. Lập đơn đặt hàng rõ ràng.
6. Kiểm tra khi nhận, ghi phiếu nhập.
7. Cuối tuần đối chiếu nhập, xuất, tồn và hao hụt thực tế so với định mức.

## Bảng kế hoạch vật tư

```
| Vật tư | Quy cách | Hạng mục dùng | Khối lượng CV | Định mức (nguồn) | Hao hụt % (nguồn) | Nhu cầu | Tồn | Cần đặt | Ngày cần | Ngày đặt |
|---|---|---|---|---|---|---|---|---|---|---|
```

## Đơn đặt hàng

```
Gửi: <nhà cung cấp> | Công trình: <…> | Ngày đặt: <…>
| Vật tư | Quy cách, thương hiệu | Đơn vị | Số lượng | Đơn giá theo báo giá ngày … | Thành tiền |
|---|---|---|---|---|---|
Giao: <ngày, giờ, địa điểm, điều kiện xe vào> | Chứng từ kèm: <hóa đơn, chứng chỉ chất lượng, phiếu giao hàng>
Người nhận tại công trường: <mã/chức danh>
```

## Kiểm tra khi nhận hàng

- Số lượng: đếm, cân, đo theo đơn vị trong đơn. Kiểm tra số xe và phiếu giao.
- Chủng loại, quy cách, nhãn mác khớp đơn và bản vẽ. Thép xem ký hiệu trên thanh, xi măng xem bao và ngày sản xuất.
- Chứng chỉ chất lượng, lấy mẫu thí nghiệm theo yêu cầu của chỉ dẫn kỹ thuật.
- Thiếu, sai, hỏng: ghi vào phiếu, chụp ảnh, báo nhà cung cấp ngay.

## Theo dõi kho

```
| Ngày | Vật tư | Nhập | Xuất (cho hạng mục) | Tồn | Người ký |
|---|---|---|---|---|---|
```

Hao hụt thực tế vượt nhiều so với định mức thì tìm nguyên nhân: đo sai, thất thoát, làm lại, để ngoài trời hư.

## Bước tiếp theo

→ `xaydung-nhat-ky-cong-truong` để ghi vật tư nhập hằng ngày. → `xaydung-thanh-toan-quyet-toan` để đối chiếu vật tư khi quyết toán.

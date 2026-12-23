---
name: sanxuat-phan-tich-nguyen-nhan
description: 'Phân tích nguyên nhân gốc rễ cho lỗi chất lượng, sự cố máy, khiếu nại bằng 5 Why, biểu đồ xương cá (con người, máy, vật liệu, phương pháp, đo lường, môi trường) và báo cáo 8D. Phân biệt nguyên nhân phát sinh và nguyên nhân lọt lưới, có hành động tạm thời, khắc phục lâu dài và cách kiểm chứng. Dùng khi người dùng nói "lỗi này do đâu", "làm 8D cho khách", "phân tích 5 Why", "vẽ xương cá", "lỗi lặp lại hoài", "viết báo cáo khắc phục phòng ngừa (CAPA)".'
---

# Phân tích nguyên nhân gốc rễ

Sửa triệu chứng thì lỗi quay lại. Kết luận "do công nhân bất cẩn" gần như luôn là dừng quá sớm, vì câu hỏi tiếp theo là: vì sao quy trình cho phép một sơ suất thành lỗi lọt ra ngoài.

## Đầu vào cần hỏi

1. Mô tả vấn đề cụ thể: cái gì, ở đâu, khi nào, bao nhiêu, phát hiện thế nào (theo kiểu 5W2H).
2. Dữ liệu: Pareto, số lô bị ảnh hưởng, mẫu lỗi, ảnh, thông số máy lúc đó.
3. Điều gì đã thay đổi gần đây: vật tư, nhà cung cấp, người, khuôn, thông số, bảo trì.
4. Hành động đã làm.

## Quy trình 8D rút gọn

| Bước | Nội dung |
|---|---|
| D1 | Lập nhóm: sản xuất, QA, bảo trì, kỹ thuật, người trực tiếp làm |
| D2 | Mô tả vấn đề bằng số liệu, không đoán nguyên nhân ở bước này |
| D3 | Hành động khoanh vùng: cách ly hàng nghi ngờ (trong kho, trên đường, tại khách), kiểm 100% tạm thời |
| D4 | Tìm nguyên nhân gốc: xương cá để liệt kê, 5 Why để đào sâu, kiểm chứng bằng dữ liệu hoặc thử tái hiện |
| D5 | Chọn biện pháp khắc phục lâu dài cho cả nguyên nhân phát sinh và nguyên nhân lọt lưới |
| D6 | Thực hiện, theo dõi số liệu để chứng minh hiệu quả |
| D7 | Phòng ngừa: cập nhật SOP, kế hoạch kiểm soát, FMEA, đào tạo, áp sang sản phẩm tương tự |
| D8 | Ghi nhận nhóm, đóng hồ sơ |

## 5 Why: hai nhánh

```
Vì sao phát sinh? → … → … → nguyên nhân gốc (thường nằm ở hệ thống, quy trình, thiết kế)
Vì sao không phát hiện? → … → … → lỗ hổng kiểm soát
```

Mỗi câu "vì sao" phải có bằng chứng. Câu nào chỉ là phỏng đoán thì đánh dấu `[cần kiểm chứng]` và nêu cách kiểm.

## Khung kết quả

```
Vấn đề: <…> | Mã hàng/lô: <…> | Phát hiện: <…>
Khoanh vùng: <hàng cách ly, số lượng, kết quả phân loại>
Nguyên nhân phát sinh: <…> | Bằng chứng: <…>
Nguyên nhân lọt lưới: <…> | Bằng chứng: <…>
| Hành động | Loại (tạm thời/lâu dài/phòng ngừa) | Người | Hạn | Cách kiểm chứng |
Trạng thái: mở/đóng | Người duyệt: <…>
```

## Nguyên tắc

- Biện pháp mạnh là chống sai (poka-yoke), thay đổi thiết kế, tự động phát hiện. "Nhắc nhở công nhân", "đào tạo lại" là biện pháp yếu nếu đứng một mình.
- Không ghi nguyên nhân chưa kiểm chứng như đã chắc chắn, nhất là trong 8D gửi khách.
- Nếu vấn đề có yếu tố an toàn, xử lý theo `sanxuat-gac-cong-an-toan` trước.

## Bước tiếp theo

→ `sanxuat-soan-sop` để cập nhật quy trình. → `sanxuat-ke-hoach-kiem-soat-spc` để theo dõi điểm kiểm soát mới.

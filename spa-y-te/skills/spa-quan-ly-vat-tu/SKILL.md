---
name: spa-quan-ly-vat-tu
description: 'Quản lý vật tư, mỹ phẩm, tinh dầu, thảo dược, đồ dùng một lần và hạn dùng cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: định mức vật tư mỗi dịch vụ, kiểm kho, nhập trước xuất trước, cảnh báo sắp hết hạn, mở nắp dùng trong bao lâu, điểm đặt hàng lại, phát hiện hao hụt, chọn nhà cung cấp có giấy tờ. Dùng khi người dùng nói "kiểm kho spa", "vật tư hao quá nhanh", "mỹ phẩm sắp hết hạn", "tính lượng cần nhập tháng sau", "lập định mức cho từng dịch vụ", "thảo dược bảo quản thế nào".'
---

# Quản lý vật tư và hạn dùng

Vật tư hết hạn hay không rõ nguồn gốc là rủi ro trực tiếp lên da và sức khỏe khách. Vật tư hao hụt không kiểm soát thì ăn mòn lãi mà chủ cơ sở không thấy. Skill này giúp biết mỗi dịch vụ tốn bao nhiêu, kho còn bao nhiêu, cái gì sắp hết hạn.

## Đầu vào cần hỏi

- Danh sách vật tư: tên, đơn vị, quy cách, giá nhập, nhà cung cấp, hạn dùng, số lô.
- Định mức đang dùng cho từng dịch vụ (nếu chưa có thì cùng KTV đo trong vài lượt).
- Số lượt mỗi dịch vụ trong tháng (từ lịch hẹn hoặc phần mềm).
- Số kiểm kho đầu kỳ, cuối kỳ, nhập trong kỳ.

## Quy trình

1. **Lập định mức** mỗi dịch vụ: vật tư nào, bao nhiêu ml/g/cái.
2. **Tính tiêu hao lý thuyết** = định mức × số lượt.
3. **Tính tiêu hao thực tế** = tồn đầu + nhập − tồn cuối.
4. **Hao hụt** = thực tế − lý thuyết. Lệch trên 10–15% thì tìm nguyên nhân: định mức sai, KTV dùng tay, đổ vỡ, hết hạn bỏ đi, thất thoát.
5. **Điểm đặt lại** = tiêu hao trung bình/ngày × số ngày giao hàng + tồn an toàn.
6. **Lượng nên nhập** = nhu cầu tháng tới − tồn hiện có, kiểm tra không vượt quá lượng dùng được trước hạn.

## Khung kết quả

```
## Bảng định mức
| Dịch vụ | Vật tư | Định mức/lượt | Giá/đơn vị | Tiền vật tư/lượt |

## Kiểm kho kỳ <từ – đến>
| Vật tư | Tồn đầu | Nhập | Tồn cuối | Thực tế dùng | Lý thuyết | Lệch % | Ghi chú |

## Cảnh báo hạn dùng
| Vật tư | Lô | Hạn dùng | Ngày mở nắp | Dùng sau mở (theo nhãn) | Còn bao lâu | Việc cần làm |

## Đề xuất nhập hàng
| Vật tư | Tồn | Dùng/tháng | Điểm đặt lại | Nên nhập | Lý do |
Nguồn số liệu: ___   |   Giả định: ___
```

## Quy tắc bảo quản và sử dụng

- Nhập trước xuất trước. Ghi ngày mở nắp lên chai, lọ, gói thảo dược.
- Hạn sau khi mở và điều kiện bảo quản lấy theo nhãn nhà sản xuất. Không có thông tin thì hỏi nhà cung cấp, không tự đặt.
- Thảo dược khô: nơi khô ráo, kín, kiểm tra ẩm mốc, mối mọt. Có dấu hiệu bất thường thì loại bỏ.
- Hết hạn, đổi màu, đổi mùi, tách lớp: không dùng cho khách, ghi sổ hủy.
- Đồ dùng một lần không dùng lại.

## Nhà cung cấp

Chỉ nhập hàng có nhãn, nguồn gốc rõ, hóa đơn chứng từ. Mỹ phẩm, thiết bị, dược liệu có thể cần giấy tờ công bố hoặc lưu hành theo quy định. Nhắc người dùng yêu cầu nhà cung cấp cung cấp giấy tờ và kiểm tra quy định hiện hành.

## Bước tiếp theo

→ `spa-tinh-gia-dich-vu` để cập nhật giá vốn khi định mức hoặc giá nhập thay đổi.

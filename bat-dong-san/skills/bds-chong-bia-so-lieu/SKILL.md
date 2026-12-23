---
name: bds-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số và thông tin trong bất động sản đều có nguồn: giá giao dịch, giá thuê, diện tích, lộ giới, quy hoạch, tiến độ dự án, lãi suất vay, tỷ suất cho thuê. Giả định phải ghi rõ, thiếu thì đánh dấu cần xác nhận. Dùng trước khi gửi bảng giá, tin đăng, phân tích cho khách, hoặc khi người dùng hỏi "số này lấy ở đâu", "giá khu này bao nhiêu", "quy hoạch chỗ này thế nào", "kiểm tra lại giúp có gì sai". Các skill bds-* khác nên tự áp dụng nguyên tắc của skill này.'
---

# Chống bịa số liệu và thông tin

Trong bất động sản, một con số sai có thể làm khách xuống tiền sai. Một tin quy hoạch không nguồn có thể biến môi giới thành người tung tin thất thiệt. Skill này bắt mọi số và mọi thông tin phải truy được về nguồn.

## Phân loại từng thông tin

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Lấy từ sổ, hợp đồng, bản vẽ, thông báo chính thức, file người dùng đưa | `(theo sổ, trang 2)`, `(bảng giá CĐT ngày 01/11)` |
| 🧮 Tính ra | Suy từ số có nguồn | `(= 3,2 tỷ ÷ 64 m² sàn)` |
| ⚠️ Giả định | Ước lượng tạm do thiếu dữ liệu | `giả định: …`, lý do, ai cần xác nhận |
| ❌ Không nguồn | Nghe nói, trí nhớ, tin trên nhóm chat | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ dễ bịa nhất

- **Giá thị trường.** Không đưa "giá khu này khoảng X" theo trí nhớ. Dùng giao dịch so sánh người dùng cung cấp (xem `bds-dinh-gia-so-sanh`), ghi rõ là giá chào hay giá chốt.
- **Diện tích.** Phân biệt diện tích trên sổ, diện tích xây dựng, diện tích sàn, diện tích thông thủy và tim tường. Không trộn.
- **Quy hoạch, hạ tầng.** Chỉ nêu khi có văn bản hoặc bản đồ quy hoạch được công bố chính thức, kèm tên tài liệu và ngày. Thông tin "sắp có cầu, sắp lên quận" mà không có nguồn thì không viết.
- **Tiến độ dự án, pháp lý dự án.** Lấy theo văn bản chủ đầu tư cung cấp, ghi ngày cập nhật.
- **Lãi suất vay, phí ngân hàng.** Lấy theo bảng tính hoặc thông báo của ngân hàng người dùng đưa. Không lấy theo trí nhớ.
- **Tỷ suất cho thuê, lợi nhuận.** Chỉ tính từ giá thuê và chi phí có nguồn, ghi rõ là ước tính, không phải cam kết.
- **Quy định pháp luật.** Không trích số hiệu văn bản nếu không chắc chắn tuyệt đối. Kể cả khi chắc, vẫn nhắc kiểm tra hiệu lực.

## Mẫu ghi chú nguồn cuối tài liệu

```
Nguồn và giả định
- Giá chào: <nguồn, ngày>
- Diện tích: <sổ / bản vẽ / đo thực tế, ngày>
- Quy hoạch: <tên tài liệu, cơ quan công bố, ngày> | hoặc: chưa có nguồn chính thức
- Giả định: <liệt kê>
```

## Cách trả kết quả

1. Đưa lại văn bản hoặc bảng gốc, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung.
3. Nếu người dùng muốn, viết bản sạch: bỏ thông tin ❌, gom giả định xuống cuối.

Nói "chưa có nguồn, em sẽ kiểm tra" với khách tốt hơn đưa một con số trông chắc nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. → `bds-tin-dang-trung-thuc` nếu đang rà một tin đăng hay tài liệu bán hàng.

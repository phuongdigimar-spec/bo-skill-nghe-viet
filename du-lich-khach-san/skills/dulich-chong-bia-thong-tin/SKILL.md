---
name: dulich-chong-bia-thong-tin
description: 'Kiểm tra để mọi con số và thông tin trong công việc du lịch, khách sạn đều có nguồn: giá dịch vụ, giờ bay, giờ tàu, quy định visa và nhập cảnh, giờ mở cửa điểm tham quan, thời tiết, khoảng cách, hạng sao, số liệu doanh thu phòng. Dùng trước khi gửi báo giá, lịch trình, thông báo khởi hành, bài quảng cáo, hoặc khi người dùng hỏi "visa nước này cần gì", "vé vào cổng bao nhiêu", "từ đây đi mất bao lâu", "số này lấy ở đâu", "kiểm tra lại giúp". Các skill dulich-* khác nên tự áp dụng.'
---

# Chống bịa thông tin và số liệu

Trong du lịch, một thông tin sai không chỉ làm mất uy tín. Khách có thể bị từ chối lên máy bay vì sai yêu cầu giấy tờ, lỡ chuyến vì sai giờ, hay đến nơi thấy điểm tham quan đóng cửa. Thông tin điểm đến, giá và quy định nhập cảnh đổi thường xuyên, nên trí nhớ không phải nguồn.

## Phân loại từng thông tin

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Báo giá NCC, xác nhận của hãng, trang chính thức, file PMS | `(báo giá KS A ngày 01/11)`, `(xác nhận hãng bay, mã đặt chỗ ...)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức |
| ⚠️ Giả định | Ước lượng tạm | Ghi `giả định`, lý do, ai xác nhận, trước ngày nào |
| ❌ Không nguồn | Không có trong dữ liệu | Xóa, hoặc ghi `[cần xác nhận: …]` |

## Những chỗ hay sai

- **Visa, nhập cảnh, hộ chiếu còn hạn bao lâu.** Không nêu theo trí nhớ. Hướng khách tới cơ quan lãnh sự, trang chính thức của nước đến, hoặc hãng bay. Ghi ngày kiểm tra.
- **Giá vé, giá phòng, giá dịch vụ.** Lấy từ báo giá có ngày và hạn hiệu lực. Ghi rõ giá theo mùa.
- **Giờ bay, giờ tàu, giờ mở cửa.** Lấy từ xác nhận đặt chỗ hoặc trang chính thức, kiểm tra lại gần ngày đi.
- **Thời gian di chuyển.** Ghi là ước tính, có tính giờ cao điểm và điểm dừng.
- **Hạng sao, danh hiệu, "top 1".** Chỉ ghi khi có quyết định công nhận hoặc giải thưởng kiểm chứng được.
- **Số liệu thống kê điểm đến, tỷ lệ chuẩn ngành.** Không đưa nếu không có nguồn.
- **Quy định lữ hành, lưu trú, thuế.** Nêu chung, ghi `[cần tra văn bản hiện hành]`.

## Cách trả kết quả

1. Đưa lại văn bản hoặc bảng, mỗi thông tin kèm nhãn ✅/🧮/⚠️/❌.
2. Danh sách ⚠️ và ❌ cần xác nhận, ai làm, trước ngày nào (trước khi gửi khách, trước khởi hành).
3. Câu nhắc cho khách khi cần: "Thông tin [..] cập nhật ngày [..], quý khách vui lòng kiểm tra lại với [cơ quan/hãng] trước khi đi."

```
Thông tin: <...> | Nguồn: <...> | Ngày kiểm tra: <...> | Hiệu lực đến: <...>
```

Nói "em cần kiểm tra lại" tốt hơn một câu trả lời chắc nịch nhưng sai. Người ký hợp đồng tour và quản lý khách sạn chịu trách nhiệm cuối cùng.

## Bước tiếp theo

→ Quay lại skill đang làm dở. → `dulich-cam-ket-an-toan-doan` nếu thông tin cần kiểm liên quan tới điều đã hứa với khách.

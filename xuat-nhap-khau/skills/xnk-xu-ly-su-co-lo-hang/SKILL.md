---
name: xnk-xu-ly-su-co-lo-hang
description: 'Xử lý sự cố lô hàng: tàu trễ hoặc rớt chuyến, hàng hư hỏng, thiếu, sai hàng, container bị giữ kiểm tra, phát sinh phí lưu container và lưu bãi, sai chứng từ, hàng bị từ chối ở nước nhập, cần khiếu nại hãng tàu hoặc đòi bồi thường bảo hiểm. Dùng khi người dùng nói "hàng về bị móp vỡ", "container bị phân luồng đỏ", "tàu trễ 2 tuần khách dọa hủy đơn", "phí lưu container lên cao quá", "làm hồ sơ claim bảo hiểm", "NCC giao thiếu hàng", "vận đơn ghi sai tên người nhận".'
---

# Xử lý sự cố lô hàng

Khi có sự cố, mấy giờ đầu quyết định nhiều thứ: bằng chứng còn hay mất, thời hạn thông báo còn hay hết, chi phí lưu bãi dừng hay tiếp tục tăng. Skill này giúp làm đúng thứ tự, giữ quyền đòi bồi thường.

## Bước 1: Ổn định tình hình

- Ghi lại sự việc: thời điểm, nơi phát hiện, ai phát hiện, mô tả.
- **Giữ bằng chứng trước khi dỡ, sửa, bán**: ảnh, video có thời gian, số container, số chì, tình trạng bao bì.
- Hàng hư hỏng: ghi chú trên phiếu giao nhận khi nhận hàng, yêu cầu lập biên bản với bên giao, đề nghị giám định nếu giá trị lớn. Không ký nhận "hàng tốt" khi chưa kiểm.
- Thông báo ngay cho các bên liên quan: forwarder, hãng tàu, công ty bảo hiểm, NCC hoặc người mua. Thời hạn thông báo lấy theo hợp đồng, đơn bảo hiểm, vận đơn. Không biết thì ghi `[cần tra trong đơn bảo hiểm / điều khoản vận đơn]` và báo càng sớm càng tốt.

## Bước 2: Xác định trách nhiệm (sơ bộ)

| Câu hỏi | Căn cứ |
|---|---|
| Rủi ro đã chuyển sang người mua chưa | Incoterms trong hợp đồng |
| Ai mua bảo hiểm, điều kiện bảo hiểm có bao gồm rủi ro này không | Đơn bảo hiểm, chứng thư |
| Lỗi do đóng gói, do vận chuyển, do bốc xếp hay do sản xuất | Biên bản, giám định, ảnh |
| Hãng vận chuyển có giới hạn trách nhiệm không | Điều khoản vận đơn |

Đây là đánh giá sơ bộ để chuẩn bị hồ sơ. Kết luận trách nhiệm cuối cùng thuộc về các bên, giám định viên, bảo hiểm, hoặc cơ quan giải quyết tranh chấp.

## Bước 3: Giảm thiệt hại

- Phí lưu container, lưu bãi: tính số ngày còn miễn phí theo báo giá, ưu tiên hoàn tất thủ tục, hỏi gia hạn miễn phí với hãng tàu nếu lỗi không do mình.
- Tàu trễ: báo khách sớm theo mẫu trong `xnk-theo-doi-lo-hang`, đưa phương án (giao từng phần, đổi phương thức, giảm giá) để khách chọn.
- Container bị kiểm tra: chuẩn bị đầy đủ tài liệu giải trình mô tả hàng, catalogue, hồ sơ phân loại. Làm việc thật, không tìm cách lách.

## Bước 4: Hồ sơ khiếu nại

```
Hồ sơ khiếu nại lô <số lô>
1. Thư khiếu nại / thông báo tổn thất (ngày gửi: ...)
2. Hợp đồng, invoice, packing list, vận đơn
3. Đơn / chứng thư bảo hiểm
4. Biên bản giao nhận, biên bản hàng hư hỏng, biên bản giám định
5. Ảnh, video có thời gian
6. Bảng tính thiệt hại: số lượng × trị giá, chi phí phát sinh, có chứng từ từng dòng
7. Thư từ trao đổi với các bên
```

Bảng tính thiệt hại theo `xnk-chong-bia-so-lieu`: mỗi dòng có chứng từ, không cộng khoản ước tính mà không ghi rõ.

## Bài học sau sự cố

Ghi ngắn: nguyên nhân gốc, chi phí, việc thay đổi cho lô sau (đóng gói, điều khoản hợp đồng, chọn forwarder, mua bảo hiểm). Lưu vào hồ sơ XNK.

## Bước tiếp theo

→ `xnk-email-doi-tac` để soạn thư khiếu nại. → `xnk-ra-soat-hop-dong` để siết điều khoản cho lô sau.

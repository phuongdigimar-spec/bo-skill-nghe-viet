---
name: nganhang-tiep-nhan-nhu-cau-vay
description: 'Phỏng vấn ban đầu khi khách cá nhân hoặc doanh nghiệp muốn vay: làm rõ mục đích, số tiền, thời hạn, nguồn trả nợ, tài sản bảo đảm, rồi sàng lọc nhanh xem có phù hợp sản phẩm nào trước khi thu hồ sơ. Dùng khi người dùng nói "khách muốn vay mua nhà", "doanh nghiệp cần vốn lưu động 5 tỷ", "khách hỏi vay tín chấp được bao nhiêu", "soạn câu hỏi gặp khách lần đầu", "ghi chép buổi gặp khách vay", hoặc cần phiếu tiếp nhận nhu cầu chuẩn.'
---

# Tiếp nhận nhu cầu vay

Hỏi kỹ ngay buổi đầu giúp tránh thu hồ sơ rồi mới phát hiện khách không đủ điều kiện. Khách đỡ mất thời gian, RM đỡ làm lại.

## Câu hỏi cốt lõi

**Khách cá nhân**
1. Vay để làm gì (mua nhà, mua xe, tiêu dùng, kinh doanh hộ gia đình)? Tổng nhu cầu và phần vốn tự có.
2. Số tiền mong muốn, thời hạn, khả năng trả mỗi tháng khách tự ước.
3. Nguồn trả nợ: lương (nhận qua tài khoản hay tiền mặt), kinh doanh, cho thuê. Có giấy tờ chứng minh không.
4. Khoản vay, thẻ tín dụng đang có, đã từng trễ hạn chưa (khách tự khai, sẽ tra cứu sau khi có đồng ý).
5. Tài sản bảo đảm dự kiến: loại, chủ sở hữu, giấy tờ, có đang thế chấp nơi khác.

**Khách doanh nghiệp**
1. Ngành nghề, thời gian hoạt động, doanh thu và lợi nhuận gần nhất (theo BCTC).
2. Mục đích vay: vốn lưu động, đầu tư tài sản, dự án. Vòng quay vốn, chu kỳ thu tiền.
3. Quan hệ tín dụng hiện tại ở các tổ chức khác.
4. Tài sản bảo đảm, bảo lãnh của chủ doanh nghiệp.

## Sàng lọc nhanh

| Câu hỏi | Nếu "không" |
|---|---|
| Mục đích vay hợp pháp, rõ ràng, có chứng từ? | Dừng, giải thích lý do |
| Có nguồn trả nợ chứng minh được? | Tư vấn khoản nhỏ hơn hoặc bổ sung người đồng trả |
| Ước tính DTI/DSCR sơ bộ trong ngưỡng nội bộ? | Chạy `nganhang-lich-tra-no` để tìm số tiền phù hợp |
| Tuổi, quốc tịch, nơi cư trú thuộc đối tượng sản phẩm? | Giới thiệu sản phẩm khác hoặc từ chối nhẹ nhàng |

Đối tượng và điều kiện lấy theo chính sách sản phẩm trong `ho-so-don-vi.md`, không tự đặt.

## Khung phiếu tiếp nhận

```markdown
# Phiếu tiếp nhận nhu cầu: <mã KH>
- Ngày gặp / kênh: 
- Loại khách: cá nhân / doanh nghiệp
- Mục đích, tổng nhu cầu, vốn tự có:
- Đề nghị: số tiền ... | thời hạn ... | phương thức trả ...
- Nguồn trả nợ (khách khai / có chứng từ):
- Nợ hiện tại (khách khai):
- Tài sản bảo đảm dự kiến:
- Sàng lọc sơ bộ: phù hợp / cần bổ sung / không phù hợp, lý do
- Hẹn bước tiếp: ...
```

## Nguyên tắc

- Ghi rõ số nào khách khai, số nào đã có chứng từ.
- Tra cứu thông tin tín dụng chỉ khi khách đã đồng ý theo mẫu của đơn vị.
- Không hứa "chắc chắn duyệt" hay hứa mức lãi khi chưa thẩm định.
- Mục đích vay mơ hồ, khách đề nghị ghi khác mục đích thật: xem `nganhang-tuan-thu-tu-van-va-aml`.

## Bước tiếp theo

→ `nganhang-danh-muc-ho-so-vay` để gửi khách danh sách giấy tờ cần chuẩn bị.

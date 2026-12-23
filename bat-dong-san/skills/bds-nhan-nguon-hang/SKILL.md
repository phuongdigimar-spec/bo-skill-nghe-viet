---
name: bds-nhan-nguon-hang
description: 'Nhận nguồn hàng từ chủ nhà một cách chuyên nghiệp: kịch bản gặp chủ, phiếu thông tin căn tách phần công khai và phần nội bộ, câu hỏi về giá chào, giá chốt, lý do bán, thời hạn, hoa hồng, quyền dẫn khách, thỏa thuận môi giới bằng văn bản. Dùng khi môi giới nói "vừa nhận được căn mới", "chủ nhà nhờ bán", "lập phiếu căn", "hỏi chủ nhà những gì", "ký hợp đồng môi giới với chủ", "chủ muốn ký gửi độc quyền", hoặc khi chủ nhà cho thuê muốn giao căn cho môi giới.'
---

# Nhận nguồn hàng và lập phiếu căn

Một căn được nhận kỹ ngay từ đầu sẽ giúp tin đăng đúng, dẫn khách trơn tru và tránh cãi nhau về hoa hồng sau này. Skill này gom tất cả vào một phiếu căn.

## Đầu vào cần hỏi chủ nhà

1. Vị trí: khu vực, đường hoặc hẻm, độ rộng hẻm, đặc điểm xung quanh.
2. Thông số: diện tích đất, diện tích sàn, kết cấu, số phòng, hướng, năm xây, hiện trạng.
3. Pháp lý: loại giấy tờ, người đứng tên, đang thế chấp không (chi tiết theo `bds-kiem-tra-phap-ly`).
4. Giá: giá chào, giá chủ chấp nhận thấp nhất (giữ nội bộ), có thương lượng không, ai chịu thuế phí.
5. Lý do và thời gian: vì sao bán, cần bán trước khi nào, đang ở hay để trống, xem nhà được giờ nào.
6. Thỏa thuận môi giới: phí bao nhiêu, trả khi nào, độc quyền hay không, thời hạn, có giao cho bên khác không.
7. Khuyết điểm chủ biết: thấm dột, nứt, hàng xóm, quy hoạch một phần. Ghi để nói thật với khách.

## Phiếu căn

```markdown
# Phiếu căn <mã căn> | Ngày nhận: <ngày> | Người nhận: <tên>

## Phần công khai (dùng cho tin đăng)
- Khu vực / đường:
- Loại BĐS:
- Diện tích đất / sàn (nguồn):
- Kết cấu, phòng, hướng:
- Pháp lý (mô tả chung):
- Giá chào:
- Điểm mạnh (có thật):
- Điểm cần nói rõ với khách:

## Phần nội bộ (không chia sẻ)
- Mã chủ nhà: <A01>, liên hệ lưu ở <hệ thống>
- Giá chủ chấp nhận:
- Lý do bán, thời hạn:
- Lịch xem nhà:
- Thỏa thuận phí: <mức, thời điểm trả, độc quyền?, hạn>
- Tình trạng pháp lý chi tiết, tín hiệu: 🔴 / 🟡 / 🟢
```

## Thỏa thuận môi giới

Nên có văn bản ghi: bên nào, căn nào, mức phí, điều kiện được hưởng phí, thời hạn, có độc quyền không, bên nào chịu chi phí quảng cáo. Claude soạn được bản nháp để hai bên tham khảo. Điều kiện hành nghề môi giới và nội dung bắt buộc của hợp đồng môi giới do pháp luật kinh doanh bất động sản quy định và có thể thay đổi. Kiểm tra văn bản hiện hành, nhờ luật sư rà nếu giá trị lớn.

## Nguyên tắc

- Không nhận lời chủ "cứ ghi giá thấp để câu khách". Giá đăng là giá chào thật (`bds-tin-dang-trung-thuc`).
- Không hứa với chủ "bán trong 1 tuần" hay "chắc chắn bán được giá X".
- Phần nội bộ không đưa vào nhóm chung (`bds-bao-mat-khach-hang`).
- Thông tin chủ nói mà chưa có giấy tờ thì đánh dấu `[chủ khai, chưa kiểm]`.

## Bước tiếp theo

→ `bds-kiem-tra-phap-ly` để soi giấy tờ, rồi `bds-dinh-gia-so-sanh` để góp ý giá chào với chủ.

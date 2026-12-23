---
name: cntt-xu-ly-su-co
description: 'Điều phối xử lý sự cố hệ thống đang chạy: đánh giá mức độ, phân vai, các bước khôi phục dịch vụ trước rồi tìm nguyên nhân, mẫu thông báo cho người dùng và khách theo từng giai đoạn, dòng thời gian sự cố, báo cáo sau sự cố (postmortem) không đổ lỗi với hành động phòng ngừa. Dùng khi người dùng nói "hệ thống sập rồi", "web không vào được", "khách báo không thanh toán được", "viết thông báo bảo trì khẩn", "viết postmortem", "tổng kết sự cố tối qua", "RCA".'
---

# Xử lý sự cố và báo cáo sau sự cố

Khi hệ thống sập, mỗi phút đều đắt. Sự cố thường kéo dài vì mọi người cùng sửa một chỗ, không ai thông báo, hoặc vội tìm nguyên nhân trong khi có thể khôi phục ngay bằng rollback. Skill này giữ sự bình tĩnh và thứ tự ưu tiên.

## Đầu vào cần hỏi

- Hiện tượng: cái gì hỏng, từ lúc nào, ảnh hưởng bao nhiêu người dùng hoặc khách, có mất dữ liệu hay tiền không.
- Thay đổi gần đây: deploy, cấu hình, hạ tầng, nhà cung cấp bên thứ ba.
- Ai đang tham gia, kênh liên lạc chung, runbook có sẵn.

## Mức độ sự cố (gợi ý, theo quy định công ty nếu có)

| Mức | Dấu hiệu |
|---|---|
| S1 | Toàn bộ dịch vụ ngưng, mất hoặc lộ dữ liệu, ảnh hưởng tiền |
| S2 | Tính năng chính hỏng với nhiều người dùng, có cách đi vòng hạn chế |
| S3 | Ảnh hưởng một phần nhỏ, có cách đi vòng |

## Trong lúc xử lý

1. **Phân vai:** một người chỉ huy (quyết định, không trực tiếp sửa), một người liên lạc (cập nhật người dùng, lãnh đạo), các người xử lý kỹ thuật.
2. **Khôi phục trước:** rollback bản deploy gần nhất, tắt tính năng qua cờ, chuyển sang hệ thống dự phòng, tăng tài nguyên. Nguyên nhân gốc tìm sau.
3. **Ghi dòng thời gian** ngay khi xảy ra: giờ, ai làm gì, kết quả.
4. **Cập nhật định kỳ** theo nhịp đã thống nhất, kể cả khi chưa có tin mới.
5. **Lệnh tác động production** phải có người thứ hai xác nhận trước khi chạy. Claude gợi ý lệnh, không tự chạy và không khẳng định lệnh an toàn khi chưa thấy hệ thống.
6. Nếu nghi bị tấn công hoặc lộ dữ liệu: giữ nguyên bằng chứng, báo ngay người phụ trách bảo mật, xem `cntt-bao-mat-du-lieu`.

## Mẫu thông báo

```
[Đang xử lý] <Giờ> Chúng tôi ghi nhận <hiện tượng mà người dùng thấy>. Đội kỹ thuật đang khắc phục.
Cập nhật tiếp theo lúc <giờ>.
[Đã khắc phục] <Giờ> Dịch vụ <…> đã hoạt động lại từ <giờ>. Thời gian ảnh hưởng: <…>.
Chúng tôi xin lỗi vì sự bất tiện và sẽ gửi báo cáo chi tiết <khi nào / nếu có>.
```

Không hứa thời gian khắc phục khi chưa chắc. Không đưa chi tiết kỹ thuật nhạy cảm vào thông báo công khai.

## Khung postmortem

```markdown
# Báo cáo sau sự cố: <tên> | Mức <S…> | Ngày <…>
Tóm tắt: <3 dòng: chuyện gì, ảnh hưởng, đã khắc phục thế nào>
Ảnh hưởng: thời gian, số người dùng/giao dịch (nguồn số liệu)
Dòng thời gian: | Giờ | Sự kiện | Người |
Nguyên nhân trực tiếp và nguyên nhân gốc (hỏi "vì sao" nhiều lần)
Điều làm tốt / điều cần cải thiện trong cách ứng phó
Hành động phòng ngừa: | Hành động | Người phụ trách | Hạn | Ticket |
```

## Nguyên tắc

- Postmortem không đổ lỗi cá nhân. Tìm lỗ hổng trong quy trình và hệ thống, vì người sai là do hệ thống cho phép sai.
- Số liệu ảnh hưởng lấy từ giám sát và log, có nguồn (xem `cntt-chong-bia-so-lieu`).
- Nghĩa vụ báo cáo sự cố cho khách theo hợp đồng hoặc cho cơ quan chức năng: hỏi pháp chế theo quy định hiện hành.

## Bước tiếp theo

→ `cntt-quet-log-loi` để phân tích log quanh thời điểm sự cố, rồi `cntt-checklist-trien-khai` để bổ sung bước kiểm tra phòng ngừa cho lần release sau.

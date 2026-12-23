---
name: cntt-checklist-trien-khai
description: 'Chuẩn bị triển khai và release an toàn: checklist trước, trong và sau khi deploy, kế hoạch rollback, migration cơ sở dữ liệu, sao lưu, cấu hình và secret theo môi trường, cửa sổ bảo trì, thông báo người dùng, release note cho khách và cho nội bộ, rà pipeline CI/CD. Dùng khi người dùng nói "tối nay deploy production", "chuẩn bị release", "viết release note", "kế hoạch rollback", "có migration dữ liệu, cần lưu ý gì", "go-live hệ thống mới", "checklist DevOps".'
---

# Checklist triển khai và release

Phần lớn sự cố production xảy ra ngay sau một lần thay đổi. Checklist không làm chậm release, nó giúp release lặp lại được, và khi có chuyện thì quay lui được trong vài phút.

## Đầu vào cần hỏi

- Nội dung release: tính năng, bản sửa lỗi, migration dữ liệu, thay đổi cấu hình hoặc hạ tầng.
- Cách triển khai: pipeline CI/CD, thủ công, blue-green, canary, cờ tính năng.
- Thời điểm, ai thực hiện, ai duyệt, ai trực sau release.
- Có ảnh hưởng người dùng không (downtime, đăng xuất, thay đổi giao diện).

## Checklist trước khi deploy

- [ ] Đạt tiêu chí kết thúc kiểm thử, không còn lỗi Nghiêm trọng/Cao đang mở (xem `cntt-ke-hoach-kiem-thu`).
- [ ] Code đã review, đã qua rà bảo mật cơ bản và quét secret (xem `cntt-gac-cong-bao-mat-ma-nguon`).
- [ ] Bản build cụ thể đã chạy trên staging giống production.
- [ ] Sao lưu dữ liệu và **đã thử khôi phục** từ bản sao lưu đó (bản sao lưu chưa thử là chưa chắc dùng được).
- [ ] Migration: đã chạy thử trên bản sao dữ liệu, biết thời gian chạy, có script đảo ngược hoặc phương án thay thế.
- [ ] Cấu hình và secret của production đã sẵn trong kho secret, không nằm trong code.
- [ ] Kế hoạch rollback viết rõ từng bước, ai quyết định rollback, tiêu chí rollback.
- [ ] Thông báo người dùng và các bên liên quan (nếu có downtime).
- [ ] Người trực sau release đã sắp xếp.

## Trong khi deploy

1. Thông báo bắt đầu trên kênh chung.
2. Làm theo kịch bản, ghi giờ từng bước.
3. Lệnh tác động production có người thứ hai xác nhận.
4. Gặp bất thường vượt tiêu chí thì rollback trước, phân tích sau.

## Sau khi deploy

- [ ] Kiểm tra nhanh các luồng chính (smoke test).
- [ ] Theo dõi tỷ lệ lỗi, thời gian phản hồi, tài nguyên trong khoảng thời gian đã thống nhất.
- [ ] Thông báo hoàn thành, đóng cửa sổ bảo trì.
- [ ] Cập nhật tài liệu, đóng ticket, ghi vào lịch sử release.

## Khung release note

```markdown
# Phiên bản <x.y.z> | Ngày <…>
Tính năng mới: <mô tả theo lợi ích người dùng>
Cải tiến: …
Sửa lỗi: <mô tả hiện tượng đã hết, không lộ chi tiết lỗ hổng bảo mật trước khi bản vá phủ hết người dùng>
Lưu ý khi cập nhật / thay đổi cần biết: …
Phiên bản nội bộ: kèm danh sách ticket, migration, thay đổi cấu hình
```

## Nguyên tắc

- Claude soạn checklist và kịch bản, không tự chạy lệnh trên production và không khẳng định lệnh an toàn khi chưa thấy hệ thống thật.
- Tránh deploy ngay trước ngày nghỉ hoặc khi không có người trực, trừ bản vá khẩn.
- Mỗi lần có sự cố sau release, thêm một dòng vào checklist để lần sau không lặp lại.

## Bước tiếp theo

→ `cntt-xu-ly-su-co` nếu release gặp vấn đề, hoặc `cntt-ho-tro-nguoi-dung` để chuẩn bị hướng dẫn và trả lời thắc mắc sau khi tính năng mới ra mắt.

---
name: baohiem-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Bảo hiểm, dùng cho tư vấn viên, đại lý bảo hiểm nhân thọ và phi nhân thọ, trưởng nhóm kinh doanh, nhân viên hỗ trợ bồi thường. Dùng khi người dùng nói chung chung như "giúp tôi làm nghề bảo hiểm", "mới vào nghề nên bắt đầu từ đâu", "tháng này cần ra hợp đồng", "khách sắp nộp hồ sơ bồi thường", "chuẩn bị họp nhóm", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh một lần, lưu hồ sơ tư vấn viên, rồi chỉ ra chuỗi skill baohiem-* phù hợp theo đúng thứ tự.'
---

# Bắt đầu: hồ sơ tư vấn viên và chọn luồng việc

Bộ skill `baohiem-*` dùng chung một **hồ sơ tư vấn viên**. Trả lời các câu hỏi cơ bản một lần, các skill sau đọc lại, không hỏi nữa.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm file `ho-so-tu-van-vien.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn (không biết thì ghi "chưa rõ", không tự đoán):

1. Vai trò: tư vấn viên/đại lý, trưởng nhóm, hỗ trợ bồi thường, hay kiêm nhiều việc.
2. Doanh nghiệp bảo hiểm đang làm đại lý, loại hình (nhân thọ, phi nhân thọ, sức khỏe), kênh (đại lý, bancassurance, môi giới, trực tuyến).
3. Danh mục sản phẩm được phép tư vấn. Tài liệu chính thức đang có: quy tắc, điều khoản, bảng minh họa, tờ rơi.
4. Chứng chỉ đại lý và phạm vi được phép tư vấn (ví dụ có được tư vấn sản phẩm liên kết đầu tư hay không).
5. Nhóm khách chính: gia đình trẻ, chủ hộ kinh doanh, doanh nghiệp, người lớn tuổi.
6. Cách xưng hô và giọng văn với khách. Quy định nội bộ về nội dung đăng mạng xã hội.

```markdown
# Hồ sơ tư vấn viên: <tên hoặc mã>
- Vai trò:
- Doanh nghiệp bảo hiểm / loại hình / kênh:
- Sản phẩm được tư vấn:
- Tài liệu chính thức đang có:
- Chứng chỉ và phạm vi tư vấn:
- Nhóm khách chính:
- Xưng hô, giọng văn:
- Quy định nội bộ cần nhớ:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Gặp khách mới | `baohiem-kich-ban-tu-van` → `baohiem-phan-tich-nhu-cau-bao-ve` → `baohiem-so-sanh-phuong-an` → `baohiem-thu-de-xuat` |
| Khách sắp ký hợp đồng | `baohiem-giai-thich-dieu-khoan-loai-tru` → `baohiem-ke-khai-suc-khoe` → `baohiem-tuan-thu-tu-van` |
| Bảo hiểm xe, nhà, tài sản, du lịch, doanh nghiệp | `baohiem-phi-nhan-tho-khai-thac` → `baohiem-giai-thich-dieu-khoan-loai-tru` |
| Khách cần bồi thường | `baohiem-ho-tro-boi-thuong` → `baohiem-xu-ly-tu-choi-boi-thuong` |
| Giữ hợp đồng, nhắc phí, tái tục | `baohiem-cham-soc-hop-dong` → `baohiem-ra-soat-hop-dong-hien-co` |
| Làm nội dung mạng xã hội | `baohiem-noi-dung-mang-xa-hoi` → `baohiem-tuan-thu-tu-van` |
| Trưởng nhóm họp tuần | `baohiem-bao-cao-kinh-doanh-nhom` → `baohiem-huan-luyen-nhom` |

Ba skill nền chạy ngầm trong mọi việc:
- `baohiem-tuan-thu-tu-van`: không hứa ngoài điều khoản, giải thích loại trừ, không tư vấn sai để bán.
- `baohiem-chong-bia-so-lieu`: phí, quyền lợi, tỷ lệ lấy từ tài liệu chính thức. Giả định ghi rõ.
- `baohiem-bao-mat-thong-tin-khach-hang`: thông tin sức khỏe, giấy tờ, tài chính của khách là dữ liệu nhạy cảm.

## Nguyên tắc chung cho mọi skill baohiem-*

- **Quyền lợi chỉ nói theo điều khoản.** Không có tài liệu thì ghi "[cần đối chiếu quy tắc, điều khoản]".
- **Khách quyết định.** Tư vấn viên trình bày đủ, khách chọn. Không ép, không dọa.
- **Kết quả dùng được ngay.** Bảng, tin nhắn mẫu, checklist.
- **Kết thúc bằng "Bước tiếp theo".** Gợi ý một skill kế tiếp và lý do.

## Bước tiếp theo

→ `baohiem-tuan-thu-tu-van` để nắm ranh giới tư vấn trước khi bắt đầu việc đầu tiên.

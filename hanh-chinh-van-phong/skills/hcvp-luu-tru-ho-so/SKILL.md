---
name: hcvp-luu-tru-ho-so
description: 'Sắp xếp và lưu trữ hồ sơ, tài liệu giấy và file điện tử cho văn phòng: lập danh mục hồ sơ, quy tắc đặt tên file và thư mục, mục lục hộp hồ sơ, phân quyền, thời hạn bảo quản, mượn trả, tiêu hủy có biên bản. Dùng khi người dùng nói "sắp xếp lại tủ hồ sơ", "đặt tên file thế nào cho dễ tìm", "lập danh mục hồ sơ năm nay", "hồ sơ này giữ bao lâu", "số hóa tài liệu", "tìm mãi không thấy hợp đồng cũ".'
---

# Lưu trữ hồ sơ

Hồ sơ tìm không ra thì coi như không có, đặc biệt khi cần đối chiếu với cơ quan thuế, đối tác hay khi có tranh chấp. Lưu trữ tốt là cách rẻ nhất để văn phòng chạy trơn tru.

## Đầu vào cần hỏi

1. Loại tài liệu: văn bản đến đi, hợp đồng, hồ sơ nhân sự, chứng từ, hồ sơ dự án.
2. Đang lưu ở đâu: tủ giấy, ổ chung, Google Drive, OneDrive, phần mềm.
3. Ai cần truy cập loại nào.
4. Đơn vị có quy định nội bộ về danh mục hồ sơ và thời hạn bảo quản chưa.

## Bước 1: Danh mục hồ sơ

Lập danh mục đầu năm, mỗi hồ sơ một mã:

| Mã | Tên hồ sơ | Bộ phận lập | Thời hạn bảo quản | Nơi lưu | Người phụ trách |
|---|---|---|---|---|---|
| HC-01 | Văn bản đi năm 2026 | Hành chính | `[cần xác nhận]` | Tủ A / Drive | Văn thư |

Thời hạn bảo quản phụ thuộc loại tài liệu và quy định hiện hành (lưu trữ, kế toán, thuế, lao động). Không tự điền số năm theo trí nhớ. Hỏi kế toán, nhân sự, pháp chế hoặc tra văn bản hiện hành, ghi `[cần xác nhận]` khi chưa rõ.

## Bước 2: Quy tắc đặt tên

```
<năm-tháng-ngày>_<loại>_<số hiệu>_<đối tác hoặc nội dung ngắn>_<phiên bản>
2026-10-22_CVdi_56-CV-CTY_ABC-doi-chieu-cong-no_v1.pdf
```

- Không dấu, không khoảng trắng, dùng gạch nối hoặc gạch dưới.
- Ngày viết năm trước để file tự sắp theo thời gian.
- Bản đã ký thì ghi `_da-ky`, bản cuối thì `_final`, không để "final-final-2".

## Bước 3: Cấu trúc thư mục

```
/Hanh-chinh/2026/01-Van-ban-den/  02-Van-ban-di/  03-Hop-dong/  04-Bien-ban-hop/  05-Mua-sam/
```

Phân quyền theo mức trong `hcvp-bao-mat-thong-tin`. Hồ sơ nhân sự và lương không nằm trong thư mục dùng chung.

## Bước 4: Mượn trả và tiêu hủy

- Sổ mượn: ngày mượn, người mượn, hồ sơ, hạn trả, ký nhận.
- Tiêu hủy chỉ khi hết thời hạn bảo quản và được người có thẩm quyền duyệt. Lập danh sách và biên bản tiêu hủy, ghi phương thức hủy.

## Không làm

- Không đề xuất hủy tài liệu khi chưa có xác nhận thời hạn bảo quản.
- Không đưa bản chụp CCCD, hợp đồng lương lên thư mục dùng chung để "tiện tìm".

## Bước tiếp theo

→ `hcvp-so-cong-van-den-di` để liên kết sổ với nơi lưu. → `hcvp-tai-san-van-phong-pham` nếu cần thêm tủ, hộp, máy scan.

---
name: hcvp-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Hành chính - Văn phòng, dùng cho nhân viên hành chính, văn thư, thư ký, trợ lý giám đốc, quản lý văn phòng. Dùng khi người dùng nói chung chung như "giúp tôi làm hành chính", "tôi mới nhận việc thư ký", "văn phòng lộn xộn quá nên bắt đầu từ đâu", "sếp giao nhiều việc quá", "chuẩn bị cho tuần tới", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh đơn vị một lần, lưu vào hồ sơ văn phòng, rồi chỉ ra chuỗi skill hcvp-* phù hợp theo đúng thứ tự.'
---

# Bắt đầu: hồ sơ văn phòng và chọn luồng việc

Việc hành chính rất vụn: một ngày có thể vừa soạn công văn, vừa đặt phòng họp, vừa đi mua mực in. Các skill `hcvp-*` dùng chung một **hồ sơ văn phòng** để không phải hỏi lại tên đơn vị, người ký, mẫu văn bản mỗi lần.

## Bước 1: Lập hoặc đọc hồ sơ văn phòng

Tìm file `ho-so-van-phong.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thông tin nào chưa có thì ghi "chưa rõ", không tự đoán:

1. Tên đơn vị, loại hình (doanh nghiệp, cơ quan, trường học, tổ chức), địa chỉ, số nhân sự.
2. Vai trò của người dùng: văn thư, hành chính, thư ký/trợ lý, quản lý văn phòng.
3. Người ký văn bản, chức danh, ai được ký thay hoặc ký thừa lệnh.
4. Quy định thể thức văn bản đơn vị đang áp dụng, có file mẫu hay không, cách đặt ký hiệu văn bản.
5. Quy trình duyệt chi và mua sắm: hạn mức, cần mấy báo giá, ai duyệt.
6. Công cụ đang dùng: email, lịch, Zalo, phần mềm quản lý văn bản, Excel.
7. Điều cần tránh: thông tin không được chia sẻ, đối tác nhạy cảm, cách xưng hô với lãnh đạo.

```markdown
# Hồ sơ văn phòng: <tên đơn vị>
- Loại hình / địa chỉ / số nhân sự:
- Vai trò người dùng:
- Người ký và thẩm quyền:
- Quy định thể thức đang áp dụng / file mẫu:
- Quy trình mua sắm, duyệt chi:
- Công cụ:
- Điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Soạn và phát hành văn bản | `hcvp-soan-cong-van-to-trinh` hoặc `hcvp-quyet-dinh-thong-bao` → `hcvp-the-thuc-van-ban` → `hcvp-so-cong-van-den-di` |
| Quản lý văn bản đến, nhắc hạn | `hcvp-so-cong-van-den-di` → `hcvp-luu-tru-ho-so` |
| Giúp việc giám đốc | `hcvp-lich-lam-viec-giam-doc` → `hcvp-email-thu-tu-giam-doc` → `hcvp-chuyen-cong-tac` |
| Tổ chức họp | `hcvp-chuan-bi-cuoc-hop` → `hcvp-bien-ban-hop` |
| Mua sắm, tài sản | `hcvp-mua-sam-bao-gia` → `hcvp-tai-san-van-phong-pham` |
| Sự kiện, khách đến | `hcvp-su-kien-noi-bo` hoặc `hcvp-le-tan-tiep-khach` |
| Sự cố văn phòng | `hcvp-xu-ly-su-co-van-phong` → `hcvp-bao-cao-hanh-chinh` |
| Báo cáo tuần/tháng | `hcvp-bao-cao-hanh-chinh` |

Ba skill nền chạy ngầm trong mọi việc:
- `hcvp-chong-bia-so-lieu`: số tiền, ngày, số hiệu văn bản phải có nguồn.
- `hcvp-bao-mat-thong-tin`: hồ sơ nhân sự, lịch lãnh đạo, văn bản mật không lộ ra ngoài.
- `hcvp-the-thuc-van-ban`: văn bản đi phải đúng thể thức đơn vị áp dụng.

## Nguyên tắc chung cho mọi skill hcvp-*

- Không tự ký, không tự quyết thay lãnh đạo. Claude soạn nháp, người có thẩm quyền duyệt.
- Không bịa số hiệu văn bản, ngày tháng, giá, tên người. Thiếu thì để `[cần xác nhận]`.
- Quy định nhà nước chỉ nêu chung, luôn nhắc đối chiếu văn bản hiện hành.
- Kết quả dùng được ngay: mẫu điền sẵn, bảng, checklist.

## Bước tiếp theo

→ Đi theo chuỗi skill vừa chọn. Nếu chưa rõ, bắt đầu bằng `hcvp-bao-cao-hanh-chinh` để nhìn lại toàn bộ việc đang tồn.

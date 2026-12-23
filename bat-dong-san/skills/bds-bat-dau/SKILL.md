---
name: bds-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Bất động sản, dùng cho môi giới tự do, sàn giao dịch, sales dự án và chủ nhà cho thuê. Dùng khi người dùng nói chung chung như "giúp tôi làm môi giới", "mới vào nghề bất động sản", "nhận được căn mới cần bán", "chuẩn bị mở bán dự án", "có mấy căn cho thuê muốn quản lý cho gọn", "nên bắt đầu từ đâu", hoặc chưa rõ gọi skill nào. Skill này hỏi bối cảnh một lần, lập hồ sơ làm việc, rồi chỉ ra chuỗi skill bds-* đúng thứ tự.'
---

# Bắt đầu: hồ sơ làm việc và chọn luồng việc

Bộ skill `bds-*` dùng cho bốn vai: môi giới tự do, nhân viên sàn, sales dự án và chủ nhà cho thuê. Các skill dùng chung một **hồ sơ làm việc**, để người dùng chỉ khai bối cảnh một lần.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm file `ho-so-bds.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thông tin nào chưa có thì để "chưa rõ", không tự đoán:

1. Vai trò: môi giới tự do, nhân viên sàn (tên sàn), sales dự án (tên dự án), chủ nhà cho thuê.
2. Khu vực hoạt động và loại sản phẩm: nhà phố, đất nền, căn hộ, phòng trọ, mặt bằng, dự án.
3. Khách chính: mua ở, mua đầu tư, thuê ở, thuê kinh doanh. Tầm tài chính thường gặp.
4. Kênh tìm khách: trang rao vặt, mạng xã hội, Zalo, video ngắn, giới thiệu.
5. Giọng văn và xưng hô với khách (em/anh chị, tôi/quý khách).
6. Quy định riêng của sàn hoặc chủ đầu tư: mẫu tin, từ cấm, chính sách hoa hồng, ai duyệt nội dung.

```markdown
# Hồ sơ BĐS: <tên người dùng / đơn vị>
- Vai trò:
- Khu vực, loại sản phẩm:
- Khách chính, tầm tài chính:
- Kênh tìm khách:
- Giọng văn & xưng hô:
- Quy định của sàn / chủ đầu tư:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Nhận một căn mới để bán | `bds-nhan-nguon-hang` → `bds-kiem-tra-phap-ly` → `bds-dinh-gia-so-sanh` → `bds-viet-tin-dang` → `bds-tin-dang-trung-thuc` |
| Có khách hỏi mua | `bds-tu-van-khach-mua` → `bds-phuong-an-vay-mua-nha` → `bds-dan-khach-xem-nha` → `bds-dam-phan-dat-coc` |
| Gọi lại khách cũ, khách nguội | `bds-kich-ban-goi-cham-khach` → `bds-xu-ly-tu-choi` |
| Mở bán dự án | `bds-sales-du-an` → `bds-tin-dang-trung-thuc` → `bds-noi-dung-mang-xa-hoi` |
| Chủ nhà cho thuê | `bds-cho-thue-van-hanh` → `bds-kiem-tra-phap-ly` (khi soạn hợp đồng) |
| Khách khiếu nại, giao dịch trục trặc | `bds-xu-ly-khieu-nai-tranh-chap` |
| Họp tuần, xem hiệu suất | `bds-bao-cao-hieu-suat` |

Ba skill nền chạy ngầm trong mọi việc:
- `bds-chong-bia-so-lieu`: giá, diện tích, quy hoạch, lãi suất đều có nguồn.
- `bds-bao-mat-khach-hang`: không lộ CCCD, sổ, thông tin tài chính của chủ nhà và khách.
- `bds-tin-dang-trung-thuc`: không hứa lợi nhuận, không tung tin quy hoạch không nguồn.

## Nguyên tắc chung cho mọi skill bds-*

- **Không bịa số.** Giá giao dịch, giá thuê, lãi suất, quy hoạch lấy từ người dùng hoặc tài liệu họ đưa. Thiếu thì ghi `[cần xác nhận]`.
- **Pháp lý là của người có thẩm quyền.** Claude giúp lập checklist và soạn nháp. Công chứng viên, luật sư, cơ quan đăng ký đất đai mới là nơi xác nhận.
- **Quy định chỉ nêu chung.** Luật đất đai, nhà ở, kinh doanh bất động sản thay đổi. Luôn nhắc kiểm tra văn bản hiện hành.
- **Kết thúc bằng "Bước tiếp theo"**, gợi ý một skill kế tiếp kèm lý do.

## Bước tiếp theo

→ Chọn skill đầu tiên trong luồng phù hợp ở bảng trên. Nếu chưa chắc, bắt đầu với `bds-nhan-nguon-hang` (người bán) hoặc `bds-tu-van-khach-mua` (người mua).

---
name: xaydung-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Xây dựng, dùng cho kỹ sư công trường, chỉ huy trưởng, QS và dự toán, tư vấn giám sát, nhà thầu nhỏ và chủ nhà tự xây. Dùng khi người dùng nói chung chung như "sắp khởi công nhà phố", "mới nhận công trình", "giúp tôi quản lý công trường", "tôi định tự xây nhà", "nên bắt đầu từ đâu", hoặc chưa rõ gọi skill nào. Skill này hỏi bối cảnh một lần, lập hồ sơ công trình, rồi chỉ ra chuỗi skill xaydung-* đúng thứ tự.'
---

# Bắt đầu: hồ sơ công trình và chọn luồng việc

Bộ skill `xaydung-*` dùng cho cả công trình dân dụng nhỏ lẫn công trường có ban chỉ huy. Các skill dùng chung một **hồ sơ công trình**, để người dùng chỉ khai bối cảnh một lần.

## Bước 1: Lập hoặc đọc hồ sơ công trình

Tìm file `ho-so-cong-trinh.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thông tin nào chưa có thì để "chưa rõ", không tự đoán:

1. Vai trò của người dùng: kỹ sư hiện trường, chỉ huy trưởng, QS, giám sát, nhà thầu, chủ nhà.
2. Công trình: loại (nhà phố, biệt thự, nhà xưởng, cải tạo), quy mô (số tầng, diện tích sàn), địa điểm, giai đoạn hiện tại.
3. Các bên: chủ đầu tư, đơn vị thiết kế, giám sát, nhà thầu chính, tổ đội. Ai ký hồ sơ thiết kế và nghiệm thu.
4. Hồ sơ đang có: giấy phép xây dựng, bản vẽ thiết kế đã duyệt, dự toán, hợp đồng, tiến độ.
5. Mốc quan trọng: khởi công, hoàn thành dự kiến, các đợt thanh toán.
6. Mẫu biểu riêng bên người dùng phải theo (của chủ đầu tư, công ty).

```markdown
# Hồ sơ công trình: <tên>
- Vai trò người dùng:
- Loại, quy mô, địa điểm:
- Giai đoạn hiện tại:
- Các bên và người ký hồ sơ:
- Hồ sơ đang có:
- Mốc tiến độ, đợt thanh toán:
- Mẫu biểu phải dùng:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Chủ nhà chuẩn bị tự xây | `xaydung-chu-nha-tu-xay` → `xaydung-du-toan-bao-gia` → `xaydung-hop-dong-giao-khoan` |
| Nhà thầu báo giá, nhận việc | `xaydung-tong-hop-khoi-luong` → `xaydung-du-toan-bao-gia` → `xaydung-hop-dong-giao-khoan` |
| Khởi công, chuẩn bị công trường | `xaydung-an-toan-cong-truong` → `xaydung-tien-do-thi-cong` → `xaydung-vat-tu-dat-hang` |
| Việc hằng ngày ở công trường | `xaydung-nhat-ky-cong-truong` → `xaydung-giam-sat-chat-luong` → `xaydung-nghiem-thu` |
| Họp tuần, báo cáo chủ đầu tư | `xaydung-gia-tri-thuc-hien` → `xaydung-bao-cao-tuan` |
| Thanh toán đợt, phát sinh | `xaydung-tong-hop-khoi-luong` → `xaydung-phat-sinh-thay-doi` → `xaydung-thanh-toan-quyet-toan` |
| Nứt, thấm, tai nạn, tranh chấp | `xaydung-xu-ly-su-co` |

Bốn skill nền chạy ngầm trong mọi việc:
- `xaydung-chong-bia-so-lieu`: khối lượng, đơn giá, định mức, tiêu chuẩn đều có nguồn.
- `xaydung-an-toan-cong-truong`: không đề xuất cách làm nào bỏ qua an toàn.
- `xaydung-ranh-gioi-trach-nhiem-ky-su`: không thay thiết kế, không tự tính kết cấu thay người ký.
- `xaydung-bao-mat-ho-so`: giữ kín thông tin cá nhân, giá thầu, bản vẽ.

## Nguyên tắc chung cho mọi skill xaydung-*

- **Không bịa số.** Đơn giá, định mức, khối lượng, thông số kỹ thuật lấy từ hồ sơ, bản vẽ, báo giá người dùng đưa. Thiếu thì ghi `[cần xác nhận]`.
- **Bản vẽ đã duyệt là căn cứ.** Claude không sửa kích thước, cốt thép, mác bê tông. Thắc mắc thì hỏi đơn vị thiết kế.
- **Quy chuẩn, tiêu chuẩn, quy định chỉ nêu chung.** Không trích số hiệu khi không chắc chắn, luôn nhắc kiểm tra văn bản hiện hành.
- **Kết thúc bằng "Bước tiếp theo"**, gợi ý một skill kế tiếp kèm lý do.

## Bước tiếp theo

→ Chọn skill đầu tiên trong luồng phù hợp. Nếu đang ở công trường mà chưa rõ, bắt đầu với `xaydung-an-toan-cong-truong`.

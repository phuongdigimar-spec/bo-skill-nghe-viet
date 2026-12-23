---
name: dulich-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill du lịch và lưu trú: công ty lữ hành, hướng dẫn viên, khách sạn, homestay, resort (sales tour, điều hành, lễ tân, buồng phòng, quản lý doanh thu phòng). Dùng khi người dùng nói chung chung như "giúp tôi làm tour", "khách sạn vắng khách", "sắp mùa cao điểm nên chuẩn bị gì", "mới mở homestay", "đội sales chốt tour kém", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh một lần, lưu hồ sơ đơn vị, rồi chỉ ra chuỗi skill dulich-* phù hợp theo thứ tự.'
---

# Bắt đầu: hồ sơ đơn vị và chọn luồng việc

Bộ skill `dulich-*` phục vụ hai mảng gần nhau: **lữ hành** (bán và tổ chức tour) và **lưu trú** (khách sạn, homestay, resort). Các skill dùng chung một **hồ sơ đơn vị**, để người dùng chỉ trả lời câu hỏi cơ bản một lần.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm file `ho-so-don-vi.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, mục nào chưa biết ghi "chưa rõ":

1. Loại hình: lữ hành nội địa, quốc tế, đại lý, hướng dẫn viên tự do, khách sạn, homestay, resort. Có giấy phép kinh doanh lữ hành loại nào (nếu có).
2. Sản phẩm chính: tuyến tour, loại phòng, số phòng, hạng sao tự công bố hoặc đã được công nhận.
3. Khách chính: khách lẻ, đoàn công ty, học sinh, khách quốc tế thị trường nào.
4. Kênh bán: website, fanpage, OTA, đại lý, bán trực tiếp.
5. Chính sách đặt cọc, hủy, hoàn tiền, trẻ em, phụ thu hiện hành.
6. Phần mềm quản lý (PMS, phần mềm tour), dữ liệu xuất được.
7. Giọng thương hiệu, cách xưng hô, ngôn ngữ phục vụ.

```markdown
# Hồ sơ đơn vị: <tên>
- Loại hình / giấy phép:
- Sản phẩm chính:
- Khách chính:
- Kênh bán:
- Chính sách cọc / hủy / hoàn / trẻ em:
- Phần mềm & dữ liệu:
- Giọng thương hiệu & ngôn ngữ:
- Đầu mối khẩn cấp (điều hành trực, quản lý trực):
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Làm tour mới | `dulich-thiet-ke-lich-trinh` → `dulich-bao-gia-tour` → `dulich-cam-ket-an-toan-doan` → `dulich-noi-dung-quang-ba` |
| Khách hỏi tour, cần chốt | `dulich-tu-van-chot-tour` → `dulich-bao-gia-tour` → `dulich-dieu-hanh-tour` |
| Chuẩn bị khởi hành | `dulich-dieu-hanh-tour` → `dulich-cam-ket-an-toan-doan` → `dulich-huong-dan-vien` |
| Sự cố trên tour | `dulich-xu-ly-su-co-doan` → `dulich-khieu-nai-hoan-tien` |
| Khách sạn vắng, giá chưa hợp | `dulich-bao-cao-van-hanh` → `dulich-doanh-thu-phong` → `dulich-kenh-ota` |
| Chuẩn hóa vận hành lưu trú | `dulich-le-tan-dat-phong` → `dulich-buong-phong` → `dulich-tra-loi-danh-gia` |
| Review xấu, khiếu nại | `dulich-tra-loi-danh-gia` → `dulich-khieu-nai-hoan-tien` |

Ba skill nền áp dụng trong mọi việc:
- `dulich-chong-bia-thong-tin`: giá, giờ, quy định visa, thông tin điểm đến có nguồn và ngày kiểm tra.
- `dulich-bao-mat-du-lieu-khach`: hộ chiếu, giấy tờ tùy thân, danh sách đoàn, thông tin sức khỏe.
- `dulich-cam-ket-an-toan-doan`: chỉ hứa điều đã xác nhận được, an toàn đoàn khách đi trước.

## Nguyên tắc chung cho mọi skill dulich-*

- Không bịa giá dịch vụ, giờ bay, quy định nhập cảnh, đánh giá, hạng sao. Thiếu thì hỏi hoặc ghi "[cần xác nhận]".
- Quy định về lữ hành, lưu trú, thuế chỉ nêu chung, nhắc kiểm tra văn bản hiện hành.
- Người phụ trách điều hành, quản lý khách sạn quyết định cuối cùng.

## Bước tiếp theo

→ Chạy skill đầu tiên trong luồng vừa chọn. Chưa rõ thì bắt đầu với `dulich-bao-cao-van-hanh` để nhìn số thật.

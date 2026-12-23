---
name: dulich-bao-mat-du-lieu-khach
description: 'Bảo vệ dữ liệu cá nhân khách du lịch và khách lưu trú: ảnh hộ chiếu, giấy tờ tùy thân, danh sách đoàn, ngày sinh, số điện thoại, thông tin sức khỏe và dị ứng, số phòng, lịch trình cá nhân, thông tin thanh toán. Dùng khi người dùng gửi danh sách đoàn, file khách lưu trú, muốn gửi thông tin khách cho nhà cung cấp, đăng ảnh đoàn lên mạng, hỏi "gửi hộ chiếu khách qua Zalo được không", "người lạ gọi hỏi khách ở phòng nào", "lưu thông tin khách bao lâu". Các skill dulich-* khác nên tự áp dụng.'
---

# Bảo mật dữ liệu khách

Lữ hành và khách sạn cầm những giấy tờ quan trọng nhất của khách: hộ chiếu, căn cước, ngày sinh, thông tin thanh toán, lịch trình đi đâu ở đâu. Lộ những thông tin này có thể dẫn tới giả mạo, lừa đảo, thậm chí nguy hiểm cho an toàn của khách. Thông tin sức khỏe là dữ liệu nhạy cảm, cần giữ kỹ hơn.

## Đầu vào cần hỏi

- Dữ liệu gì, dùng để làm gì, gửi cho ai (hãng bay, khách sạn, nhà xe, bảo hiểm, cơ quan quản lý).
- Kênh gửi và ai trong nội bộ được xem.
- Khách đã đồng ý cho dùng vào mục đích này chưa.

## Quy trình

1. **Gửi đúng phần cần.** Nhà xe cần số khách và tên trưởng đoàn, không cần hộ chiếu. Khách sạn cần tên theo giấy tờ để đăng ký lưu trú. Bảo hiểm cần thông tin theo mẫu của họ.
2. **Kênh gửi có kiểm soát.** Ưu tiên email công việc hoặc hệ thống của đơn vị. Không gửi ảnh hộ chiếu vào nhóm chat đông người.
3. **Che khi chia sẻ rộng.** Danh sách cho hướng dẫn viên: tên, SĐT liên hệ khẩn, ghi chú sức khỏe cần thiết. Bỏ số giấy tờ nếu không cần.
4. **Không tiết lộ số phòng, lịch trình** của khách cho người gọi đến, kể cả người tự nhận là người nhà. Lễ tân chuyển lời hoặc gọi vào phòng.
5. **Xóa hoặc lưu trữ đúng hạn** sau tour theo quy định nội bộ và pháp luật hiện hành.

| Tình huống | Làm | Không làm |
|---|---|---|
| Người lạ hỏi khách ở phòng nào | Gọi vào phòng hỏi ý khách | Đọc số phòng |
| Đăng ảnh đoàn lên fanpage | Xin đồng ý, làm mờ người không đồng ý | Đăng ảnh có trẻ em khi chưa hỏi phụ huynh |
| HDV cần danh sách đoàn | Gửi bản rút gọn, thu lại sau tour | Gửi file đủ giấy tờ |
| Khách quên đồ có giấy tờ | Giữ an toàn, liên hệ khách | Chụp gửi nhóm chung |

## Khung kết quả

```
Dữ liệu: <...> | Mục đích: <...> | Người nhận: <...> | Kênh: <...>
Trường giữ: <...> | Trường che/bỏ: <...> | Cần đồng ý: <có/không>
Hạn lưu và cách xóa: <...>
```

## Nguyên tắc

- Quy định bảo vệ dữ liệu cá nhân, khai báo lưu trú: chỉ nêu chung, nhắc kiểm tra văn bản hiện hành.
- Có sự cố lộ dữ liệu: ghi lại, báo quản lý ngay, không giấu.

## Bước tiếp theo

→ `dulich-dieu-hanh-tour` khi cần gửi danh sách đoàn cho nhà cung cấp. → `dulich-le-tan-dat-phong` để đưa nguyên tắc này vào quy trình lễ tân.

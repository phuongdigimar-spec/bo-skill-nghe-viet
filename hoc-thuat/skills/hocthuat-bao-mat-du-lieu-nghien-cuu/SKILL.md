---
name: hocthuat-bao-mat-du-lieu-nghien-cuu
description: 'Bảo vệ người tham gia nghiên cứu và dữ liệu nhạy cảm: phiếu đồng thuận, ẩn danh và mã hóa danh tính trong file khảo sát, bản ghi phỏng vấn, trích dẫn lời người tham gia; lưu trữ, chia sẻ, hủy dữ liệu; nhắc thủ tục xét duyệt đạo đức khi cần. Dùng khi người dùng nói "soạn phiếu đồng ý tham gia", "file khảo sát có tên và số điện thoại", "trích lời người được phỏng vấn thế nào", "gửi data cho thầy có sao không", "có cần hội đồng đạo đức không", hoặc trước khi đưa dữ liệu thô vào phân tích.'
---

# Bảo mật dữ liệu nghiên cứu

Người tham gia tin tưởng giao thông tin cho nhà nghiên cứu. Lộ danh tính trong nghiên cứu về sức khỏe, thu nhập, nơi làm việc hay ý kiến về cấp trên có thể gây hại thật cho họ. Dữ liệu gọn và ẩn danh cũng giúp hội đồng yên tâm hơn.

## Bước 1: Xác định mức nhạy cảm

Hỏi người dùng:
1. Đối tượng: có trẻ em, bệnh nhân, người lao động trong một tổ chức cụ thể, nhóm dễ bị tổn thương không?
2. Thu thập gì: họ tên, liên hệ, nơi làm, sức khỏe, tài chính, ghi âm, hình ảnh?
3. Trường hoặc tạp chí có yêu cầu xét duyệt đạo đức không? Nếu nghiên cứu trên người hoặc dữ liệu y tế, khuyên hỏi khoa hoặc hội đồng đạo đức của trường. Không tự kết luận là "không cần".

## Bước 2: Phiếu đồng thuận

```
Tên nghiên cứu: …   Người thực hiện / đơn vị: …   Liên hệ: …
Mục đích: …
Bạn sẽ làm gì: … (thời gian khoảng … phút)
Tự nguyện: bạn có thể từ chối hoặc dừng bất cứ lúc nào, không ảnh hưởng gì.
Bảo mật: thông tin được mã hóa, chỉ nhóm nghiên cứu truy cập, kết quả công bố ở dạng tổng hợp.
Lưu trữ: dữ liệu lưu đến … và hủy sau đó.  Ghi âm (nếu có): có / không.
Rủi ro và lợi ích: …
Xác nhận đồng ý: …
```

## Bước 3: Ẩn danh dữ liệu trước khi phân tích

- Tách file định danh (tên, liên hệ) khỏi file trả lời. Gán mã `NTG01`, `NTG02`… File khóa giữ riêng, có mật khẩu.
- Xóa cột không cần cho phân tích: số điện thoại, email, địa chỉ chi tiết.
- Gộp nhóm biến dễ lộ: tuổi thành khoảng, đơn vị nhỏ thành nhóm lớn.
- Bản ghi phỏng vấn: thay tên người, tên công ty, địa danh nhỏ bằng mô tả `[giám đốc chi nhánh]`.
- Trích lời người tham gia: dùng mã, bỏ chi tiết có thể nhận ra người nói.

## Khi đưa dữ liệu cho Claude hoặc người khác

- Chỉ gửi bản đã ẩn danh. Nếu người dùng dán dữ liệu có danh tính, nhắc họ che đi và chỉ dùng các cột cần thiết.
- Chia sẻ cho người hướng dẫn hay đồng tác giả qua kênh có kiểm soát quyền truy cập, không đăng công khai.
- Quy định về dữ liệu cá nhân ở Việt Nam đang được cập nhật. Nhắc người dùng kiểm tra văn bản hiện hành và quy định của trường.

## Khung kiểm tra nhanh

```
[ ] Có phiếu đồng thuận   [ ] Đã hỏi về xét duyệt đạo đức
[ ] File định danh tách riêng   [ ] Đã xóa cột liên hệ
[ ] Trích dẫn dùng mã   [ ] Có kế hoạch lưu trữ và hủy
```

## Bước tiếp theo

→ `hocthuat-thong-ke-khao-sat` để phân tích bộ dữ liệu đã ẩn danh.

---
name: spa-khuyen-mai-the-thanh-vien
description: 'Thiết kế khuyến mãi, thẻ thành viên, thẻ trả trước và chương trình khách thân thiết cho spa, thẩm mỹ, phòng khám, cơ sở YHCT/dưỡng sinh: ưu đãi khách mới, giờ vàng lấp giờ vắng, gói liệu trình, thẻ nạp tiền, hạng thành viên, giới thiệu bạn bè, quà sinh nhật, ưu đãi dịp lễ Tết. Có tính lãi và điều khoản rõ ràng. Dùng khi người dùng nói "làm khuyến mãi khai trương", "thiết kế thẻ thành viên", "thẻ nạp 5 triệu tặng bao nhiêu", "giờ vắng khách làm gì", "chương trình giới thiệu bạn", "ưu đãi 20/10, Tết", "khách mua thẻ rồi đòi hoàn".'
---

# Khuyến mãi và thẻ thành viên

Khuyến mãi tốt lấp đầy giờ vắng và kéo khách quay lại. Khuyến mãi tồi bán được nhiều thẻ, rồi cơ sở phải phục vụ lỗ suốt nhiều tháng và đối mặt khiếu nại. Mọi chương trình phải qua hai câu hỏi: **còn lãi không** và **điều khoản có rõ không**.

## Đầu vào cần hỏi

- Mục tiêu: khách mới, lấp giờ vắng, tăng quay lại, tăng giá trị mỗi lượt, thu tiền trước.
- Giá vốn từng dịch vụ (từ `spa-tinh-gia-dich-vu`) và công suất hiện tại (từ `spa-bao-cao-doanh-thu`).
- Ngân sách khuyến mãi, thời gian chạy.
- Chính sách hoàn tiền, bảo lưu hiện có.

## Chọn loại chương trình theo mục tiêu

| Mục tiêu | Gợi ý | Kiểm soát |
|---|---|---|
| Khách mới | Giá trải nghiệm buổi đầu cho dịch vụ ngắn | Mỗi khách một lần, không bắt mua gói |
| Lấp giờ vắng | Giảm giá hoặc tặng thêm phút trong khung giờ cố định | Chỉ khung giờ có số liệu là vắng |
| Quay lại | Tích buổi (ví dụ làm 5 tặng 1 dịch vụ nhỏ), quà sinh nhật | Hạn dùng rõ |
| Thu tiền trước | Thẻ nạp tiền có thêm giá trị, gói liệu trình | Tính lãi khi khách dùng hết; giới hạn % tặng |
| Giới thiệu | Cả người giới thiệu và bạn đều được ưu đãi nhỏ | Chỉ tính khi bạn thật sự đến làm |

## Tính lãi

Dùng `scripts/tinh_gia_dich_vu.py` trong skill `spa-tinh-gia-dich-vu` với `--gia-ban`, `--giam-gia` hoặc `--goi-so-buoi --goi-giam --goi-tang`. Thẻ nạp tiền tặng X%: coi như giảm giá X ÷ (100 + X) trên mỗi lượt dùng. Nếu lãi sau ưu đãi âm hoặc quá mỏng, giảm mức tặng hoặc đổi sang tặng dịch vụ có giá vốn thấp.

## Khung chương trình

```
## Tên chương trình: <tên>
- Mục tiêu & chỉ số đo: <ví dụ công suất khung 10–15h từ 30% lên 50%>
- Đối tượng, thời gian chạy:
- Ưu đãi cụ thể:
- Lãi mỗi lượt sau ưu đãi: <số, nguồn> | Chi phí tối đa của chương trình:
- Điều khoản: hạn dùng, có chuyển nhượng không, bảo lưu, hoàn tiền, không cộng dồn
- Mẫu tin nhắn / nội dung đăng (soát qua spa-soat-quang-cao-dich-vu)
- Cách đo sau chương trình:
```

## Hạng thành viên (nếu cần)

```
| Hạng | Điều kiện (chi tiêu/lượt trong 12 tháng) | Quyền lợi | Chi phí ước tính/khách |
```
Quyền lợi nên là trải nghiệm (ưu tiên giờ đẹp, thêm phút, quà nhỏ) hơn là giảm giá sâu.

## Nguyên tắc

- Giá gốc để tính giảm phải là giá thật. Không ghi "chỉ hôm nay" khi chạy cả tháng.
- Điều khoản thẻ trả trước viết rõ, đưa khách giữ một bản, nhân viên giải thích trước khi thu tiền. Nhắc kiểm tra quy định hiện hành về bảo vệ người tiêu dùng.
- Không ép khách mua thẻ trên giường, không bán gói vượt nhu cầu thật của liệu trình.
- Không thưởng quà để đổi lấy đánh giá 5 sao.

## Bước tiếp theo

→ `spa-soat-quang-cao-dich-vu` để soát nội dung truyền thông chương trình, rồi `spa-kich-ban-le-tan-tu-van` để lễ tân giới thiệu đúng.

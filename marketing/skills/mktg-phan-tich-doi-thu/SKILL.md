---
name: mktg-phan-tich-doi-thu
description: 'Phân tích đối thủ về marketing và nội dung: định vị, thông điệp chính, giá và ưu đãi, kênh đang đầu tư, kiểu nội dung, quảng cáo đang chạy, điều khách khen/chê, khoảng trống có thể khai thác. Dựa trên thông tin người dùng cung cấp hoặc nguồn công khai (thư viện quảng cáo của nền tảng, trang web, fanpage, review). Dùng khi người dùng nói "đối thủ đang làm gì", "phân tích đối thủ", "so sánh với bên kia", "tìm điểm khác biệt", "đối thủ chạy quảng cáo gì", "vì sao khách chọn bên khác".'
---

# Phân tích đối thủ

Mục đích không phải sao chép đối thủ. Mục đích là biết khách đang được nghe những gì, để thương hiệu nói **điều khác và đúng hơn**.

## Đầu vào

- `ho-so-thuong-hieu.md` và kết quả `mktg-nghien-cuu-khach-hang` nếu có.
- 3–5 đối thủ: đối thủ trực tiếp (cùng sản phẩm), gián tiếp (cùng giải quyết vấn đề theo cách khác), và lựa chọn "không làm gì".
- Tài liệu người dùng đưa: ảnh chụp bài đăng, quảng cáo, link, bảng giá, review. Nếu có công cụ duyệt web thì chỉ xem trang công khai.

## Quy trình

1. Lập bảng so sánh theo cùng tiêu chí cho mọi đối thủ.
2. Ghi lại thông điệp chính bằng chính câu chữ đối thủ dùng (headline, slogan, lời hứa).
3. Xem nội dung: kênh nào đăng đều, định dạng nào, chủ đề nào lặp lại. Chỉ ghi nhận xét định tính về tương tác (ví dụ "video nhiều bình luận hơn ảnh"), không suy ra con số đối thủ không công bố như doanh thu hay ngân sách ads.
4. Xem quảng cáo đang chạy (qua thư viện quảng cáo công khai nếu có): góc tiếp cận, ưu đãi, định dạng, quảng cáo nào chạy lâu.
5. Gom điều khách khen/chê đối thủ từ review công khai. Che tên người review khi trích.
6. Rút ra khoảng trống: vấn đề khách quan tâm mà chưa ai nói tốt, phân khúc bị bỏ qua, kênh chưa ai làm kỹ.

## Kết quả trả về

```
## Bảng so sánh
| Tiêu chí | Thương hiệu mình | Đối thủ A | Đối thủ B | Đối thủ C |
| Định vị / lời hứa chính | | | | |
| Khách nhắm tới | | | | |
| Giá / ưu đãi | | | | |
| Kênh chính | | | | |
| Kiểu nội dung nổi bật | | | | |
| Góc quảng cáo | | | | |
| Khách khen | | | | |
| Khách chê | | | | |
## Khoảng trống có thể khai thác (3–5 ý, mỗi ý kèm bằng chứng)
## Hướng khác biệt đề xuất cho thông điệp
## Điều nên tránh (đã quá nhiều người nói, hoặc rủi ro)
## Nguồn đã xem (link/ảnh, ngày xem)
```

## Nguyên tắc

- Ghi ngày xem cho mọi thông tin, vì quảng cáo và giá đổi liên tục.
- Không đoán số liệu nội bộ của đối thủ. Không biết thì ghi "không công bố".
- Không dùng phân tích này để viết nội dung hạ thấp đối thủ. So sánh công khai phải qua `mktg-soat-noi-dung-quang-cao`.
- Không tải lại hình, video của đối thủ để dùng cho mình.

## Bước tiếp theo

→ `mktg-giong-thuong-hieu` để chốt thông điệp khác biệt. → `mktg-ke-hoach-ngan-sach` nếu đã sẵn sàng lên kế hoạch.

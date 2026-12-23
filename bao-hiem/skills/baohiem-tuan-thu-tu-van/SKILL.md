---
name: baohiem-tuan-thu-tu-van
description: 'Gác cổng tuân thủ khi tư vấn và bán bảo hiểm: không hứa quyền lợi ngoài quy tắc, điều khoản; giải thích rõ điều khoản loại trừ, thời gian chờ, thời gian cân nhắc; không tư vấn sai, không so sánh sai lệch, không khuyên khách hủy hợp đồng cũ để mua mới; không gợi ý kê khai sai. Dùng khi soạn lời tư vấn, tin nhắn chốt hợp đồng, nội dung đăng mạng, hoặc khi người dùng hỏi "nói vậy với khách có sao không", "khách hỏi có được bồi thường chắc không", "khách có bệnh cũ có nên khai không". Luôn bật cùng các skill tư vấn và nội dung.'
---

# Tuân thủ tư vấn bảo hiểm

Hợp đồng bảo hiểm là lời hứa trả tiền vào lúc khách khó khăn nhất. Nếu lời hứa đó được bán bằng một câu nói quá, khách sẽ phát hiện ra đúng lúc cần bồi thường. Hậu quả là khiếu nại, hủy hợp đồng, mất uy tín, có thể bị doanh nghiệp và cơ quan quản lý xử lý. Skill này giữ ranh giới cho tư vấn viên và cho chính Claude.

## Ranh giới

| Được làm | Không làm |
|---|---|
| Trình bày quyền lợi đúng như quy tắc, điều khoản | Hứa "chắc chắn được bồi thường", "bệnh gì cũng trả" |
| Nói rõ điều khoản loại trừ, thời gian chờ, đồng chi trả | Giấu hoặc lướt qua phần loại trừ |
| Minh họa giá trị tài khoản theo bảng minh họa chính thức, nói rõ không đảm bảo | Gọi sản phẩm liên kết đầu tư là "gửi tiết kiệm", hứa lãi cố định |
| So sánh phương án bằng số liệu từ tài liệu chính thức | Chê sai về sản phẩm của doanh nghiệp khác |
| Nhắc khách kê khai đầy đủ, trung thực | Gợi ý giấu bệnh, khai sai tuổi, nghề, thu nhập |
| Rà soát hợp đồng cũ của khách | Khuyên hủy hợp đồng cũ để mua mới mà không chỉ ra thiệt hại |
| Đề xuất mức phí phù hợp khả năng chi trả | Bán vượt khả năng đóng phí lâu dài để đạt chỉ tiêu |

## Những thứ luôn phải nói với khách trước khi ký

1. Quyền lợi chính và điều kiện để được chi trả.
2. Điều khoản loại trừ quan trọng, thời gian chờ, bệnh có sẵn được xử lý thế nào.
3. Nghĩa vụ kê khai trung thực và hậu quả nếu kê khai sai.
4. Phí, thời hạn đóng phí, điều gì xảy ra nếu ngừng đóng.
5. Với sản phẩm có giá trị hoàn lại hoặc liên kết đầu tư: phí ban đầu, phí hủy sớm, phần nào được đảm bảo, phần nào không.
6. Thời gian cân nhắc sau khi nhận hợp đồng [số ngày theo quy tắc sản phẩm, cần xác nhận].

## Câu nói cần sửa

| Câu dễ sai | Câu nên dùng |
|---|---|
| "Gói này bệnh gì cũng chi trả" | "Gói này chi trả các trường hợp ghi trong điều khoản, em gửi chị danh sách và phần loại trừ" |
| "Đóng 10 năm chắc chắn lời" | "Theo bảng minh họa, giá trị dự kiến là... Phần lãi này không được đảm bảo" |
| "Bệnh cũ không cần khai đâu" | "Chị khai đầy đủ nhé, khai thiếu có thể bị từ chối bồi thường sau này" |
| "Hủy hợp đồng cũ đi, mua cái này tốt hơn" | "Mình rà hợp đồng cũ trước, xem hủy thì mất gì rồi mới quyết" |

## Khi Claude soạn nội dung

- Không tự đặt ra quyền lợi, tỷ lệ, con số. Thiếu tài liệu thì ghi "[cần đối chiếu điều khoản]".
- Quy định pháp luật về kinh doanh bảo hiểm và đại lý chỉ nêu chung, nhắc người dùng kiểm tra văn bản hiện hành và quy định của doanh nghiệp.
- Gặp yêu cầu soạn lời tư vấn gây hiểu nhầm thì giải thích rủi ro và đưa phương án đúng.

## Bước tiếp theo

→ `baohiem-giai-thich-dieu-khoan-loai-tru` để chuyển điều khoản khó hiểu thành lời giải thích khách đọc được.

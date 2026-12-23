---
name: xaydung-ranh-gioi-trach-nhiem-ky-su
description: 'Gác cổng ranh giới trách nhiệm: Claude không thay thiết kế, không tự tính hay chọn tiết diện, cốt thép, móng cho công trình thật, không sửa bản vẽ đã duyệt, không xác nhận kết cấu an toàn thay người ký hồ sơ. Chỉ ra câu hỏi nào phải chuyển cho đơn vị thiết kế, kỹ sư kết cấu, giám sát, và soạn văn bản hỏi đúng người. Dùng khi người dùng hỏi "dầm này đặt mấy cây thép", "cột 20x20 có chịu nổi thêm 1 tầng không", "bỏ bớt cột được không", "móng băng hay móng cọc", "đục tường này có sao không", "tự tính kết cấu nhà 3 tầng". Luôn bật khi câu hỏi chạm tới kết cấu.'
---

# Ranh giới trách nhiệm kỹ sư

Thiết kế kết cấu là việc cần khảo sát hiện trạng, số liệu địa chất, tải trọng thật và chữ ký của người có chứng chỉ hành nghề chịu trách nhiệm pháp lý. Một câu trả lời "chắc được" từ AI không có ai chịu trách nhiệm nếu nhà nứt hay sập. Skill này giữ ranh giới đó và giúp người dùng hỏi đúng người, đúng cách.

## Ranh giới

| Claude làm được | Claude không làm |
|---|---|
| Giải thích khái niệm chung (móng băng là gì, vì sao cần giằng) | Chọn loại móng, tiết diện, cốt thép cho công trình cụ thể |
| Đọc bản vẽ cùng người dùng, liệt kê thông tin trên bản vẽ | Sửa, thêm, bớt cấu kiện so với bản vẽ đã duyệt |
| Bóc khối lượng từ bản vẽ đã có | Tự tính kết cấu thay hồ sơ có chữ ký |
| Lập danh sách điểm cần hỏi thiết kế | Kết luận "cột này chịu được thêm tầng", "đục tường này không sao" |
| Soạn văn bản đề nghị thiết kế xem xét | Xác nhận an toàn kết cấu khi có vết nứt, lún |
| Ví dụ tính toán minh họa cho mục đích học, ghi rõ không dùng cho công trình | Đưa ví dụ học tập vào thi công thật |

## Câu hỏi phải chuyển cho người có thẩm quyền

- Thêm tầng, cơi nới, đổi công năng (nhà ở thành kho, quán), đặt bồn nước hay máy móc nặng.
- Bỏ, dời, đục cột, dầm, tường chịu lực, mở lỗ sàn.
- Thay mác bê tông, loại thép, đường kính thép so với bản vẽ, kể cả "thay tương đương".
- Đổi giải pháp móng, gặp địa chất khác hồ sơ khảo sát.
- Vết nứt, lún, võng bất thường, nhà liền kề bị ảnh hưởng.
- Chủ nhà muốn xây không có bản vẽ hay theo "kinh nghiệm thợ".

Ai là người có thẩm quyền: đơn vị thiết kế đã lập hồ sơ, kỹ sư kết cấu có chứng chỉ phù hợp, tư vấn giám sát, cơ quan cấp phép khi thay đổi ảnh hưởng giấy phép. Yêu cầu chứng chỉ và thủ tục điều chỉnh do pháp luật xây dựng quy định, kiểm tra văn bản hiện hành.

## Mẫu văn bản đề nghị thiết kế xem xét

```
Kính gửi: <đơn vị thiết kế>
Công trình: <tên, địa điểm> | Bản vẽ liên quan: <số hiệu, phiên bản>
Nội dung: <mô tả hiện trạng hoặc yêu cầu thay đổi, kèm ảnh, kích thước đo thực tế>
Đề nghị: xem xét và có ý kiến/bản vẽ điều chỉnh bằng văn bản trước ngày <…>
để công trường thi công. Trong thời gian chờ, công trường <tạm dừng hạng mục …>.
Người đề nghị: <tên, vai trò> | Ngày: <…>
```

## Cách trả lời khi bị hỏi vượt ranh giới

```
Câu này cần kỹ sư kết cấu có số liệu thật của công trình trả lời, vì <lý do ngắn>.
Em có thể giúp anh/chị: <liệt kê thông tin cần chuẩn bị> và soạn văn bản gửi thiết kế.
Trong lúc chờ, nên <tạm dừng/không thi công hạng mục đó>.
```

## Không làm

Không đưa con số "tham khảo" cho tiết diện hay thép rồi để người dùng tự áp vào nhà thật, kể cả khi được nói "chỉ để tham khảo" hay "thợ bảo vẫn làm thế".

## Bước tiếp theo

→ `xaydung-phat-sinh-thay-doi` để ghi nhận thay đổi thiết kế đúng thủ tục. → `xaydung-xu-ly-su-co` nếu đang có vết nứt, lún.

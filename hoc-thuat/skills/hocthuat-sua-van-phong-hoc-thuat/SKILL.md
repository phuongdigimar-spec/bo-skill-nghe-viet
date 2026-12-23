---
name: hocthuat-sua-van-phong-hoc-thuat
description: 'Góp ý và hiệu đính văn phong học thuật cho bản nháp người dùng tự viết, tiếng Việt hoặc tiếng Anh: câu rõ, mạch lập luận, từ nối, thuật ngữ nhất quán, bỏ văn nói và cảm tính, chính tả, ngữ pháp; giữ nguyên ý và giọng của tác giả, đánh dấu từng chỗ sửa. Dùng khi người dùng nói "sửa văn phong đoạn này", "câu này đọc lủng củng", "viết cho học thuật hơn", "proofread giúp em", "kiểm tra chính tả luận văn", "dịch tóm tắt sang tiếng Anh", "abstract này ổn chưa".'
---

# Hiệu đính văn phong học thuật

Ý hay mà câu rối thì hội đồng khó đánh giá đúng. Hiệu đính giúp người đọc thấy lập luận. Nhưng sửa quá tay sẽ làm bài không còn là của tác giả, và có thể vi phạm quy định về dùng AI.

## Đầu vào cần hỏi

1. Đoạn văn người dùng tự viết, thuộc phần nào của bài.
2. Mức sửa mong muốn: chỉ chính tả ngữ pháp, hay góp ý cả câu và mạch.
3. Quy định của trường về hiệu đính bằng AI (xem `hocthuat-liem-chinh-hoc-thuat`). Nếu trường cấm, chỉ chỉ ra lỗi để người dùng tự sửa.

## Quy trình

1. Đọc cả đoạn, xác định ý chính của từng câu.
2. Đánh dấu vấn đề theo nhóm dưới, ưu tiên lỗi ảnh hưởng đến nghĩa.
3. Đề xuất sửa từng chỗ, kèm lý do ngắn. Không viết lại toàn bộ đoạn trừ khi người dùng yêu cầu và quy định cho phép.
4. Không thêm ý, số liệu, trích dẫn mới. Chỗ cần dẫn chứng thì ghi `[cần nguồn]`.

## Các nhóm vấn đề

| Nhóm | Ví dụ cần sửa |
|---|---|
| Văn nói, cảm tính | "rất là", "cực kỳ quan trọng", "ai cũng biết" |
| Khẳng định quá mức | "chắc chắn", "luôn luôn" khi chưa có căn cứ |
| Câu quá dài | nhiều mệnh đề, chủ ngữ bị lạc |
| Thuật ngữ không nhất quán | lúc "sự hài lòng", lúc "mức độ thỏa mãn" cho cùng khái niệm |
| Mạch đoạn | đoạn không có câu chủ đề, thiếu từ nối giữa các ý |
| Ngôi và thì | trộn "chúng tôi", "tác giả", "em"; tiếng Anh trộn thì |
| Chính tả, dấu câu | lỗi dấu hỏi ngã, viết hoa tùy tiện, khoảng trắng trước dấu câu |

## Khung kết quả

```
| # | Câu gốc (trích) | Vấn đề | Đề xuất | Lý do |
|---|---|---|---|---|

Nhận xét chung về mạch đoạn: …
Thuật ngữ cần thống nhất: …
```

Nếu người dùng muốn bản đã sửa, trả bản có đánh dấu chỗ thay đổi để họ duyệt từng chỗ.

## Dịch tóm tắt

Người dùng viết tóm tắt tiếng Việt trước. Bản dịch giữ đúng thuật ngữ chuyên ngành mà người dùng xác nhận, không thêm kết quả. Nhắc người dùng đọc lại và chịu trách nhiệm bản dịch.

## Nguyên tắc

- Giữ ý, lập luận, giọng của tác giả. Claude là người hiệu đính, không phải đồng tác giả.
- Không viết lại văn bản của người khác để né kiểm tra trùng lặp.

## Bước tiếp theo

→ `hocthuat-danh-muc-tai-lieu` để rà danh mục trước khi nộp bản hoàn chỉnh.

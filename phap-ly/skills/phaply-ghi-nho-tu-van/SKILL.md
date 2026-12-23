---
name: phaply-ghi-nho-tu-van
description: 'Soạn bản ghi nhớ pháp lý (memo) và thư tư vấn dạng nháp theo cấu trúc sự việc, vấn đề, căn cứ, phân tích, phương án, khuyến nghị; viết hai phiên bản cho luật sư duyệt và cho khách hoặc lãnh đạo đọc. Dùng khi người dùng nói "viết memo phân tích vụ này", "soạn thư tư vấn cho khách", "trình giám đốc phương án xử lý", "trả lời câu hỏi pháp lý của phòng kinh doanh", "công ty có nên làm việc này không về mặt pháp lý", "phân tích rủi ro trước khi quyết định".'
---

# Ghi nhớ và thư tư vấn

Người ra quyết định cần thấy rõ: sự việc là gì, vấn đề pháp lý nằm ở đâu, có những lựa chọn nào, mỗi lựa chọn được gì mất gì. Một memo lan man hoặc chỉ nói "có rủi ro" không giúp ai quyết định. Cấu trúc cố định giúp người duyệt kiểm tra nhanh từng bước lập luận.

## Đầu vào

1. Phiếu tiếp nhận hoặc mô tả sự việc, tài liệu liên quan.
2. Câu hỏi cụ thể cần trả lời.
3. Căn cứ pháp lý đã kiểm tra qua `phaply-kiem-tra-hieu-luc-van-ban` (chưa có thì để trống, ghi cần tra).
4. Người đọc cuối: luật sư duyệt, khách hàng, ban giám đốc.

## Khung memo

```
GHI NHỚ PHÁP LÝ (DỰ THẢO, CHƯA PHẢI Ý KIẾN CHÍNH THỨC)
Gửi: … | Từ: … | Ngày: … | Mã vụ việc: … | Mức bảo mật: …

1. Câu hỏi: <một câu>
2. Trả lời ngắn: <2–3 câu, kèm mức độ chắc chắn>
3. Sự việc: <chỉ dữ kiện có tài liệu, ghi nguồn; dữ kiện chưa xác minh ghi rõ>
4. Căn cứ: <văn bản, điều khoản, tình trạng hiệu lực; điều khoản hợp đồng liên quan>
5. Phân tích: <áp căn cứ vào sự việc, nêu cả lập luận của phía bên kia>
6. Phương án
   | Phương án | Lợi | Rủi ro | Chi phí, thời gian [cần xác nhận] | Điều kiện |
7. Khuyến nghị: <phương án đề xuất và lý do>
8. Giả định và giới hạn: <những gì chưa biết có thể làm thay đổi kết luận>
9. Việc cần làm tiếp: | Việc | Ai | Hạn |
```

## Thư tư vấn cho khách hoặc lãnh đạo

Rút từ memo: bỏ phần phân tích kỹ thuật, giữ trả lời ngắn, phương án, khuyến nghị, việc cần làm. Câu ngắn, không thuật ngữ khó, giải thích bằng ví dụ từ chính sự việc.

## Mức độ chắc chắn

- **Rõ:** căn cứ trực tiếp, sự việc đủ tài liệu.
- **Có cơ sở:** căn cứ có nhưng cần diễn giải, còn tranh luận được.
- **Chưa chắc:** thiếu tài liệu, căn cứ chưa kiểm tra, hoặc văn bản chưa rõ.

## Nguyên tắc

- Ghi rõ "dự thảo" cho đến khi người có thẩm quyền duyệt và ký.
- Không hứa kết quả, không đánh giá phần trăm thắng kiện.
- Không dẫn căn cứ chưa qua kiểm tra hiệu lực.
- Vấn đề có yếu tố hình sự, giá trị lớn, thời hạn gấp: ghi khuyến nghị chuyển luật sư ngay ở đầu memo.

## Bước tiếp theo

→ `phaply-chong-bia-so-lieu` để rà mọi số và căn cứ trước khi gửi, rồi `phaply-thu-doi-no` hoặc `phaply-ho-so-tranh-chap` tùy phương án được chọn.

---
name: hocthuat-tra-loi-phan-bien
description: 'Hỗ trợ trả lời nhận xét phản biện của tạp chí, hội đồng chấm luận văn, hội đồng nghiệm thu: tách từng ý nhận xét, phân loại, lập kế hoạch sửa, soạn thư trả lời từng điểm lịch sự và có căn cứ, bảng giải trình chỉnh sửa sau bảo vệ. Dùng khi người dùng nói "tạp chí yêu cầu sửa lớn", "trả lời reviewer thế nào", "viết response letter", "bảng giải trình chỉnh sửa luận văn sau bảo vệ", "phản biện hiểu sai bài của em", "không đồng ý với nhận xét". Chủ động dùng khi người dùng dán nhận xét phản biện.'
---

# Trả lời phản biện

Thư trả lời phản biện quyết định bài được nhận hay không, nhiều khi hơn cả bản thân việc sửa. Trả lời đủ từng ý, lịch sự và chỉ rõ chỗ đã sửa giúp biên tập viên và hội đồng dễ đồng ý.

## Đầu vào cần hỏi

1. Toàn bộ nhận xét (tạp chí hoặc biên bản hội đồng) và quyết định (sửa nhỏ, sửa lớn).
2. Bản thảo hiện tại, hạn nộp lại, mẫu bảng giải trình của trường nếu có.
3. Với mỗi ý, người dùng định sửa gì. Claude không quyết định thay về nội dung khoa học.

## Quy trình

1. **Tách ý:** chia nhận xét thành từng điểm, đánh mã R1.1, R1.2, R2.1…
2. **Phân loại:** sửa được ngay, cần phân tích thêm, không đồng ý (có lý do khoa học), ngoài phạm vi.
3. **Kế hoạch sửa:** việc cụ thể, vị trí trong bài, người làm, hạn.
4. **Soạn trả lời** cho từng điểm theo khung dưới. Người dùng điền nội dung đã sửa thật.
5. **Kiểm tra lần cuối:** mọi điểm đều có trả lời, số trang hoặc dòng khớp bản mới.

## Khung thư trả lời

```
Kính gửi Biên tập viên / Hội đồng,
Chúng tôi cảm ơn … Dưới đây là phần trả lời từng ý. Chỗ sửa trong bản thảo được [tô màu / đánh dấu].

R1.1 Nhận xét: "<trích nguyên văn>"
Trả lời: Cảm ơn … Chúng tôi đã … (trang __, dòng __).
Nội dung sửa: "<đoạn mới>"

R1.2 Nhận xét: …
Trả lời (khi không đồng ý): Chúng tôi hiểu băn khoăn … Tuy nhiên, … vì <lý do có căn cứ>.
Chúng tôi đã bổ sung giải thích ở trang __ để làm rõ.
```

## Bảng giải trình sau bảo vệ (mẫu chung)

```
| STT | Ý kiến hội đồng | Thành viên | Nội dung đã chỉnh sửa | Vị trí | Ghi chú |
```

## Nguyên tắc

- Trả lời mọi ý, kể cả ý nhỏ. Bỏ sót là lý do phổ biến bị trả lại.
- Không đồng ý thì nói bằng lập luận và tài liệu đã kiểm, không tranh cãi cảm tính.
- Không hứa đã sửa khi chưa sửa. Không thêm phân tích hay trích dẫn không có thật để làm vừa lòng phản biện.
- Phản biện đề nghị trích bài của chính họ mà không liên quan thì có thể trao đổi với biên tập viên.

## Bước tiếp theo

→ `hocthuat-sua-van-phong-hoc-thuat` để rà phần đã sửa, hoặc `hocthuat-chuan-bi-bao-ve` nếu sắp bảo vệ lại.

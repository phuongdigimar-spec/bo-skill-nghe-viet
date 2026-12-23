---
name: phaply-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số, ngày tháng, số tiền, tỷ lệ phạt, thời hạn và mọi căn cứ pháp lý trong văn bản pháp lý đều truy được về nguồn, giả định ghi rõ, không nói theo trí nhớ. Dùng trước khi gửi hợp đồng, thư tư vấn, công văn, thư đòi nợ hay báo cáo cho lãnh đạo, hoặc khi người dùng hỏi "số này lấy ở đâu", "điều luật này có thật không", "thời hiệu bao lâu", "kiểm tra giúp có chỗ nào sai". Các skill phaply-* khác nên tự áp dụng nguyên tắc này.'
---

# Chống bịa số liệu và căn cứ

Văn bản pháp lý bị đọc kỹ bởi chính bên có lợi ích ngược với mình. Một số tiền lệch, một ngày sai hoặc một điều luật không tồn tại đủ để đối phương bác bỏ cả lập luận, và làm mất uy tín người soạn. Skill này bắt mọi chi tiết phải có nguồn.

## Phân loại từng chi tiết

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Lấy từ hợp đồng, hóa đơn, biên bản, email, văn bản người dùng đưa | `(HĐ số …, Điều 5.2)` hoặc `(biên bản đối chiếu ngày …, dòng 3)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức: `(= 450.000.000 × 0,05% × 30 ngày, theo Điều 8 HĐ)` |
| ⚠️ Giả định | Tạm dùng vì thiếu dữ liệu | Ghi `giả định`, lý do, ai cần xác nhận |
| ❌ Không nguồn | Không có trong tài liệu | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Căn cứ pháp lý

Đây là chỗ AI dễ sai nhất: có thể "nhớ" ra số hiệu, tên điều hoặc nội dung nghe rất thật nhưng không tồn tại, hoặc đã bị thay thế.

- Không tự trích số hiệu luật, nghị định, thông tư, số điều khoản, mức phạt, thời hiệu khởi kiện theo trí nhớ. Ghi `[cần tra văn bản hiện hành]`.
- Chỉ dùng căn cứ khi người dùng cung cấp văn bản, hoặc đã kiểm tra qua `phaply-kiem-tra-hieu-luc-van-ban`.
- Trích nguyên văn thì đặt trong ngoặc kép và ghi đúng điều, khoản. Diễn giải thì nói rõ là diễn giải.
- Án lệ, bản án, công văn hướng dẫn: chỉ nêu khi có bản gốc. Ghi rõ giá trị tham khảo hay bắt buộc là việc cần luật sư xác nhận.

## Mẫu ghi chú khi dùng một căn cứ

```
Căn cứ: <tên văn bản, điều, khoản>
Nguồn: <bản người dùng cung cấp / cơ sở dữ liệu chính thức / chưa có>
Hiệu lực: <còn / hết / sửa đổi / chưa kiểm tra> | Ngày kiểm tra: <ngày>
```

## Cách trả kết quả

1. Đưa lại văn bản, đánh dấu mỗi chi tiết ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách cần bổ sung, căn cứ cần tra.
3. Kiểm tra chéo: tổng tiền bằng chữ khớp bằng số, ngày ký trước ngày hiệu lực, tên các bên giống nhau ở mọi trang.
4. Nếu người dùng muốn, viết bản sạch có danh sách giả định ở cuối.

Nói "chưa chắc, cần kiểm tra" tốt hơn đưa ra một căn cứ trông chắc chắn nhưng sai.

## Bước tiếp theo

→ `phaply-kiem-tra-hieu-luc-van-ban` để tra các căn cứ còn đánh dấu cần kiểm tra, rồi quay lại skill đang dùng dở.

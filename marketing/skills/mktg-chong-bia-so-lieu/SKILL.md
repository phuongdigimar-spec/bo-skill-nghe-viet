---
name: mktg-chong-bia-so-lieu
description: Kiểm tra và gắn nguồn cho mọi con số, benchmark, trích dẫn trong bài viết, báo cáo, kế hoạch, đề xuất, slide marketing (tỷ lệ chuyển đổi, CTR, ROAS, quy mô thị trường, số khách, % tăng trưởng, lời khen của khách, thông số sản phẩm). Dùng trước khi gửi báo cáo cho sếp hoặc khách hàng agency, trước khi đăng nội dung có số liệu, hoặc khi người dùng hỏi "số này lấy ở đâu", "benchmark ngành là bao nhiêu", "soát lại số liệu giúp", "có chỗ nào bịa không". Các skill mktg-* khác nên tự áp dụng nguyên tắc này.
---

# Chống bịa số liệu

Một benchmark bịa ra có thể khiến cả kế hoạch đặt mục tiêu sai. Một con số sai trong quảng cáo có thể bị coi là thông tin gây hiểu nhầm. Skill này giúp mọi con số đều truy được về nguồn.

## Phân loại từng con số

| Loại | Ý nghĩa | Cách xử lý |
|---|---|---|
| Có nguồn | Lấy từ file, ảnh chụp dashboard, tài liệu người dùng đưa | Ghi nguồn ngắn: `(nguồn: export Ads Manager 1–31/10, cột Chi phí)` |
| Tính ra | Suy từ các số có nguồn | Ghi công thức: `(= 31.000.000 ÷ 5.000.000)` |
| Giả định | Ước lượng vì thiếu dữ liệu | Ghi rõ `giả định`, lý do, người dùng cần xác nhận gì |
| Không nguồn | Không có trong dữ liệu, không tính ra được | Xóa, hoặc thay bằng `[cần số liệu: …]` |

## Những chỗ hay bị bịa nhất trong marketing

- **Benchmark ngành** như "CTR trung bình ngành là X%", "tỷ lệ mở email chuẩn là Y%". Không đưa ra theo trí nhớ. Chỉ dùng khi có nguồn công khai cụ thể (tổ chức, năm, phạm vi khảo sát) và nói rõ benchmark đó có thể không khớp thị trường, ngành, tệp khách của người dùng. Cách tốt hơn: so với số liệu lịch sử của chính thương hiệu, hoặc ngưỡng hòa vốn.
- **Quy mô thị trường, hành vi người tiêu dùng**: "70% người Việt mua sắm qua mạng xã hội". Không có nguồn thì bỏ.
- **Kết quả case study, lời khen, số khách đã dùng**. Không tự viết review, không làm tròn lên cho đẹp.
- **Thông số và công dụng sản phẩm.** Chỉ lấy từ thông tin nhà sản xuất, hồ sơ công bố hoặc người dùng cung cấp.
- **Dự báo.** Mọi dự báo là giả định, nên trình bày theo khoảng (xấu, cơ sở, tốt), không đưa một con số duy nhất như chắc chắn.

## Quy trình

1. Đọc văn bản, bảng hoặc slide. Đánh dấu từng con số và từng câu dẫn nguồn ("theo nghiên cứu…").
2. Gắn nhãn một trong bốn loại trên.
3. Với số "Không nguồn": hỏi người dùng có nguồn không. Không có thì đề xuất câu viết lại không cần số.
4. Kiểm tra chéo: tổng các phần có khớp tổng không, % có tính đúng gốc không, kỳ so sánh có cùng độ dài không.

## Kết quả trả về

```
## Văn bản đã gắn nhãn (mỗi số kèm [Có nguồn]/[Tính ra]/[Giả định]/[Không nguồn])
## Tóm tắt: X có nguồn, Y tính ra, Z giả định, W không nguồn
## Cần người dùng bổ sung (danh sách)
## Bản sạch (nếu được yêu cầu): bỏ số không nguồn, giả định ghi chú ở cuối
```

Một con số chưa chắc thì nói thẳng là chưa chắc. Như vậy tốt hơn một con số trông chắc chắn nhưng sai.

## Bước tiếp theo

→ `mktg-soat-noi-dung-quang-cao` nếu văn bản sắp được đăng ra ngoài. → `mktg-bao-cao-hieu-qua` nếu đang hoàn thiện báo cáo.

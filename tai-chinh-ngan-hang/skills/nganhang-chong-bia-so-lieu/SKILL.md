---
name: nganhang-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số trong tờ trình, bảng tư vấn, email gửi khách đều có nguồn: lãi suất và phí lấy từ biểu phí hiện hành, thu nhập và doanh thu khách lấy từ chứng từ, ngưỡng chính sách lấy từ văn bản nội bộ, quy định chỉ nêu chung và nhắc kiểm tra hiệu lực. Dùng trước khi trình duyệt hồ sơ, gửi báo giá khoản vay cho khách, hoặc khi người dùng hỏi "số này lấy ở đâu", "lãi suất này còn đúng không", "rà lại tờ trình giúp". Các skill nganhang-* khác nên tự áp dụng.'
---

# Chống bịa số liệu và căn cứ

Trong ngân hàng, một con số sai có thể làm khoản vay được duyệt sai, hoặc khiến khách khiếu nại vì bị báo một mức lãi khác thực tế. Skill này bắt mọi số truy được về nguồn.

## Phân loại từng con số

| Loại | Ví dụ | Cách xử lý |
|---|---|---|
| ✅ Có chứng từ | Sao kê lương, BCTC, hợp đồng thuê, biểu phí đang hiệu lực | Ghi nguồn: `(sao kê TK lương T7-T12)`, `(biểu phí ngày ...)` |
| 🧮 Tính ra | Thu nhập bình quân, DTI, DSCR, kỳ trả | Ghi công thức và số đầu vào |
| ⚠️ Giả định | Lãi suất thả nổi sau ưu đãi, tăng trưởng doanh thu | Ghi `giả định`, lý do, kịch bản xấu đi |
| ❌ Không nguồn | "Lãi khoảng 7% thôi", "doanh thu chắc cỡ 5 tỷ" | Xóa hoặc thay `[cần xác nhận: ...]` |

## Những chỗ dễ sai nhất

- **Lãi suất và phí**: không nêu theo trí nhớ hay theo "thị trường". Hỏi biểu lãi suất, biểu phí đang áp dụng, ngày hiệu lực. Với lãi thả nổi, ghi rõ biên độ và lãi suất cơ sở theo hợp đồng mẫu, kèm kịch bản lãi tăng.
- **Ngưỡng chính sách** (DTI, DSCR, tỷ lệ cho vay trên tài sản, tuổi, thời hạn tối đa): là quy định nội bộ của từng đơn vị. Chỉ dùng số người dùng đưa, ghi nguồn văn bản.
- **Quy định pháp luật** về tín dụng, phòng chống rửa tiền, bảo vệ dữ liệu: chỉ nêu chung. Không tự trích số hiệu luật, thông tư nếu không chắc tuyệt đối, và luôn nhắc kiểm tra văn bản hiện hành với bộ phận pháp chế.
- **Số liệu khách tự khai**: tách riêng "khách khai" và "đã xác minh". Không cộng thu nhập khách khai chưa có chứng từ vào khả năng trả nợ.

Mẫu ghi chú khi dùng một căn cứ:

```
Căn cứ: <nội dung ngắn>
Nguồn: <văn bản / biểu phí / chứng từ người dùng cung cấp | chưa có>
Hiệu lực: <từ ngày ...> | Trạng thái: đã kiểm tra / cần kiểm tra
```

## Cách trả kết quả

1. Đưa lại văn bản hoặc bảng gốc, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: các số ⚠️ và ❌ cần bổ sung, ai cung cấp, trước hạn nào.
3. Nếu người dùng muốn, viết bản sạch: bỏ số ❌, chuyển giả định xuống cuối.

Nói "chưa có căn cứ, cần kiểm tra" tốt hơn một con số trông chắc chắn nhưng sai. Người trình và người phê duyệt chịu trách nhiệm cuối cùng về hồ sơ.

## Bước tiếp theo

→ Quay lại skill đang dùng dở để hoàn thiện số liệu. → `nganhang-to-trinh-tin-dung` nếu đang rà tờ trình trước khi trình duyệt.

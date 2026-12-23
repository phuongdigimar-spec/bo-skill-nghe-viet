---
name: baohiem-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số trong tư vấn bảo hiểm (phí, số tiền bảo hiểm, quyền lợi, giá trị hoàn lại, lãi suất minh họa, tỷ lệ bồi thường, thời gian chờ) đều có nguồn từ tài liệu chính thức, mọi giả định đều ghi rõ. Dùng trước khi gửi thư đề xuất, bảng so sánh, bài đăng, báo cáo nhóm, hoặc khi người dùng hỏi "số này lấy ở đâu", "lãi minh họa này nói với khách được không", "kiểm tra lại giúp tôi có chỗ nào sai". Các skill baohiem-* khác nên tự áp dụng.'
---

# Chống bịa số liệu

Trong bảo hiểm, con số sai không chỉ là lỗi soạn thảo. Khách ký hợp đồng dựa trên con số đó. Một mức phí nhớ nhầm, một quyền lợi "hình như có", một lãi minh họa nói như cam kết đều có thể thành khiếu nại sau này.

## Phân loại từng con số

| Loại | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Lấy từ quy tắc, điều khoản, bảng minh họa, báo giá hệ thống, hợp đồng | `(Điều khoản SP X, mục quyền lợi nằm viện)` hoặc `(bảng minh họa ngày 03/11)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức: `(= phí năm 20tr × 15 năm)` |
| ⚠️ Giả định | Ước lượng do thiếu dữ liệu: lạm phát, chi tiêu gia đình, chi phí điều trị | Ghi `giả định`, lý do, ai xác nhận |
| ❌ Không nguồn | Không có trong tài liệu | Xóa, hoặc thay bằng `[cần đối chiếu: …]` |

## Những con số không bao giờ nói theo trí nhớ

- Phí bảo hiểm: phụ thuộc tuổi, giới tính, nghề, sức khỏe, mức bảo vệ. Chỉ lấy từ hệ thống báo giá hoặc bảng minh họa.
- Lãi suất minh họa, lãi suất cam kết, giá trị hoàn lại: chỉ lấy từ bảng minh họa chính thức, luôn kèm câu "phần không đảm bảo có thể thấp hơn".
- Danh sách bệnh hiểm nghèo, thời gian chờ, mức đồng chi trả, giới hạn phụ: chỉ lấy từ quy tắc, điều khoản.
- Tỷ lệ bồi thường của doanh nghiệp, thị phần, xếp hạng: chỉ dùng khi có nguồn công bố, ghi ngày.
- Chi phí điều trị, học phí, lạm phát: là giả định, ghi rõ nguồn tham khảo hoặc con số do khách đưa.

## Quy định pháp luật

Không nêu thời hạn, mức phạt, nghĩa vụ pháp lý theo trí nhớ. Không tự trích số hiệu luật, nghị định, thông tư nếu không chắc chắn tuyệt đối. Khi dùng, ghi rõ văn bản do ai cung cấp và nhắc kiểm tra hiệu lực.

```
Quy định áp dụng: <nội dung ngắn>
Nguồn: <văn bản người dùng cung cấp / chưa có>
Trạng thái: đã kiểm tra hiệu lực / cần kiểm tra
```

## Cách trả kết quả

1. Đưa lại văn bản hoặc bảng gốc, mỗi số kèm nhãn ✅/🧮/⚠️/❌.
2. Tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung.
3. Viết bản sạch nếu người dùng muốn: bỏ số ❌, chuyển giả định xuống cuối.

Nói "em cần kiểm tra lại điều khoản rồi báo chị" tốt hơn đưa một con số trông chắc chắn nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. → `baohiem-thu-de-xuat` nếu đang hoàn thiện bản đề xuất gửi khách.

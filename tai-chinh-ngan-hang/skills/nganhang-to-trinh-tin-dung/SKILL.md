---
name: nganhang-to-trinh-tin-dung
description: 'Soạn tờ trình hoặc báo cáo đề xuất cấp tín dụng theo khung chuẩn: thông tin khách, phương án vay, phân tích khả năng trả nợ, tài sản bảo đảm, đánh giá rủi ro và biện pháp giảm thiểu, đề xuất điều kiện. Rà lại tờ trình có sẵn để tìm chỗ thiếu căn cứ, mâu thuẫn số liệu. Dùng khi người dùng nói "viết tờ trình cho khách này", "tóm tắt hồ sơ trình sếp duyệt", "rà tờ trình giúp", "cấp phê duyệt hỏi lại rủi ro, trả lời sao", "viết phần nhận xét đề xuất".'
---

# Tờ trình tín dụng

Tờ trình là tài liệu cấp phê duyệt dựa vào để quyết định. Viết rõ, đủ căn cứ và nói thẳng rủi ro giúp hồ sơ đi nhanh hơn, và bảo vệ chính người trình.

## Đầu vào

- Mẫu tờ trình của đơn vị (nếu có thì dùng đúng mẫu, khung dưới chỉ để bổ sung).
- Kết quả từ `nganhang-tiep-nhan-nhu-cau-vay`, `nganhang-tham-dinh-thu-nhap-ca-nhan` hoặc `nganhang-phan-tich-tai-chinh-doanh-nghiep`, `nganhang-tai-san-bao-dam`, `nganhang-lich-tra-no`.
- Kết quả tra cứu thông tin tín dụng (đã che dữ liệu nhạy cảm không cần).
- Chính sách, thẩm quyền phê duyệt áp dụng.

## Khung tờ trình

```markdown
# Tờ trình cấp tín dụng: <mã KH>
## 1. Tóm tắt đề xuất
Sản phẩm | Số tiền | Thời hạn | Lãi suất (theo biểu ... ) | Phương thức trả | TSBĐ | Thẩm quyền
## 2. Thông tin khách hàng
Pháp lý, nghề nghiệp/ngành nghề, quan hệ tín dụng hiện tại, lịch sử trả nợ
## 3. Phương án vay
Mục đích, tổng nhu cầu, vốn tự có, chứng từ mục đích
## 4. Khả năng trả nợ
Nguồn trả nợ đã xác minh, DTI hoặc DSCR so với ngưỡng nội bộ (nguồn), kịch bản lãi tăng
## 5. Tài sản bảo đảm
Mô tả, pháp lý, giá trị định giá, tỷ lệ cho vay
## 6. Rủi ro và biện pháp giảm thiểu
| Rủi ro | Mức độ | Biện pháp |
## 7. Ngoại lệ chính sách (nếu có)
Điểm nào chưa đáp ứng, lý do đề xuất, cấp có thẩm quyền chấp thuận ngoại lệ
## 8. Đề xuất và điều kiện
Điều kiện trước giải ngân, điều kiện sau giải ngân, cam kết giám sát
```

## Khi rà tờ trình có sẵn

1. Mỗi số đều có nguồn, khớp giữa các mục (số tiền ở mục 1 và mục 4 phải bằng nhau).
2. Rủi ro được nêu đủ, không chỉ liệt kê điểm mạnh.
3. Ngoại lệ chính sách được ghi rõ, không giấu trong phần nhận xét.
4. Câu chữ không dùng từ cảm tính kiểu "khách rất uy tín" mà không có dữ kiện.

Trả về bảng: mục, vấn đề, đề xuất sửa.

## Nguyên tắc

- Claude soạn nháp. Người trình kiểm tra và chịu trách nhiệm nội dung, cấp phê duyệt quyết định.
- Không làm đẹp số liệu để qua ngưỡng. Nếu chưa đạt, ghi rõ và đề xuất phương án điều chỉnh.
- Áp dụng `nganhang-chong-bia-so-lieu` trước khi gửi.

## Bước tiếp theo

→ `nganhang-giam-sat-sau-giai-ngan` để lập kế hoạch giám sát ngay khi khoản vay được duyệt.

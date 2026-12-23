---
name: nganhang-phan-tich-tai-chinh-doanh-nghiep
description: 'Phân tích báo cáo tài chính khách doanh nghiệp phục vụ thẩm định tín dụng: cơ cấu tài sản nguồn vốn, khả năng thanh toán, vòng quay vốn lưu động, hiệu quả hoạt động, đòn bẩy, dòng tiền dùng trả nợ, nhu cầu vốn lưu động, điểm bất thường. Dùng khi người dùng gửi BCTC và nói "phân tích tài chính khách này", "tính nhu cầu vốn lưu động", "doanh nghiệp vay 10 tỷ có trả nổi không", "dòng tiền trả nợ lấy số nào", "BCTC này có gì đáng ngờ", "so sánh 3 năm".'
---

# Phân tích tài chính doanh nghiệp

Tờ trình tốt không chỉ chép số từ BCTC, mà giải thích doanh nghiệp kiếm tiền thế nào và lấy gì trả nợ. Skill này đưa ra khung phân tích có số liệu dẫn nguồn.

## Đầu vào

- BCTC ít nhất 2 đến 3 kỳ gần nhất (có kiểm toán hay không, ghi rõ), báo cáo nội bộ kỳ gần nhất, tờ khai thuế.
- Chi tiết công nợ phải thu, phải trả, hàng tồn kho, dư nợ vay các tổ chức.
- Phương án vay: số tiền, mục đích, thời hạn.
- Các ngưỡng chỉ tiêu theo chính sách nội bộ, nếu có.

## Các nhóm chỉ tiêu

| Nhóm | Chỉ tiêu | Công thức |
|---|---|---|
| Thanh toán | Hệ số thanh toán hiện hành, nhanh | TS ngắn hạn ÷ Nợ ngắn hạn; (TSNH − Tồn kho) ÷ Nợ NH |
| Hoạt động | Số ngày phải thu, tồn kho, phải trả | Phải thu BQ ÷ Doanh thu × 365; Tồn kho BQ ÷ Giá vốn × 365; Phải trả BQ ÷ Giá vốn × 365 |
| Hiệu quả | Biên lãi gộp, biên lợi nhuận ròng, ROE | LN gộp ÷ DT; LNST ÷ DT; LNST ÷ VCSH BQ |
| Đòn bẩy | Nợ vay trên vốn chủ, nợ vay trên EBITDA | Nợ vay ÷ VCSH; Nợ vay ÷ EBITDA |
| Trả nợ | Dòng tiền trả nợ, DSCR | Theo định nghĩa nội bộ (ví dụ LNST + khấu hao + lãi vay); DSCR tính ở `nganhang-lich-tra-no` |

Nhu cầu vốn lưu động (cách phổ biến, đối chiếu phương pháp nội bộ): giá vốn và chi phí kế hoạch ÷ số vòng quay vốn lưu động, trừ vốn tự có và nguồn khác tham gia.

## Quy trình

1. Nhập số từ BCTC thành bảng nhiều năm, ghi nguồn từng dòng (xem `nganhang-chong-bia-so-lieu`).
2. Tính chỉ tiêu, so qua các năm, giải thích nguyên nhân thay đổi lớn.
3. Tìm điểm bất thường: doanh thu tăng mạnh nhưng dòng tiền kinh doanh âm kéo dài; phải thu hoặc tồn kho tăng nhanh hơn doanh thu; lợi nhuận khớp sát tròn số; khoản phải thu lớn từ bên liên quan.
4. Viết nhận xét: điểm mạnh, rủi ro, câu hỏi cần hỏi doanh nghiệp.

## Khung kết quả

```markdown
# Phân tích tài chính: <mã KH>, kỳ ...
## Bảng số liệu chính (nguồn: BCTC ...)
## Chỉ tiêu và so sánh các năm
## Dòng tiền trả nợ dự kiến (giả định ghi rõ)
## Điểm mạnh / Rủi ro / Câu hỏi cần làm rõ
```

## Nguyên tắc

- Không tự dự phóng doanh thu tăng trưởng mà không ghi giả định và kịch bản xấu.
- So sánh với "trung bình ngành" chỉ khi người dùng có nguồn số liệu ngành.
- Kết luận cấp tín dụng thuộc cấp có thẩm quyền.

## Bước tiếp theo

→ `nganhang-tai-san-bao-dam` nếu khoản vay có tài sản, sau đó `nganhang-lich-tra-no` để tính DSCR.

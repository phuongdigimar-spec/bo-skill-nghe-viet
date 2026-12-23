---
name: nganhang-tham-dinh-thu-nhap-ca-nhan
description: 'Thẩm định thu nhập và nghĩa vụ nợ của khách cá nhân, hộ kinh doanh: đọc sao kê lương, hợp đồng lao động, thu nhập cho thuê, doanh thu hộ kinh doanh, tách thu nhập ổn định với thu nhập không đều, đối chiếu chứng từ, tính thu nhập dùng để trả nợ. Dùng khi người dùng gửi sao kê và hỏi "thu nhập thực của khách bao nhiêu", "lương thưởng không đều thì tính sao", "hộ kinh doanh không có sổ sách thẩm định thế nào", "sao kê này có gì bất thường", "khách có vợ chồng cùng trả nợ".'
---

# Thẩm định thu nhập cá nhân

Khả năng trả nợ của khách cá nhân phụ thuộc vào thu nhập thật và ổn định, không phải số khách khai. Skill này giúp tính thu nhập có căn cứ để đưa vào DTI.

## Đầu vào

- Sao kê tài khoản nhận lương hoặc thu nhập, số tháng theo chính sách nội bộ. Nhắc che số tài khoản và thông tin đối ứng không cần (xem `nganhang-bao-mat-du-lieu-khach-hang`).
- Hợp đồng lao động, xác nhận lương, hợp đồng cho thuê, sổ sách hoặc tờ khai thuế hộ kinh doanh.
- Danh sách nghĩa vụ nợ hiện tại: khoản vay, hạn mức thẻ, bảo lãnh.
- Cách đơn vị quy đổi thu nhập: tỷ lệ tính cho thu nhập không đều, thu nhập cho thuê, hạn mức thẻ quy ra nghĩa vụ tháng. Chỉ dùng tỷ lệ người dùng đưa.

## Quy trình

1. **Lập bảng thu nhập theo tháng** từ chứng từ, tách: lương cố định, thưởng/hoa hồng, cho thuê, kinh doanh, khác.
2. **Xác định thu nhập ổn định**: lấy số bình quân hoặc số thấp hơn theo chính sách nội bộ. Thu nhập không đều áp tỷ lệ quy đổi nội bộ.
3. **Đối chiếu chéo**: lương trên hợp đồng so với sao kê; tên đơn vị trả lương; doanh thu hộ kinh doanh so với dòng tiền thực về tài khoản.
4. **Ghi nhận bất thường**: khoản lớn vào rồi ra ngay, lương vào bằng tiền mặt nộp tay đều đặn, số tròn lặp lại bất thường. Ghi khách quan để hỏi lại khách, không tự kết luận.
5. **Tính nghĩa vụ nợ tháng hiện tại** và chuyển sang `nganhang-lich-tra-no` để tính DTI.

## Khung kết quả

```markdown
# Thẩm định thu nhập: <mã KH>
| Nguồn | Chứng từ | BQ tháng | Tỷ lệ tính (nguồn) | Tính vào trả nợ |
|---|---|---|---|---|
| Lương cố định | Sao kê T.. đến T.. | | 100% | |
| Thưởng/hoa hồng | | | [tỷ lệ nội bộ] | |
| Cho thuê | HĐ thuê ... | | [tỷ lệ nội bộ] | |
| **Tổng thu nhập dùng trả nợ** | | | | |

Nghĩa vụ nợ hiện tại/tháng: ... (nguồn: khách khai / tra cứu tín dụng)
Điểm bất thường cần hỏi lại: ...
Nhận xét: ổn định / biến động / cần bổ sung
```

## Nguyên tắc

- Thu nhập khách khai chưa có chứng từ không cộng vào khả năng trả nợ, chỉ ghi để tham khảo.
- Người đồng trả nợ phải có hồ sơ thu nhập và đồng ý riêng.
- Dấu hiệu hồ sơ giả hoặc dòng tiền đáng ngờ: chuyển `nganhang-tuan-thu-tu-van-va-aml`.
- Kết luận thẩm định thuộc người thẩm định và cấp phê duyệt.

## Bước tiếp theo

→ `nganhang-lich-tra-no` để tính DTI với khoản vay đề nghị.

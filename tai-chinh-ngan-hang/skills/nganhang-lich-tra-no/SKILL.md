---
name: nganhang-lich-tra-no
description: 'Lập lịch trả nợ theo phương pháp gốc đều (dư nợ giảm dần) hoặc niên kim (trả đều mỗi kỳ), tính tổng lãi, số trả kỳ đầu cao nhất, rồi tính chỉ số khả năng trả nợ: tỷ lệ nợ trên thu nhập (DTI) cho khách cá nhân và DSCR cho khách doanh nghiệp, so với ngưỡng chính sách nội bộ người dùng nhập. Kèm script Python. Dùng khi người dùng hỏi "vay 1 tỷ 20 năm mỗi tháng trả bao nhiêu", "gốc đều hay trả đều lợi hơn", "khách lương 30 triệu vay được bao nhiêu", "tính DSCR cho phương án", "lập bảng trả nợ gửi khách".'
---

# Lịch trả nợ và khả năng trả nợ

Khách hay chỉ nhìn số trả tháng đầu tiên hoặc lãi suất ưu đãi. Với gốc đều, tháng đầu là tháng nặng nhất. Với lãi thả nổi, số trả có thể tăng sau ưu đãi. Skill này cho khách và người thẩm định thấy toàn cảnh.

## Bước 1: Hỏi đầu vào

| Thông tin | Ghi chú |
|---|---|
| Số tiền vay, thời hạn, kỳ trả (tháng/quý) | Theo phương án khách đề nghị |
| Lãi suất %/năm | Lấy từ biểu lãi suất hiện hành. Nếu ưu đãi rồi thả nổi, hỏi cả lãi giả định sau ưu đãi (xem `nganhang-chong-bia-so-lieu`) |
| Phương pháp | Gốc đều hay niên kim, theo sản phẩm |
| Thu nhập tháng đã xác minh, nợ khác/tháng | Để tính DTI, lấy từ `nganhang-tham-dinh-thu-nhap-ca-nhan` |
| Dòng tiền trả nợ năm, nghĩa vụ nợ khác năm | Để tính DSCR, lấy từ `nganhang-phan-tich-tai-chinh-doanh-nghiep` |
| Ngưỡng DTI, DSCR | Của chính sách nội bộ. Không tự đặt |

## Bước 2: Tính bằng script

```bash
python scripts/lich_tra_no.py --mau
python scripts/lich_tra_no.py --so-tien 100000000 --lai-nam 12 --so-ky 12 --phuong-phap nien-kim
python scripts/lich_tra_no.py --so-tien 1500000000 --lai-nam 9.5 --so-ky 240 --phuong-phap goc-deu --thu-nhap-thang 45000000 --no-khac-thang 3000000 --nguong-dti 50 --an-bang
```

Thêm `--csv lich.csv` để xuất bảng gửi khách, `--json` để lấy kết quả máy đọc. Script tính lãi theo kỳ (dư nợ × lãi năm ÷ số kỳ/năm). Hệ thống ngân hàng thường tính theo số ngày thực tế nên có thể lệch nhẹ. Nói rõ với khách đây là bảng minh họa.

Công thức để tự kiểm tra:

```
Niên kim: Trả mỗi kỳ = P × r ÷ (1 − (1 + r)^−n), r = lãi năm ÷ số kỳ/năm
Gốc đều: Gốc mỗi kỳ = P ÷ n; Lãi kỳ k = dư nợ đầu kỳ k × r
DTI = (trả nợ cao nhất/tháng của khoản mới + nợ khác/tháng) ÷ thu nhập tháng
DSCR = dòng tiền dùng trả nợ năm ÷ (gốc + lãi năm đầu khoản mới + nghĩa vụ nợ khác năm)
```

Ví dụ kiểm tra: 100 triệu, 12%/năm, 12 kỳ niên kim thì trả khoảng 8.884.879đ/tháng.

## Bước 3: Trình bày

1. Bảng tóm tắt: trả kỳ đầu, kỳ cuối, tổng lãi, tổng phải trả, cho cả hai phương pháp nếu khách đang phân vân.
2. DTI hoặc DSCR, so với ngưỡng nội bộ, ghi nguồn ngưỡng.
3. **Kịch bản lãi tăng**: chạy lại với lãi cao hơn 2 đến 3 điểm % (hoặc mức người dùng chọn) để thấy số trả và DTI mới.
4. Nếu vượt ngưỡng: các hướng như giảm số tiền vay, kéo dài thời hạn trong giới hạn sản phẩm, bổ sung người đồng trả nợ. Không gợi ý khai tăng thu nhập.

## Nguyên tắc

- Chỉ số đạt ngưỡng chưa có nghĩa là được duyệt. Quyết định thuộc cấp có thẩm quyền.
- Không dùng thu nhập khách khai chưa xác minh để làm đẹp DTI.

## Bước tiếp theo

→ `nganhang-to-trinh-tin-dung` để đưa kết quả vào tờ trình, hoặc `nganhang-kich-ban-tu-van-khach` để giải thích bảng trả nợ cho khách.

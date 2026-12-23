---
name: ketoan-khoa-so-cuoi-thang
description: 'Checklist khóa sổ cuối tháng, cuối quý, cuối năm cho doanh nghiệp nhỏ: chốt chứng từ, đối chiếu tiền và công nợ, kiểm tra kho, phân bổ chi phí trả trước và công cụ dụng cụ, khấu hao, trích trước, lương, kết chuyển doanh thu chi phí, kiểm tra bảng cân đối số phát sinh, khóa kỳ trên phần mềm. Dùng khi người dùng nói "cuối tháng cần làm gì", "khóa sổ tháng này", "checklist đóng sổ", "chuẩn bị lên báo cáo tài chính cuối năm", "sổ chưa cân, kiểm tra giúp".'
---

# Khóa sổ cuối tháng

Khóa sổ đều đặn mỗi tháng giúp số liệu luôn sạch, cuối năm lên báo cáo tài chính nhanh và ít sai. Skill này đưa checklist theo thứ tự, kèm kiểm tra chéo để biết sổ đã sẵn sàng chưa.

## Đầu vào cần hỏi

1. Kỳ cần khóa, phần mềm kế toán đang dùng, chế độ kế toán (từ `ho-so-don-vi.md`).
2. Bảng cân đối số phát sinh kỳ này và kỳ trước.
3. Những việc đã làm trong kỳ, những việc còn tồn.

## Checklist theo thứ tự

| # | Việc | Kiểm tra hoàn thành | Skill hỗ trợ |
|---|---|---|---|
| 1 | Chốt chứng từ: hóa đơn bán ra, mua vào, phiếu thu chi, phiếu nhập xuất | Không còn chứng từ của kỳ nằm ngoài sổ | `ketoan-soat-hoa-don-dau-vao` |
| 2 | Đối chiếu tiền mặt (biên bản kiểm quỹ) và tiền gửi | Số dư khớp, chênh lệch có giải thích | `ketoan-doi-chieu-ngan-hang` |
| 3 | Đối chiếu công nợ 131, 331, tạm ứng | Chi tiết khớp tổng hợp | `ketoan-doi-chieu-cong-no` |
| 4 | Kho: nhập xuất tồn, tính giá xuất kho | Tồn kho không âm, khớp thẻ kho | `ketoan-kiem-ke-kho` |
| 5 | Lương, bảo hiểm, thuế TNCN của kỳ | Đã ghi nhận đủ | `ketoan-tinh-luong-bao-hiem` |
| 6 | Khấu hao tài sản cố định, phân bổ công cụ dụng cụ, chi phí trả trước | Bảng phân bổ khớp sổ | `ketoan-tai-san-khau-hao` |
| 7 | Trích trước chi phí đã phát sinh chưa có hóa đơn (nếu chính sách đơn vị cho phép) | Có căn cứ | `ketoan-goi-y-hach-toan` |
| 8 | Thuế GTGT: kết chuyển đầu vào, đầu ra | Khớp số nháp tờ khai | `ketoan-chuan-bi-to-khai` |
| 9 | Kết chuyển doanh thu, chi phí, xác định kết quả | Tài khoản loại doanh thu, chi phí không còn số dư | |
| 10 | Kiểm tra bảng cân đối số phát sinh, lên báo cáo nội bộ | Các kiểm tra chéo dưới đây đạt | `ketoan-doc-bao-cao-tai-chinh` |
| 11 | Khóa kỳ trên phần mềm, lưu bản sao dữ liệu | Đã khóa, có bản sao | |

## Kiểm tra chéo

- Tổng phát sinh Nợ bằng tổng phát sinh Có. Tổng dư Nợ bằng tổng dư Có.
- Tài khoản thường chỉ có một bên số dư mà bị dư ngược (ví dụ tiền mặt dư Có, hàng tồn kho âm).
- Số dư đầu kỳ này bằng số dư cuối kỳ trước.
- Biến động lớn bất thường so với kỳ trước có giải thích.

Số hiệu tài khoản trong bảng là ví dụ phổ biến. Đối chiếu với hệ thống tài khoản của chế độ đơn vị áp dụng.

## Khung kết quả

```
# Khóa sổ <kỳ> - <đơn vị>
## Trạng thái: sẵn sàng khóa / còn vướng
## Checklist (đã xong / chưa / không áp dụng)
## Kết quả kiểm tra chéo
## Vướng mắc: việc, người xử lý, hạn
## Bút toán cuối kỳ gợi ý (chờ duyệt)
```

## Nguyên tắc

- Không đề xuất bút toán "cân sổ" không có chứng từ. Chênh lệch chưa rõ thì treo lại và ghi chú.
- Sau khi khóa kỳ, sửa số kỳ cũ cần người phụ trách kế toán đồng ý và để lại dấu vết.
- Cuối năm thêm kiểm kê quỹ, kho, tài sản, đối chiếu công nợ có xác nhận.

## Bước tiếp theo

→ `ketoan-doc-bao-cao-tai-chinh` để trình bày số cho chủ doanh nghiệp. → `ketoan-ngan-sach-thuc-te` để so với kế hoạch.

---
name: nganhang-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Tài chính - Ngân hàng, dùng cho chuyên viên quan hệ khách hàng (RM), thẩm định tín dụng, tư vấn tài chính cá nhân tại ngân hàng hoặc công ty tài chính. Dùng khi người dùng nói chung chung như "giúp tôi làm hồ sơ vay", "tháng này chỉ tiêu dư nợ cao quá", "khách muốn vay mua nhà, bắt đầu từ đâu", "nên làm gì trước", hoặc chưa rõ nên gọi skill nào. Skill hỏi bối cảnh đơn vị một lần, lưu hồ sơ, rồi chỉ ra chuỗi skill nganhang-* phù hợp theo đúng thứ tự.'
---

# Bắt đầu: hồ sơ đơn vị và chọn luồng việc

Mỗi ngân hàng, công ty tài chính có sản phẩm, chính sách tín dụng và quy trình phê duyệt riêng. Skill này ghi lại bối cảnh đó một lần để các skill sau không hỏi lại và không tự đặt ra chính sách.

## Bước 1: Lập hoặc đọc hồ sơ đơn vị

Tìm file `ho-so-don-vi.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thiếu thì để "chưa rõ":

1. Loại đơn vị (ngân hàng, công ty tài chính tiêu dùng, chi nhánh/phòng giao dịch) và vai trò người dùng (RM cá nhân, RM doanh nghiệp, thẩm định, tư vấn).
2. Nhóm sản phẩm đang bán: vay mua nhà, vay tiêu dùng, thẻ tín dụng, vay SXKD, tiết kiệm, bảo hiểm liên kết…
3. Chính sách nội bộ đang áp dụng: ngưỡng DTI, DSCR, tỷ lệ cho vay trên tài sản bảo đảm, thẩm quyền phê duyệt. Chỉ ghi số người dùng đưa.
4. Mẫu tờ trình, danh mục hồ sơ, phần mềm nội bộ đang dùng (nếu có).
5. Quy trình báo cáo giao dịch đáng ngờ nội bộ: báo cho ai, qua kênh nào.
6. Giọng văn với khách, xưng hô, những điều không được nói.

```markdown
# Hồ sơ đơn vị: <tên>
- Loại đơn vị / vai trò:
- Sản phẩm chính:
- Chính sách nội bộ (DTI, DSCR, LTV, thẩm quyền): <số + nguồn>
- Mẫu biểu đang dùng:
- Đầu mối tuân thủ / AML nội bộ:
- Giọng văn & điều cần tránh:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Khách cá nhân muốn vay | `nganhang-tiep-nhan-nhu-cau-vay` → `nganhang-danh-muc-ho-so-vay` → `nganhang-tham-dinh-thu-nhap-ca-nhan` → `nganhang-lich-tra-no` → `nganhang-to-trinh-tin-dung` |
| Khách doanh nghiệp vay vốn | `nganhang-tiep-nhan-nhu-cau-vay` → `nganhang-phan-tich-tai-chinh-doanh-nghiep` → `nganhang-tai-san-bao-dam` → `nganhang-lich-tra-no` → `nganhang-to-trinh-tin-dung` |
| Tư vấn tài chính cá nhân | `nganhang-ke-hoach-tai-chinh-ca-nhan` → `nganhang-so-sanh-san-pham` → `nganhang-kich-ban-tu-van-khach` |
| Sau giải ngân | `nganhang-giam-sat-sau-giai-ngan` → `nganhang-nhac-no-qua-han` |
| Chăm sóc và phát triển khách | `nganhang-cham-soc-danh-muc-khach-hang` → `nganhang-bao-cao-kinh-doanh-rm` |
| Khách phàn nàn | `nganhang-xu-ly-khieu-nai` |

Ba skill nền chạy ngầm trong mọi việc:
- `nganhang-chong-bia-so-lieu`: lãi suất, phí, số liệu tài chính khách đều có nguồn.
- `nganhang-bao-mat-du-lieu-khach-hang`: che CCCD, số tài khoản, sao kê trước khi chia sẻ.
- `nganhang-tuan-thu-tu-van-va-aml`: tư vấn đúng thẩm quyền, nhận diện dấu hiệu rửa tiền và báo cáo nội bộ.

## Nguyên tắc chung cho mọi skill nganhang-*

- **Không bịa lãi suất, phí, ngưỡng chính sách.** Lấy từ biểu phí và chính sách người dùng đưa.
- **Claude soạn và tính, con người quyết định.** Cấp tín dụng, phê duyệt, báo cáo đáng ngờ do người có thẩm quyền làm.
- **Trung thực với khách.** Nói rõ chi phí, rủi ro, điều kiện. Không ép bán sản phẩm kèm.
- **Kết thúc bằng "Bước tiếp theo".**

## Bước tiếp theo

→ `nganhang-tiep-nhan-nhu-cau-vay` nếu đang có khách cần vay, hoặc `nganhang-ke-hoach-tai-chinh-ca-nhan` nếu khách cần tư vấn tổng thể.

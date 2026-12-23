---
name: ketoan-chuan-bi-to-khai
description: 'Chuẩn bị và rà số liệu cho tờ khai thuế GTGT, thuế TNCN (khấu trừ từ tiền lương, tiền công), thuế TNDN tạm tính và quyết toán: gom số từ sổ sách, đối chiếu chéo doanh thu với hóa đơn, thuế đầu vào với bảng kê, lương với bảng lương, lập bảng chỉ tiêu nháp trước khi nhập vào phần mềm khai thuế. Dùng khi người dùng nói "chuẩn bị số khai thuế quý này", "tờ khai GTGT tháng này lên số thế nào", "quyết toán TNCN cuối năm", "tạm tính thuế TNDN", "sao doanh thu tờ khai lệch sổ".'
---

# Chuẩn bị số liệu tờ khai thuế

Tờ khai sai thì phải khai bổ sung, có thể bị phạt và tính tiền chậm nộp. Phần lớn sai sót đến từ số liệu chưa đối chiếu chéo. Skill này lập bảng số nháp có nguồn, để người khai nhập vào phần mềm khai thuế và tự chịu trách nhiệm ký nộp.

## Đầu vào cần hỏi

1. Loại tờ khai, kỳ khai (tháng/quý/năm), đọc phương pháp thuế GTGT trong `ho-so-don-vi.md`.
2. Mẫu tờ khai đang dùng trên phần mềm khai thuế (tên mẫu, phiên bản). Các chỉ tiêu theo đúng mẫu đó, không theo trí nhớ, vì mẫu biểu có thể thay đổi.
3. Số liệu: bảng kê hóa đơn bán ra, mua vào, sổ cái doanh thu, chi phí, bảng lương, số thuế kỳ trước còn được khấu trừ chuyển sang.
4. Thuế suất, tỷ lệ, mức giảm trừ đang áp dụng. **Người dùng xác nhận theo văn bản hiện hành**, kể cả các chính sách giảm thuế có thời hạn.

## Đối chiếu chéo trước khi điền

| Tờ khai | Đối chiếu |
|---|---|
| GTGT | Doanh thu bán ra theo hóa đơn ↔ doanh thu trên sổ. Thuế đầu vào đề nghị khấu trừ ↔ hóa đơn đã soát (`ketoan-soat-hoa-don-dau-vao`). Số còn được khấu trừ kỳ trước ↔ tờ khai kỳ trước |
| TNCN | Tổng thu nhập chịu thuế, số người, số thuế đã khấu trừ ↔ bảng lương từng tháng. Người phụ thuộc đã đăng ký đủ hồ sơ |
| TNDN tạm tính | Doanh thu, chi phí lũy kế ↔ sổ sách. Ước tính chi phí không được trừ (`ketoan-chi-phi-duoc-tru`) |
| TNDN quyết toán | Lợi nhuận kế toán ↔ báo cáo tài chính. Các khoản điều chỉnh tăng giảm có giải thích. Số đã tạm nộp trong năm |

## Khung kết quả

```
# Số liệu nháp tờ khai <loại> kỳ <…>
Mẫu tờ khai: <tên mẫu người dùng cung cấp>
| Chỉ tiêu (theo mẫu) | Số tiền | Nguồn / công thức | Ghi chú |
|---|---|---|---|
| … | … | (sổ cái 511 tháng 10) | … |
## Đối chiếu chéo: khớp / lệch (giải thích từng khoản lệch)
## Thuế phải nộp hoặc còn được khấu trừ chuyển kỳ sau
## Quy định đã dùng: nội dung, nguồn, hiệu lực (theo ketoan-chong-bia-so-lieu)
## Việc còn thiếu trước khi nộp
```

## Kiểm tra cuối trước khi nộp

- Kỳ khai, loại tờ khai (lần đầu hay bổ sung) đúng.
- Các phụ lục đi kèm đầy đủ theo mẫu.
- Tổng các chỉ tiêu tự cộng của phần mềm khớp bảng nháp.
- Hạn nộp còn bao lâu (xem `ketoan-lich-han-nop`).

## Nguyên tắc

- Không tự điền thuế suất, tỷ lệ hay mức giảm trừ nếu người dùng chưa xác nhận. Ghi `[cần xác nhận]`.
- Không thay người khai bấm nộp hay ký số. Người ký tờ khai chịu trách nhiệm về số liệu.
- Phát hiện sai ở kỳ đã nộp thì báo người dùng và gợi ý xem quy định về khai bổ sung, không tự xử lý.

## Bước tiếp theo

→ `ketoan-lich-han-nop` để chốt hạn nộp tờ khai và nộp tiền. → `ketoan-giai-trinh-co-quan-thue` nếu sau khi nộp nhận được yêu cầu giải trình.

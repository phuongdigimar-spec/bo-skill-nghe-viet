---
name: xnk-xuat-xu-co
description: 'Hỗ trợ xác định xuất xứ hàng hóa và làm việc với C/O (giấy chứng nhận xuất xứ) hoặc chứng từ tự chứng nhận xuất xứ để hưởng thuế ưu đãi theo hiệp định thương mại. Lập bảng kiểm tra tiêu chí xuất xứ, đối chiếu C/O với invoice và vận đơn, liệt kê lỗi hay gặp. Dùng khi người dùng hỏi "hàng này được hưởng ưu đãi hiệp định nào", "C/O form gì", "C/O ghi sai có bị bác không", "làm C/O cho hàng xuất", "hàng gia công có đạt xuất xứ Việt Nam không", "NCC gửi C/O nháp kiểm tra giúp".'
---

# Xuất xứ và C/O

Thuế ưu đãi theo hiệp định có thể chênh rất lớn so với thuế thông thường. Nhưng ưu đãi chỉ được áp khi hàng đạt quy tắc xuất xứ và chứng từ xuất xứ hợp lệ. C/O sai một chi tiết nhỏ có thể bị từ chối ưu đãi.

## Đầu vào cần hỏi

- Mã HS đã chốt (từ `xnk-tra-cuu-ma-hs`). Quy tắc xuất xứ gắn theo mã HS.
- Nước xuất khẩu, nước nhập khẩu, hiệp định dự định áp dụng.
- Với hàng xuất từ Việt Nam: danh sách nguyên liệu, mã HS và xuất xứ từng nguyên liệu, giá trị, công đoạn sản xuất làm tại Việt Nam.
- Với hàng nhập: C/O nháp hoặc bản chính, invoice, vận đơn, lộ trình vận chuyển (có quá cảnh hay chuyển tải không).

## Quy trình

1. **Xác định hiệp định có thể áp dụng** giữa hai nước. Người dùng tra danh sách hiệp định và biểu thuế ưu đãi hiện hành, đúng năm.
2. **Tra quy tắc xuất xứ cụ thể mặt hàng** trong phụ lục của hiệp định: xuất xứ thuần túy, chuyển đổi mã số, hàm lượng giá trị khu vực, công đoạn gia công cụ thể. Claude không nêu tỷ lệ hay tiêu chí theo trí nhớ.
3. **Kiểm tra hàng có đạt** bằng bảng dưới, với hàng xuất.
4. **Kiểm tra chứng từ xuất xứ** với hàng nhập.
5. **Ghi kết luận sơ bộ** và điểm cần người có chuyên môn hoặc cơ quan cấp C/O xác nhận.

## Bảng kiểm tra tiêu chí (hàng xuất)

| Nguyên liệu | Mã HS | Xuất xứ | Trị giá | Có chứng từ chứng minh không | Đạt chuyển đổi mã số không |
|---|---|---|---|---|---|
| ... | [cần tra] | ... | ... | ... | ... |

Tiêu chí áp dụng: `[ghi theo phụ lục hiệp định, người dùng cung cấp]`
Công thức hàm lượng giá trị (nếu dùng): `[theo hiệp định]`. Kết quả tính: ...

## Checklist đối chiếu C/O (hàng nhập)

```
[ ] Đúng mẫu C/O hoặc đúng hình thức tự chứng nhận của hiệp định
[ ] Tên, địa chỉ người xuất khẩu và người nhập khẩu khớp hợp đồng, invoice
[ ] Mô tả hàng, mã HS, số lượng, trọng lượng khớp invoice và packing list
[ ] Số và ngày invoice ghi trên C/O đúng
[ ] Tiêu chí xuất xứ ghi đúng ô, đúng cách ghi
[ ] Cảng xếp, phương tiện vận chuyển khớp vận đơn
[ ] Có quá cảnh, chuyển tải: đủ điều kiện vận chuyển trực tiếp theo hiệp định
[ ] Chữ ký, con dấu, ngày cấp; C/O cấp sau có ghi chú đúng quy định
[ ] Thời hạn nộp C/O cho hải quan: [cần tra quy định hiện hành]
```

Lỗi nào phát hiện thì ghi rõ và soạn email đề nghị NCC sửa trước khi hàng về.

## Không làm

- Không khẳng định hàng đạt xuất xứ khi chưa đối chiếu quy tắc cụ thể.
- Không giúp ghi xuất xứ theo nơi trung chuyển hoặc nơi đóng gói lại để hưởng ưu đãi.
- Không nêu thuế suất ưu đãi theo trí nhớ.

## Bước tiếp theo

→ `xnk-landed-cost` để so landed cost có và không có ưu đãi. → `xnk-email-doi-tac` để gửi NCC yêu cầu sửa C/O.

---
name: xnk-luu-tru-ho-so
description: 'Sắp xếp và lưu trữ hồ sơ xuất nhập khẩu theo từng lô để tra cứu nhanh và sẵn sàng khi cơ quan hải quan kiểm tra sau thông quan hoặc khi kiểm toán: cấu trúc thư mục, cách đặt tên file, danh mục chứng từ bắt buộc, phân quyền, thời hạn lưu. Dùng khi người dùng nói "sắp xếp lại hồ sơ hải quan", "chuẩn bị hồ sơ cho đợt kiểm tra sau thông quan", "lưu chứng từ thế nào cho dễ tìm", "lô năm ngoái thiếu giấy gì", "đặt tên file chứng từ", "lập danh mục hồ sơ một lô hàng".'
---

# Lưu trữ hồ sơ xuất nhập khẩu

Hồ sơ của một lô hàng có thể bị cơ quan hải quan yêu cầu xuất trình nhiều năm sau khi thông quan. Thiếu chứng từ chứng minh trị giá, xuất xứ hay mục đích sử dụng có thể dẫn tới truy thu. Lưu đúng ngay từ đầu rẻ hơn nhiều so với đi tìm lại.

## Đầu vào cần hỏi

- Doanh nghiệp đang lưu ở đâu: giấy, máy tính cá nhân, ổ chung, phần mềm.
- Số lô mỗi tháng, loại hình (kinh doanh, gia công, sản xuất xuất khẩu, tạm nhập tái xuất).
- Ai cần xem: phòng XNK, kế toán, giám đốc, dịch vụ hải quan thuê ngoài.
- Thời hạn lưu doanh nghiệp đang áp dụng. Thời hạn theo quy định: `[cần tra văn bản hiện hành về lưu trữ hồ sơ hải quan và kế toán]`.

## Cấu trúc thư mục gợi ý

```
XNK/
  <Năm>/
    NK-<năm>-<số thứ tự>_<mã NCC>_<mặt hàng ngắn>/
      01_Hop-dong_PO_PI
      02_Thanh-toan (chứng từ ngân hàng, L/C)
      03_Invoice_Packing-list
      04_Van-don
      05_CO_Chung-nhan
      06_Kiem-tra-chuyen-nganh_Giay-phep
      07_To-khai_Bien-lai-thue
      08_Cuoc_Phi_Hoa-don-dich-vu
      09_Phan-loai-HS (hồ sơ phân loại, kết quả xác định trước)
      10_Su-co_Khieu-nai
      _Danh-muc.md
```

Lô xuất dùng tiền tố `XK-`. Tên file: `<số lô>_<loại chứng từ>_<số chứng từ>_<ngày yyyymmdd>`, không dấu, không khoảng trắng.

## Danh mục hồ sơ một lô

```markdown
# Danh mục hồ sơ <số lô>
| # | Chứng từ | Số / ngày | Bản gốc lưu ở đâu | File | Có / Thiếu |
|---|---|---|---|---|---|
| 1 | Hợp đồng | | | | |
| 2 | Commercial invoice | | | | |
| 3 | Packing list | | | | |
| 4 | Vận đơn | | | | |
| 5 | C/O (nếu hưởng ưu đãi) | | | | |
| 6 | Giấy phép, kết quả kiểm tra chuyên ngành | | | | |
| 7 | Tờ khai hải quan, chứng từ nộp thuế | | | | |
| 8 | Chứng từ thanh toán | | | | |
| 9 | Hóa đơn cước, phí, bảo hiểm | | | | |
| 10 | Hồ sơ phân loại mã HS, trị giá | | | | |
Người lập: ... | Ngày đóng hồ sơ: ...
```

## Rà soát định kỳ

Mỗi tháng chọn vài lô đã thông quan, kiểm tra danh mục có đủ không, trị giá trên tờ khai khớp chứng từ thanh toán không, mã HS khớp hồ sơ phân loại không. Lỗi tìm thấy thì báo người phụ trách và xem có cần khai bổ sung theo thủ tục hiện hành không, việc này do người khai quyết định.

## Phân quyền

Thư mục thanh toán và hợp đồng chỉ người cần mới được xem. Dịch vụ hải quan thuê ngoài chỉ nhận đúng phần cần để khai. Xem `xnk-bao-mat-du-lieu`.

## Bước tiếp theo

→ `xnk-gac-cong-khai-bao-hai-quan` nếu rà soát phát hiện sai sót cần xử lý. → `xnk-bao-cao-chi-phi-logistics` để dùng dữ liệu đã sắp xếp làm báo cáo.

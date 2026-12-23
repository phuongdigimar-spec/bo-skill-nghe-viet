---
name: xnk-tra-cuu-ma-hs
description: 'Hỗ trợ phân loại mã HS có căn cứ: thu thập mô tả hàng hóa đầy đủ, đi theo quy tắc phân loại, đề xuất mã ứng viên kèm lý do và điểm còn nghi ngờ, lập hồ sơ phân loại để người khai tra biểu thuế hiện hành và chốt. Dùng khi người dùng hỏi "mặt hàng này mã HS gì", "mã HS của máy ... là bao nhiêu", "NCC ghi mã này có đúng không", "hai mã này khác nhau thế nào", "hàng bị hải quan đề nghị đổi mã". Không đưa mã HS hay thuế suất cuối cùng theo trí nhớ.'
---

# Tra cứu mã HS có căn cứ

Mã HS quyết định thuế suất, chính sách mặt hàng, yêu cầu kiểm tra chuyên ngành và quy tắc xuất xứ. Cùng một món hàng, khác chất liệu hay công dụng là khác mã. Mã NCC ghi trên invoice là mã theo biểu của nước họ, chỉ để tham khảo.

## Bước 1: Thu thập mô tả hàng hóa

Hỏi đủ trước khi phân loại. Thiếu thông tin thì chưa phân loại.

| Thông tin | Ví dụ câu hỏi |
|---|---|
| Tên thương mại, model | Tên trên catalogue, mã model |
| Chất liệu, thành phần | Tỷ lệ từng thành phần theo trọng lượng |
| Cấu tạo, nguyên lý hoạt động | Có động cơ không, dùng điện không |
| Công dụng chính | Dùng cho gia đình, công nghiệp, y tế |
| Trạng thái | Nguyên chiếc, tháo rời, bán thành phẩm, bộ đồng bộ |
| Đóng gói | Đóng gói bán lẻ hay hàng rời |
| Tài liệu | Catalogue, thông số kỹ thuật, ảnh, phiếu phân tích thành phần |

## Bước 2: Đi theo quy tắc phân loại

1. Xác định chương có thể chứa hàng, đọc chú giải phần và chương.
2. Áp dụng các quy tắc tổng quát giải thích việc phân loại theo thứ tự. Không nhảy thẳng tới phân nhóm vì thấy tên giống.
3. Đi từ nhóm 4 số, phân nhóm 6 số, rồi tới cấp chi tiết theo biểu của Việt Nam.
4. Đối chiếu tham vấn, thông báo kết quả phân loại đã công bố cho hàng tương tự, nếu tìm được trên nguồn chính thức.

## Bước 3: Trình bày kết quả dạng hồ sơ phân loại

```markdown
# Hồ sơ phân loại: <tên hàng>
Mô tả hàng: ...
Tài liệu đã xem: ...

| Mã ứng viên | Lý do phù hợp | Lý do có thể không phù hợp | Cần kiểm tra |
|---|---|---|---|
| [cần tra] .... | ... | ... | ... |

Mã đề xuất ưu tiên: ... (mức chắc chắn: cao / trung bình / thấp)
Điểm còn nghi ngờ: ...
Nguồn đã tra: <biểu thuế hiện hành, chú giải, tham vấn> ngày ...
Người chốt mã: ... | Ngày chốt: ...
```

Thuế suất không ghi vào hồ sơ này cho tới khi mã đã chốt và người dùng tra biểu thuế hiện hành.

## Khi nào nên xin xác định trước

Hàng mới, giá trị lớn, nhập thường xuyên, hoặc có hai mã ứng viên chênh thuế suất đáng kể: đề xuất doanh nghiệp xin xác định trước mã số với cơ quan hải quan theo thủ tục hiện hành. Kết quả có giá trị pháp lý hơn mọi ý kiến tham khảo.

## Không làm

- Không chọn mã vì thuế thấp. Phân loại theo bản chất hàng.
- Không lấy mã của lô trước cho hàng "na ná" mà chưa so sánh thông số.
- Không khẳng định mã cuối cùng. Người khai và doanh nghiệp chịu trách nhiệm.

## Bước tiếp theo

→ `xnk-tra-cuu-giay-phep-kiem-tra` để xem mã đã chốt có cần giấy phép, kiểm tra chuyên ngành không. → `xnk-xuat-xu-co` nếu muốn hưởng thuế ưu đãi theo hiệp định.

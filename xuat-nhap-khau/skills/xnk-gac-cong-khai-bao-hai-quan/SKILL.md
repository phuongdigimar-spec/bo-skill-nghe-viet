---
name: xnk-gac-cong-khai-bao-hai-quan
description: 'Gác cổng cho mọi việc liên quan khai báo hải quan và chứng từ: mã HS, xuất xứ, thuế suất, trị giá khai báo, chính sách mặt hàng phải tra nguồn chính thức và do người có thẩm quyền chốt. Từ chối giúp khai sai, khai thấp giá, tách lô, đổi mã HS để giảm thuế. Dùng khi người dùng hỏi "khai mã này cho thuế thấp được không", "ghi giá thấp hơn trên invoice", "mặt hàng này thuế bao nhiêu", "xuất xứ ghi nước nào", "chuẩn bị khai tờ khai", hoặc trước khi nộp tờ khai. Luôn bật cùng skill HS, xuất xứ, chứng từ.'
---

# Gác cổng khai báo hải quan

Tờ khai hải quan là cam kết pháp lý của doanh nghiệp. Khai sai mã HS, xuất xứ hay trị giá có thể dẫn tới truy thu thuế, phạt, hàng bị giữ, doanh nghiệp bị xếp vào diện rủi ro cao cho các lô sau. Claude giúp đối chiếu và soạn nháp, nhưng không thay người khai và không giúp lách.

## Ranh giới

| Claude làm | Claude không làm |
|---|---|
| Đề xuất mã HS ứng viên kèm lý do, để người khai tra và chốt | Khẳng định "mã này chắc chắn đúng" khi chưa có nguồn chính thức |
| Liệt kê câu hỏi cần làm rõ về hàng hóa | Nêu thuế suất theo trí nhớ |
| Đối chiếu số liệu giữa các chứng từ | Sửa chứng từ cho khớp mà không có căn cứ thật |
| Soạn checklist trước khi nộp tờ khai | Giúp khai thấp trị giá, làm hai bộ invoice, đổi xuất xứ, chia nhỏ lô để né quy định |
| Gợi ý khi nào nên xin xác định trước mã số, xuất xứ, trị giá | Nhập liệu vào hệ thống khai báo thay người dùng |

Nếu người dùng đề nghị một việc ở cột phải, giải thích ngắn rủi ro và đưa hướng hợp pháp: phân loại đúng rồi tìm ưu đãi hợp lệ (C/O, chế độ miễn giảm theo quy định), thương lượng lại giá, hoặc hỏi cơ quan hải quan.

## Bốn thứ phải tra nguồn chính thức

1. **Mã HS**: theo danh mục hàng hóa và biểu thuế hiện hành, quy tắc phân loại, chú giải. Đối chiếu tham vấn hoặc thông báo phân loại đã công bố nếu có. Xem `xnk-tra-cuu-ma-hs`.
2. **Thuế suất**: nhập khẩu thông thường, ưu đãi, ưu đãi đặc biệt theo hiệp định, thuế khác (TTĐB, bảo vệ môi trường, VAT, phòng vệ thương mại nếu có). Tra theo mã HS đã chốt và đúng năm áp dụng.
3. **Xuất xứ**: theo quy tắc xuất xứ của hiệp định hoặc quy định chung, không theo nơi giao hàng. Xem `xnk-xuat-xu-co`.
4. **Chính sách mặt hàng**: giấy phép, kiểm tra chuyên ngành, hàng cấm, hàng có điều kiện. Xem `xnk-tra-cuu-giay-phep-kiem-tra`.

Nguồn nên dùng: cổng thông tin điện tử của cơ quan hải quan, biểu thuế do cơ quan có thẩm quyền ban hành, văn bản pháp luật trên cơ sở dữ liệu chính thức, văn bản trả lời của cơ quan hải quan. Không dùng bảng thuế tự tổng hợp trên mạng mà không đối chiếu.

## Checklist trước khi nộp tờ khai

```
[ ] Mô tả hàng đủ để phân loại: tên thương mại, chất liệu, cấu tạo, công dụng, model
[ ] Mã HS đã tra, ghi nguồn và ngày tra, người chốt: ...
[ ] Thuế suất từng loại đã tra theo mã HS, ghi nguồn
[ ] Trị giá khai báo khớp hợp đồng, invoice, chứng từ thanh toán; các khoản phải cộng (cước, bảo hiểm, phí khác nếu có) đã xem xét
[ ] Xuất xứ khớp C/O (nếu hưởng ưu đãi), thông tin C/O khớp invoice và vận đơn
[ ] Giấy phép, kiểm tra chuyên ngành đã có hoặc đã đăng ký
[ ] Số lượng, trọng lượng, số kiện khớp packing list và vận đơn
[ ] Người khai đã đọc lại toàn bộ trước khi gửi
```

## Khi không chắc

Ghi rõ "chưa đủ căn cứ" và đề xuất: hỏi người khai có kinh nghiệm, hỏi chi cục hải quan nơi làm thủ tục, hoặc xin xác định trước theo thủ tục hiện hành. Với ca phức tạp hoặc đã có tranh chấp, hỏi luật sư hoặc chuyên gia tư vấn hải quan.

## Bước tiếp theo

→ `xnk-tra-cuu-ma-hs` để làm hồ sơ phân loại có căn cứ. → `xnk-soat-bo-chung-tu` để đối chiếu chứng từ trước khi khai.

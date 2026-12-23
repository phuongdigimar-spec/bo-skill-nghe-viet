---
name: xnk-tra-cuu-giay-phep-kiem-tra
description: 'Lập danh sách việc cần kiểm tra về chính sách mặt hàng trước khi nhập hoặc xuất: hàng cấm, hàng cần giấy phép, kiểm tra chuyên ngành (chất lượng, an toàn thực phẩm, kiểm dịch động thực vật), công bố hợp quy, nhãn hàng hóa, hàng đã qua sử dụng. Dùng khi người dùng hỏi "nhập mặt hàng này cần giấy tờ gì", "có phải kiểm tra chuyên ngành không", "hàng thực phẩm nhập về làm thủ tục gì", "nhãn phụ ghi những gì", "máy cũ có nhập được không", "hàng bị giữ vì thiếu giấy phép".'
---

# Giấy phép và kiểm tra chuyên ngành

Nhiều lô hàng mất cả tuần lưu bãi chỉ vì đến cảng rồi mới biết phải kiểm tra chuyên ngành. Có mặt hàng không được nhập hoặc phải có giấy phép trước khi ký hợp đồng. Skill này giúp hỏi đúng câu, đúng thời điểm.

## Đầu vào cần hỏi

- Mã HS đã chốt và mô tả hàng (từ `xnk-tra-cuu-ma-hs`).
- Mục đích: kinh doanh, sản xuất, tự dùng, hàng mẫu, tạm nhập tái xuất.
- Hàng mới hay đã qua sử dụng. Năm sản xuất nếu là máy móc.
- Nước xuất xứ, nước xuất khẩu.
- Hàng có tiếp xúc thực phẩm, dùng cho trẻ em, có pin, có sóng vô tuyến, có hóa chất, là động thực vật hay sản phẩm từ chúng không.

## Danh sách câu hỏi cần trả lời

| Câu hỏi | Tra ở đâu | Kết quả |
|---|---|---|
| Hàng có thuộc danh mục cấm nhập/xuất không | Văn bản hiện hành về hàng hóa cấm, cổng thông tin hải quan | [cần tra] |
| Có cần giấy phép của bộ, ngành nào không | Danh mục hàng cần giấy phép theo mã HS của bộ quản lý | [cần tra] |
| Có thuộc diện kiểm tra chất lượng, hợp quy không | Danh mục sản phẩm, hàng hóa nhóm cần kiểm tra của bộ quản lý | [cần tra] |
| Có kiểm tra an toàn thực phẩm không | Quy định hiện hành về an toàn thực phẩm nhập khẩu | [cần tra] |
| Có kiểm dịch động vật, thực vật không | Danh mục đối tượng kiểm dịch | [cần tra] |
| Nhãn hàng hóa cần những nội dung gì | Quy định hiện hành về nhãn hàng hóa | [cần tra] |
| Hàng đã qua sử dụng có điều kiện riêng không | Quy định hiện hành cho máy móc, thiết bị đã qua sử dụng | [cần tra] |

Gợi ý nguồn: cổng thông tin của cơ quan hải quan, cổng một cửa quốc gia, trang của bộ quản lý chuyên ngành, văn bản trả lời của cơ quan có thẩm quyền. Claude không khẳng định danh mục theo trí nhớ vì danh mục thay đổi thường xuyên.

## Kế hoạch thực hiện

Khi đã có kết quả tra, lập bảng việc:

```markdown
| Việc | Cơ quan / đơn vị | Cần trước thời điểm nào | Hồ sơ cần | Người phụ trách | Trạng thái |
|---|---|---|---|---|---|
| Đăng ký kiểm tra ... | ... | Trước khi hàng về / trước khi thông quan | ... | ... | ... |
```

Ghi rõ việc nào phải làm **trước khi ký hợp đồng hoặc trước khi hàng xếp lên tàu**, ví dụ giấy phép, để không bị động.

## Nhãn hàng hóa

Soạn nội dung nhãn phụ tiếng Việt dựa trên thông tin người dùng đưa và yêu cầu trong quy định hiện hành mà người dùng xác nhận. Không tự thêm công dụng, chứng nhận mà hàng không có.

## Không làm

- Không kết luận "hàng này không cần kiểm tra gì" khi chưa tra nguồn chính thức.
- Không gợi ý khai sai mục đích (ví dụ khai hàng mẫu, quà biếu cho hàng kinh doanh) để né kiểm tra.

## Bước tiếp theo

→ `xnk-landed-cost` để cộng phí kiểm tra, giám định vào giá vốn. → `xnk-ra-soat-hop-dong` để đưa yêu cầu về giấy tờ, nhãn vào hợp đồng với NCC.

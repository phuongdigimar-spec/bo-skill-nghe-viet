---
name: ketoan-soat-hoa-don-dau-vao
description: 'Rà soát hóa đơn đầu vào trước khi hạch toán và kê khai: kiểm tra thông tin người mua, mã số thuế, tình trạng người bán, nội dung hàng hóa dịch vụ, thuế suất, tính toán, chứng từ thanh toán, hợp đồng đi kèm, hóa đơn trùng hoặc bất thường. Dùng khi người dùng nói "kiểm tra hóa đơn đầu vào tháng này", "hóa đơn này có được khấu trừ không", "rà bảng kê hóa đơn mua vào", "nhà cung cấp này có vấn đề không", "hóa đơn sai tên công ty thì sao", hoặc trước khi khai thuế GTGT.'
---

# Soát hóa đơn đầu vào

Hóa đơn đầu vào lỗi có thể làm đơn vị mất quyền khấu trừ thuế GTGT, bị loại chi phí, hoặc bị kéo vào rủi ro nếu người bán có vấn đề. Rà ngay khi nhận hóa đơn dễ sửa hơn nhiều so với lúc bị kiểm tra.

## Đầu vào cần hỏi

1. Danh sách hóa đơn đầu vào trong kỳ (bảng kê từ phần mềm hóa đơn hoặc tải từ cổng hóa đơn điện tử của cơ quan thuế), hoặc file hóa đơn cụ thể.
2. Thông tin đơn vị mua đúng như đăng ký (tên, địa chỉ, MST) từ `ho-so-don-vi.md`.
3. Chứng từ thanh toán tương ứng (sao kê, ủy nhiệm chi), hợp đồng, phiếu nhập kho nếu có.
4. Phương pháp tính thuế GTGT của đơn vị.

## Checklist từng hóa đơn

| Nhóm | Kiểm tra |
|---|---|
| Người mua | Tên, địa chỉ, MST đơn vị đúng. Sai sót nhỏ hay lớn thì xử lý khác nhau, cần đối chiếu quy định hiện hành |
| Người bán | MST còn hoạt động trên trang tra cứu của cơ quan thuế tại ngày lập hóa đơn. Không thuộc danh sách rủi ro được thông báo |
| Hóa đơn | Có mã của cơ quan thuế (nếu thuộc loại có mã), ký hiệu, số, ngày lập hợp lý, chữ ký số người bán |
| Nội dung | Tên hàng hóa dịch vụ rõ ràng, phù hợp ngành nghề kinh doanh và hợp đồng. Không ghi chung chung kiểu "hàng hóa" |
| Số tiền | Đơn giá × số lượng, tiền thuế, tổng cộng đúng. Thuế suất phù hợp mặt hàng, người dùng xác nhận theo văn bản hiện hành |
| Thanh toán | Khoản có giá trị từ ngưỡng quy định trở lên cần chứng từ thanh toán không dùng tiền mặt mới được khấu trừ. Ngưỡng này người dùng tự xác nhận |
| Trùng lặp | Cùng người bán, cùng số hóa đơn, cùng số tiền xuất hiện hai lần |
| Thời điểm | Hóa đơn thuộc kỳ nào, có kê khai muộn không |

## Dấu hiệu cần cảnh giác

- Người bán mới thành lập, ngành nghề không liên quan, địa chỉ khó xác minh, giá trị lớn bất thường.
- Hóa đơn điều chỉnh, thay thế liên tục.
- Thanh toán cho một bên khác người bán trên hóa đơn.

## Khung kết quả

```
# Soát hóa đơn đầu vào <kỳ>
## Tổng: … hóa đơn, tiền hàng … đ, thuế GTGT … đ
## Đạt (bảng rút gọn)
## Cần bổ sung: hóa đơn | vấn đề | việc cần làm (xin điều chỉnh, bổ sung UNC, hợp đồng)
## Rủi ro cao, đề nghị chưa kê khai khấu trừ đến khi làm rõ
## Ghi chú quy định cần tra
```

## Nguyên tắc

- Kết luận "được khấu trừ" hay "được tính chi phí" là việc của kế toán phụ trách và tư vấn thuế. Skill này chỉ chỉ ra điểm cần kiểm tra.
- Không nêu ngưỡng tiền, thuế suất, cách xử lý hóa đơn sai sót theo trí nhớ. Hỏi người dùng hoặc ghi `[cần tra văn bản hiện hành]`.
- Không tự liên hệ người bán. Soạn sẵn email đề nghị điều chỉnh để người dùng gửi.

## Bước tiếp theo

→ `ketoan-goi-y-hach-toan` cho các hóa đơn đạt. → `ketoan-chuan-bi-to-khai` khi đã soát xong cả kỳ.

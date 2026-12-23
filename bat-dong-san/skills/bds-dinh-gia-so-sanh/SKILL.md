---
name: bds-dinh-gia-so-sanh
description: 'Ước khoảng giá chào hoặc giá thuê bằng phương pháp so sánh với các giao dịch và tin chào tương đồng mà người dùng cung cấp: chọn căn so sánh, điều chỉnh theo vị trí, diện tích, mặt tiền, hẻm, pháp lý, hiện trạng, ra khoảng giá và lập luận để nói chuyện với chủ nhà hoặc khách. Dùng khi người dùng hỏi "căn này nên chào bao nhiêu", "chủ đòi giá này có cao không", "giá thuê bao nhiêu là hợp lý", "khách trả giá này có nên báo chủ", "so sánh giúp mấy căn này". Không thay thẩm định giá chính thức.'
---

# Định giá so sánh

Chủ nhà thường muốn giá cao, khách muốn giá thấp. Môi giới cần một khoảng giá có lập luận để cả hai bên chấp nhận nói chuyện. Skill này dùng dữ liệu so sánh do người dùng đưa. Không lấy "giá khu vực" theo trí nhớ.

## Đầu vào cần hỏi

- Phiếu căn cần định giá (`bds-nhan-nguon-hang`).
- Ít nhất 3 căn so sánh, càng gần càng tốt về vị trí, loại hình, thời điểm. Mỗi căn cần: vị trí, diện tích, mặt tiền hoặc hẻm, pháp lý, hiện trạng, giá, **là giá chào hay giá đã chốt**, ngày, nguồn.
- Mục đích: góp ý giá chào cho chủ, tư vấn giá trả cho khách, hay định giá thuê.

Thiếu căn so sánh thì dừng và nói rõ cần thêm dữ liệu. Không tự điền.

## Quy trình

1. Đưa các căn về cùng đơn vị: đồng/m² đất, hoặc đồng/m² sàn với căn hộ, hoặc đồng/tháng với giá thuê.
2. Ghi rõ căn nào là giá chào. Giá chào thường cao hơn giá chốt, mức chênh lệch lấy từ kinh nghiệm thực tế của người dùng, không tự đặt.
3. Lập bảng điều chỉnh. Mức điều chỉnh từng yếu tố do người dùng xác nhận theo hiểu biết thị trường của họ.
4. Ra khoảng giá thấp và cao, kèm căn so sánh nặng ký nhất.
5. Nêu yếu tố không lượng hóa được: phong thủy, hàng xóm, tâm lý chủ cần tiền gấp.

## Khung kết quả

```
| Căn | Nguồn, ngày | Loại giá | Đơn giá gốc | Vị trí | Diện tích | Hẻm/MT | Pháp lý | Hiện trạng | Đơn giá sau điều chỉnh |
|---|---|---|---|---|---|---|---|---|---|

Khoảng giá đề xuất: <thấp> đến <cao> (đơn vị)
Căn so sánh sát nhất: <mã> vì <lý do>
Giả định điều chỉnh: <liệt kê, ai xác nhận>
Độ tin cậy: cao / vừa / thấp, vì <số căn, độ gần, loại giá>
Lưu ý: ước tính để tham khảo khi thương lượng, không phải chứng thư thẩm định giá.
```

## Nói chuyện với chủ nhà khi giá kỳ vọng cao

- Đưa bảng so sánh, không nói "giá anh cao quá".
- Đề xuất thử giá chào trong một khoảng thời gian, hẹn xem lại theo số cuộc gọi và lượt xem thực tế.
- Tôn trọng quyết định cuối của chủ.

## Không làm

- Không ra một con số duy nhất như thể chắc chắn.
- Không gọi là "thẩm định giá". Khi cần chứng thư để vay hay làm thủ tục, khách phải dùng thẩm định viên hoặc tổ chức thẩm định có đủ điều kiện.
- Không dự báo giá tương lai.

## Bước tiếp theo

→ `bds-viet-tin-dang` khi chủ đã chốt giá chào. → `bds-dam-phan-dat-coc` nếu đang dùng bảng này để thương lượng.

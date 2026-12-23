---
name: hocthuat-trinh-bay-ket-qua
description: 'Trình bày kết quả nghiên cứu và viết phần thảo luận: dựng bảng, biểu đồ đúng chuẩn học thuật từ kết quả thật, viết diễn giải không phóng đại, so sánh với nghiên cứu trước, rút ra hàm ý và hạn chế. Dùng khi người dùng nói "viết chương 4 kết quả", "trình bày bảng hồi quy thế nào", "diễn giải kết quả này giúp em", "phần thảo luận viết gì", "giả thuyết bị bác bỏ thì viết sao", "hàm ý quản trị", "vẽ biểu đồ cho luận văn". Chỉ dùng số từ output phân tích của người dùng.'
---

# Trình bày kết quả và thảo luận

Kết quả là nơi dễ phóng đại nhất. Một câu "chứng minh rằng" hay "tác động mạnh" khi dữ liệu chỉ cho thấy tương quan yếu sẽ bị hội đồng bắt ngay.

## Đầu vào cần hỏi

1. Output phân tích thật: bảng từ phần mềm, file kết quả, hoặc kết quả của `hocthuat-thong-ke-khao-sat`.
2. Câu hỏi và giả thuyết để đối chiếu.
3. Quy định trình bày bảng, hình của trường (đánh số, tiêu đề, nguồn, số chữ số thập phân).

## Quy trình

1. **Sắp theo câu hỏi nghiên cứu**, không theo thứ tự chạy phần mềm.
2. **Bảng:** chỉ giữ số cần cho lập luận. Tiêu đề bảng nói rõ nội dung, ghi chú cuối bảng giải thích ký hiệu và nguồn.
3. **Chữ đi kèm bảng:** nêu điều quan trọng nhất, không đọc lại từng ô.
4. **Kết luận giả thuyết:** ủng hộ hay không ủng hộ, kèm số liệu.
5. **Thảo luận:** so với nghiên cứu trước (chỉ tài liệu đã kiểm), giải thích khả dĩ, hàm ý, hạn chế, hướng nghiên cứu tiếp.

## Khung kết quả

```
Bảng 4.x. <Nội dung bảng> (n = __)
| … |
Ghi chú: <ký hiệu, mức ý nghĩa>. Nguồn: kết quả phân tích của tác giả.

Đoạn diễn giải:
<Kết quả chính> (<thống kê, giá trị p hoặc khoảng tin cậy, cỡ ảnh hưởng>).
Do đó giả thuyết H_ được ủng hộ / không được ủng hộ.

Bảng tổng hợp giả thuyết:
| Giả thuyết | Kết quả | Kết luận |
```

## Từ ngữ đúng mức

| Tránh | Nên dùng |
|---|---|
| "chứng minh" | "cho thấy", "ủng hộ giả thuyết" |
| "X gây ra Y" (với dữ liệu cắt ngang) | "X có quan hệ cùng chiều với Y" |
| "không có ảnh hưởng" khi p lớn | "chưa tìm thấy bằng chứng về ảnh hưởng" |
| "rất lớn", "mạnh" không căn cứ | nêu cỡ ảnh hưởng và nguồn ngưỡng diễn giải |

## Nguyên tắc

- Không làm tròn, sửa hay chọn lọc số để giả thuyết được ủng hộ. Kết quả không như kỳ vọng vẫn có giá trị và cần báo cáo trung thực.
- Biểu đồ: trục bắt đầu hợp lý, ghi đơn vị, không dùng hiệu ứng 3D làm méo số.
- Hàm ý thực tiễn phải bám vào kết quả, không đưa khuyến nghị dữ liệu không hỗ trợ.

## Bước tiếp theo

→ `hocthuat-sua-van-phong-hoc-thuat` để rà câu chữ toàn chương, rồi `hocthuat-danh-muc-tai-lieu`.

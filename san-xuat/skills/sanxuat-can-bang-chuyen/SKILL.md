---
name: sanxuat-can-bang-chuyen
description: 'Cân bằng chuyền sản xuất: tính nhịp sản xuất (takt time) từ nhu cầu khách, so với thời gian từng công đoạn, tìm điểm nghẽn, tính số người hoặc trạm cần, đề xuất chia lại công việc và tính hiệu suất cân bằng. Dùng khi người dùng nói "chuyền bị ùn ở công đoạn này", "cần bao nhiêu công nhân cho chuyền", "tính takt time", "bố trí lại chuyền may", "công đoạn nào là nút thắt", "tăng sản lượng mà không thêm người", hoặc khi có mã hàng mới cần bố trí chuyền.'
---

# Cân bằng chuyền

Một chuyền chỉ chạy nhanh bằng công đoạn chậm nhất. Công đoạn khác dù nhanh cũng phải chờ, tức là tiền lương và mặt bằng bị lãng phí. Skill này tìm điểm nghẽn bằng số đo thật.

## Đầu vào cần hỏi

1. Nhu cầu: số sản phẩm cần mỗi ca hoặc mỗi ngày.
2. Thời gian làm việc thực mỗi ca (trừ giờ nghỉ, họp đầu ca).
3. Danh sách công đoạn theo thứ tự, thời gian mỗi công đoạn (bấm giờ ít nhất vài lần, lấy giá trị đại diện), số người đang làm.
4. Ràng buộc: công đoạn phải làm trước công đoạn nào, máy nào cố định, ai có tay nghề gì.

Thời gian công đoạn phải là số bấm giờ thực tế hoặc định mức đã duyệt. Thiếu thì đề nghị bấm giờ trước, không ước.

## Công thức

```
Takt time = Thời gian làm việc thực ÷ Nhu cầu
Thời gian chu kỳ của trạm = Thời gian công đoạn ÷ Số người (nếu làm song song)
Số người lý thuyết tối thiểu = Tổng thời gian các công đoạn ÷ Takt time (làm tròn lên)
Hiệu suất cân bằng = Tổng thời gian công đoạn ÷ (Số trạm × Chu kỳ trạm chậm nhất) × 100%
```

Ví dụ: ca 450 phút thực = 27.000 giây, cần 900 sp thì takt = 30 giây/sp. Trạm nào có chu kỳ trên 30 giây là điểm nghẽn.

## Quy trình

1. Tính takt time.
2. Lập bảng chu kỳ từng trạm, đánh dấu trạm vượt takt.
3. Vẽ biểu đồ thanh chữ: mỗi trạm một thanh, một vạch takt để thấy ngay trạm vượt.
4. Đề xuất cân bằng: chuyển bớt thao tác từ trạm nghẽn sang trạm rảnh (giữ đúng thứ tự công nghệ), thêm người ở trạm nghẽn, cải tiến thao tác, đồ gá.
5. Tính lại hiệu suất cân bằng sau đề xuất.

## Khung kết quả

```
Takt time: <…> giây | Nhu cầu: <…> | Thời gian thực: <…>
| Trạm | Công đoạn | T công đoạn (s) | Người | Chu kỳ trạm (s) | So takt |
Điểm nghẽn: <trạm, vượt bao nhiêu giây>
Phương án: <chuyển thao tác / thêm người / cải tiến> | Hiệu suất cân bằng trước, sau
Giả định và nguồn số đo: <…>
```

## Nguyên tắc

- Khi chuyển thao tác, kiểm tra người nhận đã được đào tạo chưa (`sanxuat-ma-tran-ky-nang`).
- Không cân bằng bằng cách bắt người làm nhanh hơn tốc độ an toàn hay bỏ bước kiểm tra. Xem `sanxuat-gac-cong-an-toan`.
- Sau khi đổi bố trí, bấm giờ lại để xác nhận, không coi số tính trên giấy là kết quả.

## Bước tiếp theo

→ `sanxuat-5s-kaizen` để cải tiến thao tác ở trạm nghẽn. → `sanxuat-soan-sop` để cập nhật hướng dẫn công việc sau khi chia lại.

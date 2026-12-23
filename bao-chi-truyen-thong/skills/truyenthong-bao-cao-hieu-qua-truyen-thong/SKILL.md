---
name: truyenthong-bao-cao-hieu-qua-truyen-thong
description: 'Viết báo cáo hiệu quả truyền thông và PR theo tháng, quý hoặc sau chiến dịch, sự kiện, khủng hoảng: so với mục tiêu, độ phủ, sắc thái, thông điệp, thị phần tiếng nói, bài tiêu biểu, bài học, đề xuất kỳ sau. Số liệu lấy từ điểm báo và dữ liệu người dùng đưa, không tự thêm. Dùng khi người dùng nói "làm báo cáo PR tháng", "báo cáo kết quả họp báo", "tổng kết chiến dịch truyền thông", "báo cáo cho ban giám đốc về độ phủ", "agency báo cáo khách hàng", "đánh giá sau khủng hoảng".'
---

# Báo cáo hiệu quả truyền thông

Lãnh đạo không cần danh sách 80 đường dẫn. Họ cần biết truyền thông có giúp mục tiêu kinh doanh không, điều gì hiệu quả, điều gì cần đổi. Báo cáo tốt trả lời được ba câu đó trên trang đầu.

## Đầu vào

- Kết quả từ `truyenthong-theo-doi-diem-bao` (bản JSON hoặc bảng), kỳ này và kỳ trước nếu có.
- Mục tiêu trong `truyenthong-ke-hoach-truyen-thong`.
- Hoạt động đã làm: thông cáo, họp báo, phỏng vấn, sự kiện, chi phí (người dùng cung cấp).
- Dữ liệu khác nếu có: lượt truy cập trang tin, câu hỏi từ phóng viên, phản hồi nội bộ.
- Người đọc báo cáo: ban giám đốc, khách hàng của agency, trưởng phòng.

## Quy trình

1. **So mục tiêu**: mỗi mục tiêu một dòng, đạt, chưa đạt, chưa đo được. Không đổi mục tiêu sau khi có kết quả.
2. **Chọn 3 phát hiện chính**, mỗi phát hiện có số và nguồn.
3. **Giải thích nguyên nhân** dựa trên hoạt động thật. Không gán kết quả cho PR khi không có liên hệ rõ (doanh số tăng có thể do nhiều yếu tố).
4. **Chọn bài tiêu biểu**: tốt nhất, đáng lo nhất, kèm lý do.
5. **Đề xuất kỳ sau**: cụ thể, có người phụ trách.

## Khung báo cáo

```
BÁO CÁO TRUYỀN THÔNG <kỳ> | Người lập: … | Ngày: …

1. Tóm tắt (5 dòng): kết quả so mục tiêu, 3 phát hiện, 1 đề xuất quan trọng nhất

2. So với mục tiêu
| Mục tiêu | Chỉ tiêu | Kết quả | Đạt? | Nguồn số liệu |

3. Độ phủ và sắc thái
| Chỉ số | Kỳ này | Kỳ trước | Thay đổi |
| Số tin | | | |
| Sắc thái ròng | | | |
| Tỷ lệ mang thông điệp | | | |
| Tỷ lệ báo hạng A | | | |
| Thị phần tiếng nói | | | |

4. Hoạt động và kết quả từng hoạt động
5. Bài tiêu biểu (tích cực, tiêu cực) kèm đường dẫn
6. Rủi ro đang theo dõi
7. Đề xuất kỳ sau | Việc | Người phụ trách | Hạn |
Phụ lục: danh sách bài, phương pháp gán sắc thái, giới hạn dữ liệu
```

## Nguyên tắc

- Mỗi số có nguồn, áp dụng `truyenthong-chong-bia-so-lieu`. Thiếu kỳ trước thì ghi "chưa có dữ liệu so sánh", không ước.
- Ghi rõ giới hạn: sắc thái do người gán, tiếp cận thiếu ở một số bài, chưa theo dõi đủ kênh.
- Không dùng "giá trị quảng cáo tương đương" làm kết luận chính. Nếu khách hàng bắt buộc có, để ở phụ lục và ghi rõ hạn chế.
- Báo cáo về khủng hoảng nói thẳng điều chưa làm tốt.

## Bước tiếp theo

→ `truyenthong-ke-hoach-truyen-thong` để điều chỉnh kế hoạch kỳ sau theo kết quả.

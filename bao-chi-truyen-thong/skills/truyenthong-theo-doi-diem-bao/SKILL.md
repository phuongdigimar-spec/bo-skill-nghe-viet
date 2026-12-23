---
name: truyenthong-theo-doi-diem-bao
description: 'Theo dõi điểm báo (media monitoring) từ file CSV hoặc bảng người dùng đưa: chuẩn hóa dữ liệu, gán sắc thái và chủ đề, đếm tin theo kênh, cơ quan, tuần tháng, tính tỷ lệ tích cực tiêu cực, chỉ số sắc thái ròng, tỷ lệ mang thông điệp, thị phần tiếng nói so với đối thủ, cảnh báo sớm tin xấu. Kèm script Python. Dùng khi người dùng nói "tổng hợp điểm báo tuần", "đếm tin bài tháng này", "báo nào viết về mình", "tin tiêu cực tăng không", "so sánh độ phủ với đối thủ", "làm bản điểm báo cho sếp".'
---

# Theo dõi điểm báo

Điểm báo cho biết báo chí đang nói gì về tổ chức, nói ở đâu, với sắc thái nào. Làm đều đặn thì phát hiện sớm tin xấu và đo được kết quả PR bằng số thay vì cảm giác. Skill này dành cho tin trên báo chí. Bình luận, review và mạng xã hội bán hàng thuộc bộ `marketing/`.

## Đầu vào

- File CSV hoặc bảng danh sách bài: ngày, cơ quan, kênh, tiêu đề, thương hiệu được nhắc, đường dẫn.
- Thông điệp chính hiện tại (từ `ho-so-truyen-thong.md`) để gán cột thông điệp.
- Danh sách cơ quan hạng A, B, C (từ `truyenthong-danh-sach-va-tiep-can-bao-chi`).
- Khoảng thời gian cần tổng hợp, đối thủ cần so sánh.

## Bước 1: Chuẩn hóa và gán nhãn

Cột dùng cho script: `ngay, co_quan, kenh, tieu_de, thuong_hieu, sac_thai, chu_de, muc_do, thong_diep, tiep_can, hang, duong_dan`. Xem đầu file script để biết giá trị hợp lệ.

- **Sắc thái** gán theo cách bài nói về thương hiệu, không theo không khí chung của bài. Bài trung lập có một câu chê vẫn có thể là trung tính. Khi Claude gán giúp, ghi rõ "Claude gán, cần người dùng rà" và đưa danh sách bài khó quyết.
- **Mức độ nhắc**: chính (bài viết về thương hiệu), phụ (một đoạn), thoáng qua (một câu).
- **Tiếp cận** chỉ điền khi có số từ công cụ đo hoặc cơ quan báo chí công bố. Không tự ước.
- Bỏ các cột có dữ liệu cá nhân trước khi chạy, xem `truyenthong-bao-mat-nguon-tin`.

## Bước 2: Chạy script

```bash
python scripts/diem_bao.py --tao-mau mau_diem_bao.csv
python scripts/diem_bao.py diem_bao_t10.csv --thuong-hieu "Công ty A"
python scripts/diem_bao.py diem_bao_t10.csv --tu 2026-10-01 --den 2026-10-31 --theo tuan --json
```

Script tính:
- Số tin theo kênh, chủ đề, cơ quan, theo ngày/tuần/tháng.
- Tỷ lệ tích cực, tiêu cực. **Chỉ số sắc thái ròng** = (số tin tích cực − số tin tiêu cực) ÷ tổng số tin × 100, chạy từ −100 đến 100.
- Tỷ lệ mang thông điệp chính (chỉ tính trên tin đã gán có/không), tỷ lệ nhắc chính, tỷ lệ báo hạng A.
- Tổng tiếp cận ước tính, chỉ cộng dòng có số và báo số dòng thiếu.
- **Thị phần tiếng nói** khi file có nhiều thương hiệu: số tin mỗi thương hiệu ÷ tổng số tin.

## Bước 3: Đọc kết quả

```
Kỳ: …   Tổng tin: …   Sắc thái ròng: … (kỳ trước: …)
Điểm nổi bật: 3 ý, mỗi ý dẫn số
Tin cần chú ý: bài tiêu cực, bài sai thông tin (kèm đường dẫn, đề xuất xử lý)
Thông điệp: tỷ lệ mang thông điệp, thông điệp nào ít xuất hiện
So với đối thủ: thị phần tiếng nói, sắc thái
```

## Cảnh báo sớm

Đề nghị xem ngay khi: tin tiêu cực xuất hiện ở báo hạng A, nhiều báo cùng đưa một tin tiêu cực trong ngày, có thông tin sai về tổ chức. Chuyển sang `truyenthong-xu-ly-khung-hoang` hoặc `truyenthong-dinh-chinh-phan-hoi`.

## Nguyên tắc

- Số tin không bằng tác động. Một bài sâu trên báo hạng A có thể giá trị hơn mười tin đăng lại.
- Không dùng "giá trị quảng cáo tương đương" làm chỉ số chính.
- Không bịa bài chưa có trong dữ liệu. Thiếu kỳ trước thì không so sánh.

## Bước tiếp theo

→ `truyenthong-bao-cao-hieu-qua-truyen-thong` để biến số liệu thành báo cáo cho lãnh đạo.

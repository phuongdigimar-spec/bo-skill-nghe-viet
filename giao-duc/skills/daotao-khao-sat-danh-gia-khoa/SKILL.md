---
name: daotao-khao-sat-danh-gia-khoa
description: 'Soạn phiếu khảo sát cuối buổi, cuối khóa, khảo sát phụ huynh, và tổng hợp kết quả từ file CSV (Google Forms, LMS, Excel) ra thống kê: điểm trung bình, trung vị, phân loại kết quả học tập, tỷ lệ hài lòng từng câu, NPS, câu cần cải thiện, so sánh theo lớp hoặc khóa; kèm script Python chạy được ngay. Dùng khi người dùng nói "làm form khảo sát cuối khóa", "tổng hợp điểm lớp", "phân tích file khảo sát này", "học viên đánh giá khóa thế nào", "thống kê điểm kiểm tra", "báo cáo sau khóa học". Chủ động dùng khi có file CSV điểm hoặc phản hồi.'
---

# Khảo sát và đánh giá sau khóa

Khảo sát chỉ có giá trị khi dẫn tới một thay đổi cụ thể cho khóa sau. Skill này làm hai việc: soạn phiếu hỏi đúng điều cần biết, và tổng hợp số liệu đúng, không thổi phồng.

## Phần 1: Soạn phiếu khảo sát

- Gọn: khoảng 6–10 câu thang 1–5, 1 câu giới thiệu 0–10 (NPS), 1–2 câu mở. Phiếu dài thì người học trả lời qua loa.
- Mỗi câu hỏi một ý. Tránh "Nội dung hay và giảng viên nhiệt tình?" vì gộp hai ý.
- Nhóm câu gợi ý: nội dung hữu ích, độ khó phù hợp, giảng viên dễ hiểu, thời lượng, tài liệu, hỗ trợ, khả năng áp dụng.
- Câu mở nên hỏi cụ thể: "Một điều nên giữ, một điều nên đổi".
- Ghi rõ khảo sát ẩn danh hay không. Đã nói ẩn danh thì không hỏi tên, email, số điện thoại.

## Phần 2: Tổng hợp bằng script

Yêu cầu file CSV có dòng tiêu đề. Bảng điểm cần cột mã người học (không cần tên) và cột điểm. Khảo sát: các câu thang 1–5 được tự nhận diện, cột `nps` thang 0–10.

```bash
python scripts/tong_hop.py --tao-mau ./mau                          # tạo dữ liệu mẫu để thử
python scripts/tong_hop.py --diem diem.csv --cot diem --nhom lop
python scripts/tong_hop.py --khao-sat khao_sat.csv --nhom khoa --json
```

- `--nguong 8,6.5,5` và `--nhan "Tốt,Khá,Đạt,Chưa đạt"` đổi theo quy định của đơn vị. Hỏi người dùng trước, không tự áp ngưỡng nào là "chuẩn".
- Nhóm dưới 5 phiếu tự động bị ẩn khi tách theo nhóm, để không suy ra được ai trả lời.
- Câu mở chỉ được đếm. Claude đọc file và nhóm ý kiến theo chủ đề, không trích nguyên văn ý kiến có chi tiết nhận diện người viết.

## Khung báo cáo

```
## Tóm tắt 3 dòng (điều tốt nhất, vấn đề lớn nhất, đề xuất số 1)
## Số liệu chung: số người, tỷ lệ phản hồi (= số phiếu / số học viên), điểm TB, phân loại
## Từng câu khảo sát: TB, % hài lòng, % chưa hài lòng
## Ý kiến mở theo chủ đề (số ý kiến mỗi chủ đề)
## 3 thay đổi cho khóa sau, mỗi thay đổi gắn với số liệu nào
## Giới hạn của dữ liệu
```

## Nguyên tắc

- Ghi tỷ lệ phản hồi. 12 phiếu trên 80 học viên thì không đại diện cho cả lớp, nói rõ điều đó.
- Không dùng chữ "học viên rất hài lòng" khi số liệu không nói vậy. Mọi con số theo `daotao-kiem-tra-nguon-va-dap-an`.
- Trung bình dễ che giấu nhóm chưa đạt. Luôn xem kèm phân loại và trung vị.
- Danh sách mã cần hỗ trợ chỉ gửi cho người dạy, không công bố (xem `daotao-an-toan-nguoi-hoc`).
- Không dùng kết quả khảo sát ẩn danh để quy trách nhiệm cá nhân.

## Bước tiếp theo

→ `daotao-cham-soc-hoc-vien` cho nhóm cần hỗ trợ, hoặc `daotao-do-hieu-qua-dao-tao` để đo tiếp hiệu quả sau 1–3 tháng.

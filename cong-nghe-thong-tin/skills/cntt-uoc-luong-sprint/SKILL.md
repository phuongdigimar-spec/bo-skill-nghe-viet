---
name: cntt-uoc-luong-sprint
description: 'Lập kế hoạch sprint dựa trên velocity lịch sử: tính velocity trung bình và khoảng dao động, điều chỉnh theo ngày nghỉ của team, dự báo còn bao nhiêu sprint để xong backlog, đề xuất story đưa vào sprint tới theo ưu tiên, kèm script Python. Dùng khi người dùng nói "sprint tới nhận bao nhiêu điểm", "velocity team mình", "bao giờ xong backlog", "sprint planning", "team có 2 người nghỉ phép thì nhận ít lại bao nhiêu", "khách hỏi khi nào release".'
---

# Ước lượng sprint và velocity

Nhận quá nhiều điểm thì sprint nào cũng trễ, team mệt và mất uy tín. Nhận quá ít thì lãng phí. Dùng velocity thật của team, có điều chỉnh theo người vắng mặt, sẽ cho cam kết đáng tin hơn cảm giác.

## Đầu vào cần hỏi

- Điểm hoàn thành thật (story đạt Definition of Done) của 3–6 sprint gần nhất, lấy từ báo cáo của Jira hoặc công cụ tương tự.
- Số người, số ngày làm việc của sprint tới, tổng ngày-người nghỉ (phép, lễ, đào tạo).
- Backlog đã ước lượng điểm và xếp ưu tiên (file CSV hoặc danh sách).

## Bước 1: Chạy script

```bash
python scripts/uoc_luong_sprint.py --tao-mau backlog_mau.csv
python scripts/uoc_luong_sprint.py --velocity 21,18,24,20,17 --nguoi 5 --ngay-sprint 10 --ngay-nghi 6 --csv backlog_mau.csv
```

- `--velocity`: điểm hoàn thành các sprint gần nhất.
- `--backlog`: tổng điểm còn lại nếu không có file CSV.
- `--nguoi`, `--ngay-sprint`, `--ngay-nghi`: để tính hệ số năng lực = (người × ngày − ngày nghỉ) ÷ (người × ngày).
- `--json`: kết quả dạng máy đọc.

Tính tay nếu không chạy được script:

```
Velocity TB = tổng điểm các sprint ÷ số sprint
Năng lực sprint tới = Velocity TB × hệ số năng lực (khoảng: min và max lịch sử × hệ số)
Số sprint cần = làm tròn lên (backlog ÷ năng lực), tính cho cả thấp, TB, cao
```

Ví dụ: velocity 21, 18, 24, 20, 17 có TB 20. Team 5 người, sprint 10 ngày, nghỉ 6 ngày-người: hệ số 44 ÷ 50 = 0,88, năng lực 17,6 điểm. Backlog 45 điểm cần 3 sprint nếu theo TB.

## Bước 2: Trình bày

```markdown
# Kế hoạch sprint <số> | <ngày bắt đầu> → <ngày kết thúc>
Mục tiêu sprint: <một câu>
Năng lực: <TB> điểm (khoảng <thấp>–<cao>), hệ số <…> do <lý do>
Story cam kết: | Mã | Tên | Điểm | Người nhận |
Story dự phòng (làm nếu còn thời gian): …
Rủi ro và phụ thuộc: …
Dự báo backlog: còn <x> điểm, khoảng <a>–<b> sprint
```

## Nguyên tắc

- Velocity là công cụ lập kế hoạch của team, không dùng để so sánh hay chấm điểm từng người. Dùng sai cách sẽ khiến điểm bị thổi phồng và số liệu mất giá trị.
- Không cộng điểm story làm dở vào velocity.
- Khi team đổi người, đổi độ dài sprint, đổi cách chấm điểm thì velocity cũ kém tin cậy. Nói rõ điều này.
- Báo khách khoảng thời gian (lạc quan đến bi quan), không báo một ngày cố định.
- Script chỉ đề xuất. Team quyết định cam kết trong buổi planning.

## Bước tiếp theo

→ `cntt-bao-cao-tien-do` để theo dõi sprint và báo cáo cho khách hoặc lãnh đạo.

---
name: hocthuat-thong-ke-khao-sat
description: 'Phân tích dữ liệu khảo sát định lượng từ file CSV: thống kê mô tả từng biến, kiểm định độ tin cậy thang đo Cronbach alpha, tương quan biến tổng hiệu chỉnh, alpha nếu loại biến, gợi ý bước phân tích tiếp theo và cách diễn giải đúng mức. Có script Python chạy không cần cài thêm thư viện. Dùng khi người dùng nói "chạy Cronbach alpha", "thống kê mô tả mẫu khảo sát", "thang đo này có đạt không", "nên loại biến nào", "kiểm tra độ tin cậy", "diễn giải bảng SPSS này giúp em".'
---

# Thống kê khảo sát và Cronbach alpha

Kiểm tra độ tin cậy thang đo là bước bắt buộc trước khi phân tích sâu hơn. Skill này tính nhanh, minh bạch, để người dùng hiểu số và tự kiểm lại bằng phần mềm chính thức.

## Đầu vào cần hỏi

1. File CSV đã ẩn danh: mỗi dòng một người, mỗi cột một câu, giá trị số (xem `hocthuat-bao-mat-du-lieu-nghien-cuu`).
2. Câu nào thuộc thang đo nào (ví dụ HL1–HL4 là "Hài lòng").
3. Câu nào đảo chiều, thang mấy mức, mã dữ liệu thiếu.
4. Ngưỡng đánh giá mà người hướng dẫn hoặc tài liệu phương pháp của người dùng áp dụng. Claude không tự đặt ngưỡng như quy định cứng.

## Chạy script

```bash
python scripts/thong_ke_khao_sat.py --tao-mau du_lieu_mau.csv
python scripts/thong_ke_khao_sat.py du_lieu_mau.csv --thang-do "HL=HL1,HL2,HL3,HL4" --thang-do "TT=TT1,TT2,TT3"
python scripts/thong_ke_khao_sat.py du_lieu.csv --thang-do "HL=HL1,HL2,HL3" --dao-chieu HL3 --muc-max 5
```

- Không có `--thang-do`: chỉ in thống kê mô tả mọi cột số.
- `--dao-chieu`: mã hóa ngược câu đó theo (min + max − giá trị) trước khi tính alpha.
- Dòng thiếu dữ liệu trong một thang đo bị loại khỏi phép tính alpha của thang đó (xóa theo danh sách). Script báo số dòng dùng được.
- `--json` để lấy kết quả dạng máy đọc.

Công thức: alpha = k/(k−1) × (1 − tổng phương sai từng câu / phương sai tổng điểm), phương sai mẫu (chia n−1). Tương quan biến tổng hiệu chỉnh là tương quan Pearson giữa câu đó và tổng các câu còn lại.

## Khung kết quả

```
Mẫu: n = __ (dùng được cho thang đo X: __)
| Biến | n | TB | ĐLC | Min | Max |

Thang đo HL (k = 4): Cronbach alpha = 0,___
| Câu | TB nếu loại | Tương quan biến tổng hiệu chỉnh | Alpha nếu loại |
Nhận xét: … (so với ngưỡng [nguồn ngưỡng người dùng dùng])
```

## Diễn giải đúng mức

- Alpha cao không chứng minh thang đo đo đúng khái niệm. Đó là độ tin cậy, chưa phải độ giá trị.
- Không loại biến chỉ để alpha đẹp hơn. Cân nhắc nội dung khái niệm, và ghi rõ lý do loại trong bài.
- Alpha quá cao có thể do các câu gần như trùng ý.
- Bước tiếp theo thường là phân tích nhân tố, tương quan, hồi quy. Làm bằng phần mềm thống kê chuyên dụng, script này không thay thế.

## Nguyên tắc

- Không sửa, thêm hay bớt quan sát để ra kết quả mong muốn. Đây là bịa dữ liệu.
- Kết quả cần được người dùng đối chiếu với phần mềm họ báo cáo trong bài.

## Bước tiếp theo

→ `hocthuat-trinh-bay-ket-qua` để đưa kết quả vào bảng và viết diễn giải.

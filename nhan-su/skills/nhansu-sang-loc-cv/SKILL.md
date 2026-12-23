---
name: nhansu-sang-loc-cv
description: Sàng lọc CV và hồ sơ ứng viên bằng bảng tiêu chí có trọng số, gồm điều kiện bắt buộc, thang điểm rõ cho từng mức, và script Python chấm điểm hàng loạt từ file CSV rồi xếp hạng. Dùng khi người dùng nói "có 50 CV, lọc giúp", "chấm điểm ứng viên", "so sánh mấy hồ sơ này", "ai nên gọi phỏng vấn", "làm bảng tiêu chí sàng lọc", "đọc CV này xem có hợp vị trí không", hoặc dán CV và hỏi nhận xét.
---

# Sàng lọc CV có trọng số

Đọc CV theo cảm giác thường thiên về người viết đẹp hoặc người "giống mình". Bảng tiêu chí có trọng số giúp mọi hồ sơ được chấm cùng một thước, và giải thích được vì sao chọn ai.

## Đầu vào cần hỏi

1. JD của vị trí (hoặc chạy `nhansu-viet-jd`).
2. CV hoặc file danh sách ứng viên. Trước khi đọc, áp `nhansu-bao-mat-du-lieu-nhan-su`: đổi tên thành mã `UV-001`, bỏ ảnh, ngày sinh, quê quán, CCCD.
3. Số người muốn mời phỏng vấn.

## Bước 1: Lập bảng tiêu chí

Rút từ JD 3–6 tiêu chí, gán trọng số cộng lại 100. Viết mô tả cho từng mức điểm để hai người chấm cho ra kết quả gần nhau.

| Tiêu chí | Trọng số | 1 điểm | 3 điểm | 5 điểm |
|---|---|---|---|---|
| Kinh nghiệm việc tương tự | 30 | Chưa làm | Làm 1–2 năm | Làm trên 3 năm, có kết quả cụ thể |
| Kỹ năng chuyên môn | 30 | Không thể hiện | Có nêu, chưa có bằng chứng | Có ví dụ, sản phẩm, chứng chỉ |
| Giao tiếp (qua cách viết hồ sơ, thư) | 20 | Khó hiểu | Rõ ràng | Rõ, gọn, đúng trọng tâm |
| Phù hợp lịch làm, địa điểm | 20 | Không khớp | Khớp một phần | Khớp hoàn toàn |

Điều kiện bắt buộc (ví dụ "có bằng lái hạng phù hợp") để riêng, không trộn vào điểm. Không dùng giới tính, tuổi, quê quán, hôn nhân, ngoại hình làm tiêu chí (xem `nhansu-chong-thien-kien`).

## Bước 2: Chấm

- **Ít CV (dưới 10)**: đọc từng CV, điền điểm kèm một câu bằng chứng trích từ CV cho mỗi tiêu chí.
- **Nhiều CV**: người dùng hoặc Claude điền điểm vào CSV (cột `ma_ung_vien` và mỗi tiêu chí một cột), rồi chạy script:

```bash
python scripts/cham_diem_ung_vien.py ung_vien.csv --tieu-chi "kinh_nghiem:30,chuyen_mon:30,giao_tiep:20,phu_hop_lich:20" --bat-buoc "kinh_nghiem>=2" --top 10 --xuat ket_qua.csv
```

- Chạy không tham số để xem ví dụ với dữ liệu mẫu. `--tao-mau ung_vien.csv` tạo file mẫu để điền.
- Script tự từ chối tiêu chí nhạy cảm (giới tính, tuổi, quê quán…) và bỏ qua các cột đó nếu có trong file.
- Ô trống được tính 0 và được đánh dấu "thiếu điểm" để người chấm bổ sung.

## Bước 3: Trình bày

```
Vị trí: <...>   Số hồ sơ: <n>   Đạt bắt buộc: <m>
| Hạng | Mã | Điểm/100 | Điểm mạnh (bằng chứng) | Điểm cần hỏi thêm khi phỏng vấn |
Đề xuất mời phỏng vấn: <danh sách mã>
Hồ sơ sát ngưỡng nên người phụ trách xem lại: <mã>
```

## Nguyên tắc

- Điểm là công cụ hỗ trợ. Người phụ trách xem lại và quyết định ai được mời.
- Khoảng trống trong CV (nghỉ sinh con, chăm người nhà, chuyển nghề) không tự động trừ điểm. Ghi thành câu hỏi phỏng vấn nếu thật sự liên quan.
- Không tra mạng xã hội của ứng viên để chấm điểm.

## Bước tiếp theo

→ `nhansu-cau-hoi-phong-van` để soạn câu hỏi STAR đào sâu đúng những điểm còn nghi vấn của từng ứng viên.

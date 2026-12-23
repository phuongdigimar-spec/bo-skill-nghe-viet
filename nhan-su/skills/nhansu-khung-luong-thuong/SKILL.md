---
name: nhansu-khung-luong-thuong
description: Xây khung lương theo bậc và vị trí, quy chế thưởng (theo KPI, doanh số, dự án, cuối năm), cách xét tăng lương công bằng, và bảng tính thưởng minh bạch từ số liệu. Dùng khi người dùng nói "xây thang bảng lương", "nhân viên cùng vị trí lương lệch nhau", "làm quy chế thưởng doanh số", "tính thưởng tháng theo KPI", "tăng lương bao nhiêu là hợp lý", "thưởng Tết chia thế nào", "lương có cạnh tranh không".
---

# Khung lương và tính thưởng

Nhân viên thường chấp nhận mức lương chưa cao, nhưng khó chấp nhận cảm giác bất công. Khung lương và quy chế thưởng viết rõ giúp trả lời được câu "vì sao tôi nhận mức này".

## Đầu vào cần hỏi

1. Danh sách vị trí, số người mỗi vị trí, mức lương hiện tại (dùng mã, chỉ người có quyền mới gửi).
2. Ngân sách quỹ lương, quỹ thưởng kỳ này.
3. Nguồn tham khảo lương thị trường người dùng có (báo cáo lương, tin tuyển dụng tương tự, kèm ngày). Không có thì ghi "chưa so thị trường".
4. Mục tiêu: giữ người, thu hút người, kiểm soát chi phí.

## Phần A: Khung lương

1. Nhóm vị trí thành các ngạch theo mức độ trách nhiệm, độ khó, ảnh hưởng (ví dụ: nhân viên, chuyên viên/trưởng ca, quản lý).
2. Mỗi ngạch một dải lương: mức thấp, giữa, cao. Độ rộng dải và độ chồng lấn giữa các ngạch do tổ chức chọn.
3. Ghi tiêu chí lên bậc trong ngạch (năng lực, thâm niên, kết quả đánh giá).
4. Đặt từng người lên khung, đánh dấu người dưới mức thấp hoặc trên mức cao để xử lý dần.

```
| Ngạch | Vị trí | Mức thấp | Mức giữa | Mức cao | Tiêu chí lên bậc | Nguồn tham khảo |
```

## Phần B: Quy chế thưởng

```
Loại thưởng: <KPI tháng / doanh số / dự án / cuối năm>
Đối tượng: <...>   Điều kiện nhận: <đủ công, không vi phạm...>
Công thức: <ví dụ: Thưởng = Mức thưởng mục tiêu × % hoàn thành KPI (trần 120%, dưới 70% không thưởng)>
Kỳ tính & ngày chi: <...>
Trường hợp đặc biệt: nghỉ giữa kỳ, chuyển vị trí, nghỉ thai sản
```

Ví dụ minh họa (số giả định): mức thưởng mục tiêu 2.000.000đ, hoàn thành 90% → thưởng 1.800.000đ.

## Phần C: Tính thưởng từ số liệu

Nhận bảng KPI thực tế đã chốt, tính cho từng mã nhân viên, trình bày công thức từng dòng để kiểm tra lại được. Với dữ liệu nhiều, viết script Python dùng thư viện `csv` để tính. Luôn để bảng kết quả cho người duyệt xem lại trước khi chi.

## Xét tăng lương

Căn cứ gợi ý: kết quả đánh giá, vị trí trong dải lương (người thấp trong dải và làm tốt nên ưu tiên), ngân sách. Kiểm tra chênh lệch giữa nhóm nam và nữ cùng vị trí, cùng mức kết quả. Có chênh mà không giải thích được bằng tiêu chí công việc thì cần xem lại.

## Nguyên tắc

- Không bịa mức lương thị trường, mức lương tối thiểu vùng, tỷ lệ đóng bảo hiểm, thuế thu nhập cá nhân. Hỏi nguồn, hoặc ghi "cần kiểm tra theo quy định hiện hành", và nhắc người dùng đối chiếu với kế toán.
- Lương từng người là dữ liệu mật. Báo cáo chung chỉ dùng số tổng hoặc trung vị theo nhóm.
- AI tính và đề xuất. Mức lương thưởng cuối cùng do người có thẩm quyền duyệt.

## Bước tiếp theo

→ `nhansu-thong-bao-noi-bo` để công bố quy chế thưởng mới rõ ràng, hoặc `nhansu-so-tay-noi-quy` để đưa chính sách vào sổ tay nhân viên.

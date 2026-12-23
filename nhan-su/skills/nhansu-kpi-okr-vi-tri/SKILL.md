---
name: nhansu-kpi-okr-vi-tri
description: Xây bộ KPI hoặc OKR cho từng vị trí và từng nhóm, nối từ mục tiêu của tổ chức xuống việc hằng ngày, có công thức tính, nguồn dữ liệu, chỉ tiêu, trọng số và tần suất theo dõi. Dùng khi người dùng nói "đặt KPI cho nhân viên bán hàng", "làm OKR quý cho team marketing", "KPI cho kế toán, thủ kho, phục vụ", "KPI này đo sao", "nhân viên kêu KPI không công bằng", "nên dùng KPI hay OKR", "gắn KPI với thưởng".
---

# KPI và OKR theo vị trí

KPI đo việc vận hành đều đặn có đạt chuẩn không. OKR dùng để đẩy một thay đổi lớn trong một quý. Chỉ tiêu tốt giúp nhân viên tự biết mình đang làm tốt hay chưa mà không cần chờ sếp nhận xét.

## Đầu vào cần hỏi

1. Vị trí hoặc nhóm, JD, mục tiêu của tổ chức/bộ phận kỳ này.
2. Dữ liệu đang có: phần mềm bán hàng, chấm công, CRM, sổ sách. Không có dữ liệu thì không đặt KPI đó, hoặc phải tạo cách ghi nhận trước.
3. Số liệu hiện tại (mức nền) để đặt chỉ tiêu thực tế. Không có thì ghi "chưa có mức nền, theo dõi 1 tháng rồi chốt".
4. Có gắn với thưởng không (nếu có, nối sang `nhansu-khung-luong-thuong`).

## Quy trình

1. Viết 1 câu: vị trí này tồn tại để tạo ra kết quả gì.
2. Chọn 3–5 KPI, cân bằng giữa kết quả (doanh số, sản lượng) và chất lượng (lỗi, khiếu nại, đánh giá khách). Chỉ đo một chiều sẽ kéo hành vi lệch, ví dụ chạy số mà bỏ chất lượng.
3. Mỗi KPI ghi đủ: công thức, nguồn dữ liệu, chỉ tiêu, trọng số, tần suất.
4. Kiểm tra: nhân viên có kiểm soát được phần lớn kết quả này không. Nếu không, đổi sang chỉ số họ tác động được.

## Khung KPI

| KPI | Công thức | Nguồn | Mức nền | Chỉ tiêu | Trọng số | Tần suất |
|---|---|---|---|---|---|---|
| Doanh số cá nhân | Tổng tiền đơn đã thanh toán | Phần mềm bán hàng | ... | ... | 40% | Tuần |
| Tỷ lệ khách khiếu nại | Số khiếu nại ÷ số đơn | Sổ CSKH | ... | ... | 20% | Tháng |

Cách tính điểm gợi ý: % hoàn thành từng KPI (có trần, ví dụ tối đa 120%) × trọng số, cộng lại. Thống nhất trước cách làm tròn và trường hợp dữ liệu thiếu.

## Khung OKR (một quý)

```
Mục tiêu (O): <câu truyền cảm hứng, định tính>
  KR1: <số đo được, từ X lên Y>
  KR2: ...
  KR3: ...
Việc chính để đạt: <3–5 đầu việc>
Kiểm tra: hằng tuần 15 phút, chấm 0–1.0 cuối quý
```

OKR nên đặt hơi tham vọng và không gắn trực tiếp với thưởng, vì gắn thưởng khiến mọi người đặt mục tiêu an toàn.

## Nguyên tắc

- Không bịa mức chỉ tiêu "chuẩn ngành". Dùng số liệu của chính tổ chức hoặc nguồn người dùng đưa.
- Ít mà rõ tốt hơn nhiều mà rối. Trên 6 KPI một người thường không theo dõi nổi.
- Trao đổi với nhân viên trước khi chốt, để họ hiểu và cam kết.

## Bước tiếp theo

→ `nhansu-danh-gia-hieu-suat` khi đến kỳ đánh giá, dùng chính bộ KPI này làm căn cứ.

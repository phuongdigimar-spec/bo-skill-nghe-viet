---
name: dulich-doanh-thu-phong
description: 'Quản lý doanh thu phòng cho khách sạn, homestay, resort: tính công suất phòng, giá phòng bình quân (ADR), doanh thu trên mỗi phòng sẵn có (RevPAR) theo ngày và theo kỳ, đọc xu hướng, thử kịch bản tăng giá hoặc giảm giá, đề xuất giá theo ngày trong tuần, mùa, sự kiện, quy tắc lưu trú tối thiểu. Kèm script Python. Dùng khi quản lý nói "tính công suất tháng này", "ADR với RevPAR là gì", "giảm giá để lấp phòng có lợi không", "cuối tuần nên tăng giá bao nhiêu", "mùa thấp điểm làm gì", hoặc gửi file doanh thu phòng từ PMS.'
---

# Quản lý doanh thu phòng

Phòng trống hôm nay không bán lại được ngày mai. Nhưng hạ giá để lấp đầy chưa chắc có lợi: công suất tăng mà giá giảm sâu thì doanh thu trên mỗi phòng có thể thấp hơn. Ba chỉ số cơ bản giúp nhìn rõ chuyện này.

## Ba chỉ số

```
Công suất % = đêm phòng đã bán ÷ đêm phòng sẵn sàng bán
ADR = doanh thu phòng ÷ đêm phòng đã bán
RevPAR = doanh thu phòng ÷ đêm phòng sẵn sàng bán = ADR × công suất
```

Đêm phòng sẵn sàng đã trừ phòng hỏng, phòng dùng nội bộ. Doanh thu phòng không gồm ăn uống, dịch vụ khác. Hỏi rõ doanh thu đã trừ hoa hồng OTA và thuế chưa, và dùng thống nhất cho mọi kỳ.

## Bước 1: Tính bằng script

```bash
python scripts/chi_so_phong.py --tao-mau tuan.csv
python scripts/chi_so_phong.py --file tuan.csv
python scripts/chi_so_phong.py --phong-san-sang 900 --phong-ban 630 --doanh-thu 567000000
python scripts/chi_so_phong.py --file tuan.csv --thu-gia 950000 --thu-cong-suat 70
```

File mẫu là dữ liệu giả. Dữ liệu thật xuất từ PMS hoặc sổ phòng.

## Bước 2: Đọc số

- So theo ngày trong tuần: ngày nào công suất thấp, ngày nào gần đầy mà giá vẫn thấp.
- So cùng kỳ năm trước hoặc tháng trước nếu có. Không so với "trung bình thị trường" khi không có nguồn.
- Tách theo kênh (trực tiếp, OTA, đại lý) và theo loại phòng nếu dữ liệu có.

## Bước 3: Thử kịch bản và đề xuất

| Tình huống | Hướng cân nhắc |
|---|---|
| Ngày gần đầy, đặt sớm | Tăng giá dần, áp lưu trú tối thiểu cho ngày cao điểm |
| Ngày vắng kéo dài | Gói giá trị cộng thêm (ăn sáng, đưa đón) trước khi giảm giá trơn |
| Giảm giá để tăng công suất | Dùng `--thu-gia --thu-cong-suat` xem RevPAR có tăng không |
| Sự kiện lớn gần cơ sở | Xác nhận lịch sự kiện từ nguồn chính thức trước khi đổi giá |

Kịch bản là phép tính "nếu thì", không phải dự báo. Công suất sau khi đổi giá là giả định, ghi rõ.

## Khung kết quả

```
KỲ: <...> | Nguồn: <file PMS, ngày xuất>
Công suất ...% | ADR ... | RevPAR ... | So kỳ trước: ...
Ngày yếu: <...> | Ngày mạnh: <...>
Đề xuất giá: <ngày/loại phòng → giá> | Giả định: <...> | Theo dõi lại: <ngày>
```

## Nguyên tắc

- Giá hiển thị cho khách phải đúng giá thật, ghi rõ thuế phí. Không tăng giá rồi ghi giảm ảo.
- Giữ chênh lệch giá giữa các kênh theo hợp đồng OTA đang có, hỏi nếu chưa rõ.
- Quản lý quyết định giá cuối cùng.

## Bước tiếp theo

→ `dulich-kenh-ota` để cập nhật giá và chính sách lên các kênh. → `dulich-bao-cao-van-hanh` để đưa chỉ số vào báo cáo tháng.

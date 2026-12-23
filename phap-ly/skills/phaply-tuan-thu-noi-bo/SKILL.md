---
name: phaply-tuan-thu-noi-bo
description: 'Lập và rà checklist tuân thủ pháp luật nội bộ cho doanh nghiệp theo từng mảng: giấy phép và đăng ký, lao động, thuế và hóa đơn, bảo vệ dữ liệu cá nhân, quảng cáo, an toàn, môi trường, hợp đồng; ghi căn cứ cần tra, tần suất, người phụ trách, bằng chứng. Dùng khi người dùng nói "lập checklist tuân thủ", "công ty đang thiếu giấy phép gì", "chuẩn bị đoàn kiểm tra", "rà soát pháp lý định kỳ", "quy định mới cần làm gì", "tự kiểm tra trước khi cơ quan nhà nước làm việc".'
---

# Tuân thủ nội bộ

Doanh nghiệp thường bị xử phạt không phải vì cố ý vi phạm, mà vì không ai được giao theo dõi một nghĩa vụ định kỳ. Checklist tuân thủ biến các nghĩa vụ rải rác thành danh sách có người phụ trách, tần suất và bằng chứng, xem lại được trước mỗi kỳ kiểm tra.

## Đầu vào

1. Ngành nghề, địa điểm hoạt động, quy mô lao động, loại hình (lấy từ `ho-so-phap-ly.md`).
2. Giấy phép, chứng nhận đang có và ngày hết hạn.
3. Các văn bản pháp luật người dùng đã cung cấp hoặc đã tóm tắt qua `phaply-tom-tat-van-ban-phap-luat`.
4. Kết quả kiểm tra, thanh tra lần trước (nếu có).

## Mảng cần rà

Liệt kê nghĩa vụ chung theo mảng. Căn cứ, tần suất, thời hạn cụ thể đều để `[cần tra văn bản hiện hành]` cho đến khi được kiểm tra qua `phaply-kiem-tra-hieu-luc-van-ban`.

| Mảng | Câu hỏi rà soát chung |
|---|---|
| Đăng ký, giấy phép | Ngành nghề đăng ký khớp hoạt động thực tế? Giấy phép con còn hạn? Thông tin đăng ký đã cập nhật? |
| Lao động | Hợp đồng lao động đủ, nội quy, thỏa ước (nếu có), bảo hiểm, an toàn vệ sinh lao động |
| Thuế, hóa đơn | Kê khai đúng kỳ, hóa đơn điện tử, chứng từ chi phí |
| Dữ liệu cá nhân | Có chính sách, sự đồng ý, phân quyền truy cập, quy trình khi lộ dữ liệu |
| Quảng cáo, thương mại | Nội dung quảng cáo có căn cứ, khuyến mại có thủ tục theo quy định |
| Hợp đồng | Mẫu chuẩn được rà định kỳ, sổ theo dõi hợp đồng, thẩm quyền ký |
| Ngành đặc thù | Điều kiện kinh doanh riêng của ngành: hỏi người dùng và luật sư |

## Khung checklist

```
CHECKLIST TUÂN THỦ | Đơn vị: … | Kỳ rà: … | Người rà: …
| # | Mảng | Nghĩa vụ | Căn cứ (tình trạng kiểm tra) | Tần suất/hạn | Phụ trách | Bằng chứng | Trạng thái |
Trạng thái: ✅ đạt / ⚠️ thiếu bằng chứng / ❌ chưa làm / ❓ chưa rõ có áp dụng không
```

## Kết quả rà soát

1. Tổng số nghĩa vụ, số đạt, thiếu, chưa làm, chưa rõ.
2. Danh sách ❌ xếp theo mức rủi ro, đề xuất việc cụ thể và hạn.
3. Danh sách ❓ cần luật sư hoặc cơ quan quản lý hướng dẫn.
4. Mốc định kỳ đưa vào `phaply-lich-thoi-han`.

## Nguyên tắc

- Không tự nêu mức phạt, thời hạn nộp, ngưỡng áp dụng theo trí nhớ.
- "Chưa rõ có áp dụng không" là câu trả lời hợp lệ, tốt hơn đoán.
- Checklist là công cụ tự rà, không xác nhận doanh nghiệp đã tuân thủ đầy đủ.

## Bước tiếp theo

→ `phaply-bao-cao-phap-che` để báo cáo kết quả rà soát cho ban giám đốc.

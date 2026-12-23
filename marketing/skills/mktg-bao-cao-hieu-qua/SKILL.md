---
name: mktg-bao-cao-hieu-qua
description: 'Lập báo cáo hiệu quả marketing tuần/tháng/chiến dịch từ số liệu người dùng đưa (file xuất mạng xã hội, Ads Manager, Google Analytics, email, CRM, doanh số): chỉ số chính theo mục tiêu, so với kỳ trước và kế hoạch, kênh và nội dung hiệu quả nhất, nhận định có số liệu, việc cần làm kỳ sau. Viết được bản cho sếp, cho khách hàng agency, hoặc bản trình bày ngắn. Dùng khi người dùng nói "làm báo cáo marketing", "báo cáo tháng cho sếp", "report cho khách", "tổng kết chiến dịch", "kênh nào hiệu quả", "họp đầu tuần cần số".'
---

# Báo cáo hiệu quả marketing

Báo cáo không phải nơi dồn hết mọi chỉ số. Nó cần trả lời ba câu: **đã đạt mục tiêu chưa, vì sao, và kỳ tới làm gì**. Người đọc bận nên tóm tắt phải đứng một mình được.

## Bước 1: Gom và làm sạch dữ liệu

- Hỏi kỳ báo cáo, mục tiêu đã đặt (từ kế hoạch), người đọc (sếp, khách agency, đội nội bộ).
- Mở từng file, lập bảng ánh xạ cột. Ghi rõ định nghĩa: "tiếp cận" hay "hiển thị", "click liên kết" hay "mọi click", chuyển đổi tính theo nền tảng hay theo đơn thực tế.
- Bỏ thông tin cá nhân của khách (tên, số điện thoại, email) trước khi phân tích và trình bày.
- Kiểm tra kỳ so sánh có cùng độ dài, cùng định nghĩa không.

## Bước 2: Chọn chỉ số theo mục tiêu

| Mục tiêu | Chỉ số chính | Chỉ số hỗ trợ |
|---|---|---|
| Nhận biết | Tiếp cận, lượt xem, tăng người theo dõi | Tần suất, tìm kiếm tên thương hiệu |
| Tương tác | Tỷ lệ tương tác, lượt chia sẻ, lưu, bình luận | Thời gian xem video |
| Lưu lượng | Lượt truy cập, CTR | Tỷ lệ thoát, thời gian trên trang |
| Lead / chuyển đổi | Số lead/đơn, CPA, tỷ lệ chuyển đổi | Chất lượng lead (theo phản hồi sales) |
| Doanh thu | Doanh thu, ROAS, lợi nhuận sau chi phí marketing | Giá trị đơn, tỷ lệ mua lại |

Tính bằng công cụ chạy code hoặc công thức bảng tính, không nhẩm. Số liệu ads có thể dùng script của `mktg-doc-so-lieu-ads`.

## Bước 3: Nhận định

Mỗi nhận định đi kèm số liệu. Khi một chỉ số thay đổi, tách ra xem đến từ kênh, nội dung hay chiến dịch nào. Chỉ nói nguyên nhân khi dữ liệu ủng hộ, còn lại ghi "có thể do…, cần kiểm tra…". Không có kế hoạch hay kỳ trước thì không bịa phần so sánh.

## Kết quả trả về

```
# Báo cáo marketing <kỳ>
## Tóm tắt 3 dòng (đạt/chưa đạt mục tiêu, điểm sáng, vấn đề)
## Chỉ số chính so với mục tiêu và kỳ trước
| Chỉ số | Kế hoạch | Thực tế | % đạt | Kỳ trước | Thay đổi |
## Theo kênh
## Top 3 nội dung/quảng cáo tốt nhất & kém nhất (vì sao)
## Ngân sách: đã chi / kế hoạch, chi phí trên kết quả
## Nhận định (mỗi ý có số liệu)
## Việc cần làm kỳ tới (việc, người phụ trách, hạn)
## Ghi chú dữ liệu, định nghĩa & giả định
```

Bản cho khách agency: thêm phần "công việc đã thực hiện" và giữ ngôn ngữ dễ hiểu. Cần biểu đồ thì vẽ đường theo thời gian cho xu hướng, cột cho so sánh kênh. Cần file thì xuất Excel hoặc slide.

## Nguyên tắc

- Mọi số truy được về file gốc (`mktg-chong-bia-so-lieu`).
- Không giấu kết quả xấu. Báo cáo trung thực giúp ra quyết định đúng và giữ được niềm tin.

## Bước tiếp theo

→ `mktg-chong-bia-so-lieu` để soát số trước khi gửi. → `mktg-ke-hoach-ngan-sach` để lên kế hoạch kỳ sau.

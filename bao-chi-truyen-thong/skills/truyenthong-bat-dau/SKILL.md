---
name: truyenthong-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill báo chí, PR và truyền thông doanh nghiệp. Lập hồ sơ truyền thông một lần (vai trò, tổ chức, người phát ngôn, thông điệp, quy trình duyệt, kênh báo chí) rồi chọn chuỗi skill truyenthong-* đúng thứ tự. Dùng khi người dùng nói "tôi làm PR, giúp tôi bắt đầu", "tôi là phóng viên, nên dùng skill nào", "chuẩn bị ra mắt sản phẩm với báo chí", "công ty sắp có tin xấu", "lên kế hoạch truyền thông quý", hoặc chưa rõ nên gọi skill nào trong bộ.'
---

# Bắt đầu: hồ sơ truyền thông và chọn luồng việc

Bộ `truyenthong-*` phục vụ hai phía của cùng một nghề: người viết báo (phóng viên, biên tập viên) và người làm việc với báo chí (PR in-house, agency, truyền thông nội bộ). Nội dung quảng cáo và mạng xã hội bán hàng đã có bộ `marketing/` lo. Bộ này tập trung vào tin tức, quan hệ báo chí, phát ngôn và khủng hoảng.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm `ho-so-truyen-thong.md` trong thư mục làm việc. Có thì đọc. Chưa có thì hỏi gọn một lần, thiếu gì để "chưa rõ":

1. Vai trò: phóng viên, biên tập viên, PR in-house, PR agency, truyền thông nội bộ.
2. Tổ chức: tên cơ quan báo chí hoặc doanh nghiệp, lĩnh vực, mảng phụ trách.
3. Người phát ngôn chính thức và người có quyền duyệt nội dung ra ngoài.
4. Thông điệp cốt lõi hiện tại (với PR) hoặc chuẩn mực tòa soạn, sổ tay văn phong (với phóng viên).
5. Kênh báo chí trọng tâm: báo điện tử, báo in, truyền hình, phát thanh, báo chuyên ngành.
6. Điều nhạy cảm: chủ đề đang tranh chấp, thông tin chưa được công bố, cam kết bảo mật.

```markdown
# Hồ sơ truyền thông: <tên tổ chức>
- Vai trò người dùng:
- Lĩnh vực / mảng:
- Người phát ngôn / người duyệt:
- Thông điệp cốt lõi hoặc chuẩn mực tòa soạn:
- Kênh báo chí trọng tâm:
- Chủ đề nhạy cảm, thông tin chưa công bố:
- Cập nhật lần cuối: <ngày>
```

Hồ sơ không chứa số điện thoại riêng của nhà báo hay danh tính nguồn tin. Những thứ đó để ở nơi riêng, xem `truyenthong-bao-mat-nguon-tin`.

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Viết một bài báo | `truyenthong-len-de-tai-tac-nghiep` → `truyenthong-chuan-bi-phong-van` → `truyenthong-kiem-chung-thong-tin` → `truyenthong-viet-tin-bai` → `truyenthong-bien-tap-ban-thao` |
| Bài có sai sót, bị khiếu nại | `truyenthong-dinh-chinh-phan-hoi` → `truyenthong-dao-duc-nghe-bao` |
| Công bố tin doanh nghiệp | `truyenthong-thong-cao-bao-chi` → `truyenthong-bo-tai-lieu-bao-chi` → `truyenthong-danh-sach-va-tiep-can-bao-chi` |
| Họp báo, sự kiện ra mắt | `truyenthong-chuan-bi-phat-ngon` → `truyenthong-hop-bao-su-kien` → `truyenthong-theo-doi-diem-bao` |
| Có dấu hiệu khủng hoảng | `truyenthong-xu-ly-khung-hoang` → `truyenthong-chuan-bi-phat-ngon` → `truyenthong-truyen-thong-noi-bo` |
| Lập kế hoạch quý/năm | `truyenthong-ke-hoach-truyen-thong` → `truyenthong-danh-sach-va-tiep-can-bao-chi` |
| Báo cáo tháng cho sếp | `truyenthong-theo-doi-diem-bao` → `truyenthong-bao-cao-hieu-qua-truyen-thong` |
| Thông báo thay đổi trong công ty | `truyenthong-truyen-thong-noi-bo` |

Bốn skill nền chạy cùng mọi việc:
- `truyenthong-chong-bia-so-lieu`: số liệu, trích dẫn, ngày tháng đều có nguồn.
- `truyenthong-kiem-chung-thong-tin`: thông tin quan trọng phải được xác nhận từ nhiều nguồn độc lập.
- `truyenthong-dao-duc-nghe-bao`: quyền riêng tư, nguồn ẩn danh, không bịa lời ai.
- `truyenthong-bao-mat-nguon-tin`: giữ kín nguồn tin, danh bạ, tài liệu nội bộ.

## Nguyên tắc chung

- Không bịa trích dẫn, số liệu, sự kiện. Thiếu thì hỏi hoặc ghi `[cần xác nhận]`.
- Quy định về báo chí, quảng cáo, dữ liệu cá nhân chỉ nêu chung, luôn nhắc kiểm tra văn bản hiện hành.
- Claude soạn và rà soát. Tổng biên tập, người phát ngôn, lãnh đạo doanh nghiệp quyết định cuối và chịu trách nhiệm.
- Mỗi kết quả kết thúc bằng một gợi ý bước tiếp theo.

## Bước tiếp theo

→ Đi theo dòng đầu tiên của luồng đã chọn. Chưa rõ thì bắt đầu với `truyenthong-ke-hoach-truyen-thong` (PR) hoặc `truyenthong-len-de-tai-tac-nghiep` (phóng viên).

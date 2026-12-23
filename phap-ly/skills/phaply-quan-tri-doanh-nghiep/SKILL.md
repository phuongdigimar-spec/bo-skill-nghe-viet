---
name: phaply-quan-tri-doanh-nghiep
description: 'Hỗ trợ hồ sơ quản trị doanh nghiệp: thông báo mời họp, chương trình họp, biên bản và nghị quyết của hội đồng thành viên, hội đồng quản trị, đại hội đồng cổ đông, quyết định của chủ sở hữu, giấy ủy quyền, danh mục hồ sơ thay đổi đăng ký doanh nghiệp. Đối chiếu điều lệ công ty. Dùng khi người dùng nói "soạn biên bản họp hội đồng thành viên", "nghị quyết bổ nhiệm giám đốc", "chuẩn bị đại hội cổ đông", "làm giấy ủy quyền ký hợp đồng", "thay đổi người đại diện cần giấy tờ gì".'
---

# Hồ sơ quản trị doanh nghiệp

Một nghị quyết sai thủ tục triệu tập hoặc không đủ tỷ lệ biểu quyết có thể bị yêu cầu hủy, kéo theo các hợp đồng và quyết định dựa trên nó. Điều lệ công ty thường quy định cụ thể hơn luật về triệu tập, tỷ lệ, thẩm quyền, nên luôn đối chiếu điều lệ trước.

## Đầu vào

1. Loại hình doanh nghiệp và cơ quan ra quyết định (chủ sở hữu, hội đồng thành viên, hội đồng quản trị, đại hội đồng cổ đông).
2. Điều lệ công ty hiện hành (bản người dùng cung cấp).
3. Nội dung cần thông qua: bổ nhiệm, miễn nhiệm, phê duyệt hợp đồng, tăng vốn, chia lợi nhuận, sửa điều lệ.
4. Danh sách thành viên hoặc cổ đông, tỷ lệ sở hữu (che khi chia sẻ, xem `phaply-bao-mat-ho-so`).

## Bước 1: Kiểm tra thủ tục theo điều lệ

```
| Hạng mục | Điều lệ quy định (điều …) | Thực tế | Đạt? |
| Người có quyền triệu tập | | | |
| Thời hạn gửi thông báo mời họp | | | |
| Điều kiện tiến hành họp | | | |
| Tỷ lệ biểu quyết thông qua nội dung này | | | |
| Hình thức: họp, lấy ý kiến bằng văn bản, trực tuyến | | | |
```

Điều lệ không quy định hoặc không có điều lệ: ghi `[cần đối chiếu quy định hiện hành về doanh nghiệp]`, không tự nêu tỷ lệ.

## Bước 2: Soạn văn bản

**Biên bản họp:** tên công ty, thời gian, địa điểm, thành phần và tỷ lệ dự họp, chủ tọa, thư ký, chương trình, ý kiến phát biểu chính, kết quả biểu quyết từng nội dung (tán thành, không tán thành, không có ý kiến), thời điểm kết thúc, chữ ký.

**Nghị quyết/quyết định:** căn cứ (điều lệ, biên bản họp ngày …), các điều quyết nghị viết rõ ràng, hiệu lực, người thi hành.

**Giấy ủy quyền:** người ủy quyền, người được ủy quyền, phạm vi cụ thể (loại hợp đồng, giá trị tối đa), thời hạn, có được ủy quyền lại không.

## Bước 3: Việc sau họp

- Thay đổi phải đăng ký hoặc thông báo với cơ quan đăng ký kinh doanh: lập danh mục hồ sơ, thời hạn ghi `[cần tra quy định hiện hành]`, đưa vào `phaply-lich-thoi-han`.
- Cập nhật sổ đăng ký thành viên/cổ đông, danh sách người được ủy quyền ký trong `ho-so-phap-ly.md`.
- Lưu bản gốc có chữ ký theo quy định nội bộ.

## Nguyên tắc

- Biên bản ghi đúng diễn biến thật, không soạn "biên bản hợp thức hóa" cho cuộc họp không diễn ra.
- Tỷ lệ biểu quyết tính đúng theo phần vốn góp hoặc số cổ phần có quyền biểu quyết, ghi công thức.
- Sửa điều lệ, tăng giảm vốn, chuyển nhượng phần vốn, tái cấu trúc: khuyên luật sư rà trước khi ký.

## Bước tiếp theo

→ `phaply-lich-thoi-han` để theo dõi hạn đăng ký thay đổi, hoặc `phaply-tuan-thu-noi-bo` để cập nhật checklist tuân thủ định kỳ.

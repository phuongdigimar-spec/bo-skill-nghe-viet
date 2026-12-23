---
name: hocthuat-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Học thuật, dùng cho sinh viên làm khóa luận, học viên cao học viết luận văn, nghiên cứu sinh, giảng viên viết bài báo và hướng dẫn sinh viên. Dùng khi người dùng nói chung chung như "tôi sắp làm luận văn", "giúp tôi nghiên cứu", "viết bài báo khoa học bắt đầu từ đâu", "đề tài của tôi nên làm gì trước", "chuẩn bị bảo vệ", hoặc chưa rõ gọi skill nào. Skill này hỏi bối cảnh một lần, lập hồ sơ nghiên cứu, rồi chỉ ra chuỗi skill hocthuat-* đúng thứ tự.'
---

# Bắt đầu: hồ sơ nghiên cứu và chọn luồng việc

Bộ skill `hocthuat-*` dùng cho mọi ngành: kinh tế, quản trị, giáo dục, y tế công cộng, kỹ thuật, xã hội học… Các skill dùng chung một **hồ sơ nghiên cứu**, để người dùng không phải kể lại bối cảnh mỗi lần.

## Bước 1: Lập hoặc đọc hồ sơ nghiên cứu

Tìm file `ho-so-nghien-cuu.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thiếu thì để "chưa rõ":

1. Vai trò: sinh viên, học viên cao học, nghiên cứu sinh, giảng viên.
2. Loại sản phẩm: tiểu luận, khóa luận, luận văn, luận án, bài báo, đề tài cấp cơ sở.
3. Ngành, tên đề tài (dự kiến), hướng tiếp cận: định lượng, định tính, hỗn hợp.
4. Trường/khoa và quy định đang áp dụng: mẫu trình bày, kiểu trích dẫn (APA, IEEE, Harvard…), quy định về dùng AI.
5. Người hướng dẫn, mốc nộp đề cương, nộp bản thảo, bảo vệ.
6. Ngôn ngữ viết: tiếng Việt, tiếng Anh, song ngữ.

Ghi vào `ho-so-nghien-cuu.md`:

```markdown
# Hồ sơ nghiên cứu: <tên đề tài>
- Vai trò / loại sản phẩm:
- Ngành / hướng tiếp cận:
- Trường, khoa / kiểu trích dẫn:
- Quy định dùng AI của trường: <đã có văn bản / chưa rõ>
- Người hướng dẫn:
- Mốc thời gian:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Mới bắt đầu, chưa có đề tài | `hocthuat-chon-de-tai` → `hocthuat-tong-quan-tai-lieu` → `hocthuat-de-cuong-nghien-cuu` → `hocthuat-ke-hoach-tien-do` |
| Làm khảo sát định lượng | `hocthuat-thiet-ke-bang-hoi` → `hocthuat-bao-mat-du-lieu-nghien-cuu` → `hocthuat-thong-ke-khao-sat` → `hocthuat-trinh-bay-ket-qua` |
| Viết bản thảo luận văn/bài báo | `hocthuat-viet-phuong-phap` → `hocthuat-trinh-bay-ket-qua` → `hocthuat-sua-van-phong-hoc-thuat` → `hocthuat-danh-muc-tai-lieu` |
| Nộp bài báo | `hocthuat-chon-tap-chi-nop-bai` → `hocthuat-tra-loi-phan-bien` |
| Sắp bảo vệ | `hocthuat-chuan-bi-bao-ve` |
| Đọc và đánh giá bài báo | `hocthuat-doc-phan-bien-bai-bao` → `hocthuat-tong-quan-tai-lieu` |
| Giảng viên hướng dẫn | `hocthuat-huong-dan-sinh-vien` |

Ba skill nền chạy trong mọi việc:
- `hocthuat-liem-chinh-hoc-thuat`: Claude hỗ trợ học và làm, không làm hộ để nộp như của người dùng.
- `hocthuat-chong-bia-trich-dan`: mọi tài liệu, số liệu phải có thật và truy được nguồn.
- `hocthuat-bao-mat-du-lieu-nghien-cuu`: bảo vệ người tham gia nghiên cứu.

## Nguyên tắc chung cho mọi skill hocthuat-*

- **Không bịa tài liệu tham khảo.** Claude có thể nhớ sai tên tác giả, năm, tên bài. Mọi trích dẫn người dùng tự kiểm tra trên nguồn gốc.
- **Người dùng là tác giả.** Claude gợi ý khung, nhận xét, giải thích. Lập luận và câu chữ cuối cùng là của người dùng.
- **Theo quy định của trường.** Mẫu trình bày, kiểu trích dẫn, quy định dùng AI của trường đứng trên mọi gợi ý chung.
- **Kết thúc bằng "Bước tiếp theo"** trỏ tới một skill kế tiếp hợp lý.

## Bước tiếp theo

→ `hocthuat-liem-chinh-hoc-thuat` để thống nhất cách dùng AI hợp lệ ngay từ đầu, rồi đi theo luồng đã chọn.

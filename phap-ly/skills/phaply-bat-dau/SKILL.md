---
name: phaply-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Pháp lý, dùng cho pháp chế doanh nghiệp, văn phòng luật và chủ doanh nghiệp tự rà hợp đồng. Dùng khi người dùng nói chung chung như "giúp tôi việc pháp lý", "công ty sắp ký hợp đồng lớn", "đối tác nợ tiền không trả", "nên bắt đầu từ đâu", "lập bộ quy trình pháp chế", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh một lần, lưu vào hồ sơ pháp lý của đơn vị, rồi chỉ ra chuỗi skill phaply-* phù hợp theo đúng thứ tự, mỗi lần một bước.'
---

# Bắt đầu: hồ sơ pháp lý và chọn luồng việc

Việc pháp lý sai một chi tiết nhỏ (tên pháp nhân, người ký, thời hạn) có thể làm cả hợp đồng vô dụng. Các skill `phaply-*` dùng chung một **hồ sơ pháp lý** để không phải hỏi lại và không nhầm thông tin nền.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm file `ho-so-phap-ly.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, thiếu thì để "chưa rõ", không tự đoán:

1. Vai trò người dùng: pháp chế nội bộ, luật sư/chuyên viên văn phòng luật, chủ doanh nghiệp, kế toán kiêm nhiệm.
2. Đơn vị: tên pháp nhân đầy đủ, loại hình, ngành nghề chính, người đại diện theo pháp luật, ai được ủy quyền ký.
3. Loại việc thường gặp: hợp đồng mua bán, dịch vụ, thuê, lao động, phân phối, đầu tư, tranh chấp, công nợ.
4. Quy trình duyệt hiện có: ai rà, ai duyệt, ngưỡng giá trị phải trình ban giám đốc.
5. Mẫu hợp đồng chuẩn và điều khoản "lằn ranh đỏ" không nhượng bộ (nếu có).
6. Luật sư hoặc công ty luật đang hợp tác, khi nào cần chuyển việc cho họ.

```markdown
# Hồ sơ pháp lý: <tên đơn vị>
- Vai trò người dùng:
- Pháp nhân / người đại diện / người được ủy quyền ký:
- Loại việc thường gặp:
- Quy trình và ngưỡng duyệt:
- Mẫu chuẩn / lằn ranh đỏ:
- Luật sư hợp tác & tiêu chí chuyển việc:
- Cập nhật lần cuối: <ngày>
```

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Nhận vụ việc hoặc khách mới | `phaply-tiep-nhan-vu-viec` → `phaply-bao-mat-ho-so` → `phaply-ghi-nho-tu-van` |
| Đối tác gửi hợp đồng để ký | `phaply-ra-soat-hop-dong` → `phaply-dieu-khoan-rui-ro` → `phaply-so-sanh-phien-ban-hop-dong` |
| Tự soạn hợp đồng | `phaply-soan-hop-dong` → `phaply-kiem-tra-hieu-luc-van-ban` → `phaply-ra-soat-hop-dong` |
| NDA, thỏa thuận bảo mật | `phaply-nda-bao-mat` → `phaply-lich-thoi-han` |
| Khách nợ, đối tác vi phạm | `phaply-thu-doi-no` → `phaply-ho-so-tranh-chap` |
| Văn bản luật mới ban hành | `phaply-kiem-tra-hieu-luc-van-ban` → `phaply-tom-tat-van-ban-phap-luat` → `phaply-tuan-thu-noi-bo` |
| Họp hội đồng, đại hội | `phaply-quan-tri-doanh-nghiep` → `phaply-lich-thoi-han` |
| Báo cáo định kỳ cho ban giám đốc | `phaply-lich-thoi-han` → `phaply-bao-cao-phap-che` |

Ba skill nền chạy ngầm trong mọi việc:
- `phaply-chong-bia-so-lieu`: mọi con số, ngày, căn cứ đều có nguồn.
- `phaply-kiem-tra-hieu-luc-van-ban`: không dẫn văn bản pháp luật theo trí nhớ, luôn ghi tình trạng hiệu lực.
- `phaply-bao-mat-ho-so`: che thông tin khách và vụ việc trước khi chia sẻ.

## Nguyên tắc chung cho mọi skill phaply-*

- **Không thay luật sư.** Kết quả là bản nháp và phân tích hỗ trợ. Ý kiến pháp lý chính thức, chữ ký và trách nhiệm thuộc người có thẩm quyền.
- **Không bịa căn cứ.** Không tự đặt số hiệu luật, điều khoản, mức phạt, thời hiệu. Thiếu thì ghi `[cần tra văn bản hiện hành]`.
- **Đúng dữ liệu gốc.** Tên, số tiền, ngày lấy từ tài liệu người dùng đưa, ghi rõ trang hoặc điều.
- **Kết thúc bằng "Bước tiếp theo"**, gợi ý một skill kế tiếp kèm lý do.

## Bước tiếp theo

→ `phaply-tiep-nhan-vu-viec` nếu đang có một vụ việc cụ thể cần ghi nhận, hoặc `phaply-ra-soat-hop-dong` nếu đã có hợp đồng trong tay.

---
name: truyenthong-danh-sach-va-tiep-can-bao-chi
description: 'Xây và giữ quan hệ báo chí: lập danh sách cơ quan báo chí và phóng viên theo mảng, phân hạng ưu tiên, viết email giới thiệu đề tài (pitch) riêng cho từng người, lịch theo dõi, ghi nhận tương tác, xử lý khi phóng viên từ chối. Dùng khi người dùng nói "lập media list", "gửi thông cáo cho báo nào", "viết email pitch cho phóng viên", "phóng viên không trả lời", "chăm sóc quan hệ báo chí", "mời báo dự sự kiện", "đề xuất bài phỏng vấn độc quyền".'
---

# Danh sách báo chí và tiếp cận phóng viên

Gửi một thông cáo cho vài trăm địa chỉ thường không được ai đăng. Gửi đúng đề tài cho đúng phóng viên phụ trách mảng, kèm lý do họ nên quan tâm, hiệu quả hơn nhiều và giữ được quan hệ lâu dài.

## Đầu vào

- Đề tài hoặc thông cáo cần tiếp cận, khán giả mục tiêu.
- Danh sách hiện có (nếu có), lịch sử làm việc với từng cơ quan.
- Giới hạn: không gửi cho cơ quan nào, có độc quyền với ai không.

## Bước 1: Lập danh sách

Claude không tự biết phóng viên nào đang phụ trách mảng nào, vì thông tin này đổi liên tục. Người dùng cung cấp hoặc tự tra từ các bài gần đây trên từng báo. Không bịa tên, email nhà báo.

```
| Cơ quan | Loại kênh | Chuyên mục | Phóng viên (mảng) | Bài gần nhất liên quan | Hạng | Lần liên hệ cuối | Ghi chú |
```

Hạng gợi ý: A (đúng mảng, đã viết về lĩnh vực, khán giả trùng mục tiêu), B (đúng mảng, chưa quan hệ), C (liên quan một phần). Cột liên hệ cá nhân giữ ở file riêng có phân quyền, xem `truyenthong-bao-mat-nguon-tin`.

## Bước 2: Viết email pitch

Mỗi email riêng cho từng người, dưới 150 chữ:

```
Tiêu đề: [Đề tài cụ thể, có tin] – không viết "Thông cáo báo chí" chung chung

Chào anh/chị …,
Tôi thấy anh/chị đã viết về … (bài ngày …). [1 câu nối với đề tài.]
Tin chính: … (1–2 câu, có số liệu nếu có).
Chúng tôi có thể hỗ trợ: phỏng vấn <chức danh>, số liệu gốc, thăm thực tế, ảnh.
Thông cáo đầy đủ ở dưới / đính kèm. Mốc đăng: …
Cảm ơn anh/chị, <tên, chức danh, kênh liên hệ công việc>
```

## Bước 3: Theo dõi

- Nhắc lại một lần sau vài ngày nếu chưa phản hồi, có thêm giá trị mới (góc mới, số liệu mới). Không gọi dồn.
- Phóng viên từ chối: cảm ơn, ghi lại lý do để lần sau gửi đúng hơn.
- Ghi nhật ký tương tác vào danh sách. Gỡ người không còn phụ trách mảng hoặc yêu cầu không nhận nữa.

## Nguyên tắc

- Không hứa quảng cáo để đổi lấy bài, không gửi quà giá trị kèm thông cáo.
- Không đòi xem bài trước khi đăng. Có thể đề nghị xác nhận số liệu kỹ thuật.
- Độc quyền đã hứa với một báo thì giữ, nói rõ mốc thời gian độc quyền.

## Bước tiếp theo

→ `truyenthong-bo-tai-lieu-bao-chi` để phóng viên có đủ tư liệu. → `truyenthong-theo-doi-diem-bao` để ghi nhận báo nào đã đăng.

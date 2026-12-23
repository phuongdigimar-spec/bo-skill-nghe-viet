---
name: cntt-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Công nghệ thông tin, dùng cho BA, PM, dev, tester, DevOps, IT helpdesk ở công ty phần mềm, công ty outsourcing hoặc phòng IT doanh nghiệp. Dùng khi người dùng nói chung chung như "giúp tôi quản lý dự án phần mềm", "team tôi mới nhận dự án", "bắt đầu sprint mới", "khách gửi yêu cầu, nên làm gì trước", "hệ thống hay lỗi", hoặc chưa rõ gọi skill nào. Skill này hỏi bối cảnh một lần, lập hồ sơ dự án, rồi chỉ ra chuỗi skill cntt-* đúng thứ tự.'
---

# Bắt đầu: hồ sơ dự án và chọn luồng việc

Bộ skill `cntt-*` phủ vòng đời một sản phẩm phần mềm: lấy yêu cầu, ước lượng, phát triển, kiểm thử, triển khai, vận hành, hỗ trợ người dùng. Các skill dùng chung một **hồ sơ dự án**, để người dùng không phải giải thích lại stack, quy trình và khách hàng mỗi lần.

## Bước 1: Lập hoặc đọc hồ sơ dự án

Tìm `ho-so-du-an.md` trong thư mục làm việc. Có thì đọc và dùng luôn. Chưa có thì hỏi gọn trong một tin nhắn, chỗ nào chưa rõ ghi "chưa rõ", không tự đoán:

1. Tên dự án/sản phẩm, loại (web, mobile, nội bộ, tích hợp), khách hàng hay phòng ban sử dụng.
2. Mô hình: sản phẩm tự làm, outsourcing (fixed price hay time and material), hay phòng IT nội bộ.
3. Stack chính: ngôn ngữ, framework, cơ sở dữ liệu, hạ tầng (cloud, on-premise), công cụ (Jira, Git, CI/CD).
4. Quy trình: Scrum (độ dài sprint), Kanban, waterfall. Đơn vị ước lượng (story point, giờ, ngày công).
5. Thành viên và vai trò. Ai duyệt yêu cầu, ai duyệt release.
6. Ràng buộc: dữ liệu nhạy cảm (cá nhân, tài chính, y tế), hợp đồng bảo mật (NDA), quy định nội bộ về dùng AI và chia sẻ mã nguồn.

```markdown
# Hồ sơ dự án: <tên>
- Loại sản phẩm / người dùng:
- Mô hình hợp tác:
- Stack & công cụ:
- Quy trình & đơn vị ước lượng:
- Vai trò & người duyệt:
- Dữ liệu nhạy cảm / NDA / quy định dùng AI:
- Cập nhật lần cuối: <ngày>
```

Lưu ý: hồ sơ không chứa mật khẩu, khóa API, chuỗi kết nối hay địa chỉ máy chủ thật. Chỉ ghi "có", "lưu ở đâu" (ví dụ: vault của công ty).

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Khách gửi yêu cầu mới | `cntt-thu-thap-yeu-cau` → `cntt-viet-user-story` → `cntt-dac-ta-chuc-nang` → `cntt-uoc-luong-bao-gia` |
| Lên kế hoạch sprint | `cntt-viet-user-story` → `cntt-uoc-luong-sprint` → `cntt-bao-cao-tien-do` |
| Viết và review code | `cntt-review-code` → `cntt-gac-cong-bao-mat-ma-nguon` → `cntt-tai-lieu-ky-thuat` |
| Kiểm thử trước release | `cntt-ke-hoach-kiem-thu` → `cntt-bao-cao-loi` → `cntt-checklist-trien-khai` |
| Hệ thống đang lỗi | `cntt-xu-ly-su-co` → `cntt-quet-log-loi` → `cntt-bao-cao-loi` |
| Khách đòi thêm việc | `cntt-quan-ly-thay-doi` → `cntt-uoc-luong-bao-gia` → `cntt-bao-cao-tien-do` |
| Người dùng báo không dùng được | `cntt-ho-tro-nguoi-dung` → `cntt-bao-cao-loi` |

Ba skill nền chạy ngầm trong mọi việc:
- `cntt-gac-cong-bao-mat-ma-nguon`: không để lộ secret, khóa API; rà lỗi bảo mật cơ bản theo OWASP.
- `cntt-bao-mat-du-lieu`: che dữ liệu cá nhân của khách và người dùng cuối trong log, ticket, dữ liệu mẫu.
- `cntt-chong-bia-so-lieu`: số liệu hiệu năng, ước lượng, phiên bản thư viện, CVE đều có nguồn.

## Nguyên tắc chung cho mọi skill cntt-*

- **Không bịa.** Không đoán API, tham số, phiên bản hay cấu hình. Không chắc thì nói và chỉ chỗ tra (tài liệu chính thức, mã nguồn, changelog).
- **Không dán dữ liệu thật vào nơi không cần.** Ví dụ, log, dữ liệu kiểm thử đều dùng bản đã che.
- **Con người duyệt cuối.** Code, cấu hình, lệnh chạy trên production phải có người review và chịu trách nhiệm.
- **Kết quả dùng được ngay.** Ưu tiên bảng, checklist, mẫu ticket, đoạn code ngắn có giải thích.

## Bước tiếp theo

→ Chọn skill đầu tiên trong luồng phù hợp ở bảng trên. Nếu chưa rõ, bắt đầu bằng `cntt-thu-thap-yeu-cau`, vì hầu hết rắc rối dự án bắt nguồn từ yêu cầu mơ hồ.

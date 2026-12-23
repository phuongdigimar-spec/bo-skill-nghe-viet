---
name: cntt-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số và mọi khẳng định kỹ thuật trong tài liệu IT đều có nguồn: ước lượng, velocity, thời gian phản hồi, uptime, dung lượng, phiên bản thư viện, tên hàm API, mã lỗi, CVE, chi phí cloud. Giả định ghi rõ. Dùng trước khi gửi báo giá, báo cáo tiến độ, đề xuất kiến trúc, báo cáo sự cố cho khách hoặc sếp, hoặc khi người dùng hỏi "số này lấy ở đâu", "hàm này có thật không", "phiên bản này còn hỗ trợ không", "kiểm tra lại giúp". Các skill cntt-* khác nên tự áp dụng.'
---

# Chống bịa số liệu và chi tiết kỹ thuật

Trong IT, một con số sai trong báo giá làm dự án lỗ. Một tên hàm bịa làm dev mất nửa ngày. Một CVE gán nhầm làm khách hoảng. AI đặc biệt dễ "bịa trông như thật" ở các chi tiết này, nên cần rà có hệ thống.

## Phân loại từng khẳng định

| Nhãn | Ý nghĩa | Cách ghi |
|---|---|---|
| ✅ Có nguồn | Lấy từ Jira, Git, log, dashboard giám sát, hóa đơn cloud, tài liệu chính thức | `(Jira sprint 14, báo cáo velocity)`, `(Grafana, p95 tuần 44)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức: `(= 3 dev × 8 ngày × 6 giờ hiệu dụng)` |
| ⚠️ Giả định | Ước lượng do thiếu dữ liệu | Ghi `giả định`, lý do, ai xác nhận |
| ❌ Không nguồn | Không truy được | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ hay bịa nhất

- **API, tên hàm, tham số, cờ dòng lệnh.** Chỉ khẳng định khi thấy trong tài liệu chính thức hoặc mã nguồn người dùng đưa. Nếu viết theo hiểu biết chung, nói rõ "cần đối chiếu tài liệu phiên bản bạn đang dùng".
- **Phiên bản, ngày hết hỗ trợ (EOL), tính tương thích.** Thay đổi liên tục. Ghi `[cần tra trang phát hành chính thức]` thay vì nêu ngày theo trí nhớ.
- **CVE và mức độ nghiêm trọng.** Không tự gán mã CVE. Tra cơ sở dữ liệu lỗ hổng chính thức hoặc công cụ quét dependency của dự án.
- **Hiệu năng.** "Nhanh hơn 3 lần" phải có đo trước sau, cùng môi trường, ghi cách đo.
- **Chi phí cloud và giá license.** Bảng giá đổi theo vùng và thời điểm. Lấy từ công cụ tính giá của nhà cung cấp hoặc hóa đơn thật, ghi ngày tra.
- **Uptime, SLA.** Lấy từ hệ thống giám sát, ghi khoảng thời gian và cách tính (có trừ bảo trì có kế hoạch không).
- **Ước lượng.** Ghi rõ là ước lượng, ai ước lượng, dựa trên dữ liệu nào (velocity lịch sử, dự án tương tự).

## Cách trả kết quả

1. Đưa lại văn bản gốc, mỗi số hoặc khẳng định kỹ thuật kèm nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: số lượng mỗi loại, danh sách ⚠️ và ❌ cần bổ sung, ai cần xác nhận.
3. Nếu người dùng muốn, viết bản sạch: bỏ ❌, gom giả định vào mục "Giả định và rủi ro" ở cuối.

```
Giả định và rủi ro
- Giả định: <nội dung> | Lý do: <…> | Người xác nhận: <…> | Hạn: <…>
```

## Nguyên tắc

- Nói "chưa chắc, cần kiểm tra" tốt hơn một con số trông chắc chắn nhưng sai.
- Quy định pháp lý về dữ liệu, an ninh mạng, hợp đồng phần mềm chỉ nêu chung và nhắc kiểm tra văn bản hiện hành với bộ phận pháp chế.
- Người ký báo giá, báo cáo vẫn chịu trách nhiệm cuối cùng.

## Bước tiếp theo

→ Quay lại skill đang dùng dở để hoàn thiện số liệu. → `cntt-uoc-luong-bao-gia` nếu đang rà số trước khi gửi báo giá cho khách.

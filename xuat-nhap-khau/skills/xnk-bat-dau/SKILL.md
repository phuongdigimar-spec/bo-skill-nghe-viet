---
name: xnk-bat-dau
description: 'Điểm bắt đầu và điều phối cho bộ skill Xuất nhập khẩu, dùng cho nhân viên XNK, chứng từ, khai báo hải quan, logistics, forwarder và chủ doanh nghiệp tự nhập hàng. Dùng khi người dùng nói chung chung như "giúp tôi làm xuất nhập khẩu", "sắp nhập lô hàng đầu tiên", "nên bắt đầu từ đâu", "chuẩn bị hàng xuất đi", "lô hàng bị vướng", hoặc chưa rõ nên gọi skill nào. Skill này hỏi bối cảnh doanh nghiệp một lần, lưu vào hồ sơ XNK, rồi chỉ ra chuỗi skill xnk-* phù hợp theo đúng thứ tự.'
---

# Bắt đầu: hồ sơ xuất nhập khẩu và chọn luồng việc

Một lô hàng đi qua nhiều tay: người mua, người bán, hãng tàu, forwarder, hải quan, ngân hàng. Bộ skill `xnk-*` dùng chung một **hồ sơ XNK** để không phải hỏi lại những điều cơ bản ở mỗi việc.

## Bước 1: Lập hoặc đọc hồ sơ

Tìm file `ho-so-xnk.md` trong thư mục làm việc. Có thì đọc và dùng. Chưa có thì hỏi gọn trong một tin nhắn, chỗ nào không rõ ghi "chưa rõ", không tự đoán:

1. Vai trò: doanh nghiệp nhập, doanh nghiệp xuất, forwarder, đại lý hải quan, hay chủ hàng nhỏ.
2. Mặt hàng chính, nước đối tác, cảng hoặc sân bay hay dùng.
3. Phương thức vận tải thường dùng: biển FCL/LCL, hàng không, đường bộ, chuyển phát.
4. Điều kiện giao hàng (Incoterms) và phương thức thanh toán quen dùng.
5. Ai khai hải quan: tự khai hay thuê dịch vụ. Có kế toán theo dõi thuế không.
6. Đối tác cố định: nhà cung cấp, người mua, forwarder, hãng tàu (chỉ tên công ty, không ghi thông tin cá nhân).
7. Mặt hàng từng bị kiểm tra chuyên ngành, từng có vướng mắc về mã HS hoặc xuất xứ.

```markdown
# Hồ sơ XNK: <tên doanh nghiệp>
- Vai trò:
- Mặt hàng chính / nước đối tác:
- Cảng, sân bay hay dùng:
- Vận tải thường dùng:
- Incoterms và thanh toán quen dùng:
- Khai hải quan: tự khai / thuê dịch vụ
- Đối tác cố định:
- Mã HS đã được xác nhận (kèm nguồn): 
- Vướng mắc từng gặp:
- Cập nhật lần cuối: <ngày>
```

Lưu xong thì báo người dùng có thể sửa bất cứ lúc nào.

## Bước 2: Chọn luồng việc

| Nhu cầu | Chuỗi skill theo thứ tự |
|---|---|
| Nhập mặt hàng mới lần đầu | `xnk-tham-dinh-nha-cung-cap` → `xnk-tra-cuu-ma-hs` → `xnk-tra-cuu-giay-phep-kiem-tra` → `xnk-landed-cost` → `xnk-ra-soat-hop-dong` |
| Chào giá xuất khẩu | `xnk-bao-gia-incoterms` → `xnk-xuat-xu-co` → `xnk-ra-soat-hop-dong` |
| Chuẩn bị chứng từ một lô hàng | `xnk-soat-bo-chung-tu` → `xnk-gac-cong-khai-bao-hai-quan` → `xnk-luu-tru-ho-so` |
| Đặt chỗ và theo dõi vận chuyển | `xnk-booking-van-chuyen` → `xnk-theo-doi-lo-hang` |
| Thanh toán bằng L/C | `xnk-ra-soat-hop-dong` → `xnk-thanh-toan-quoc-te` → `xnk-soat-bo-chung-tu` |
| Lô hàng gặp sự cố | `xnk-xu-ly-su-co-lo-hang` → `xnk-email-doi-tac` |
| Họp tháng, xem chi phí | `xnk-bao-cao-chi-phi-logistics` → `xnk-landed-cost` |

Ba skill nền chạy ngầm trong mọi việc:
- `xnk-chong-bia-so-lieu`: mọi con số, mã HS, thuế suất, thời hạn đều có nguồn hoặc ghi rõ cần xác nhận.
- `xnk-gac-cong-khai-bao-hai-quan`: mã HS, xuất xứ, thuế suất, trị giá khai báo phải tra nguồn chính thức và do người có thẩm quyền chốt.
- `xnk-bao-mat-du-lieu`: giá mua, thông tin đối tác, tài khoản ngân hàng, giấy tờ cá nhân không đưa ra ngoài.

## Nguyên tắc chung cho mọi skill xnk-*

- **Không bịa mã HS, thuế suất, cước, thời hạn.** Lấy từ chứng từ, biểu thuế hiện hành, báo giá thật. Thiếu thì ghi `[cần xác nhận]`.
- **Không trích số hiệu văn bản pháp luật theo trí nhớ.** Nêu quy định chung và nhắc kiểm tra văn bản hiện hành trên nguồn chính thức.
- **Con người chịu trách nhiệm khai báo.** Claude soạn nháp, đối chiếu, gợi ý câu hỏi. Người khai hải quan và doanh nghiệp quyết định và ký.
- **Kết quả dùng được ngay**: bảng, checklist, email mẫu, công thức tính.
- **Kết thúc bằng "Bước tiếp theo"** trỏ tới skill kế tiếp hợp lý.

## Bước tiếp theo

→ Chọn skill đầu tiên trong chuỗi ở bảng trên. Nếu chưa chắc, bắt đầu bằng `xnk-chong-bia-so-lieu` để thống nhất cách ghi nguồn cho mọi số liệu.

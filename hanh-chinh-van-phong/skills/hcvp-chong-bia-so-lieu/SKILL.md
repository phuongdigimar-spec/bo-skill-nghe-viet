---
name: hcvp-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số, ngày tháng, số hiệu văn bản, tên người, giá tiền trong văn bản hành chính đều có nguồn, giả định ghi rõ, không viết theo trí nhớ. Dùng trước khi trình ký, gửi báo cáo cho lãnh đạo, phát hành công văn, hoặc khi người dùng hỏi "số này lấy đâu ra", "kiểm tra lại giúp có sai gì không", "ngày này đúng chưa", "căn cứ văn bản nào". Các skill hcvp-* khác nên tự áp dụng nguyên tắc của skill này.'
---

# Chống bịa số liệu và căn cứ

Văn bản hành chính mang tên đơn vị và chữ ký lãnh đạo. Một số hiệu văn bản ghi nhầm, một ngày họp sai, một khoản tiền gõ thừa số 0 đều làm mất uy tín và có thể gây hậu quả thật. Skill này buộc mọi chi tiết phải truy được về nguồn.

## Phân loại từng chi tiết

| Loại | Ý nghĩa | Cách xử lý |
|---|---|---|
| ✅ Có nguồn | Lấy từ văn bản gốc, email, báo giá, sổ sách, lời người dùng | Ghi nguồn: `(theo CV 125/CV-ABC ngày 20/10)` |
| 🧮 Tính ra | Suy từ số có nguồn | Ghi công thức: `(= 10 ghế × 1.200.000đ)` |
| ⚠️ Giả định | Tạm điền do thiếu dữ liệu | Ghi `giả định`, ai cần xác nhận |
| ❌ Không nguồn | Không có trong dữ liệu | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những chỗ hay sai nhất trong văn bản hành chính

- **Số, ký hiệu văn bản**: lấy từ sổ đăng ký, không tự đánh số. Văn bản chưa phát hành thì để `Số: …/…`.
- **Căn cứ pháp lý**: không tự trích số hiệu luật, nghị định, thông tư theo trí nhớ. Chỉ ghi căn cứ người dùng đưa, và nhắc kiểm tra còn hiệu lực.
- **Ngày tháng**: đối chiếu thứ trong tuần với ngày (thứ Hai có đúng là ngày 10 không). Kiểm tra hạn xử lý còn trong tương lai.
- **Tên, chức danh**: viết đúng như hồ sơ văn phòng hoặc danh thiếp. Không đoán học hàm, học vị.
- **Số tiền**: số bằng chữ phải khớp số bằng số. Ghi rõ đã gồm hay chưa gồm VAT.
- **Số liệu báo cáo**: tổng các dòng phải bằng dòng tổng. Phần trăm phải cộng lại hợp lý.

## Cách trả kết quả

1. Đưa lại văn bản, đánh dấu các chi tiết theo nhãn ✅/🧮/⚠️/❌.
2. Bảng tóm tắt: chi tiết cần xác nhận, ai xác nhận, trước hạn nào.
3. Nếu người dùng muốn, viết bản sạch: bỏ chi tiết ❌, chuyển giả định thành câu hỏi gửi người liên quan.

Mẫu ghi chú khi dùng một căn cứ:

```
Căn cứ: <tên văn bản người dùng cung cấp>
Hiệu lực: đã kiểm tra / cần kiểm tra | Người kiểm tra: <tên>
```

## Không làm

- Không điền số cho "tròn" văn bản. Một ô `[cần xác nhận]` an toàn hơn một con số trông đẹp nhưng sai.
- Không sửa số liệu người dùng đưa mà không báo. Thấy bất hợp lý thì hỏi.

## Bước tiếp theo

→ Quay lại skill đang dùng dở. → `hcvp-the-thuc-van-ban` để rà thể thức trước khi trình ký.

---
name: phaply-so-sanh-phien-ban-hop-dong
description: 'So sánh hai phiên bản hợp đồng để tìm mọi chỗ thêm, xóa, sửa, kể cả thay đổi nhỏ về số tiền, tỷ lệ phạt, thời hạn, chủ thể được quyền mà đối tác không đánh dấu; xếp theo Điều và đánh giá thay đổi nào bất lợi. Có script Python dùng difflib. Dùng khi người dùng nói "bên kia gửi lại bản sửa, xem đổi gì", "so sánh bản cũ bản mới", "có sửa lén chỗ nào không", "đối chiếu bản đã duyệt với bản đưa ký", "bản ký có giống bản chốt không".'
---

# So sánh phiên bản hợp đồng

Đối tác gửi lại bản "đã sửa theo góp ý" nhưng đôi khi kèm thêm vài thay đổi không đánh dấu: một con số, một chữ "Bên A" thành "Bên B", một điều khoản mới ở cuối. Đọc bằng mắt rất dễ sót. So sánh tự động từng dòng rồi người đọc đánh giá là cách an toàn.

## Đầu vào

1. Hai file: bản mình đã duyệt (cũ) và bản nhận về (mới). Nếu là .docx hoặc .pdf, lưu ra .txt (UTF-8) trước.
2. Mình là bên nào, để đánh giá thay đổi có lợi hay bất lợi.
3. Danh sách góp ý mình đã gửi (nếu có), để đối chiếu "đã sửa đúng chưa".

## Chạy script

```bash
python scripts/diff_hop_dong.py --tao-mau ./mau
python scripts/diff_hop_dong.py mau/ban_cu.txt mau/ban_moi.txt
python scripts/diff_hop_dong.py ban_cu.txt ban_moi.txt --html so_sanh.html
```

- Kết quả: mức giống nhau (%), danh sách thay đổi, mỗi mục ghi loại (SỬA/XÓA/THÊM), thuộc Điều nào, dòng cũ (-), dòng mới (+), và các con số hoặc tỷ lệ khác nhau.
- `--html` xuất bảng song song để gửi người duyệt. `--json` cho máy đọc.
- Không chạy được script: đặt hai bản cạnh nhau, so từng Điều, đặc biệt mọi con số, ngày, tên bên.

## Đánh giá từng thay đổi

| # | Điều | Loại | Cũ | Mới | Có trong góp ý của mình? | Ảnh hưởng | Mức |
|---|---|---|---|---|---|---|---|

- **Có trong góp ý**: kiểm tra đã sửa đúng câu chữ đề xuất chưa.
- **Không có trong góp ý**: đánh dấu "thay đổi ngoài đàm phán", ưu tiên xem trước.
- Mức 🔴/🟡/🟢 theo cách chấm của `phaply-ra-soat-hop-dong`.

## Khung kết quả

```
So sánh: <bản cũ ngày …> với <bản mới ngày …> | Giống nhau: …%
Tổng thay đổi: … | Ngoài đàm phán: … | Bất lợi cho mình: …
Thay đổi cần phản hồi ngay:
1. Điều … : "…" thành "…" – đề xuất: giữ nguyên bản cũ / chấp nhận / sửa thành …
Góp ý của mình chưa được sửa: …
```

## Lưu ý

- Script so theo dòng, nên định dạng khác nhau (xuống dòng, khoảng trắng) có thể sinh thay đổi giả. Đọc lại các mục SỬA trước khi kết luận.
- Bảng biểu, chữ ký, con dấu, hình ảnh không so được bằng văn bản thuần. Kiểm tra bằng mắt.
- Trước khi ký, so bản đưa ký với bản đã chốt cuối cùng một lần nữa.

## Bước tiếp theo

→ `phaply-dieu-khoan-rui-ro` để phản hồi các thay đổi bất lợi, hoặc `phaply-lich-thoi-han` nếu bản cuối đã chốt và cần đưa các mốc vào lịch.

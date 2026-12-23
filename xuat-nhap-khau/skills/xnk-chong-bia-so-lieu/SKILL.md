---
name: xnk-chong-bia-so-lieu
description: 'Kiểm tra để mọi con số trong việc xuất nhập khẩu đều có nguồn: trị giá, số lượng, trọng lượng, cước, phí, tỷ giá, thuế suất, mã HS, thời hạn, ngày tàu chạy. Gắn nhãn có chứng từ, tính ra, giả định, không nguồn. Dùng trước khi gửi báo giá, chốt landed cost, khai tờ khai, gửi báo cáo cho sếp, hoặc khi người dùng hỏi "số này lấy ở đâu", "thuế suất này còn đúng không", "kiểm tra giúp có chỗ nào lệch", "cước này có hợp lý không". Các skill xnk-* khác nên tự áp dụng nguyên tắc này.'
---

# Chống bịa số liệu

Trong XNK, một con số sai không chỉ làm lệch báo cáo. Sai trọng lượng giữa invoice và vận đơn có thể làm ngân hàng từ chối bộ chứng từ. Sai thuế suất làm sai giá vốn và có thể bị truy thu. Skill này bắt mọi số phải truy được về nguồn.

## Phân loại từng con số

| Nhãn | Ý nghĩa | Cách ghi |
|---|---|---|
| [Chứng từ] | Lấy từ hợp đồng, invoice, packing list, vận đơn, báo giá, tờ khai, sao kê | `(Invoice số INV-0921, dòng 3)` |
| [Tính] | Suy ra từ số có chứng từ | `(= 1.200 kg × đơn giá cước trong báo giá ngày 02/11)` |
| [Giả định] | Ước lượng tạm vì thiếu dữ liệu | `giả định, lý do, ai xác nhận, trước ngày nào` |
| [Không nguồn] | Không có trong dữ liệu | Xóa, hoặc thay bằng `[cần xác nhận: …]` |

## Những thứ không được nói theo trí nhớ

- **Mã HS và thuế suất**: luôn tra biểu thuế hiện hành và nguồn của cơ quan hải quan. Xem `xnk-tra-cuu-ma-hs`.
- **Thuế suất ưu đãi theo hiệp định**: phụ thuộc mã HS, xuất xứ, loại C/O và lộ trình từng năm. Xem `xnk-xuat-xu-co`.
- **Cước, phụ phí, local charge**: đổi theo tuần, theo hãng. Chỉ dùng báo giá có ngày và hiệu lực.
- **Tỷ giá**: ghi rõ loại tỷ giá dùng cho mục đích gì (tính thuế, ghi sổ, báo giá) và ngày áp dụng. Tỷ giá tính thuế do cơ quan có thẩm quyền công bố, người dùng xác nhận.
- **Thời hạn**: thời gian lưu container miễn phí, hạn nộp thuế, hạn nộp C/O, hạn xuất trình chứng từ theo L/C. Lấy từ hợp đồng, báo giá, L/C hoặc văn bản hiện hành.
- **Số hiệu văn bản pháp luật**: không tự trích. Nếu người dùng đưa văn bản thì ghi tên, ngày hiệu lực, điều khoản áp dụng.

## Kiểm tra chéo bắt buộc

Cùng một thông tin xuất hiện ở nhiều chứng từ thì phải khớp: tên hàng, số lượng, số kiện, trọng lượng tịnh và cả bì, thể tích, trị giá, đơn vị tiền tệ, Incoterms, tên và địa chỉ các bên, cảng đi, cảng đến. Lệch chỗ nào thì liệt kê, không tự sửa cho khớp.

## Cách trả kết quả

1. Văn bản hoặc bảng gốc, mỗi số kèm nhãn.
2. Bảng tóm tắt: số lượng từng loại nhãn, danh sách [Giả định] và [Không nguồn] cần bổ sung, ai bổ sung.
3. Ghi chú quy định cần tra:

```
Nội dung cần tra: <ví dụ thuế suất nhập khẩu ưu đãi của mã ...>
Nguồn đề nghị: <biểu thuế hiện hành / cổng thông tin hải quan / văn bản người dùng cung cấp>
Trạng thái: đã kiểm tra ngày ... / chưa kiểm tra
```

Nói "chưa chắc, cần tra" tốt hơn đưa một con số trông chắc chắn nhưng sai.

## Bước tiếp theo

→ Quay lại skill đang làm dở để hoàn thiện số liệu. → `xnk-soat-bo-chung-tu` nếu đang chuẩn bị bộ chứng từ.

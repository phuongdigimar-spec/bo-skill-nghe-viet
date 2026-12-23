---
name: hcvp-bao-cao-hanh-chinh
description: 'Lập báo cáo hành chính tuần, tháng, quý cho lãnh đạo: tình hình văn bản đến đi và quá hạn, kết luận họp đã thực hiện, mua sắm và chi phí văn phòng, tài sản, sự cố, sự kiện, việc tồn và kiến nghị. Dùng khi người dùng nói "làm báo cáo hành chính tháng", "tổng hợp việc tuần này cho sếp", "báo cáo chi phí văn phòng", "báo cáo công tác văn thư", "kế hoạch tuần tới của phòng hành chính", hoặc đưa các file số liệu để tổng hợp.'
---

# Báo cáo hành chính định kỳ

Việc hành chính thường vô hình: làm tốt thì không ai thấy, chỉ khi sai mới bị nhắc. Báo cáo định kỳ có số liệu giúp lãnh đạo thấy khối lượng việc, thấy rủi ro sớm và quyết định nhanh các việc đang chờ.

## Đầu vào cần hỏi

1. Kỳ báo cáo, người nhận, mẫu báo cáo đơn vị đang dùng (nếu có).
2. Nguồn số liệu: sổ công văn, bảng theo dõi kết luận họp, sổ chi văn phòng, sổ tài sản, biên bản sự cố.
3. Việc nổi bật trong kỳ, việc đang vướng cần lãnh đạo quyết.

## Quy trình

1. Gom số liệu từ các skill khác: chạy script trong `hcvp-so-cong-van-den-di` để có số văn bản quá hạn, lấy bảng theo dõi từ `hcvp-bien-ban-hop`.
2. Đối chiếu với kỳ trước để thấy xu hướng.
3. Mỗi con số ghi nguồn. Số chưa chốt thì ghi `tạm tính` (xem `hcvp-chong-bia-so-lieu`).
4. Viết phần kiến nghị cụ thể: việc gì, cần ai quyết, trước khi nào.

## Khung báo cáo

```
BÁO CÁO CÔNG TÁC HÀNH CHÍNH <kỳ>
Người lập: <…> | Ngày: <…>

1. Tóm tắt (3 dòng): việc chính, điểm cần chú ý, kiến nghị lớn nhất.

2. Văn thư
| Chỉ tiêu | Kỳ này | Kỳ trước | Ghi chú |
| Văn bản đến | | | |
| Văn bản đi | | | |
| Quá hạn xử lý | | | Theo người: … |

3. Họp và kết luận: số kết luận đã xong / đang làm / quá hạn.

4. Mua sắm và chi phí văn phòng
| Khoản | Dự toán | Thực chi | Chênh lệch | Nguồn |

5. Tài sản, bảo trì, sự cố: tăng, giảm, hỏng, sự cố và cách xử lý.

6. Sự kiện, khách đến làm việc.

7. Việc tồn và kế hoạch kỳ tới
| Việc | Người phụ trách | Hạn | Cần hỗ trợ |

8. Kiến nghị
```

## Nguyên tắc

- Ngắn, có số, có so sánh. Lãnh đạo đọc phần 1 và 8 trước, phần còn lại để tra cứu.
- Nêu người chậm việc ở dạng số liệu, không bình luận cá nhân.
- Chi phí lấy từ chứng từ, không làm tròn để đẹp. Chênh lệch lớn thì giải thích.
- Báo cáo có chi phí và tên người: gửi đúng người nhận (xem `hcvp-bao-mat-thong-tin`).

## Bước tiếp theo

→ `hcvp-chuan-bi-cuoc-hop` nếu báo cáo sẽ trình bày trong họp giao ban. → `hcvp-so-cong-van-den-di` để nhắc các văn bản quá hạn nêu trong báo cáo.

---
name: ketoan-goi-y-hach-toan
description: Gợi ý bút toán định khoản cho nghiệp vụ kinh tế phát sinh (mua hàng, bán hàng, chi phí, lương, tài sản, ngân hàng, thuế, tạm ứng, hàng trả lại, chiết khấu) theo chế độ kế toán người dùng đã xác nhận, kèm chứng từ cần có. Dùng khi người dùng hỏi "nghiệp vụ này hạch toán thế nào", "định khoản giúp", "ghi Nợ Có tài khoản nào", "phí ngân hàng hạch toán vào đâu", "mua tài sản trả góp ghi sổ ra sao". Mọi bút toán là gợi ý, cần kế toán trưởng hoặc người phụ trách kế toán duyệt.
---

# Gợi ý hạch toán

Hạch toán đúng ngay từ đầu giúp báo cáo tài chính và tờ khai thuế khớp nhau. Skill này đưa bút toán gợi ý kèm lý do, để người phụ trách kế toán duyệt nhanh.

## Đầu vào cần hỏi

1. Chế độ kế toán đơn vị đang áp dụng (đọc từ `ho-so-don-vi.md`). Chưa có thì hỏi. Hệ thống tài khoản và cách ghi có thể khác nhau giữa các chế độ và giữa các lần sửa đổi, nên không tự giả định.
2. Mô tả nghiệp vụ: ai, mua bán gì, bao nhiêu tiền, đã thanh toán chưa, bằng tiền mặt hay chuyển khoản, có hóa đơn không.
3. Phương pháp thuế GTGT của đơn vị.
4. Hệ thống tài khoản chi tiết riêng của đơn vị (nếu có tài khoản cấp 2, cấp 3 tự mở).

## Quy trình

1. Xác định bản chất nghiệp vụ: tăng giảm tài sản, nợ phải trả, doanh thu, chi phí.
2. Chọn tài khoản theo hệ thống tài khoản của chế độ người dùng xác nhận. Số hiệu tài khoản dưới đây chỉ là ví dụ phổ biến. Người dùng cần đối chiếu với danh mục tài khoản của đơn vị.
3. Tách thuế GTGT đầu vào hoặc đầu ra nếu đơn vị theo phương pháp khấu trừ và hóa đơn hợp lệ.
4. Liệt kê chứng từ cần lưu kèm bút toán.
5. Nêu điểm cần lưu ý về thuế (chi phí có thể bị loại, hóa đơn cần bổ sung).

## Khung kết quả

```
Nghiệp vụ: <mô tả ngắn>
Chế độ kế toán áp dụng: <theo hồ sơ đơn vị>
| Nợ TK | Có TK | Số tiền | Diễn giải |
|---|---|---|---|
| … | … | … | … |
Chứng từ kèm theo: hóa đơn số …, hợp đồng, phiếu nhập/xuất, UNC/phiếu chi
Lưu ý thuế: …
Trạng thái: GỢI Ý, chờ người phụ trách kế toán duyệt
```

## Ví dụ minh họa (chỉ để tham khảo cách trình bày)

Mua văn phòng phẩm có hóa đơn GTGT, trả bằng chuyển khoản, đơn vị khấu trừ thuế:

| Nợ TK | Có TK | Số tiền | Diễn giải |
|---|---|---|---|
| 642 (chi phí quản lý) | 112 | tiền hàng | Văn phòng phẩm T10 |
| 1331 (thuế GTGT được khấu trừ) | 112 | tiền thuế | Thuế GTGT đầu vào |

Nếu đơn vị theo chế độ dùng tài khoản khác cho chi phí quản lý, dùng tài khoản tương ứng của chế độ đó.

## Nghiệp vụ dễ sai, nên hỏi kỹ

- Mua tài sản: là tài sản cố định, công cụ dụng cụ hay chi phí ngay. Tiêu chuẩn ghi nhận người dùng xác nhận (xem `ketoan-tai-san-khau-hao`).
- Khoản chi không có hóa đơn, chi bằng tiền mặt giá trị lớn, chi cho cá nhân.
- Doanh thu nhận trước, hàng gửi bán, hàng khuyến mại, chiết khấu thương mại.
- Chênh lệch tỷ giá, lãi vay, tiền phạt.

## Nguyên tắc

- Không đoán số tiền. Thiếu thì để `[cần số liệu]`.
- Không khẳng định một khoản "chắc chắn được trừ khi tính thuế". Chuyển sang `ketoan-chi-phi-duoc-tru` để rà.
- Bút toán chỉ được ghi sổ sau khi người có trách nhiệm duyệt.

## Bước tiếp theo

→ `ketoan-khoa-so-cuoi-thang` khi đã ghi đủ nghiệp vụ trong kỳ. → `ketoan-chi-phi-duoc-tru` nếu có khoản chi nghi ngờ.

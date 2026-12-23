---
name: xnk-bao-gia-incoterms
description: 'Chọn điều kiện giao hàng Incoterms phù hợp và lập báo giá xuất khẩu hoặc so sánh báo giá nhập khẩu theo từng điều kiện: ai trả cước, ai mua bảo hiểm, rủi ro chuyển giao ở đâu, chi phí nào nằm trong giá. Dùng khi người dùng hỏi "nên mua FOB hay CIF", "khách hỏi giá CIF thì tính sao", "EXW khác FCA thế nào", "lập báo giá xuất khẩu", "NCC báo DDP có nên nhận không", "tính giá xuất từ giá xuất xưởng". Ghi rõ phiên bản Incoterms áp dụng.'
---

# Incoterms và báo giá

Incoterms trả lời ba câu: ai trả chi phí gì, rủi ro chuyển sang người mua ở điểm nào, ai làm thủ tục thông quan. Chọn sai làm doanh nghiệp gánh chi phí không lường trước, hoặc chịu rủi ro hàng hư hỏng mà không có bảo hiểm.

## Đầu vào cần hỏi

- Vai trò: người bán hay người mua. Mặt hàng, số lượng, cách đóng gói.
- Phương thức vận tải: biển container, hàng rời, hàng không, đường bộ.
- Địa điểm: kho người bán, cảng đi, cảng đến, kho người mua.
- Doanh nghiệp có forwarder quen, có giá cước tốt không. Có tự làm thủ tục ở nước kia được không.
- Giá xuất xưởng hoặc giá mua đã có.

## Bảng so sánh nhanh (để giải thích, không thay bản gốc)

| Nhóm | Điều kiện | Ý chính |
|---|---|---|
| Người mua lo gần hết | EXW | Người bán chỉ để hàng sẵn tại cơ sở của mình |
| Giao cho người chuyên chở | FCA, FAS, FOB | Người bán giao hàng cho người chuyên chở hoặc lên tàu. FAS, FOB dùng cho đường biển, nội thủy |
| Người bán trả cước chặng chính | CFR, CIF, CPT, CIP | Người bán trả cước, nhưng rủi ro đã chuyển sang người mua từ nơi giao hàng. CIF, CIP người bán mua bảo hiểm |
| Giao tại nơi đến | DAP, DPU, DDP | Người bán chịu chi phí và rủi ro tới nơi đến. DDP người bán lo cả thủ tục và thuế nhập khẩu |

Nội dung chi tiết từng nghĩa vụ, mức bảo hiểm tối thiểu, cách dùng cho container: người dùng đối chiếu bản Incoterms chính thức. Luôn ghi phiên bản trong hợp đồng, ví dụ "FOB Hai Phong, Incoterms [năm phiên bản]".

## Gợi ý chọn

- Hàng container nên cân nhắc FCA, CPT, CIP thay cho FOB, CFR, CIF, vì người bán thường giao container tại bãi trước khi lên tàu.
- Người mua có forwarder tốt: nhận FOB hoặc FCA để tự kiểm soát cước.
- Người bán mới, chưa có kinh nghiệm thủ tục ở nước người mua: tránh DDP.
- CIF, CIP: kiểm tra phạm vi bảo hiểm có đủ cho hàng của mình không.

## Khung báo giá xuất khẩu

```
Giá xuất xưởng (EXW) / đơn vị: ...                    [nguồn]
+ Đóng gói xuất khẩu, vận chuyển ra cảng: ...           [báo giá]
+ Phí thông quan xuất, phí tại cảng đi: ...             [báo giá]
= Giá FOB/FCA: ...
+ Cước chặng chính: ...                                 [báo giá forwarder, hiệu lực đến ...]
= Giá CFR/CPT: ...
+ Bảo hiểm: ...                                         [báo giá bảo hiểm]
= Giá CIF/CIP: ...
Hiệu lực báo giá: ... | Tỷ giá dùng: ... | Phiên bản Incoterms: ...
```

Ghi rõ giá đã bao gồm hay chưa gồm thuế nào, phí nào, và điều kiện thay đổi giá khi cước biến động.

## Bước tiếp theo

→ `xnk-landed-cost` để so landed cost giữa các điều kiện với người mua. → `xnk-ra-soat-hop-dong` để đưa điều kiện đã chọn vào hợp đồng cho chặt.

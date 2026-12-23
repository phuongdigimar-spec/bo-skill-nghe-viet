---
name: cntt-ke-hoach-kiem-thu
description: 'Giúp tester và QA lập kế hoạch kiểm thử và viết test case: phạm vi, loại kiểm thử, môi trường, dữ liệu test giả, tiêu chí bắt đầu và kết thúc; test case từ user story và đặc tả theo phân vùng tương đương, giá trị biên, bảng quyết định, chuyển trạng thái; checklist kiểm thử hồi quy và UAT. Dùng khi người dùng nói "viết test case cho màn hình này", "lập test plan", "chuẩn bị UAT với khách", "test những gì trước release", "checklist regression", "sinh dữ liệu test".'
---

# Kế hoạch kiểm thử và test case

Kiểm thử không nhằm chứng minh phần mềm chạy được, mà nhằm tìm chỗ nó không chạy được trước khi người dùng tìm ra. Test case tốt bám vào yêu cầu, có kết quả mong đợi rõ ràng, và ưu tiên chỗ rủi ro cao.

## Đầu vào cần hỏi

- User story, tiêu chí nghiệm thu, đặc tả (từ `cntt-viet-user-story`, `cntt-dac-ta-chuc-nang`).
- Phạm vi release: tính năng mới, phần sửa, phần có thể bị ảnh hưởng.
- Môi trường, thiết bị, trình duyệt cần hỗ trợ.
- Thời gian dành cho kiểm thử, số người.

## Quy trình

1. **Đánh giá rủi ro:** phần nào hỏng thì thiệt hại lớn (tiền, dữ liệu, pháp lý), phần nào hay đổi, phần nào phức tạp. Rủi ro cao kiểm kỹ trước.
2. **Chọn kỹ thuật thiết kế test:**
   - Phân vùng tương đương: chia đầu vào thành nhóm hợp lệ và không hợp lệ, mỗi nhóm một case.
   - Giá trị biên: ngay dưới, đúng, ngay trên giới hạn (ví dụ 0, 1, max, max+1).
   - Bảng quyết định: khi nhiều điều kiện kết hợp (hạng khách × loại mã giảm giá).
   - Chuyển trạng thái: đơn hàng đi qua các trạng thái hợp lệ, thử chuyển trạng thái không hợp lệ.
3. **Viết test case** truy về tiêu chí nghiệm thu.
4. **Chuẩn bị dữ liệu test giả**, không dùng dữ liệu khách thật (xem `cntt-bao-mat-du-lieu`).
5. **Xác định hồi quy:** các luồng chính phải chạy lại mỗi release, ứng viên để tự động hóa.

## Khung test plan

```markdown
# Kế hoạch kiểm thử: <release>
Phạm vi trong / ngoài | Loại kiểm thử (chức năng, hồi quy, tích hợp, hiệu năng, bảo mật cơ bản, UAT)
Môi trường và thiết bị | Dữ liệu test | Vai trò và lịch
Tiêu chí bắt đầu: build ổn định, môi trường sẵn sàng, …
Tiêu chí kết thúc: không còn lỗi mức Nghiêm trọng/Cao đang mở, tỷ lệ case đạt theo thỏa thuận, …
Rủi ro kiểm thử
```

## Khung test case

```markdown
| Mã | Story/AC | Tiêu đề | Điều kiện trước | Các bước | Dữ liệu | Kết quả mong đợi | Ưu tiên |
| TC-031 | ST-102/AC2 | Quên mật khẩu với email chưa đăng ký | Đang ở trang đăng nhập | 1… 2… | email giả chưa tồn tại | Hiện thông báo chung, không tiết lộ email có tồn tại hay không | Cao |
```

## Nguyên tắc

- Mỗi kết quả mong đợi phải kiểm được, không viết "hệ thống chạy bình thường".
- Nhớ các case bảo mật cơ bản: truy cập không đăng nhập, đổi ID để xem dữ liệu người khác, nhập ký tự đặc biệt (xem `cntt-gac-cong-bao-mat-ma-nguon`).
- UAT do khách thực hiện và ký. Tester chuẩn bị kịch bản và hỗ trợ, không ký thay.
- Không báo "đã test đầy đủ". Báo rõ đã test gì, chưa test gì.

## Bước tiếp theo

→ `cntt-bao-cao-loi` để ghi lỗi tìm được, sau đó `cntt-checklist-trien-khai` khi đạt tiêu chí kết thúc.

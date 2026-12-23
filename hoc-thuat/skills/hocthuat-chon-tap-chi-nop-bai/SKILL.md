---
name: hocthuat-chon-tap-chi-nop-bai
description: 'Hỗ trợ chọn tạp chí hoặc hội thảo để nộp bài báo và chuẩn bị hồ sơ nộp: đối chiếu phạm vi, đối tượng độc giả, yêu cầu định dạng, phí, thời gian xử lý; nhận diện dấu hiệu tạp chí săn mồi và hội thảo kém chất lượng; soạn thư gửi biên tập viên, checklist nộp bài. Dùng khi người dùng nói "nên nộp bài vào tạp chí nào", "tạp chí này có uy tín không", "có email mời đăng bài nhanh", "viết cover letter", "chuẩn bị nộp bài quốc tế", "tạp chí có được tính điểm không".'
---

# Chọn tạp chí và nộp bài

Nộp nhầm tạp chí săn mồi có thể mất tiền, mất bài và để lại vết xấu trong hồ sơ khoa học. Nộp đúng tạp chí về phạm vi giúp giảm khả năng bị từ chối ngay từ vòng biên tập.

## Đầu vào cần hỏi

1. Tóm tắt bài, ngành, phương pháp, ngôn ngữ.
2. Mục tiêu: tốt nghiệp, xét học hàm, điểm công trình, hay phổ biến kết quả. Danh mục tạp chí được tính điểm do cơ quan có thẩm quyền ban hành và cập nhật, người dùng phải tra danh mục hiện hành.
3. Ràng buộc: thời gian, ngân sách phí xuất bản, yêu cầu truy cập mở của nhà tài trợ.
4. Danh sách tạp chí người dùng đang cân nhắc.

## Quy trình

1. Lập bảng so sánh các tạp chí người dùng đưa hoặc tự tìm. Claude không khẳng định chỉ số, xếp hạng, phí hay thời gian xử lý theo trí nhớ, mọi ô lấy từ trang chính thức của tạp chí và cơ sở dữ liệu chỉ mục.
2. Rà dấu hiệu săn mồi.
3. Đọc kỹ hướng dẫn tác giả của tạp chí đã chọn, lập checklist.
4. Soạn thư gửi biên tập viên.

## Bảng so sánh

```
| Tạp chí | Phạm vi khớp? | Chỉ mục (tự tra) | Phí | Thời gian xử lý (theo trang tạp chí) | Có trong danh mục tính điểm? | Ghi chú |
```

## Dấu hiệu tạp chí hoặc hội thảo đáng ngờ

- Email mời đăng bài hàng loạt, khen bài quá mức, hứa đăng trong vài ngày.
- Phạm vi quá rộng, nhận mọi ngành.
- Không rõ quy trình bình duyệt, ban biên tập không kiểm chứng được.
- Tên gần giống tạp chí uy tín, trang web nhiều lỗi, địa chỉ mơ hồ.
- Phí chỉ được công bố sau khi bài đã nhận, hoặc đòi phí ngay khi nộp.
- Tự nhận chỉ số hay chỉ mục nhưng tra không thấy trên cơ sở dữ liệu chính thức.

Có dấu hiệu thì khuyên người dùng hỏi người hướng dẫn, thư viện trường, và tra trực tiếp trên trang của cơ sở dữ liệu chỉ mục.

## Checklist nộp bài

```
[ ] Đúng định dạng và giới hạn số từ   [ ] Tóm tắt, từ khóa theo yêu cầu
[ ] Kiểu trích dẫn của tạp chí          [ ] Khai báo dùng AI, tài trợ, xung đột lợi ích
[ ] Đồng ý của mọi đồng tác giả        [ ] Xét duyệt đạo đức (nếu có)
[ ] Không nộp đồng thời nơi khác       [ ] Thư gửi biên tập viên
```

## Khung thư gửi biên tập viên

```
Kính gửi Biên tập viên tạp chí <tên>,
Chúng tôi gửi bản thảo "<tên bài>" để xem xét đăng ở mục <loại bài>.
Bài nghiên cứu <vấn đề>, sử dụng <phương pháp>, cho thấy <kết quả chính>.
Bài phù hợp với tạp chí vì <lý do gắn với phạm vi>.
Bản thảo chưa được công bố và không được nộp đồng thời ở nơi khác. Mọi tác giả đã đồng ý.
```

## Bước tiếp theo

→ `hocthuat-tra-loi-phan-bien` khi nhận được kết quả bình duyệt.

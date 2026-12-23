# Bộ skill nghề tiếng Việt cho Claude

362 skill chia thành 19 bộ nghề, kèm 28 script Python. Mỗi bộ dùng độc lập được, không gắn với thương hiệu nào.

| Nhóm | Bộ (thư mục) | Tiền tố | Số skill | Script đi kèm |
|---|---|---|---|---|
| Kinh doanh | [ban-hang-online](ban-hang-online/) | `shop-` | 18 | Tính giá bán có lãi |
| | [marketing](marketing/) | `mktg-` | 20 | Ngân sách quảng cáo, chỉ số ads, A/B test |
| | [bao-chi-truyen-thong](bao-chi-truyen-thong/) | `truyenthong-` | 20 | Theo dõi điểm báo |
| | [bat-dong-san](bat-dong-san/) | `bds-` | 19 | Phương án vay mua nhà |
| Dịch vụ | [spa-y-te](spa-y-te/) | `spa-` | 19 | Giá vốn dịch vụ, liệu trình |
| | [nha-hang-fnb](nha-hang-fnb/) | `fnb-` | 18 | Food cost, giá bán món |
| | [du-lich-khach-san](du-lich-khach-san/) | `dulich-` | 18 | Báo giá tour, công suất phòng, ADR, RevPAR |
| Tài chính | [ke-toan](ke-toan/) | `ketoan-` | 20 | Khớp sao kê ngân hàng |
| | [tai-chinh-ngan-hang](tai-chinh-ngan-hang/) | `nganhang-` | 19 | Lịch trả nợ, DTI, DSCR |
| | [bao-hiem](bao-hiem/) | `baohiem-` | 18 | Khoảng trống bảo vệ tài chính |
| Vận hành doanh nghiệp | [nhan-su](nhan-su/) | `nhansu-` | 20 | Chấm điểm CV theo trọng số |
| | [hanh-chinh-van-phong](hanh-chinh-van-phong/) | `hcvp-` | 19 | Sổ công văn quá hạn, so sánh 3 báo giá |
| | [phap-ly](phap-ly/) | `phaply-` | 18 | Lịch thời hạn, so sánh 2 bản hợp đồng |
| Kỹ thuật, sản xuất | [xay-dung](xay-dung/) | `xaydung-` | 19 | Khối lượng, giá trị thực hiện (EVM) |
| | [san-xuat](san-xuat/) | `sanxuat-` | 20 | OEE, Pareto lỗi |
| | [xuat-nhap-khau](xuat-nhap-khau/) | `xnk-` | 19 | Landed cost |
| | [cong-nghe-thong-tin](cong-nghe-thong-tin/) | `cntt-` | 19 | Ước lượng sprint, quét log lỗi |
| Giáo dục, nghiên cứu | [giao-duc](giao-duc/) | `daotao-` | 20 | Tổng hợp điểm và khảo sát |
| | [hoc-thuat](hoc-thuat/) | `hocthuat-` | 19 | Thống kê và Cronbach alpha, kiểm tra tài liệu tham khảo |

## Bộ nào cũng thiết kế giống nhau

- **`*-bat-dau`**: hỏi bối cảnh một lần, lưu thành file hồ sơ. Các skill sau đọc lại hồ sơ đó, không hỏi lại. Có bảng gợi ý nên gọi skill nào, theo thứ tự nào.
- **Skill gác cổng**: chống bịa số liệu, bảo mật dữ liệu cá nhân, cộng một gác cổng riêng của từng nghề. Ví dụ: an toàn thực phẩm và dị ứng, an toàn công trường, ranh giới trách nhiệm kỹ sư, tuân thủ tư vấn và phòng chống rửa tiền, hiệu lực văn bản luật, liêm chính học thuật, đạo đức nghề báo, giới hạn chuyên môn của spa.
- **Mỗi skill kết thúc bằng "Bước tiếp theo"**, nên các việc nối thành chuỗi.
- **Không ghi cứng số liệu hay thay đổi**: thuế suất, tỷ lệ bảo hiểm, phí sàn, ngưỡng, hạn nộp đều để người dùng xác nhận theo văn bản hiện hành. Không trích số hiệu luật theo trí nhớ.

## Cài đặt

**Claude Code, cách nhanh nhất**: thêm kho này một lần, rồi cài bộ của nghề mình.

```
/plugin marketplace add phuongdigimar-spec/bo-skill-nghe-viet
/plugin install nghe-marketing@bo-skill-nghe-viet
```

Tên bộ là `nghe-` cộng tên thư mục, ví dụ `nghe-ke-toan`, `nghe-spa-y-te`. Nên chỉ cài các bộ của nghề mình làm để Claude chọn skill nhanh và chính xác hơn.

**Claude Code, chép tay**: copy các thư mục bên trong `<bộ>/skills/` vào:
- Windows: `C:\Users\<tên bạn>\.claude\skills\`
- macOS/Linux: `~/.claude/skills/`

Đúng cấu trúc thì sẽ có `.claude/skills/mktg-bat-dau/SKILL.md`. Mở lại Claude Code là dùng được. Tên skill không trùng nhau nên cài nhiều bộ cùng lúc được.

**Claude Desktop / claude.ai**: vào Settings → Capabilities → Skills, tải lên các file `.skill` trong `<bộ>/dong-goi/`.

**Script Python**: nếu Windows báo lỗi đường dẫn quá dài, copy thư mục script ra chỗ ngắn hơn (ví dụ `C:\scripts\`) rồi chạy. Script nào cũng có `--help`, và đa số có `--tao-mau` để tạo dữ liệu thử.

## Bắt đầu dùng

Nói "bắt đầu với bộ skill <tên nghề>" để Claude lập hồ sơ. Sau đó cứ nói việc bình thường, Claude tự chọn skill phù hợp.

> Các skill hỗ trợ soạn thảo và phân tích, không thay thế kế toán, luật sư, bác sĩ, kỹ sư, thẩm định viên hay người có chuyên môn và trách nhiệm pháp lý. Luôn kiểm tra quy định hiện hành trước khi áp dụng.

## Giấy phép

[MIT](LICENSE). Được dùng, sửa và chia sẻ lại tự do, kể cả cho mục đích thương mại, miễn giữ thông báo bản quyền.

Tác giả: Phương Builder (Đoàn Văn Phương).

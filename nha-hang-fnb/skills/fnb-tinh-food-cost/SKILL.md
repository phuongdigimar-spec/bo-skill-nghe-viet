---
name: fnb-tinh-food-cost
description: 'Tính giá vốn nguyên liệu (food cost) và giá bán cho từng món ăn, đồ uống theo công thức định lượng, có tính tỷ lệ thu hồi sau sơ chế, số suất, thuế trong giá, phí app giao hàng. Kèm script Python. Dùng khi chủ quán hay bếp trưởng hỏi "món này vốn bao nhiêu", "bán giá này có lời không", "food cost bao nhiêu phần trăm", "định giá ly cà phê mới", "giá thịt tăng thì món lỗ chưa", "lên app phải bán bao nhiêu", hoặc khi ra món mới, đổi nhà cung cấp, rà lại cả menu.'
---

# Tính food cost và giá bán món

Nhiều quán định giá theo cảm tính hoặc theo quán bên cạnh, rồi bất ngờ khi cuối tháng không còn lãi. Food cost tính đúng phải dựa trên định lượng thật và tỷ lệ thu hồi thật: 1 kg thịt bò mua về chỉ còn khoảng phần trăm nào đó sau khi lọc gân mỡ, và phần mất đó cũng là tiền.

## Bước 1: Gom đầu vào

- Công thức định lượng đã chuẩn hóa (chưa có thì làm `fnb-cong-thuc-dinh-luong` trước).
- Giá mua mỗi nguyên liệu, lấy từ hóa đơn gần nhất, ghi ngày (xem `fnb-chong-bia-so-lieu`).
- Tỷ lệ thu hồi (yield) đo bằng cân tại bếp. Chưa đo thì ghi giả định, đề nghị đo.
- Food cost mục tiêu do chủ quán đặt. Không tự đưa "chuẩn ngành".
- Giá bán hiện tại (nếu kiểm tra), giá đã gồm thuế hay chưa, % hoa hồng app theo hợp đồng của quán.

## Bước 2: Tính bằng script

Script chỉ dùng thư viện chuẩn của Python:

```bash
python scripts/tinh_food_cost.py --tao-mau pho_bo.csv
python scripts/tinh_food_cost.py --cong-thuc pho_bo.csv --food-cost-muc-tieu 32
python scripts/tinh_food_cost.py --cong-thuc pho_bo.csv --gia-ban 95000 --phi-kenh 25
```

- `--so-suat`: công thức nấu theo mẻ (nồi nước dùng, mẻ bánh) thì nhập số suất ra được.
- `--vat`: % thuế đã nằm trong giá bán. `--lam-tron`: làm tròn giá đề xuất.
- File mẫu là dữ liệu giả để thử. Thay toàn bộ giá bằng hóa đơn của quán.

Công thức để kiểm tra tay:

```
Chi phí 1 nguyên liệu = định lượng ÷ (quy cách × tỷ lệ thu hồi) × giá mua
Giá vốn mỗi suất = tổng chi phí ÷ số suất
Food cost % = giá vốn ÷ giá bán trước thuế
Giá đề xuất = giá vốn ÷ food cost mục tiêu × (1 + thuế)
Trên app: quán còn = giá bán ÷ (1 + thuế) − giá bán × % phí app
```

Cách app tính phí (trên giá trước hay sau khuyến mãi, có thuế trên phí không) khác nhau theo hợp đồng. Ghi `[cần xác nhận với hợp đồng app]` nếu chưa rõ.

## Bước 3: Trình bày

```
Món: <tên> | Ngày giá: <...> | Nguồn giá: <HĐ NCC ...>
| Nguyên liệu | Định lượng | Thu hồi | Chi phí | Tỷ trọng |
Giá vốn/suất: ... | Giá bán hiện tại: ... | Food cost: ...%
Giá đề xuất tại quán: ... | Trên app: ...
Độ nhạy: nếu [nguyên liệu tỷ trọng lớn nhất] tăng 10% → food cost ...%
Giả định: <...>
```

Chỉ ra 1 đến 2 nguyên liệu chiếm tỷ trọng lớn nhất, vì đó là chỗ đáng thương lượng giá hoặc chỉnh định lượng nhất.

## Nguyên tắc

- Không giảm định lượng ngầm để kéo food cost xuống. Nếu đổi định lượng, báo khách hàng qua menu hoặc giữ nguyên chất lượng.
- Food cost chỉ là một phần. Nhân công, mặt bằng, điện nước, bao bì mang đi cũng phải tính khi chốt giá.
- Chủ quán chốt giá cuối cùng.

## Bước tiếp theo

→ `fnb-thiet-ke-menu` để xếp món theo lãi gộp và độ bán chạy. → `fnb-kenh-giao-hang` nếu món sẽ bán trên app.

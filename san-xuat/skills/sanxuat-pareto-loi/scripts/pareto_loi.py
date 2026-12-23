#!/usr/bin/env python3
"""Lập bảng và biểu đồ Pareto lỗi từ file CSV. Chỉ dùng thư viện chuẩn.

CSV có thể ở hai dạng:
  1. Mỗi dòng một loại lỗi kèm số lượng:   loai_loi,so_luong
  2. Mỗi dòng một sản phẩm lỗi (không có cột số lượng): mỗi dòng tính là 1

Ví dụ:
  python pareto_loi.py --tao-mau loi.csv
  python pareto_loi.py loi.csv
  python pareto_loi.py loi.csv --cot-loi loai_loi --cot-so-luong so_luong --nguong 80
  python pareto_loi.py loi.csv --json
"""
import argparse
import csv
import json
import sys
from collections import Counter

MAU = [
    ("2026-11-02", "A", "Ba via", 42), ("2026-11-02", "A", "Thiếu liệu", 15),
    ("2026-11-02", "B", "Trầy xước", 30), ("2026-11-02", "B", "Ba via", 38),
    ("2026-11-03", "A", "Sai kích thước", 9), ("2026-11-03", "A", "Bọt khí", 12),
    ("2026-11-03", "B", "Trầy xước", 25), ("2026-11-03", "B", "Cong vênh", 6),
    ("2026-11-03", "B", "Ba via", 20), ("2026-11-03", "A", "Khác", 3),
]


def tao_mau(duong_dan):
    with open(duong_dan, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ngay", "ca", "loai_loi", "so_luong"])
        for d in MAU:
            w.writerow(d)
    print(f"Đã tạo file mẫu: {duong_dan} ({len(MAU)} dòng). Số liệu là giả lập để thử script.")


def doc(duong_dan, cot_loi, cot_sl):
    dem = Counter()
    with open(duong_dan, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        cot = r.fieldnames or []
        if cot_loi not in cot:
            sys.exit(f"Không thấy cột '{cot_loi}'. Các cột đang có: {', '.join(cot)}")
        co_sl = cot_sl in cot
        for i, d in enumerate(r, start=2):
            ten = (d[cot_loi] or "").strip() or "(trống)"
            if co_sl:
                try:
                    sl = float((d[cot_sl] or "0").replace(",", "."))
                except ValueError:
                    sys.exit(f"Dòng {i}: số lượng không phải số.")
                if sl < 0:
                    sys.exit(f"Dòng {i}: số lượng âm.")
            else:
                sl = 1
            dem[ten] += sl
    if not dem or sum(dem.values()) == 0:
        sys.exit("Không có dữ liệu lỗi.")
    return dem


def pareto(dem, nguong):
    tong = sum(dem.values())
    bang, tich_luy = [], 0
    for ten, sl in sorted(dem.items(), key=lambda x: (-x[1], x[0])):
        truoc = tich_luy / tong * 100
        tich_luy += sl
        bang.append({"loai_loi": ten, "so_luong": round(sl, 2), "pct": round(sl / tong * 100, 1),
                     "tich_luy_pct": round(tich_luy / tong * 100, 1),
                     "nhom_uu_tien": truoc < nguong})
    return tong, bang


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Bảng và biểu đồ Pareto lỗi từ CSV")
    p.add_argument("file", nargs="?", help="Đường dẫn file CSV")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--cot-loi", default="loai_loi", help="Tên cột loại lỗi (mặc định loai_loi)")
    p.add_argument("--cot-so-luong", default="so_luong", help="Tên cột số lượng (mặc định so_luong; không có thì mỗi dòng = 1)")
    p.add_argument("--nguong", type=float, default=80, help="Ngưỡng %% tích lũy để chọn nhóm ưu tiên (mặc định 80)")
    p.add_argument("--rong", type=int, default=40, help="Độ dài thanh dài nhất (ký tự)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not a.file:
        p.error("cần đường dẫn file CSV, hoặc dùng --tao-mau để tạo dữ liệu mẫu")

    tong, bang = pareto(doc(a.file, a.cot_loi, a.cot_so_luong), a.nguong)
    if a.json:
        print(json.dumps({"tong": tong, "nguong_pct": a.nguong, "bang": bang}, ensure_ascii=False, indent=2))
        return
    lon_nhat = bang[0]["so_luong"]
    rong_ten = max([len("Loại lỗi")] + [len(r["loai_loi"]) for r in bang])
    print(f"Tổng số lỗi: {tong:g}\n")
    print(f"{'Loại lỗi':<{rong_ten}}  {'SL':>7} {'%':>6} {'Tích lũy':>9}  Biểu đồ")
    for r in bang:
        thanh = "#" * max(1, round(r["so_luong"] / lon_nhat * a.rong))
        dau = "*" if r["nhom_uu_tien"] else " "
        print(f"{r['loai_loi']:<{rong_ten}}  {r['so_luong']:>7g} {r['pct']:>5}% {r['tich_luy_pct']:>8}% {dau}{thanh}")
    uu_tien = [r["loai_loi"] for r in bang if r["nhom_uu_tien"]]
    print(f"\n* Nhóm ưu tiên (tới ngưỡng {a.nguong:g}% tích lũy): {', '.join(uu_tien)}")
    print(f"  {len(uu_tien)}/{len(bang)} loại lỗi, chiếm {bang[len(uu_tien) - 1]['tich_luy_pct']}% tổng lỗi.")


if __name__ == "__main__":
    main()

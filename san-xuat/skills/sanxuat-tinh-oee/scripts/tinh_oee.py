#!/usr/bin/env python3
"""Tính OEE (Availability x Performance x Quality) từ file CSV dữ liệu ca. Chỉ dùng thư viện chuẩn.

Cột CSV bắt buộc (dòng đầu là tiêu đề):
  ngay, ca, may, thoi_gian_ca_phut, nghi_ke_hoach_phut, dung_may_phut,
  chu_ky_ly_tuong_giay, tong_san_pham, san_pham_loi

Ví dụ:
  python tinh_oee.py --tao-mau du_lieu_ca.csv
  python tinh_oee.py du_lieu_ca.csv
  python tinh_oee.py du_lieu_ca.csv --theo may
  python tinh_oee.py du_lieu_ca.csv --theo ca --json
"""
import argparse
import csv
import json
import sys
from collections import OrderedDict

COT = ["ngay", "ca", "may", "thoi_gian_ca_phut", "nghi_ke_hoach_phut", "dung_may_phut",
       "chu_ky_ly_tuong_giay", "tong_san_pham", "san_pham_loi"]

MAU = [
    ["2026-11-02", "A", "May-01", 480, 30, 45, 20, 1150, 23],
    ["2026-11-02", "B", "May-01", 480, 30, 20, 20, 1240, 18],
    ["2026-11-02", "A", "May-02", 480, 30, 90, 30, 640, 32],
    ["2026-11-02", "B", "May-02", 480, 30, 60, 30, 700, 21],
    ["2026-11-03", "A", "May-01", 480, 30, 30, 20, 1200, 12],
    ["2026-11-03", "B", "May-01", 480, 30, 75, 20, 1050, 40],
    ["2026-11-03", "A", "May-02", 480, 30, 40, 30, 760, 15],
    ["2026-11-03", "B", "May-02", 480, 30, 120, 30, 560, 28],
]


def tao_mau(duong_dan):
    with open(duong_dan, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(COT)
        w.writerows(MAU)
    print(f"Đã tạo file mẫu: {duong_dan} ({len(MAU)} dòng). Số liệu là giả lập để thử script.")


def doc(duong_dan):
    with open(duong_dan, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        thieu = [c for c in COT if c not in (r.fieldnames or [])]
        if thieu:
            sys.exit(f"Thiếu cột: {', '.join(thieu)}")
        dong = []
        for i, d in enumerate(r, start=2):
            try:
                x = {k: d[k].strip() for k in ("ngay", "ca", "may")}
                for k in COT[3:]:
                    x[k] = float(d[k].replace(",", "."))
            except ValueError:
                sys.exit(f"Dòng {i}: có ô không phải số.")
            ke_hoach = x["thoi_gian_ca_phut"] - x["nghi_ke_hoach_phut"]
            chay = ke_hoach - x["dung_may_phut"]
            if ke_hoach <= 0 or chay < 0:
                sys.exit(f"Dòng {i}: thời gian dừng/nghỉ vượt thời gian ca.")
            if x["san_pham_loi"] > x["tong_san_pham"]:
                sys.exit(f"Dòng {i}: số lỗi lớn hơn tổng sản phẩm.")
            x["ke_hoach_phut"] = ke_hoach
            x["chay_phut"] = chay
            dong.append(x)
    if not dong:
        sys.exit("File không có dữ liệu.")
    return dong


def tinh(nhom):
    """Cộng dồn theo thời gian để gộp nhiều ca/máy có chu kỳ khác nhau vẫn đúng."""
    ke_hoach = sum(d["ke_hoach_phut"] for d in nhom)
    chay = sum(d["chay_phut"] for d in nhom)
    ly_tuong_tong = sum(d["chu_ky_ly_tuong_giay"] * d["tong_san_pham"] for d in nhom) / 60
    ly_tuong_dat = sum(d["chu_ky_ly_tuong_giay"] * (d["tong_san_pham"] - d["san_pham_loi"]) for d in nhom) / 60
    a = chay / ke_hoach if ke_hoach else 0
    p = ly_tuong_tong / chay if chay else 0
    q = ly_tuong_dat / ly_tuong_tong if ly_tuong_tong else 0
    tong = sum(d["tong_san_pham"] for d in nhom)
    loi = sum(d["san_pham_loi"] for d in nhom)
    return OrderedDict([
        ("so_dong", len(nhom)), ("ke_hoach_phut", round(ke_hoach, 1)), ("dung_may_phut", round(ke_hoach - chay, 1)),
        ("tong_san_pham", int(tong)), ("san_pham_loi", int(loi)),
        ("availability_pct", round(a * 100, 1)), ("performance_pct", round(p * 100, 1)),
        ("quality_pct", round(q * 100, 1)), ("oee_pct", round(a * p * q * 100, 1)),
        ("canh_bao", "Performance trên 100%: kiểm tra lại chu kỳ lý tưởng" if p > 1 else ""),
    ])


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính OEE từ CSV dữ liệu ca (A x P x Q)",
                                epilog="Cột: " + ", ".join(COT))
    p.add_argument("file", nargs="?", help="Đường dẫn file CSV dữ liệu ca")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--theo", choices=["may", "ca", "ngay"], help="Nhóm kết quả theo máy, ca hoặc ngày")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not a.file:
        p.error("cần đường dẫn file CSV, hoặc dùng --tao-mau để tạo dữ liệu mẫu")

    dong = doc(a.file)
    ket_qua = OrderedDict()
    if a.theo:
        nhom = OrderedDict()
        for d in dong:
            nhom.setdefault(d[a.theo], []).append(d)
        for k, v in nhom.items():
            ket_qua[k] = tinh(v)
    ket_qua["TONG"] = tinh(dong)

    if a.json:
        print(json.dumps(ket_qua, ensure_ascii=False, indent=2))
        return
    tieu_de = f"{'Nhóm':<12}{'Dừng(ph)':>9}{'Tổng SP':>9}{'Lỗi':>6}{'A%':>7}{'P%':>7}{'Q%':>7}{'OEE%':>7}"
    print(tieu_de)
    print("-" * len(tieu_de))
    for k, r in ket_qua.items():
        print(f"{k:<12}{r['dung_may_phut']:>9.0f}{r['tong_san_pham']:>9}{r['san_pham_loi']:>6}"
              f"{r['availability_pct']:>7}{r['performance_pct']:>7}{r['quality_pct']:>7}{r['oee_pct']:>7}")
        if r["canh_bao"]:
            print(f"  ! {k}: {r['canh_bao']}")
    t = ket_qua["TONG"]
    yeu = min(("Availability", t["availability_pct"]), ("Performance", t["performance_pct"]),
              ("Quality", t["quality_pct"]), key=lambda x: x[1])
    print(f"\nThành phần thấp nhất: {yeu[0]} ({yeu[1]}%). Nên ưu tiên cải tiến ở đây.")


if __name__ == "__main__":
    main()

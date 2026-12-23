#!/usr/bin/env python3
"""Thống kê mô tả và Cronbach alpha từ file CSV khảo sát. Chỉ dùng thư viện chuẩn.

Ví dụ:
  python thong_ke_khao_sat.py --tao-mau du_lieu_mau.csv
  python thong_ke_khao_sat.py du_lieu_mau.csv --thang-do "HL=HL1,HL2,HL3,HL4" --thang-do "TT=TT1,TT2,TT3"
  python thong_ke_khao_sat.py du_lieu.csv --thang-do "HL=HL1,HL2,HL3" --dao-chieu HL3 --muc-max 5
"""
import argparse
import csv
import json
import math
import random
import sys


def doc_csv(duong_dan, ma_thieu):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        sample = f.read(4096)
        f.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        rows = list(csv.DictReader(f, dialect=dialect))
    du_lieu = []
    for r in rows:
        d = {}
        for k, v in r.items():
            if k is None:
                continue
            v = (v or "").strip().replace(",", ".")
            if v == "" or v in ma_thieu:
                d[k.strip()] = None
                continue
            try:
                d[k.strip()] = float(v)
            except ValueError:
                d[k.strip()] = v
        du_lieu.append(d)
    return du_lieu


def tb(xs):
    return sum(xs) / len(xs)


def pssai(xs):
    m = tb(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - 1)


def pearson(a, b):
    ma, mb = tb(a), tb(b)
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    sa = math.sqrt(sum((x - ma) ** 2 for x in a))
    sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return sab / (sa * sb) if sa and sb else float("nan")


def alpha(cot):
    """cot: list các list điểm, mỗi list là một câu, cùng độ dài."""
    k = len(cot)
    tong = [sum(vals) for vals in zip(*cot)]
    vt = pssai(tong)
    if k < 2 or vt == 0:
        return float("nan")
    return k / (k - 1) * (1 - sum(pssai(c) for c in cot) / vt)


def mo_ta(du_lieu):
    cot_so = []
    for k in du_lieu[0].keys():
        vals = [r.get(k) for r in du_lieu]
        if all(v is None or isinstance(v, float) for v in vals) and any(v is not None for v in vals):
            cot_so.append(k)
    out = []
    for k in cot_so:
        xs = [r[k] for r in du_lieu if r.get(k) is not None]
        out.append({"bien": k, "n": len(xs), "tb": round(tb(xs), 3),
                    "dlc": round(math.sqrt(pssai(xs)), 3) if len(xs) > 1 else None,
                    "min": min(xs), "max": max(xs), "thieu": len(du_lieu) - len(xs)})
    return out


def phan_tich_thang_do(ten, cau, du_lieu, dao, muc_min, muc_max):
    for c in cau:
        if c not in du_lieu[0]:
            sys.exit(f"Không thấy cột '{c}' trong file.")
    dong = [r for r in du_lieu if all(isinstance(r.get(c), float) for c in cau)]
    if len(dong) < 3:
        sys.exit(f"Thang đo {ten}: chỉ có {len(dong)} dòng đủ dữ liệu, không tính được.")
    cot = []
    for c in cau:
        vals = [r[c] for r in dong]
        if c in dao:
            vals = [muc_min + muc_max - v for v in vals]
        cot.append(vals)
    a = alpha(cot)
    chi_tiet = []
    for i, c in enumerate(cau):
        con_lai = [cot[j] for j in range(len(cau)) if j != i]
        tong_con_lai = [sum(v) for v in zip(*con_lai)]
        chi_tiet.append({
            "cau": c + (" (đảo)" if c in dao else ""),
            "tb_thang_do_neu_loai": round(tb(tong_con_lai), 3),
            "tuong_quan_bien_tong_hieu_chinh": round(pearson(cot[i], tong_con_lai), 3),
            "alpha_neu_loai": round(alpha(con_lai), 3) if len(con_lai) >= 2 else None,
        })
    return {"thang_do": ten, "k": len(cau), "n_dung_duoc": len(dong),
            "n_loai_do_thieu": len(du_lieu) - len(dong), "cronbach_alpha": round(a, 3),
            "chi_tiet": chi_tiet}


def tao_mau(duong_dan, n=60, seed=7):
    """Dữ liệu giả lập, KHÔNG phải dữ liệu thật. Chỉ để thử script."""
    rnd = random.Random(seed)
    def likert(goc, nhieu):
        return max(1, min(5, round(goc + rnd.gauss(0, nhieu))))
    with open(duong_dan, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ma", "gioi_tinh", "tuoi", "HL1", "HL2", "HL3", "HL4", "TT1", "TT2", "TT3"])
        for i in range(1, n + 1):
            hl = rnd.uniform(2, 4.5)
            tt = rnd.uniform(1.5, 4.5)
            row = [f"NTG{i:02d}", rnd.choice([1, 2]), rnd.randint(19, 45)]
            row += [likert(hl, 0.6) for _ in range(3)] + [likert(3, 1.2)]
            row += [likert(tt, 0.7) for _ in range(3)]
            if i == 5:
                row[5] = ""  # một ô thiếu để thử xử lý dữ liệu thiếu
            w.writerow(row)
    print(f"Đã tạo {duong_dan}: {n} dòng giả lập (HL4 cố ý là câu yếu, dòng 5 thiếu HL3).")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Thống kê mô tả và Cronbach alpha từ CSV khảo sát")
    p.add_argument("file", nargs="?", help="File CSV (mỗi dòng một người, mỗi cột một câu)")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV giả lập để thử")
    p.add_argument("--thang-do", action="append", default=[], help='Dạng "TEN=C1,C2,C3". Lặp lại cho nhiều thang đo')
    p.add_argument("--dao-chieu", default="", help="Các câu đảo chiều, cách nhau bằng dấu phẩy")
    p.add_argument("--muc-min", type=float, default=1, help="Mức thấp nhất của thang (mặc định 1)")
    p.add_argument("--muc-max", type=float, default=5, help="Mức cao nhất của thang (mặc định 5)")
    p.add_argument("--ma-thieu", default="NA,na,-99,.", help="Các giá trị coi là thiếu")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        if not a.file:
            return
    if not a.file:
        p.error("cần đường dẫn file CSV hoặc --tao-mau")

    du_lieu = doc_csv(a.file, set(a.ma_thieu.split(",")))
    if not du_lieu:
        sys.exit("File không có dòng dữ liệu.")
    dao = {x.strip() for x in a.dao_chieu.split(",") if x.strip()}
    out = {"n": len(du_lieu), "mo_ta": mo_ta(du_lieu), "thang_do": []}
    for td in a.thang_do:
        if "=" not in td:
            sys.exit(f"Sai cú pháp --thang-do: {td}")
        ten, ds = td.split("=", 1)
        cau = [c.strip() for c in ds.split(",") if c.strip()]
        out["thang_do"].append(phan_tich_thang_do(ten.strip(), cau, du_lieu, dao, a.muc_min, a.muc_max))

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    print(f"Số dòng: {out['n']}\n\nTHỐNG KÊ MÔ TẢ")
    print(f"{'Biến':<12}{'n':>5}{'TB':>9}{'ĐLC':>9}{'Min':>7}{'Max':>7}{'Thiếu':>7}")
    for m in out["mo_ta"]:
        print(f"{m['bien']:<12}{m['n']:>5}{m['tb']:>9}{str(m['dlc']):>9}{m['min']:>7g}{m['max']:>7g}{m['thieu']:>7}")
    for t in out["thang_do"]:
        print(f"\nTHANG ĐO {t['thang_do']} (k = {t['k']}, n dùng được = {t['n_dung_duoc']}, loại do thiếu = {t['n_loai_do_thieu']})")
        print(f"Cronbach alpha = {t['cronbach_alpha']}")
        print(f"{'Câu':<12}{'TB nếu loại':>13}{'TQ biến tổng HC':>17}{'Alpha nếu loại':>16}")
        for c in t["chi_tiet"]:
            print(f"{c['cau']:<12}{c['tb_thang_do_neu_loai']:>13}{c['tuong_quan_bien_tong_hieu_chinh']:>17}{str(c['alpha_neu_loai']):>16}")
    if out["thang_do"]:
        print("\nLưu ý: so với ngưỡng mà tài liệu phương pháp của bạn dùng. Không loại câu chỉ để alpha đẹp hơn.")


if __name__ == "__main__":
    main()

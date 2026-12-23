#!/usr/bin/env python3
"""Tính giá trị thực hiện và độ lệch tiến độ/chi phí theo từng hạng mục. Chỉ dùng thư viện chuẩn.

File CSV đầu vào (UTF-8, có dòng tiêu đề), các cột:
  hang_muc, gia_tri_du_toan, ke_hoach_pct, thuc_hien_pct, chi_phi_thuc_te
- gia_tri_du_toan: giá trị dự toán/hợp đồng của hạng mục (đ).
- ke_hoach_pct: % khối lượng theo kế hoạch đến ngày báo cáo.
- thuc_hien_pct: % khối lượng đã làm xong (theo khối lượng đo được, không theo cảm giác).
- chi_phi_thuc_te: chi phí đã chi cho hạng mục (đ). Bỏ trống nếu không theo dõi.

Ví dụ:
  python gia_tri_thuc_hien.py --tao-mau mau_gtth.csv
  python gia_tri_thuc_hien.py mau_gtth.csv
  python gia_tri_thuc_hien.py mau_gtth.csv --json
"""
import argparse
import csv
import json
import sys

MAU = [
    ["hang_muc", "gia_tri_du_toan", "ke_hoach_pct", "thuc_hien_pct", "chi_phi_thuc_te"],
    ["Móng", "400000000", "100", "100", "420000000"],
    ["Khung bê tông tầng 1-2", "600000000", "80", "60", "380000000"],
    ["Xây tô", "300000000", "30", "20", "70000000"],
    ["Điện nước", "200000000", "10", "0", ""],
]


def so(x):
    x = (x or "").strip().replace(",", "")
    return float(x) if x else None


def chi_so(ev, pv, ac):
    return {"SV": ev - pv, "SPI": round(ev / pv, 3) if pv else None,
            "CV": (ev - ac) if ac is not None else None,
            "CPI": round(ev / ac, 3) if ac else None}


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Giá trị thực hiện (PV, EV, AC, SPI, CPI) theo hạng mục từ file CSV")
    p.add_argument("file", nargs="?", help="File CSV theo dõi hạng mục")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Chạy: python gia_tri_thuc_hien.py {a.tao_mau}")
        return
    if not a.file:
        p.error("Cần đường dẫn file CSV, hoặc dùng --tao-mau để tạo file mẫu.")
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    kq, canh_bao = [], []
    T = {"BAC": 0.0, "PV": 0.0, "EV": 0.0, "AC": 0.0, "EV_co_AC": 0.0}
    for r in rows:
        ten = r["hang_muc"].strip()
        bac, kh, th, ac = so(r["gia_tri_du_toan"]), so(r["ke_hoach_pct"]), so(r["thuc_hien_pct"]), so(r.get("chi_phi_thuc_te"))
        if bac is None or kh is None or th is None:
            canh_bao.append(f"{ten}: thiếu giá trị dự toán hoặc %, bỏ qua.")
            continue
        for nhan, v in (("kế hoạch", kh), ("thực hiện", th)):
            if not 0 <= v <= 100:
                canh_bao.append(f"{ten}: % {nhan} = {v} nằm ngoài 0 đến 100.")
        pv, ev = bac * kh / 100, bac * th / 100
        d = {"hang_muc": ten, "BAC": bac, "PV": pv, "EV": ev, "AC": ac}
        d.update(chi_so(ev, pv, ac))
        kq.append(d)
        T["BAC"] += bac; T["PV"] += pv; T["EV"] += ev
        if ac is not None:
            T["AC"] += ac; T["EV_co_AC"] += ev
        else:
            canh_bao.append(f"{ten}: chưa có chi phí thực tế, không tính CPI.")
    tong = {"BAC": T["BAC"], "PV": T["PV"], "EV": T["EV"], "AC_da_theo_doi": T["AC"],
            "SV": T["EV"] - T["PV"], "SPI": round(T["EV"] / T["PV"], 3) if T["PV"] else None,
            "CPI_tren_hang_muc_co_AC": round(T["EV_co_AC"] / T["AC"], 3) if T["AC"] else None,
            "pct_hoan_thanh_theo_gia_tri": round(T["EV"] / T["BAC"] * 100, 1) if T["BAC"] else None}

    if a.json:
        print(json.dumps({"hang_muc": kq, "tong": tong, "canh_bao": canh_bao}, ensure_ascii=False, indent=2))
        return
    f = lambda v: "-" if v is None else f"{v:,.0f}".replace(",", ".")
    print(f"{'Hạng mục':<24} {'PV':>14} {'EV':>14} {'AC':>14} {'SPI':>6} {'CPI':>6}")
    for d in kq:
        print(f"{d['hang_muc'][:24]:<24} {f(d['PV']):>14} {f(d['EV']):>14} {f(d['AC']):>14} "
              f"{d['SPI'] if d['SPI'] is not None else '-':>6} {d['CPI'] if d['CPI'] is not None else '-':>6}")
    print(f"\nTổng dự toán: {f(tong['BAC'])}đ | Hoàn thành theo giá trị: {tong['pct_hoan_thanh_theo_gia_tri']}%")
    print(f"PV {f(tong['PV'])}đ | EV {f(tong['EV'])}đ | SV {f(tong['SV'])}đ | SPI {tong['SPI']}")
    print(f"CPI (chỉ tính hạng mục có chi phí thực tế): {tong['CPI_tren_hang_muc_co_AC']}")
    print("SPI dưới 1: chậm so với kế hoạch. CPI dưới 1: chi nhiều hơn giá trị làm được.")
    if canh_bao:
        print(f"\nCảnh báo ({len(canh_bao)}):")
        for c in canh_bao:
            print(f"  - {c}")


if __name__ == "__main__":
    main()

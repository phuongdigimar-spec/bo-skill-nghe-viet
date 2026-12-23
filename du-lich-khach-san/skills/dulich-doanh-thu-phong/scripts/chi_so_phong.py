#!/usr/bin/env python3
"""Tính công suất phòng (occupancy), ADR, RevPAR cho khách sạn, homestay, resort. Chỉ dùng thư viện chuẩn.

Cách 1, một kỳ:
  python chi_so_phong.py --phong-san-sang 900 --phong-ban 630 --doanh-thu 567000000
Cách 2, theo ngày từ CSV (cột: ngay, phong_san_sang, phong_ban, doanh_thu_phong):
  python chi_so_phong.py --tao-mau tuan.csv
  python chi_so_phong.py --file tuan.csv
Thử kịch bản giá và công suất:
  python chi_so_phong.py --file tuan.csv --thu-gia 950000 --thu-cong-suat 70

phong_san_sang = số phòng có thể bán trong ngày (đã trừ phòng hỏng, phòng dùng nội bộ).
doanh_thu_phong = doanh thu tiền phòng, không gồm ăn uống, dịch vụ khác.
"""
import argparse
import csv
import json
import sys

MAU = [
    ["ngay", "phong_san_sang", "phong_ban", "doanh_thu_phong"],
    ["2026-11-02", "30", "18", "15300000"],
    ["2026-11-03", "30", "20", "17000000"],
    ["2026-11-04", "29", "17", "14280000"],
    ["2026-11-05", "30", "22", "18920000"],
    ["2026-11-06", "30", "27", "25650000"],
    ["2026-11-07", "30", "29", "29000000"],
    ["2026-11-08", "30", "24", "21600000"],
]


def chi_so(san_sang, ban, doanh_thu):
    if san_sang <= 0:
        raise ValueError("phòng sẵn sàng phải > 0")
    if ban > san_sang:
        raise ValueError("phòng bán lớn hơn phòng sẵn sàng")
    return {"phong_san_sang": san_sang, "phong_ban": ban, "doanh_thu_phong": round(doanh_thu),
            "cong_suat_pct": round(ban / san_sang * 100, 2),
            "adr": round(doanh_thu / ban) if ban else None,
            "revpar": round(doanh_thu / san_sang)}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính công suất phòng, ADR, RevPAR")
    p.add_argument("--file", help="CSV theo ngày: ngay, phong_san_sang, phong_ban, doanh_thu_phong")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo CSV mẫu 7 ngày (dữ liệu giả)")
    p.add_argument("--phong-san-sang", type=float, help="Tổng đêm phòng sẵn sàng trong kỳ")
    p.add_argument("--phong-ban", type=float, help="Tổng đêm phòng đã bán trong kỳ")
    p.add_argument("--doanh-thu", type=float, help="Doanh thu phòng trong kỳ (đ)")
    p.add_argument("--thu-gia", type=float, help="Kịch bản: ADR muốn thử (đ)")
    p.add_argument("--thu-cong-suat", type=float, help="Kịch bản: công suất muốn thử (%%)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Thay bằng số liệu thật từ phần mềm quản lý phòng.")
        return

    theo_ngay = []
    try:
        if a.file:
            with open(a.file, encoding="utf-8-sig", newline="") as f:
                for i, r in enumerate(csv.DictReader(f), start=2):
                    try:
                        c = chi_so(float(r["phong_san_sang"]), float(r["phong_ban"]), float(r["doanh_thu_phong"]))
                    except (KeyError, ValueError) as e:
                        sys.exit(f"Dòng {i}: dữ liệu không hợp lệ ({e}).")
                    c["ngay"] = r.get("ngay", "")
                    theo_ngay.append(c)
            if not theo_ngay:
                sys.exit("File không có dòng dữ liệu.")
            tong = chi_so(sum(d["phong_san_sang"] for d in theo_ngay), sum(d["phong_ban"] for d in theo_ngay),
                          sum(d["doanh_thu_phong"] for d in theo_ngay))
        elif None not in (a.phong_san_sang, a.phong_ban, a.doanh_thu):
            tong = chi_so(a.phong_san_sang, a.phong_ban, a.doanh_thu)
        else:
            p.error("cần --file, hoặc đủ --phong-san-sang --phong-ban --doanh-thu, hoặc --tao-mau")
    except ValueError as e:
        sys.exit(f"Lỗi dữ liệu: {e}")

    out = {"tong_ky": tong, "theo_ngay": theo_ngay}
    if a.thu_gia is not None and a.thu_cong_suat is not None:
        revpar_moi = a.thu_gia * a.thu_cong_suat / 100
        out["kich_ban"] = {"adr": a.thu_gia, "cong_suat_pct": a.thu_cong_suat, "revpar": round(revpar_moi),
                           "doanh_thu_phong_ky": round(revpar_moi * tong["phong_san_sang"]),
                           "chenh_revpar_so_voi_hien_tai": round(revpar_moi - tong["revpar"])}

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: "-" if v is None else f"{v:,.0f}đ".replace(",", ".")
    if theo_ngay:
        print("Ngày         Sẵn sàng  Bán  Công suất         ADR      RevPAR")
        for d in theo_ngay:
            print(f"{d['ngay']:<12} {d['phong_san_sang']:>8g} {d['phong_ban']:>4g} {d['cong_suat_pct']:>9}% "
                  f"{f(d['adr']):>11} {f(d['revpar']):>11}")
    t = tong
    print(f"Cả kỳ: {t['phong_ban']:g}/{t['phong_san_sang']:g} đêm phòng, công suất {t['cong_suat_pct']}%, "
          f"ADR {f(t['adr'])}, RevPAR {f(t['revpar'])}, doanh thu phòng {f(t['doanh_thu_phong'])}")
    if "kich_ban" in out:
        k = out["kich_ban"]
        print(f"Kịch bản ADR {f(k['adr'])} x công suất {k['cong_suat_pct']}%: RevPAR {f(k['revpar'])} "
              f"({'+' if k['chenh_revpar_so_voi_hien_tai'] >= 0 else ''}{f(k['chenh_revpar_so_voi_hien_tai'])} so với hiện tại), "
              f"doanh thu phòng cả kỳ {f(k['doanh_thu_phong_ky'])}")


if __name__ == "__main__":
    main()

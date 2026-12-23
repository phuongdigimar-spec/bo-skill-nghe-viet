#!/usr/bin/env python3
"""So sánh báo giá mua sắm của nhiều nhà cung cấp (thường là 3). Chỉ dùng thư viện chuẩn.

Cột CSV (mỗi dòng là một hạng mục của một nhà cung cấp):
  ncc            tên nhà cung cấp
  hang_muc       tên hạng mục (viết giống nhau giữa các NCC để so được)
  so_luong       số lượng
  don_gia        đơn giá chưa VAT (đ)
  vat_pct        thuế suất VAT ghi trên báo giá (%), để trống nếu báo giá đã gồm VAT
  giao_hang_ngay số ngày giao hàng (tùy chọn)
  bao_hanh_thang số tháng bảo hành (tùy chọn)

Ví dụ:
  python so_sanh_bao_gia.py --tao-mau bao-gia-mau.csv
  python so_sanh_bao_gia.py bao-gia-mau.csv
"""
import argparse
import csv
import json
import sys
from collections import OrderedDict

MAU = [
    ["ncc", "hang_muc", "so_luong", "don_gia", "vat_pct", "giao_hang_ngay", "bao_hanh_thang"],
    ["Công ty A", "Ghế văn phòng", "10", "1200000", "10", "7", "12"],
    ["Công ty A", "Bàn làm việc 1m2", "5", "2500000", "10", "7", "12"],
    ["Công ty A", "Tủ hồ sơ", "2", "3000000", "10", "7", "12"],
    ["Công ty B", "Ghế văn phòng", "10", "1100000", "10", "10", "24"],
    ["Công ty B", "Bàn làm việc 1m2", "5", "2700000", "10", "10", "24"],
    ["Công ty B", "Tủ hồ sơ", "2", "2800000", "10", "10", "24"],
    ["Công ty C", "Ghế văn phòng", "10", "1050000", "10", "5", "6"],
    ["Công ty C", "Bàn làm việc 1m2", "5", "2400000", "10", "5", "6"],
]


def so(s, mac_dinh=0.0):
    """Nên ghi số thuần (1200000). Chấp nhận thêm dạng 1.200.000 hoặc 1,200,000."""
    s = (s or "").strip().replace(" ", "")
    if not s:
        return mac_dinh
    try:
        return float(s)
    except ValueError:
        return float(s.replace(".", "").replace(",", ""))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="So sánh báo giá mua sắm giữa các nhà cung cấp từ file CSV")
    p.add_argument("file", nargs="?", help="File CSV báo giá")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo file mẫu: {a.tao_mau}")
        return
    if not a.file:
        p.error("cần đường dẫn file CSV, hoặc dùng --tao-mau")

    with open(a.file, encoding="utf-8-sig", newline="") as f:
        dong = list(csv.DictReader(f))

    ncc = OrderedDict()
    tat_ca_hm = []
    gia_hm = {}
    for i, d in enumerate(dong, start=2):
        ten, hm = d["ncc"].strip(), d["hang_muc"].strip()
        try:
            sl, dg, vat = so(d["so_luong"]), so(d["don_gia"]), so(d.get("vat_pct"))
        except ValueError:
            sys.exit(f"Dòng {i}: số lượng, đơn giá hoặc VAT không phải số")
        n = ncc.setdefault(ten, {"truoc_vat": 0.0, "vat": 0.0, "hang_muc": [], "giao": None, "bao_hanh": None})
        n["truoc_vat"] += sl * dg
        n["vat"] += sl * dg * vat / 100
        n["hang_muc"].append(hm)
        if d.get("giao_hang_ngay"):
            n["giao"] = max(n["giao"] or 0, so(d["giao_hang_ngay"]))
        if d.get("bao_hanh_thang"):
            bh = so(d["bao_hanh_thang"])
            n["bao_hanh"] = bh if n["bao_hanh"] is None else min(n["bao_hanh"], bh)
        if hm not in tat_ca_hm:
            tat_ca_hm.append(hm)
        gia_hm.setdefault(hm, []).append((dg, ten))

    bang = []
    for ten, n in ncc.items():
        thieu = [h for h in tat_ca_hm if h not in n["hang_muc"]]
        bang.append({"ncc": ten, "truoc_vat": round(n["truoc_vat"]), "vat": round(n["vat"]),
                     "tong": round(n["truoc_vat"] + n["vat"]), "thieu_hang_muc": thieu,
                     "giao_hang_ngay": n["giao"], "bao_hanh_thang": n["bao_hanh"]})
    du = [b for b in bang if not b["thieu_hang_muc"]]
    thap_nhat = min(du, key=lambda b: b["tong"]) if du else None
    for b in bang:
        b["chenh_so_voi_thap_nhat_pct"] = (round((b["tong"] / thap_nhat["tong"] - 1) * 100, 2)
                                           if thap_nhat and not b["thieu_hang_muc"] else None)
    re_nhat_tung_muc = {hm: {"ncc": min(v)[1], "don_gia": round(min(v)[0])} for hm, v in gia_hm.items()}
    out = {"nha_cung_cap": sorted(bang, key=lambda b: (bool(b["thieu_hang_muc"]), b["tong"])),
           "ncc_thap_nhat_du_hang_muc": thap_nhat["ncc"] if thap_nhat else None,
           "don_gia_thap_nhat_tung_muc": re_nhat_tung_muc}

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    print(f"So sánh {len(ncc)} báo giá, {len(tat_ca_hm)} hạng mục\n")
    for b in out["nha_cung_cap"]:
        dong_in = f"- {b['ncc']}: trước VAT {f(b['truoc_vat'])}, VAT {f(b['vat'])}, tổng {f(b['tong'])}"
        if b["chenh_so_voi_thap_nhat_pct"] is not None:
            dong_in += f" (+{b['chenh_so_voi_thap_nhat_pct']}% so với thấp nhất)" if b["chenh_so_voi_thap_nhat_pct"] else " (thấp nhất)"
        print(dong_in)
        g = "?" if b["giao_hang_ngay"] is None else f"{b['giao_hang_ngay']:g}"
        bh = "?" if b["bao_hanh_thang"] is None else f"{b['bao_hanh_thang']:g}"
        print(f"    giao hàng chậm nhất: {g} ngày | bảo hành ngắn nhất: {bh} tháng")
        if b["thieu_hang_muc"]:
            print(f"    CHƯA BÁO GIÁ ĐỦ, thiếu: {', '.join(b['thieu_hang_muc'])} (không xếp hạng tổng)")
    print("\nĐơn giá thấp nhất từng hạng mục:")
    for hm, v in re_nhat_tung_muc.items():
        print(f"  - {hm}: {f(v['don_gia'])} ({v['ncc']})")
    print("\nLưu ý: giá thấp nhất chưa chắc là lựa chọn tốt nhất. Đối chiếu thêm quy cách, bảo hành, giao hàng, điều khoản thanh toán.")


if __name__ == "__main__":
    main()

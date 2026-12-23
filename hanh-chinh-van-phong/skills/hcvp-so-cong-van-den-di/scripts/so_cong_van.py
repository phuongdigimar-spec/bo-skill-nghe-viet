#!/usr/bin/env python3
"""Sổ theo dõi công văn đến/đi: cảnh báo quá hạn, sắp đến hạn, xong trễ hạn.
Chỉ dùng thư viện chuẩn.

Cột CSV (dòng đầu là tên cột):
  loai          den | di
  so_ky_hieu    số, ký hiệu văn bản
  ngay          ngày đến (văn bản đến) hoặc ngày ban hành (văn bản đi)
  noi_gui_nhan  nơi gửi (đến) hoặc nơi nhận (đi)
  trich_yeu     trích yếu nội dung
  nguoi_xu_ly   người được giao xử lý
  han_xu_ly     hạn xử lý (để trống nếu không có hạn)
  trang_thai    chua_xu_ly | dang_xu_ly | da_xong
  ngay_xong     ngày hoàn thành (nếu đã xong)
Ngày nhận dạng dd/mm/yyyy hoặc yyyy-mm-dd.

Ví dụ:
  python so_cong_van.py --tao-mau so-cong-van-mau.csv
  python so_cong_van.py so-cong-van-mau.csv --hom-nay 04/11/2026 --trong 3
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta

MAU = [
    ["loai", "so_ky_hieu", "ngay", "noi_gui_nhan", "trich_yeu", "nguoi_xu_ly", "han_xu_ly", "trang_thai", "ngay_xong"],
    ["den", "125/CV-ABC", "20/10/2026", "Công ty ABC", "Đề nghị đối chiếu công nợ quý III", "Lan", "30/10/2026", "dang_xu_ly", ""],
    ["den", "88/TB-PX", "28/10/2026", "UBND phường", "Thông báo lịch kiểm tra PCCC", "Minh", "05/11/2026", "chua_xu_ly", ""],
    ["den", "45/GM-HH", "01/11/2026", "Hiệp hội ngành", "Giấy mời hội thảo", "Lan", "07/11/2026", "chua_xu_ly", ""],
    ["den", "301/CV-NH", "15/10/2026", "Ngân hàng X", "Cập nhật hồ sơ pháp lý tài khoản", "Hà", "25/10/2026", "da_xong", "28/10/2026"],
    ["di", "56/CV-CTY", "22/10/2026", "Công ty ABC", "Trả lời đối chiếu công nợ", "Lan", "", "da_xong", "22/10/2026"],
    ["den", "12/CV-KH", "03/11/2026", "Khách hàng Y", "Đề nghị gia hạn hợp đồng", "Minh", "20/11/2026", "chua_xu_ly", ""],
]


def doc_ngay(s):
    s = (s or "").strip()
    if not s:
        return None
    for f in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    raise ValueError(f"Không đọc được ngày: {s!r}")


def phan_loai(d, hom_nay, trong):
    han = doc_ngay(d.get("han_xu_ly"))
    tt = (d.get("trang_thai") or "").strip().lower()
    xong = doc_ngay(d.get("ngay_xong"))
    if tt == "da_xong":
        if han and xong and xong > han:
            return "xong_tre", (xong - han).days
        return "xong_dung_han", None
    if not han:
        return "khong_han", None
    con = (han - hom_nay).days
    if con < 0:
        return "qua_han", con
    if con <= trong:
        return "sap_den_han", con
    return "con_han", con


NHAN = {"qua_han": "QUÁ HẠN", "sap_den_han": "SẮP ĐẾN HẠN", "xong_tre": "XONG NHƯNG TRỄ",
        "con_han": "Còn hạn", "khong_han": "Không có hạn", "xong_dung_han": "Xong đúng hạn"}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Sổ theo dõi công văn đến/đi, cảnh báo quá hạn từ file CSV")
    p.add_argument("file", nargs="?", help="File CSV sổ công văn")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--hom-nay", help="Ngày tính (mặc định hôm nay), dd/mm/yyyy")
    p.add_argument("--trong", type=int, default=3, help="Cảnh báo văn bản đến hạn trong N ngày (mặc định 3)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo file mẫu: {a.tao_mau}")
        return
    if not a.file:
        p.error("cần đường dẫn file CSV, hoặc dùng --tao-mau")

    hom_nay = doc_ngay(a.hom_nay) if a.hom_nay else date.today()
    with open(a.file, encoding="utf-8-sig", newline="") as f:
        dong = list(csv.DictReader(f))

    nhom = defaultdict(list)
    theo_nguoi = defaultdict(lambda: defaultdict(int))
    for i, d in enumerate(dong, start=2):
        try:
            loai, so_ngay = phan_loai(d, hom_nay, a.trong)
        except ValueError as e:
            sys.exit(f"Dòng {i}: {e}")
        muc = {"dong": i, "loai": d.get("loai"), "so_ky_hieu": d.get("so_ky_hieu"),
               "trich_yeu": d.get("trich_yeu"), "nguoi_xu_ly": d.get("nguoi_xu_ly"),
               "han_xu_ly": d.get("han_xu_ly"), "so_ngay": so_ngay}
        nhom[loai].append(muc)
        theo_nguoi[d.get("nguoi_xu_ly") or "(chưa giao)"][loai] += 1

    for k in ("qua_han", "sap_den_han", "con_han"):
        nhom[k].sort(key=lambda m: m["so_ngay"])

    out = {"hom_nay": hom_nay.strftime("%d/%m/%Y"), "trong_ngay": a.trong, "tong": len(dong),
           "nhom": {k: nhom[k] for k in NHAN}, "theo_nguoi": {k: dict(v) for k, v in theo_nguoi.items()}}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    print(f"Sổ công văn tính đến {out['hom_nay']} ({len(dong)} văn bản, cảnh báo trong {a.trong} ngày)")
    for k in ("qua_han", "sap_den_han", "xong_tre"):
        print(f"\n== {NHAN[k]}: {len(nhom[k])}")
        for m in nhom[k]:
            if k == "qua_han":
                ghi = f"trễ {-m['so_ngay']} ngày"
            elif k == "sap_den_han":
                ghi = "đến hạn hôm nay" if m["so_ngay"] == 0 else f"còn {m['so_ngay']} ngày"
            else:
                ghi = f"xong trễ {m['so_ngay']} ngày"
            print(f"  - {m['so_ky_hieu']} | {m['trich_yeu']} | {m['nguoi_xu_ly']} | hạn {m['han_xu_ly']} | {ghi}")
    print("\n== Thống kê khác: " + ", ".join(f"{NHAN[k]} {len(nhom[k])}" for k in ("con_han", "khong_han", "xong_dung_han")))
    print("\n== Theo người xử lý (quá hạn / sắp đến hạn / đang mở)")
    for ng, c in sorted(theo_nguoi.items()):
        mo = c["qua_han"] + c["sap_den_han"] + c["con_han"] + c["khong_han"]
        print(f"  - {ng}: {c['qua_han']} / {c['sap_den_han']} / {mo}")


if __name__ == "__main__":
    main()

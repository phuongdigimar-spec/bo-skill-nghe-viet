#!/usr/bin/env python3
"""Lịch thời hạn pháp lý và hợp đồng từ file CSV. Chỉ dùng thư viện chuẩn.

Cột CSV (UTF-8, có dòng tiêu đề):
  ma, ten, loai, doi_tac, ngay_het_han, bao_truoc_ngay, phu_trach, ghi_chu
  - ngay_het_han: dd/mm/yyyy hoặc yyyy-mm-dd
  - bao_truoc_ngay: số ngày phải thông báo trước (gia hạn/chấm dứt). Để trống = 0.

Ví dụ:
  python lich_thoi_han.py --tao-mau mau_thoi_han.csv
  python lich_thoi_han.py mau_thoi_han.csv --hom-nay 04/11/2026 --trong 60
  python lich_thoi_han.py thoi_han.csv --xuat canh_bao.csv
"""
import argparse
import csv
import json
import sys
from datetime import date, datetime, timedelta

MAU = [
    ["ma", "ten", "loai", "doi_tac", "ngay_het_han", "bao_truoc_ngay", "phu_trach", "ghi_chu"],
    ["HD-001", "Hợp đồng thuê văn phòng", "hop_dong", "Công ty X", "31/12/2026", "60", "Lan", "Tự động gia hạn nếu không báo"],
    ["HD-002", "Hợp đồng dịch vụ vệ sinh", "hop_dong", "Công ty Y", "15/11/2026", "30", "Minh", ""],
    ["HD-003", "Hợp đồng phân phối", "hop_dong", "Công ty Z", "20/10/2026", "0", "Lan", "Đã quá hạn, chưa gia hạn"],
    ["NDA-01", "Thỏa thuận bảo mật dự án A", "nda", "Công ty W", "30/06/2027", "0", "Hà", ""],
    ["GP-01", "Giấy phép con [tên giấy phép]", "giay_phep", "Cơ quan cấp phép", "10/01/2027", "45", "Minh", "Hạn nộp hồ sơ gia hạn cần xác nhận"],
    ["VV-01", "Hạn phản hồi thư khiếu nại", "vu_viec", "Khách hàng K", "08/11/2026", "0", "Hà", ""],
]


def doc_ngay(s):
    s = (s or "").strip()
    for fmt in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"ngày không đọc được: '{s}'")


def phan_loai(con_lai_het_han, con_lai_bao, trong):
    if con_lai_het_han < 0:
        return "QUA_HAN", "🔴 Đã quá hạn"
    if con_lai_bao is not None and con_lai_bao < 0:
        return "LO_HAN_BAO", "🔴 Đã lỡ hạn thông báo"
    moc = min(con_lai_het_han, con_lai_bao if con_lai_bao is not None else con_lai_het_han)
    if moc <= 7:
        return "GAP", "🟠 Gấp (≤7 ngày)"
    if moc <= trong:
        return "SAP_DEN", f"🟡 Sắp đến (≤{trong} ngày)"
    return "BINH_THUONG", "🟢 Còn xa"


THU_TU = {"QUA_HAN": 0, "LO_HAN_BAO": 1, "GAP": 2, "SAP_DEN": 3, "BINH_THUONG": 4}


def xu_ly(path, hom_nay, trong):
    ket_qua, loi = [], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            try:
                het = doc_ngay(r.get("ngay_het_han"))
                bt = int((r.get("bao_truoc_ngay") or "0").strip() or 0)
            except ValueError as e:
                loi.append(f"Dòng {i}: {e}")
                continue
            ngay_bao = het - timedelta(days=bt) if bt > 0 else None
            con_het = (het - hom_nay).days
            con_bao = (ngay_bao - hom_nay).days if ngay_bao else None
            ma_tt, nhan = phan_loai(con_het, con_bao, trong)
            ket_qua.append({
                "ma": r.get("ma", ""), "ten": r.get("ten", ""), "loai": r.get("loai", ""),
                "doi_tac": r.get("doi_tac", ""), "phu_trach": r.get("phu_trach", ""),
                "ngay_het_han": het.strftime("%d/%m/%Y"), "con_lai_ngay": con_het,
                "han_thong_bao": ngay_bao.strftime("%d/%m/%Y") if ngay_bao else "",
                "con_lai_den_han_bao": con_bao if con_bao is not None else "",
                "trang_thai": ma_tt, "nhan": nhan, "ghi_chu": r.get("ghi_chu", ""),
            })
    ket_qua.sort(key=lambda x: (THU_TU[x["trang_thai"]], x["con_lai_ngay"]))
    return ket_qua, loi


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Cảnh báo hợp đồng, giấy phép, thời hạn pháp lý sắp hết hoặc quá hạn")
    p.add_argument("csv", nargs="?", help="File CSV thời hạn")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu")
    p.add_argument("--hom-nay", help="Ngày tính (dd/mm/yyyy), mặc định hôm nay. Dùng để thử")
    p.add_argument("--trong", type=int, default=30, help="Cảnh báo các mốc trong N ngày tới (mặc định 30)")
    p.add_argument("--tat-ca", action="store_true", help="In cả các mục còn xa")
    p.add_argument("--xuat", metavar="FILE", help="Xuất kết quả ra CSV")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo file mẫu: {a.tao_mau}")
        return
    if not a.csv:
        p.error("cần file CSV, hoặc dùng --tao-mau")
    hom_nay = doc_ngay(a.hom_nay) if a.hom_nay else date.today()
    ket_qua, loi = xu_ly(a.csv, hom_nay, a.trong)

    if a.xuat and ket_qua:
        with open(a.xuat, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(ket_qua[0].keys()))
            w.writeheader()
            w.writerows(ket_qua)
    if a.json:
        print(json.dumps({"hom_nay": hom_nay.strftime("%d/%m/%Y"), "ket_qua": ket_qua, "loi": loi},
                         ensure_ascii=False, indent=2))
        return

    dem = {}
    for r in ket_qua:
        dem[r["nhan"]] = dem.get(r["nhan"], 0) + 1
    print(f"Ngày tính: {hom_nay.strftime('%d/%m/%Y')} | Cửa sổ cảnh báo: {a.trong} ngày | Tổng: {len(ket_qua)} mục")
    for k, v in dem.items():
        print(f"  {k}: {v}")
    print()
    for r in ket_qua:
        if r["trang_thai"] == "BINH_THUONG" and not a.tat_ca:
            continue
        dong = f"{r['nhan']} | {r['ma']} {r['ten']} ({r['doi_tac']}) | hết hạn {r['ngay_het_han']} (còn {r['con_lai_ngay']} ngày)"
        if r["han_thong_bao"]:
            dong += f" | hạn báo {r['han_thong_bao']} (còn {r['con_lai_den_han_bao']} ngày)"
        dong += f" | {r['phu_trach']}"
        print(dong)
    for e in loi:
        print(f"Lỗi: {e}")
    if a.xuat:
        print(f"\nĐã xuất: {a.xuat}")


if __name__ == "__main__":
    main()

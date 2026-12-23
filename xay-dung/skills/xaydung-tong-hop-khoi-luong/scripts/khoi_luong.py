#!/usr/bin/env python3
"""Tổng hợp khối lượng từ bảng diễn giải và kiểm tra đơn vị. Chỉ dùng thư viện chuẩn.

File CSV đầu vào (UTF-8, có dòng tiêu đề), các cột:
  ma_hieu, hang_muc, dien_giai, so_luong, dai, rong, cao, don_vi, khoi_luong_nhap
- so_luong: số cấu kiện giống nhau. Ghi số âm cho phần trừ (lỗ cửa, phần giao).
- dai, rong, cao: kích thước theo mét. Bỏ trống cột không dùng.
- don_vi: m3, m2, m (md), cai, bo, kg, tan... Đơn vị đếm/khối lượng thì ghi số vào khoi_luong_nhap
  hoặc so_luong.
- khoi_luong_nhap: khối lượng đã tính sẵn (nếu có) để script đối chiếu.

Ví dụ:
  python khoi_luong.py --tao-mau mau_khoi_luong.csv
  python khoi_luong.py mau_khoi_luong.csv
  python khoi_luong.py mau_khoi_luong.csv --xuat tong_hop.csv --json
"""
import argparse
import csv
import json
import sys
from collections import OrderedDict

CHUAN_HOA = {"m3": "m3", "m³": "m3", "khoi": "m3", "khối": "m3",
             "m2": "m2", "m²": "m2",
             "m": "m", "md": "m", "m dài": "m", "mét": "m",
             "cai": "cái", "cái": "cái", "bo": "bộ", "bộ": "bộ", "cay": "cây", "cây": "cây",
             "kg": "kg", "tan": "tấn", "tấn": "tấn", "t": "tấn"}
SO_KICH_THUOC = {"m3": 3, "m2": 2, "m": 1}

MAU = [
    ["ma_hieu", "hang_muc", "dien_giai", "so_luong", "dai", "rong", "cao", "don_vi", "khoi_luong_nhap"],
    ["BT-01", "Bê tông móng M1", "Móng đơn trục A, 1.4x1.4x0.4", "6", "1.4", "1.4", "0.4", "m3", ""],
    ["BT-01", "Bê tông móng M1", "Móng đơn trục B", "4", "1.4", "1.4", "0.4", "m³", "3.136"],
    ["BT-02", "Bê tông cột tầng 1", "Cột 220x220 cao 3.3", "10", "0.22", "0.22", "3.3", "m3", ""],
    ["XT-01", "Xây tường 220", "Tường trục 1", "1", "12", "", "3.3", "m2", ""],
    ["XT-01", "Xây tường 220", "Trừ cửa đi D1", "-2", "0.9", "", "2.2", "m2", ""],
    ["XT-01", "Xây tường 220", "Trừ cửa sổ S1 (ghi nhầm mm)", "-3", "1200", "", "1400", "m2", ""],
    ["CT-01", "Cốt thép móng D12", "Theo bảng thống kê thép", "", "", "", "", "kg", "845.6"],
    ["CT-01", "Cốt thép móng D12", "Bổ sung thép chờ", "", "", "", "", "tấn", "0.05"],
]


def so(x):
    x = (x or "").strip().replace(",", ".")
    return float(x) if x else None


def xu_ly(rows):
    tong = OrderedDict()
    canh_bao = []
    for i, r in enumerate(rows, start=2):
        dv_goc = (r.get("don_vi") or "").strip().lower()
        dv = CHUAN_HOA.get(dv_goc)
        ma = (r.get("ma_hieu") or "").strip()
        ten = (r.get("hang_muc") or "").strip()
        if not dv:
            canh_bao.append(f"Dòng {i} ({ma}): đơn vị '{r.get('don_vi')}' không nhận ra, bỏ qua dòng.")
            continue
        sl = so(r.get("so_luong"))
        kt = [v for v in (so(r.get("dai")), so(r.get("rong")), so(r.get("cao"))) if v is not None]
        kl_nhap = so(r.get("khoi_luong_nhap"))
        for v in kt:
            if v <= 0:
                canh_bao.append(f"Dòng {i} ({ma}): kích thước {v} không dương. Phần trừ nên ghi âm ở so_luong.")
            elif v > 100:
                canh_bao.append(f"Dòng {i} ({ma}): kích thước {v} m quá lớn, có thể đang ghi mm/cm.")
        if dv in SO_KICH_THUOC:
            can = SO_KICH_THUOC[dv]
            if len(kt) != can:
                canh_bao.append(f"Dòng {i} ({ma}): đơn vị {dv} cần {can} kích thước nhưng có {len(kt)}.")
            if kt:
                kl = (sl if sl is not None else 1.0)
                for v in kt:
                    kl *= v
            else:
                kl = kl_nhap if kl_nhap is not None else 0.0
            if kt and kl_nhap is not None and abs(kl - kl_nhap) > max(0.01 * abs(kl), 1e-6):
                canh_bao.append(f"Dòng {i} ({ma}): tính lại được {kl:.3f} {dv}, khác số nhập {kl_nhap} {dv}.")
        else:
            if kt:
                canh_bao.append(f"Dòng {i} ({ma}): đơn vị {dv} là đơn vị đếm/khối lượng nhưng có ghi kích thước, bỏ qua kích thước.")
            kl = kl_nhap if kl_nhap is not None else (sl or 0.0)
        tong.setdefault((ma, ten), {}).setdefault(dv, 0.0)
        tong[(ma, ten)][dv] += kl
    for (ma, ten), theo_dv in tong.items():
        if len(theo_dv) > 1:
            dvs = ", ".join(theo_dv)
            goi_y = " (kg và tấn: quy đổi 1 tấn = 1000 kg rồi cộng)" if set(theo_dv) == {"kg", "tấn"} else ""
            canh_bao.append(f"Hạng mục {ma} {ten}: lẫn nhiều đơn vị ({dvs}), không cộng gộp{goi_y}.")
        for dv, kl in theo_dv.items():
            if kl < 0:
                canh_bao.append(f"Hạng mục {ma} {ten}: tổng {kl:.3f} {dv} bị âm, kiểm tra phần trừ.")
    return tong, canh_bao


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tổng hợp khối lượng xây dựng và kiểm tra đơn vị từ file CSV diễn giải")
    p.add_argument("file", nargs="?", help="File CSV diễn giải khối lượng")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu (có cài sẵn vài lỗi để thấy cảnh báo) rồi thoát")
    p.add_argument("--xuat", metavar="FILE", help="Ghi bảng tổng hợp ra CSV")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Chạy: python khoi_luong.py {a.tao_mau}")
        return
    if not a.file:
        p.error("Cần đường dẫn file CSV, hoặc dùng --tao-mau để tạo file mẫu.")
    with open(a.file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    tong, canh_bao = xu_ly(rows)
    bang = [{"ma_hieu": ma, "hang_muc": ten, "don_vi": dv, "khoi_luong": round(kl, 3)}
            for (ma, ten), theo_dv in tong.items() for dv, kl in theo_dv.items()]

    if a.xuat:
        with open(a.xuat, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=["ma_hieu", "hang_muc", "don_vi", "khoi_luong"])
            w.writeheader()
            w.writerows(bang)
    if a.json:
        print(json.dumps({"so_dong": len(rows), "tong_hop": bang, "canh_bao": canh_bao}, ensure_ascii=False, indent=2))
        return
    print(f"Đọc {len(rows)} dòng diễn giải.\n")
    print(f"{'Mã hiệu':<8} {'Hạng mục':<24} {'ĐV':<5} {'Khối lượng':>12}")
    for b in bang:
        print(f"{b['ma_hieu']:<8} {b['hang_muc'][:24]:<24} {b['don_vi']:<5} {b['khoi_luong']:>12,.3f}")
    print(f"\nCảnh báo ({len(canh_bao)}):" if canh_bao else "\nKhông có cảnh báo.")
    for c in canh_bao:
        print(f"  - {c}")
    if a.xuat:
        print(f"\nĐã ghi bảng tổng hợp vào {a.xuat}")


if __name__ == "__main__":
    main()

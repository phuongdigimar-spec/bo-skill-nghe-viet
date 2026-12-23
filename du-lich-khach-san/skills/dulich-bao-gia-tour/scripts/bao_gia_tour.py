#!/usr/bin/env python3
"""Báo giá tour theo đầu khách từ bảng chi phí. Chỉ dùng thư viện chuẩn.

File chi phí là CSV (UTF-8) có các cột:
  hang_muc, cach_tinh, don_gia, so_luong
- cach_tinh: "khach" (mỗi khách chịu, ví dụ vé, ăn, phòng tính theo khách)
             hoặc "doan" (cả đoàn chia nhau, ví dụ xe, hướng dẫn viên)
- so_luong: số ngày, số bữa, số đêm… nhân với đơn giá (bỏ trống = 1)

Ví dụ:
  python bao_gia_tour.py --tao-mau ha_long.csv
  python bao_gia_tour.py --chi-phi ha_long.csv --so-khach 15,20,25 --loi-nhuan 15
  python bao_gia_tour.py --chi-phi ha_long.csv --so-khach 20 --mien-phi 1 --vat 8
"""
import argparse
import csv
import json
import math
import sys

MAU = [
    ["hang_muc", "cach_tinh", "don_gia", "so_luong"],
    ["Xe 29 chỗ (trọn gói 2 ngày)", "doan", "4500000", "1"],
    ["Hướng dẫn viên (công/ngày)", "doan", "800000", "2"],
    ["Khách sạn, phòng đôi (giá/khách/đêm)", "khach", "450000", "1"],
    ["Ăn chính (giá/khách/bữa)", "khach", "150000", "4"],
    ["Vé tham quan, tàu (giá/khách)", "khach", "350000", "1"],
    ["Bảo hiểm du lịch (giá/khách)", "khach", "20000", "1"],
    ["Nước uống (giá/khách/ngày)", "khach", "10000", "2"],
]


def so(x, mac_dinh=None):
    x = (x or "").strip().replace(",", "")
    if x == "":
        if mac_dinh is None:
            raise ValueError
        return mac_dinh
    return float(x)


def doc_chi_phi(duong_dan):
    khach, doan, dong = 0.0, 0.0, []
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            loai = (r.get("cach_tinh") or "").strip().lower()
            try:
                tien = so(r.get("don_gia")) * so(r.get("so_luong"), 1.0)
            except ValueError:
                sys.exit(f"Dòng {i}: thiếu hoặc sai số ở don_gia/so_luong.")
            if loai == "khach":
                khach += tien
            elif loai == "doan":
                doan += tien
            else:
                sys.exit(f"Dòng {i}: cach_tinh phải là 'khach' hoặc 'doan'.")
            dong.append({"hang_muc": (r.get("hang_muc") or "").strip(), "cach_tinh": loai, "thanh_tien": tien})
    if not dong:
        sys.exit("File chi phí không có dòng nào.")
    return khach, doan, dong


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Báo giá tour theo đầu khách từ bảng chi phí")
    p.add_argument("--chi-phi", help="File CSV chi phí")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu (dữ liệu giả, không phải giá thị trường)")
    p.add_argument("--so-khach", default="20", help="Một hoặc nhiều quy mô đoàn, cách nhau bởi dấu phẩy (gồm cả khách miễn phí)")
    p.add_argument("--mien-phi", type=int, default=0, help="Số khách miễn phí trong đoàn (FOC), chi phí của họ chia cho khách trả tiền")
    p.add_argument("--loi-nhuan", type=float, default=0, help="%% lợi nhuận mong muốn trên giá bán trước thuế")
    p.add_argument("--vat", type=float, default=0, help="%% thuế cộng vào giá bán (mặc định 0, hỏi kế toán mức áp dụng)")
    p.add_argument("--lam-tron", type=float, default=10000, help="Làm tròn giá bán lên bội số này (đ)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Thay bằng báo giá thật của nhà cung cấp trước khi dùng.")
        return
    if not a.chi_phi:
        p.error("cần --chi-phi FILE hoặc --tao-mau FILE")
    if not 0 <= a.loi_nhuan < 100:
        sys.exit("--loi-nhuan phải trong khoảng [0, 100).")
    try:
        quy_mo = [int(x) for x in a.so_khach.split(",") if x.strip()]
    except ValueError:
        sys.exit("--so-khach phải là số nguyên, ví dụ 15,20,25.")

    khach, doan, dong = doc_chi_phi(a.chi_phi)
    ket_qua = []
    for n in quy_mo:
        tra_tien = n - a.mien_phi
        if tra_tien <= 0:
            sys.exit(f"Đoàn {n} khách với {a.mien_phi} khách miễn phí: không còn khách trả tiền.")
        tong = khach * n + doan
        von = tong / tra_tien
        gia_net = von / (1 - a.loi_nhuan / 100)
        gia_ban = math.ceil(gia_net * (1 + a.vat / 100) / a.lam_tron) * a.lam_tron if a.lam_tron > 0 \
            else gia_net * (1 + a.vat / 100)
        lai_doan = (gia_ban / (1 + a.vat / 100) - von) * tra_tien
        ket_qua.append({"so_khach": n, "khach_tra_tien": tra_tien, "tong_chi_phi": round(tong),
                        "gia_von_moi_khach": round(von), "gia_truoc_thue": round(gia_net),
                        "gia_bao_khach": round(gia_ban), "lai_du_kien_ca_doan": round(lai_doan)})

    out = {"chi_phi_theo_khach": round(khach), "chi_phi_theo_doan": round(doan),
           "mien_phi": a.mien_phi, "loi_nhuan_pct": a.loi_nhuan, "vat_pct": a.vat, "bang_gia": ket_qua}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    print(f"Chi phí mỗi khách: {f(khach)} | Chi phí cả đoàn chia chung: {f(doan)}")
    print(f"Khách miễn phí: {a.mien_phi} | Lợi nhuận mục tiêu: {a.loi_nhuan}% | Thuế: {a.vat}%")
    print("Số khách | Trả tiền | Giá vốn/khách | Giá báo/khách | Lãi dự kiến cả đoàn")
    for r in ket_qua:
        print(f"{r['so_khach']:>8} | {r['khach_tra_tien']:>8} | {f(r['gia_von_moi_khach']):>13} | "
              f"{f(r['gia_bao_khach']):>13} | {f(r['lai_du_kien_ca_doan']):>14}")


if __name__ == "__main__":
    main()

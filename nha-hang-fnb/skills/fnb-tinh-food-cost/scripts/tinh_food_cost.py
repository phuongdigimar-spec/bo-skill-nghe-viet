#!/usr/bin/env python3
"""Tính food cost và giá bán một món từ công thức định lượng. Chỉ dùng thư viện chuẩn.

File công thức là CSV (UTF-8) có các cột:
  nguyen_lieu, dinh_luong, don_vi, gia_mua, quy_cach, ty_le_thu_hoi
- dinh_luong: lượng dùng trong công thức (đã sơ chế), cùng đơn vị với quy_cach
- gia_mua: giá mua một quy cách (ví dụ 280000 cho 1 kg)
- quy_cach: lượng của một quy cách mua (ví dụ 1000 nếu đơn vị là g và mua theo kg)
- ty_le_thu_hoi: % dùng được sau sơ chế (bỏ trống = 100)

Ví dụ:
  python tinh_food_cost.py --tao-mau pho_bo.csv
  python tinh_food_cost.py --cong-thuc pho_bo.csv --food-cost-muc-tieu 32
  python tinh_food_cost.py --cong-thuc pho_bo.csv --gia-ban 95000 --phi-kenh 25
"""
import argparse
import csv
import json
import math
import sys

MAU = [
    ["nguyen_lieu", "dinh_luong", "don_vi", "gia_mua", "quy_cach", "ty_le_thu_hoi"],
    ["Bánh phở tươi", "200", "g", "18000", "1000", "100"],
    ["Thịt bò thăn", "80", "g", "280000", "1000", "90"],
    ["Nước dùng (giá vốn nồi tự nấu)", "450", "ml", "30000", "5000", "100"],
    ["Hành, rau thơm", "30", "g", "40000", "1000", "70"],
    ["Gia vị, nước chấm", "1", "phần", "1500", "1", "100"],
]


def so(x, mac_dinh=None):
    x = (x or "").strip().replace(",", ".")
    if x == "":
        if mac_dinh is None:
            raise ValueError("thiếu số")
        return mac_dinh
    return float(x)


def doc_cong_thuc(duong_dan):
    dong = []
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            try:
                dl, gia, qc = so(r.get("dinh_luong")), so(r.get("gia_mua")), so(r.get("quy_cach"))
                th = so(r.get("ty_le_thu_hoi"), 100.0)
            except ValueError:
                sys.exit(f"Dòng {i}: thiếu hoặc sai số ở dinh_luong/gia_mua/quy_cach.")
            if qc <= 0 or th <= 0 or th > 100:
                sys.exit(f"Dòng {i}: quy_cach phải > 0, ty_le_thu_hoi trong khoảng (0, 100].")
            chi_phi = dl / (qc * th / 100) * gia
            dong.append({"nguyen_lieu": r.get("nguyen_lieu", "").strip(), "dinh_luong": dl,
                         "don_vi": r.get("don_vi", "").strip(), "ty_le_thu_hoi": th,
                         "chi_phi": chi_phi})
    if not dong:
        sys.exit("File công thức không có dòng nguyên liệu nào.")
    return dong


def lam_tron_len(x, buoc):
    return math.ceil(x / buoc) * buoc if buoc > 0 else x


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính food cost và giá bán món theo công thức định lượng")
    p.add_argument("--cong-thuc", help="File CSV công thức")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu (dữ liệu giả, không phải giá thị trường)")
    p.add_argument("--so-suat", type=float, default=1, help="Công thức ra bao nhiêu suất (mặc định 1)")
    p.add_argument("--food-cost-muc-tieu", type=float, help="%% food cost mục tiêu do quán đặt")
    p.add_argument("--gia-ban", type=float, help="Giá bán khách trả (đ) để kiểm tra")
    p.add_argument("--vat", type=float, default=0, help="%% thuế đã gồm trong giá bán (mặc định 0)")
    p.add_argument("--phi-kenh", type=float, default=0, help="%% hoa hồng app giao hàng tính trên giá bán")
    p.add_argument("--lam-tron", type=float, default=1000, help="Làm tròn giá đề xuất lên bội số này (đ)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Thay bằng giá trên hóa đơn của quán trước khi dùng.")
        return
    if not a.cong_thuc:
        p.error("cần --cong-thuc FILE hoặc --tao-mau FILE")
    if a.so_suat <= 0:
        sys.exit("--so-suat phải > 0.")

    dong = doc_cong_thuc(a.cong_thuc)
    tong = sum(d["chi_phi"] for d in dong)
    moi_suat = tong / a.so_suat
    he_so_thue = 1 + a.vat / 100
    out = {"tong_chi_phi_cong_thuc": round(tong), "so_suat": a.so_suat, "gia_von_moi_suat": round(moi_suat),
           "chi_tiet": [{"nguyen_lieu": d["nguyen_lieu"], "chi_phi": round(d["chi_phi"]),
                         "ty_trong_pct": round(d["chi_phi"] / tong * 100, 1)} for d in dong]}

    if a.food_cost_muc_tieu:
        fc = a.food_cost_muc_tieu / 100
        gia_net = moi_suat / fc
        out["muc_tieu_pct"] = a.food_cost_muc_tieu
        out["gia_truoc_thue"] = round(gia_net)
        out["gia_de_xuat_tai_quan"] = lam_tron_len(gia_net * he_so_thue, a.lam_tron)
        if a.phi_kenh:
            mau = fc * (1 / he_so_thue - a.phi_kenh / 100)
            if mau <= 0:
                sys.exit("Phí kênh quá cao: không có giá app nào đạt food cost mục tiêu.")
            out["gia_de_xuat_tren_app"] = lam_tron_len(moi_suat / mau, a.lam_tron)

    if a.gia_ban:
        net = a.gia_ban / he_so_thue
        out["tai_gia_ban"] = {"gia_ban": a.gia_ban, "doanh_thu_truoc_thue": round(net),
                              "food_cost_pct": round(moi_suat / net * 100, 2),
                              "lai_gop_moi_suat": round(net - moi_suat)}
        if a.phi_kenh:
            net_app = net - a.gia_ban * a.phi_kenh / 100
            out["tren_app"] = {"phi_kenh_pct": a.phi_kenh, "quan_con_lai_truoc_thue": round(net_app),
                               "food_cost_pct": round(moi_suat / net_app * 100, 2) if net_app > 0 else None,
                               "lai_gop_moi_suat": round(net_app - moi_suat)}

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    print("Nguyên liệu                         Chi phí   Tỷ trọng")
    for d in out["chi_tiet"]:
        print(f"  {d['nguyen_lieu'][:32]:<32} {f(d['chi_phi']):>10}  {d['ty_trong_pct']:>5}%")
    print(f"Tổng công thức: {f(out['tong_chi_phi_cong_thuc'])} cho {a.so_suat:g} suất")
    print(f"Giá vốn mỗi suất: {f(out['gia_von_moi_suat'])}")
    if "gia_de_xuat_tai_quan" in out:
        print(f"Food cost mục tiêu {a.food_cost_muc_tieu}%: giá trước thuế {f(out['gia_truoc_thue'])}, "
              f"giá đề xuất tại quán {f(out['gia_de_xuat_tai_quan'])}")
        if "gia_de_xuat_tren_app" in out:
            print(f"Giá đề xuất trên app (phí {a.phi_kenh}%): {f(out['gia_de_xuat_tren_app'])}")
    if "tai_gia_ban" in out:
        r = out["tai_gia_ban"]
        print(f"Tại giá {f(a.gia_ban)}: food cost {r['food_cost_pct']}%, lãi gộp {f(r['lai_gop_moi_suat'])}/suất")
    if "tren_app" in out:
        r = out["tren_app"]
        print(f"Trên app cùng giá: quán còn {f(r['quan_con_lai_truoc_thue'])}, food cost {r['food_cost_pct']}%, "
              f"lãi gộp {f(r['lai_gop_moi_suat'])}/suất")


if __name__ == "__main__":
    main()

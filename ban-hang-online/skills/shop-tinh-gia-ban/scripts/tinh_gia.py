#!/usr/bin/env python3
"""Tính giá bán / lãi cho một sản phẩm bán online. Chỉ dùng thư viện chuẩn.

Ví dụ:
  python tinh_gia.py --gia-von 85000 --phi-phan-tram 14.5 --phi-co-dinh 6000 --lai-muc-tieu 20
  python tinh_gia.py --gia-von 85000 --phi-phan-tram 14.5 --gia-ban 159000 --giam-gia 30
"""
import argparse
import json
import sys


def chi_phi_co_dinh(a):
    rui_ro = a.ty_le_hoan / 100 * a.mat_moi_don_hoan
    return a.gia_von + a.phi_co_dinh + a.ads_moi_don + rui_ro, rui_ro


def ty_le_bien_doi(a):
    return (a.phi_phan_tram + a.thue_phan_tram + a.ads_phan_tram) / 100


def lai_tai_gia(gia, a):
    cd, _ = chi_phi_co_dinh(a)
    phi_pt = gia * ty_le_bien_doi(a)
    lai = gia - phi_pt - cd
    return {"gia_ban": round(gia), "phi_theo_phan_tram": round(phi_pt), "chi_phi_co_dinh": round(cd),
            "lai": round(lai), "lai_tren_gia_ban_pct": round(lai / gia * 100, 2) if gia else None}


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính giá bán có lãi cho shop online")
    p.add_argument("--gia-von", type=float, required=True, help="Giá vốn 1 sản phẩm (đ)")
    p.add_argument("--phi-phan-tram", type=float, default=0, help="Tổng %% phí sàn + thanh toán + dịch vụ + affiliate")
    p.add_argument("--thue-phan-tram", type=float, default=0, help="%% thuế tính trên doanh thu")
    p.add_argument("--ads-phan-tram", type=float, default=0, help="Chi phí quảng cáo tính theo %% doanh thu")
    p.add_argument("--phi-co-dinh", type=float, default=0, help="Đóng gói + phí xử lý + ship shop chịu (đ/đơn)")
    p.add_argument("--ads-moi-don", type=float, default=0, help="Chi phí quảng cáo trên mỗi đơn (đ)")
    p.add_argument("--ty-le-hoan", type=float, default=0, help="%% đơn hoàn/hủy sau khi gửi")
    p.add_argument("--mat-moi-don-hoan", type=float, default=0, help="Tiền mất trên mỗi đơn hoàn (đ)")
    p.add_argument("--lai-muc-tieu", type=float, help="%% lãi mong muốn trên giá bán")
    p.add_argument("--gia-ban", type=float, help="Giá bán muốn kiểm tra (đ)")
    p.add_argument("--giam-gia", type=float, help="%% giảm giá áp lên --gia-ban")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    cd, rui_ro = chi_phi_co_dinh(a)
    bd = ty_le_bien_doi(a)
    out = {"chi_phi_co_dinh_moi_don": round(cd), "trong_do_rui_ro_hoan": round(rui_ro),
           "tong_phan_tram_bien_doi": round(bd * 100, 2)}
    if bd >= 1:
        sys.exit("Tổng % phí + thuế + ads >= 100%: không có giá nào có lãi.")
    out["gia_hoa_von"] = round(cd / (1 - bd))
    if a.lai_muc_tieu is not None:
        mau = 1 - bd - a.lai_muc_tieu / 100
        if mau <= 0:
            sys.exit("Lãi mục tiêu quá cao so với tổng % phí: không đạt được.")
        out["gia_de_xuat"] = round(cd / mau)
        out["kiem_tra_gia_de_xuat"] = lai_tai_gia(cd / mau, a)
    if a.gia_ban:
        out["tai_gia_ban"] = lai_tai_gia(a.gia_ban, a)
        if a.giam_gia:
            out["sau_giam_gia"] = lai_tai_gia(a.gia_ban * (1 - a.giam_gia / 100), a)
            out["sau_giam_gia"]["giam_pct"] = a.giam_gia

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    print(f"Chi phí cố định/đơn: {f(out['chi_phi_co_dinh_moi_don'])} (rủi ro hoàn: {f(out['trong_do_rui_ro_hoan'])})")
    print(f"Tổng % biến đổi: {out['tong_phan_tram_bien_doi']}%")
    print(f"Giá hòa vốn: {f(out['gia_hoa_von'])}")
    if "gia_de_xuat" in out:
        print(f"Giá đề xuất (lãi {a.lai_muc_tieu}%): {f(out['gia_de_xuat'])}")
    for k, nhan in (("tai_gia_ban", "Tại giá bán"), ("sau_giam_gia", "Sau giảm giá")):
        if k in out:
            r = out[k]
            print(f"{nhan} {f(r['gia_ban'])}: lãi {f(r['lai'])} ({r['lai_tren_gia_ban_pct']}% giá bán)")


if __name__ == "__main__":
    main()

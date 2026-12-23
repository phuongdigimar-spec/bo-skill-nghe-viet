#!/usr/bin/env python3
"""Tính ngược phễu: từ doanh thu mục tiêu ra số đơn, click, hiển thị và ngân sách quảng cáo cần có.
Chỉ dùng thư viện chuẩn. Mọi tỷ lệ đầu vào là GIẢ ĐỊNH của người dùng, nên kết quả in kèm 3 kịch bản.

Ví dụ:
  python ngan_sach.py --doanh-thu-muc-tieu 300000000 --gia-tri-don 450000 --cvr 1.8 --cpc 3500 --ty-le-tu-ads 60 --bien-loi-nhuan 40
  python ngan_sach.py --doanh-thu-muc-tieu 300000000 --gia-tri-don 450000 --cvr 1.8 --cpm 45000 --ctr 1.2
"""
import argparse
import json
import sys


def ke_hoach(a, he_so_cvr):
    dt_ads = a.doanh_thu_muc_tieu * a.ty_le_tu_ads / 100
    don = dt_ads / a.gia_tri_don
    cvr = a.cvr * he_so_cvr / 100
    click = don / cvr
    if a.cpc:
        ngan_sach = click * a.cpc
        hien_thi = click / (a.ctr / 100) if a.ctr else None
    else:
        hien_thi = click / (a.ctr / 100)
        ngan_sach = hien_thi / 1000 * a.cpm
    kq = {
        "cvr_pct": round(cvr * 100, 3), "doanh_thu_tu_ads": round(dt_ads), "so_don": round(don),
        "so_click": round(click), "so_hien_thi": round(hien_thi) if hien_thi else None,
        "ngan_sach": round(ngan_sach), "cpa_ngam_dinh": round(ngan_sach / don) if don else None,
        "roas_ngam_dinh": round(dt_ads / ngan_sach, 2) if ngan_sach else None,
        "ngan_sach_moi_ngay": round(ngan_sach / a.so_ngay),
    }
    if a.bien_loi_nhuan:
        kq["roas_hoa_von"] = round(100 / a.bien_loi_nhuan, 2)
        kq["loi_nhuan_sau_ads"] = round(dt_ads * a.bien_loi_nhuan / 100 - ngan_sach)
    return kq


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính ngân sách quảng cáo từ doanh thu mục tiêu")
    p.add_argument("--doanh-thu-muc-tieu", type=float, required=True, help="Doanh thu mục tiêu cả kỳ (đ)")
    p.add_argument("--gia-tri-don", type=float, required=True, help="Giá trị đơn trung bình (đ)")
    p.add_argument("--cvr", type=float, required=True, help="%% click thành đơn (lấy từ số liệu thật của bạn)")
    p.add_argument("--cpc", type=float, help="Chi phí mỗi click (đ)")
    p.add_argument("--cpm", type=float, help="Chi phí mỗi 1.000 hiển thị (đ), dùng cùng --ctr")
    p.add_argument("--ctr", type=float, help="%% click trên hiển thị")
    p.add_argument("--ty-le-tu-ads", type=float, default=100, help="%% doanh thu kỳ vọng đến từ quảng cáo trả phí")
    p.add_argument("--bien-loi-nhuan", type=float, help="%% lợi nhuận gộp trước chi phí ads")
    p.add_argument("--so-ngay", type=int, default=30, help="Số ngày của kỳ kế hoạch")
    p.add_argument("--bien-dong", type=float, default=30, help="%% CVR lệch lên/xuống cho kịch bản tốt/xấu")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if not a.cpc and not (a.cpm and a.ctr):
        sys.exit("Cần --cpc, hoặc cặp --cpm và --ctr.")
    if a.gia_tri_don <= 0 or a.cvr <= 0 or a.so_ngay <= 0:
        sys.exit("--gia-tri-don, --cvr, --so-ngay phải lớn hơn 0.")
    bd = a.bien_dong / 100
    kq = {
        "xau": ke_hoach(a, 1 - bd),
        "co_so": ke_hoach(a, 1),
        "tot": ke_hoach(a, 1 + bd),
    }
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
        return
    f = lambda v: "-" if v is None else f"{v:,.0f}".replace(",", ".")
    print(f"Doanh thu mục tiêu {f(a.doanh_thu_muc_tieu)}đ, {a.ty_le_tu_ads:g}% từ ads, kỳ {a.so_ngay} ngày")
    print("(Tất cả tỷ lệ là giả định đầu vào. Kết quả không phải cam kết.)\n")
    nhan = {"xau": "xấu (CVR thấp hơn)", "co_so": "cơ sở", "tot": "tốt (CVR cao hơn)"}
    for ten, r in kq.items():
        print(f"== Kịch bản {nhan[ten]}: CVR {r['cvr_pct']}%")
        print(f"  Đơn cần {f(r['so_don'])} | Click cần {f(r['so_click'])} | Hiển thị {f(r['so_hien_thi'])}")
        print(f"  Ngân sách {f(r['ngan_sach'])}đ (~{f(r['ngan_sach_moi_ngay'])}đ/ngày) | "
              f"CPA {f(r['cpa_ngam_dinh'])}đ | ROAS {r['roas_ngam_dinh']}x")
        if "roas_hoa_von" in r:
            ket = "lãi" if r["loi_nhuan_sau_ads"] >= 0 else "LỖ"
            print(f"  ROAS hòa vốn {r['roas_hoa_von']}x | Lợi nhuận sau ads {f(r['loi_nhuan_sau_ads'])}đ ({ket})")


if __name__ == "__main__":
    main()

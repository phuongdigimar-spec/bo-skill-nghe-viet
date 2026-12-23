#!/usr/bin/env python3
"""A/B test cho tỷ lệ (CTR, tỷ lệ chuyển đổi, tỷ lệ mở email...). Chỉ dùng thư viện chuẩn.

Hai chế độ:
1) Đọc kết quả (kiểm định z hai tỷ lệ, hai phía):
   python ab_test.py --a-mau 12000 --a-dat 240 --b-mau 11800 --b-dat 295
2) Ước cỡ mẫu cần cho mỗi phiên bản trước khi chạy:
   python ab_test.py --co-mau --ty-le-goc 2 --muc-tang 20
"""
import argparse
import json
import math
import sys
from statistics import NormalDist

N = NormalDist()


def doc_ket_qua(a):
    pa, pb = a.a_dat / a.a_mau, a.b_dat / a.b_mau
    gop = (a.a_dat + a.b_dat) / (a.a_mau + a.b_mau)
    se_gop = math.sqrt(gop * (1 - gop) * (1 / a.a_mau + 1 / a.b_mau))
    z = (pb - pa) / se_gop if se_gop else 0.0
    p = 2 * (1 - N.cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / a.a_mau + pb * (1 - pb) / a.b_mau)
    zc = N.inv_cdf(1 - a.alpha / 2)
    kq = {
        "ty_le_a_pct": round(pa * 100, 3), "ty_le_b_pct": round(pb * 100, 3),
        "chenh_lech_diem_pct": round((pb - pa) * 100, 3),
        "muc_tang_tuong_doi_pct": round((pb - pa) / pa * 100, 2) if pa else None,
        "khoang_tin_cay_chenh_lech_pct": [round((pb - pa - zc * se) * 100, 3), round((pb - pa + zc * se) * 100, 3)],
        "z": round(z, 3), "p_value": round(p, 4), "alpha": a.alpha,
        "co_y_nghia_thong_ke": p < a.alpha,
    }
    canh_bao = []
    if min(a.a_dat, a.b_dat) < 30:
        canh_bao.append("Số lượt đạt ở một nhóm dưới 30: kết quả rất dễ dao động, nên chạy thêm.")
    if abs(a.a_mau - a.b_mau) / max(a.a_mau, a.b_mau) > 0.2:
        canh_bao.append("Hai nhóm lệch cỡ mẫu trên 20%: kiểm tra cách chia lưu lượng.")
    kq["canh_bao"] = canh_bao
    return kq


def co_mau(a):
    p1 = a.ty_le_goc / 100
    p2 = p1 * (1 + a.muc_tang / 100)
    if not 0 < p1 < 1 or not 0 < p2 < 1:
        sys.exit("Tỷ lệ gốc hoặc tỷ lệ sau khi tăng nằm ngoài (0%, 100%).")
    za, zb = N.inv_cdf(1 - a.alpha / 2), N.inv_cdf(a.power)
    pbar = (p1 + p2) / 2
    n = ((za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (p2 - p1) ** 2
    n = math.ceil(n)
    return {"ty_le_goc_pct": a.ty_le_goc, "ty_le_mong_doi_pct": round(p2 * 100, 3), "alpha": a.alpha,
            "power": a.power, "co_mau_moi_phien_ban": n, "tong_co_mau": 2 * n,
            "so_luot_dat_ky_vong_nhom_goc": round(n * p1)}


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Đọc kết quả hoặc ước cỡ mẫu cho A/B test tỷ lệ")
    p.add_argument("--a-mau", type=float, help="Số lượt (hiển thị, khách truy cập, email gửi) của A")
    p.add_argument("--a-dat", type=float, help="Số lượt đạt mục tiêu của A")
    p.add_argument("--b-mau", type=float)
    p.add_argument("--b-dat", type=float)
    p.add_argument("--co-mau", action="store_true", help="Chế độ ước cỡ mẫu")
    p.add_argument("--ty-le-goc", type=float, help="%% tỷ lệ hiện tại (lấy từ số liệu thật)")
    p.add_argument("--muc-tang", type=float, help="%% tăng tương đối nhỏ nhất muốn phát hiện")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--power", type=float, default=0.8)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    if a.co_mau:
        if a.ty_le_goc is None or a.muc_tang is None:
            sys.exit("Chế độ --co-mau cần --ty-le-goc và --muc-tang.")
        kq = co_mau(a)
        if a.json:
            print(json.dumps(kq, ensure_ascii=False, indent=2))
            return
        f = lambda v: f"{v:,}".replace(",", ".")
        print(f"Tỷ lệ gốc {kq['ty_le_goc_pct']}% -> muốn phát hiện {kq['ty_le_mong_doi_pct']}%")
        print(f"Cần khoảng {f(kq['co_mau_moi_phien_ban'])} lượt mỗi phiên bản (tổng {f(kq['tong_co_mau'])}), "
              f"alpha {a.alpha}, power {a.power}")
        return

    if None in (a.a_mau, a.a_dat, a.b_mau, a.b_dat) or min(a.a_mau, a.b_mau) <= 0:
        sys.exit("Cần đủ --a-mau --a-dat --b-mau --b-dat (cỡ mẫu > 0), hoặc dùng --co-mau.")
    if a.a_dat > a.a_mau or a.b_dat > a.b_mau:
        sys.exit("Số lượt đạt không thể lớn hơn cỡ mẫu.")
    kq = doc_ket_qua(a)
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
        return
    print(f"A: {kq['ty_le_a_pct']}% | B: {kq['ty_le_b_pct']}% | Chênh {kq['chenh_lech_diem_pct']} điểm % "
          f"(tương đối {kq['muc_tang_tuong_doi_pct']}%)")
    lo, hi = kq["khoang_tin_cay_chenh_lech_pct"]
    print(f"Khoảng tin cậy {int((1 - a.alpha) * 100)}% của chênh lệch: {lo} đến {hi} điểm %")
    print(f"z = {kq['z']}, p = {kq['p_value']} -> "
          + ("Khác biệt có ý nghĩa thống kê." if kq["co_y_nghia_thong_ke"] else "Chưa đủ bằng chứng là có khác biệt."))
    for c in kq["canh_bao"]:
        print("Lưu ý: " + c)


if __name__ == "__main__":
    main()

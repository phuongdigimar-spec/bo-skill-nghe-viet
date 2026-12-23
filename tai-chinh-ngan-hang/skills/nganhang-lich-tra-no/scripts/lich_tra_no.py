#!/usr/bin/env python3
"""Lập lịch trả nợ (gốc đều hoặc niên kim) và tính chỉ số khả năng trả nợ (DTI, DSCR).
Chỉ dùng thư viện chuẩn. Lãi tính đơn giản: lãi kỳ = dư nợ đầu kỳ x lãi năm / số kỳ mỗi năm.
Ngân hàng thật thường tính lãi theo số ngày thực tế, nên số tiền có thể lệch nhẹ.

Ví dụ:
  python lich_tra_no.py --mau
  python lich_tra_no.py --so-tien 100000000 --lai-nam 12 --so-ky 12 --phuong-phap nien-kim
  python lich_tra_no.py --so-tien 1500000000 --lai-nam 9.5 --so-ky 240 --phuong-phap goc-deu \\
      --thu-nhap-thang 45000000 --no-khac-thang 3000000 --nguong-dti 50 --an-bang
  python lich_tra_no.py --so-tien 5000000000 --lai-nam 10 --so-ky 60 --phuong-phap goc-deu \\
      --dong-tien-tra-no-nam 2400000000 --nghia-vu-khac-nam 300000000 --nguong-dscr 1.2
"""
import argparse
import csv
import json
import sys

MAU = """Lệnh mẫu (số liệu minh họa, không phải lãi suất thị trường):
1) Vay tiêu dùng niên kim:
   python lich_tra_no.py --so-tien 100000000 --lai-nam 12 --so-ky 12 --phuong-phap nien-kim
2) Vay mua nhà gốc đều, kiểm tra DTI theo ngưỡng nội bộ 50%:
   python lich_tra_no.py --so-tien 1500000000 --lai-nam 9.5 --so-ky 240 --phuong-phap goc-deu --thu-nhap-thang 45000000 --no-khac-thang 3000000 --nguong-dti 50 --an-bang
3) Vay doanh nghiệp, kiểm tra DSCR theo ngưỡng nội bộ 1,2:
   python lich_tra_no.py --so-tien 5000000000 --lai-nam 10 --so-ky 60 --phuong-phap goc-deu --dong-tien-tra-no-nam 2400000000 --nghia-vu-khac-nam 300000000 --nguong-dscr 1.2 --an-bang
4) Xuất lịch ra CSV: thêm --csv lich.csv
"""


def lap_lich(so_tien, lai_nam, so_ky, phuong_phap, ky_moi_nam):
    r = lai_nam / 100 / ky_moi_nam
    du_no = so_tien
    lich = []
    if phuong_phap == "nien-kim":
        tra_ky = so_tien / so_ky if r == 0 else so_tien * r / (1 - (1 + r) ** -so_ky)
    for k in range(1, so_ky + 1):
        lai = du_no * r
        if phuong_phap == "goc-deu":
            goc = so_tien / so_ky
        else:
            goc = tra_ky - lai
        if k == so_ky:
            goc = du_no  # dồn phần lẻ làm tròn vào kỳ cuối
        du_no_cuoi = du_no - goc
        lich.append({"ky": k, "du_no_dau_ky": du_no, "goc": goc, "lai": lai,
                     "tong_tra": goc + lai, "du_no_cuoi_ky": max(du_no_cuoi, 0.0)})
        du_no = du_no_cuoi
    return lich


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Lịch trả nợ gốc đều / niên kim và chỉ số DTI, DSCR")
    p.add_argument("--mau", action="store_true", help="In các lệnh mẫu rồi thoát")
    p.add_argument("--so-tien", type=float, help="Số tiền vay (đ)")
    p.add_argument("--lai-nam", type=float, help="Lãi suất danh nghĩa %%/năm do người dùng nhập")
    p.add_argument("--so-ky", type=int, help="Tổng số kỳ trả")
    p.add_argument("--ky-moi-nam", type=int, default=12, help="Số kỳ mỗi năm (mặc định 12 = hàng tháng)")
    p.add_argument("--phuong-phap", choices=["goc-deu", "nien-kim"], default="nien-kim")
    p.add_argument("--thu-nhap-thang", type=float, help="Thu nhập ổn định hằng tháng đã xác minh (đ), để tính DTI")
    p.add_argument("--no-khac-thang", type=float, default=0, help="Nghĩa vụ trả nợ khác mỗi tháng (đ)")
    p.add_argument("--nguong-dti", type=float, help="Ngưỡng DTI tối đa theo chính sách nội bộ (%%)")
    p.add_argument("--dong-tien-tra-no-nam", type=float, help="Dòng tiền dùng trả nợ năm đầu (đ), để tính DSCR")
    p.add_argument("--nghia-vu-khac-nam", type=float, default=0, help="Gốc + lãi các khoản vay khác trong năm (đ)")
    p.add_argument("--nguong-dscr", type=float, help="DSCR tối thiểu theo chính sách nội bộ")
    p.add_argument("--an-bang", action="store_true", help="Chỉ in tóm tắt, không in từng kỳ")
    p.add_argument("--csv", help="Ghi lịch trả nợ ra file CSV")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.mau:
        print(MAU)
        return
    if a.so_tien is None or a.lai_nam is None or a.so_ky is None:
        p.error("cần --so-tien, --lai-nam, --so-ky (hoặc dùng --mau để xem ví dụ)")
    if a.so_tien <= 0 or a.so_ky <= 0 or a.lai_nam < 0 or a.ky_moi_nam <= 0:
        p.error("số tiền, số kỳ, số kỳ mỗi năm phải dương; lãi suất không âm")

    lich = lap_lich(a.so_tien, a.lai_nam, a.so_ky, a.phuong_phap, a.ky_moi_nam)
    nam_dau = lich[:a.ky_moi_nam]
    tra_nam_dau = sum(x["tong_tra"] for x in nam_dau)
    out = {
        "phuong_phap": a.phuong_phap,
        "so_tien": round(a.so_tien), "lai_nam_pct": a.lai_nam, "so_ky": a.so_ky,
        "tra_ky_dau": round(lich[0]["tong_tra"]), "tra_ky_cuoi": round(lich[-1]["tong_tra"]),
        "tra_cao_nhat_mot_ky": round(max(x["tong_tra"] for x in lich)),
        "tong_lai": round(sum(x["lai"] for x in lich)),
        "tong_tra": round(sum(x["tong_tra"] for x in lich)),
        "tra_nam_dau": round(tra_nam_dau),
    }
    canh_bao = []
    if a.thu_nhap_thang:
        # Dùng kỳ trả cao nhất (kỳ đầu với gốc đều) để thận trọng, quy về tháng.
        tra_thang = out["tra_cao_nhat_mot_ky"] * a.ky_moi_nam / 12
        dti = (tra_thang + a.no_khac_thang) / a.thu_nhap_thang * 100
        out["dti_pct"] = round(dti, 2)
        out["dti_cong_thuc"] = "(trả nợ cao nhất/tháng của khoản này + nợ khác/tháng) / thu nhập tháng"
        if a.nguong_dti is not None:
            out["dti_dat"] = dti <= a.nguong_dti
            if dti > a.nguong_dti:
                canh_bao.append(f"DTI {dti:.2f}% vượt ngưỡng nội bộ {a.nguong_dti}%")
    if a.dong_tien_tra_no_nam:
        nghia_vu = tra_nam_dau + a.nghia_vu_khac_nam
        dscr = a.dong_tien_tra_no_nam / nghia_vu
        out["dscr"] = round(dscr, 2)
        out["dscr_cong_thuc"] = "dòng tiền trả nợ năm / (gốc + lãi năm đầu khoản này + nghĩa vụ khác năm)"
        if a.nguong_dscr is not None:
            out["dscr_dat"] = dscr >= a.nguong_dscr
            if dscr < a.nguong_dscr:
                canh_bao.append(f"DSCR {dscr:.2f} thấp hơn ngưỡng nội bộ {a.nguong_dscr}")
    out["canh_bao"] = canh_bao

    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(lich[0].keys()))
            w.writeheader()
            for x in lich:
                w.writerow({k: (round(v) if isinstance(v, float) else v) for k, v in x.items()})

    if a.json:
        out["lich"] = [{k: (round(v) if isinstance(v, float) else v) for k, v in x.items()} for x in lich]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return

    f = lambda v: f"{v:,.0f}".replace(",", ".")
    print(f"Phương pháp: {a.phuong_phap} | Vay {f(a.so_tien)}đ | Lãi {a.lai_nam}%/năm | {a.so_ky} kỳ")
    if not a.an_bang:
        print(f"{'Kỳ':>4} {'Dư nợ đầu kỳ':>16} {'Gốc':>14} {'Lãi':>14} {'Tổng trả':>14} {'Dư nợ cuối':>16}")
        for x in lich:
            print(f"{x['ky']:>4} {f(x['du_no_dau_ky']):>16} {f(x['goc']):>14} {f(x['lai']):>14} "
                  f"{f(x['tong_tra']):>14} {f(x['du_no_cuoi_ky']):>16}")
    print(f"Trả kỳ đầu: {f(out['tra_ky_dau'])}đ | Trả kỳ cuối: {f(out['tra_ky_cuoi'])}đ")
    print(f"Tổng lãi: {f(out['tong_lai'])}đ | Tổng phải trả: {f(out['tong_tra'])}đ | Trả năm đầu: {f(out['tra_nam_dau'])}đ")
    if "dti_pct" in out:
        print(f"DTI: {out['dti_pct']}% ({out['dti_cong_thuc']})")
    if "dscr" in out:
        print(f"DSCR: {out['dscr']} ({out['dscr_cong_thuc']})")
    for c in canh_bao:
        print("CẢNH BÁO: " + c)
    if a.csv:
        print(f"Đã ghi lịch trả nợ vào {a.csv}")


if __name__ == "__main__":
    main()

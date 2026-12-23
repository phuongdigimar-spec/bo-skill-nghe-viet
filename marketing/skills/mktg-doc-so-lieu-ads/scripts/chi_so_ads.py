#!/usr/bin/env python3
"""Tính chỉ số quảng cáo (CPM, CTR, CPC, CVR, CPA, ROAS, tần suất) và ngưỡng hòa vốn.
Chỉ dùng thư viện chuẩn. Không so với benchmark ngành: chỉ so với ngưỡng hòa vốn của chính bạn.

Ví dụ một dòng:
  python chi_so_ads.py --chi-phi 5000000 --hien-thi 420000 --click 6300 --chuyen-doi 95 --doanh-thu 31000000 --bien-loi-nhuan 35

Ví dụ nhiều dòng từ file CSV (UTF-8, có dòng tiêu đề):
  python chi_so_ads.py --csv ads.csv --bien-loi-nhuan 35
  Cột bắt buộc: ten, chi_phi, hien_thi, click, chuyen_doi
  Cột tùy chọn: doanh_thu, tiep_can
"""
import argparse
import csv
import json
import sys


def so(v):
    """Đọc số kiểu 1.234.567 hoặc 1,234,567 hoặc 1234567.5."""
    if v is None:
        return 0.0
    s = str(v).strip().replace(" ", "")
    if not s:
        return 0.0
    if s.count(".") > 1 or (s.count(".") == 1 and len(s.split(".")[1]) == 3 and "," not in s):
        s = s.replace(".", "")
    s = s.replace(",", "")
    return float(s)


def chia(a, b):
    return a / b if b else None


def tinh(dong, bien):
    cp, ht, ck, cd = dong["chi_phi"], dong["hien_thi"], dong["click"], dong["chuyen_doi"]
    dt, tc = dong.get("doanh_thu", 0), dong.get("tiep_can", 0)
    kq = {
        "ten": dong.get("ten", "Tổng"),
        "chi_phi": cp, "hien_thi": ht, "click": ck, "chuyen_doi": cd, "doanh_thu": dt,
        "cpm": chia(cp * 1000, ht), "ctr_pct": chia(ck * 100, ht), "cpc": chia(cp, ck),
        "cvr_pct": chia(cd * 100, ck), "cpa": chia(cp, cd),
        "roas": chia(dt, cp) if dt else None, "aov": chia(dt, cd) if dt else None,
        "tan_suat": chia(ht, tc) if tc else None,
    }
    if bien and dt:
        roas_hv = 100 / bien
        kq["roas_hoa_von"] = roas_hv
        kq["cpa_hoa_von"] = kq["aov"] * bien / 100 if kq["aov"] else None
        kq["loi_nhuan_sau_ads"] = dt * bien / 100 - cp
        if kq["roas"] is None:
            kq["danh_gia"] = "Không đủ dữ liệu"
        elif kq["roas"] >= roas_hv:
            kq["danh_gia"] = "Trên hòa vốn"
        else:
            kq["danh_gia"] = "Dưới hòa vốn"
    return kq


def doc_csv(duong_dan):
    import os
    if not os.path.isfile(duong_dan):
        sys.exit(f"Không tìm thấy file: {duong_dan}")
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        can = {"ten", "chi_phi", "hien_thi", "click", "chuyen_doi"}
        thieu = can - set(r.fieldnames or [])
        if thieu:
            sys.exit(f"File thiếu cột: {', '.join(sorted(thieu))}. Đổi tên cột trong file xuất cho khớp trước.")
        ds = []
        for row in r:
            d = {"ten": row["ten"]}
            for k in ("chi_phi", "hien_thi", "click", "chuyen_doi", "doanh_thu", "tiep_can"):
                d[k] = so(row.get(k))
            ds.append(d)
        return ds


def tong(ds):
    t = {"ten": "TỔNG"}
    for k in ("chi_phi", "hien_thi", "click", "chuyen_doi", "doanh_thu"):
        t[k] = sum(d.get(k, 0) for d in ds)
    t["tiep_can"] = 0  # tiếp cận không cộng dồn được giữa các nhóm
    return t


def dinh_dang(v, kieu):
    if v is None:
        return "-"
    if kieu == "tien":
        return f"{v:,.0f}đ".replace(",", ".")
    if kieu == "pct":
        return f"{v:.2f}%"
    if kieu == "x":
        return f"{v:.2f}x"
    return f"{v:,.0f}".replace(",", ".")


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính chỉ số quảng cáo và ngưỡng hòa vốn")
    p.add_argument("--csv", help="File CSV nhiều chiến dịch/nhóm/quảng cáo")
    p.add_argument("--ten", default="Chiến dịch")
    p.add_argument("--chi-phi", type=float, help="Tiền đã tiêu (đ)")
    p.add_argument("--hien-thi", type=float, help="Số lượt hiển thị")
    p.add_argument("--click", type=float, help="Số click (ghi rõ click loại nào khi báo cáo)")
    p.add_argument("--chuyen-doi", type=float, help="Số chuyển đổi (đơn, lead...)")
    p.add_argument("--doanh-thu", type=float, default=0, help="Doanh thu ghi nhận (đ)")
    p.add_argument("--tiep-can", type=float, default=0, help="Số người tiếp cận (để tính tần suất)")
    p.add_argument("--bien-loi-nhuan", type=float, help="%% lợi nhuận gộp trên doanh thu TRƯỚC chi phí ads")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.csv:
        ds = doc_csv(a.csv)
        if len(ds) > 1:
            ds.append(tong(ds))
    else:
        if None in (a.chi_phi, a.hien_thi, a.click, a.chuyen_doi):
            sys.exit("Cần --csv hoặc đủ --chi-phi --hien-thi --click --chuyen-doi.")
        ds = [{"ten": a.ten, "chi_phi": a.chi_phi, "hien_thi": a.hien_thi, "click": a.click,
               "chuyen_doi": a.chuyen_doi, "doanh_thu": a.doanh_thu, "tiep_can": a.tiep_can}]
    if a.bien_loi_nhuan is not None and not 0 < a.bien_loi_nhuan <= 100:
        sys.exit("--bien-loi-nhuan phải nằm trong khoảng (0, 100].")

    kq = [tinh(d, a.bien_loi_nhuan) for d in ds]
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
        return
    for r in kq:
        print(f"== {r['ten']}")
        print(f"  Chi phí {dinh_dang(r['chi_phi'], 'tien')} | Hiển thị {dinh_dang(r['hien_thi'], 'so')} | "
              f"Click {dinh_dang(r['click'], 'so')} | Chuyển đổi {dinh_dang(r['chuyen_doi'], 'so')}")
        print(f"  CPM {dinh_dang(r['cpm'], 'tien')} | CTR {dinh_dang(r['ctr_pct'], 'pct')} | "
              f"CPC {dinh_dang(r['cpc'], 'tien')} | CVR {dinh_dang(r['cvr_pct'], 'pct')} | CPA {dinh_dang(r['cpa'], 'tien')}")
        if r["doanh_thu"]:
            print(f"  Doanh thu {dinh_dang(r['doanh_thu'], 'tien')} | ROAS {dinh_dang(r['roas'], 'x')} | "
                  f"Giá trị đơn TB {dinh_dang(r['aov'], 'tien')}")
        if r.get("tan_suat"):
            print(f"  Tần suất {r['tan_suat']:.2f}")
        if "roas_hoa_von" in r:
            print(f"  ROAS hòa vốn {dinh_dang(r['roas_hoa_von'], 'x')} | CPA hòa vốn {dinh_dang(r['cpa_hoa_von'], 'tien')} | "
                  f"Lợi nhuận sau ads {dinh_dang(r['loi_nhuan_sau_ads'], 'tien')} -> {r['danh_gia']}")
    if a.bien_loi_nhuan is None:
        print("\nGợi ý: thêm --bien-loi-nhuan để biết chiến dịch đang trên hay dưới hòa vốn.")


if __name__ == "__main__":
    main()

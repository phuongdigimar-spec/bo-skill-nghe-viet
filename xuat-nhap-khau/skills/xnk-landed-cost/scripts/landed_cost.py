#!/usr/bin/env python3
"""Ước tính giá vốn hàng nhập về kho (landed cost) và phân bổ theo từng mặt hàng.

Chỉ dùng thư viện chuẩn. Mọi thuế suất, tỷ giá, cước, phí do người dùng nhập.
Script KHÔNG tự biết thuế suất hay mã HS. Kết quả là ước tính để lập giá vốn,
số thuế phải nộp chính thức theo tờ khai hải quan.

Ví dụ:
  python landed_cost.py --tao-mau hang_mau.csv
  python landed_cost.py hang_mau.csv --ty-gia 25000 --dieu-kien FOB --cuoc 1200 --bao-hiem 150 --phi-noi-dia 18000000
  python landed_cost.py hang_mau.csv --ty-gia 25000 --dieu-kien CIF --phi-noi-dia 18000000 --phan-bo-phi trong-luong --json

Cột CSV bắt buộc: ma_hang, so_luong, don_gia
Cột tùy chọn: ten_hang, ma_hs, trong_luong_kg, the_tich_cbm,
              thue_nk_pct, thue_ttdb_pct, thue_vat_pct
"""
import argparse
import csv
import json
import sys

MAU = [
    ["ma_hang", "ten_hang", "ma_hs", "so_luong", "don_gia", "trong_luong_kg", "the_tich_cbm",
     "thue_nk_pct", "thue_ttdb_pct", "thue_vat_pct"],
    ["A01", "Hàng mẫu A", "[cần tra]", "1000", "5", "800", "4", "10", "0", "10"],
    ["B02", "Hàng mẫu B", "[cần tra]", "200", "20", "600", "3", "5", "0", "10"],
    ["C03", "Hàng mẫu C", "[cần tra]", "50", "40", "100", "1", "0", "0", "8"],
]


def so(x, mac_dinh=0.0):
    x = (x or "").strip().replace(",", ".")
    return float(x) if x else mac_dinh


def doc_csv(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        dong = list(csv.DictReader(f))
    if not dong:
        sys.exit("File CSV không có dòng dữ liệu.")
    for cot in ("ma_hang", "so_luong", "don_gia"):
        if cot not in dong[0]:
            sys.exit(f"Thiếu cột bắt buộc: {cot}")
    hang = []
    for d in dong:
        hang.append({
            "ma_hang": d["ma_hang"].strip(),
            "ten_hang": (d.get("ten_hang") or "").strip(),
            "ma_hs": (d.get("ma_hs") or "").strip(),
            "so_luong": so(d["so_luong"]),
            "don_gia": so(d["don_gia"]),
            "kg": so(d.get("trong_luong_kg")),
            "cbm": so(d.get("the_tich_cbm")),
            "nk": so(d.get("thue_nk_pct")),
            "ttdb": so(d.get("thue_ttdb_pct")),
            "vat": so(d.get("thue_vat_pct")),
        })
    return hang


def ty_trong(hang, cach):
    khoa = {"gia-tri": "tri_gia_nt", "trong-luong": "kg", "the-tich": "cbm", "so-luong": "so_luong"}[cach]
    tong = sum(h[khoa] for h in hang)
    if tong <= 0:
        sys.exit(f"Không phân bổ theo '{cach}' được: tổng cột này bằng 0. Điền dữ liệu hoặc chọn cách khác.")
    return [h[khoa] / tong for h in hang]


def tinh(hang, a):
    for h in hang:
        h["tri_gia_nt"] = h["so_luong"] * h["don_gia"]
    tong_hang_nt = sum(h["tri_gia_nt"] for h in hang)
    gom_cuoc = a.dieu_kien in ("CFR", "CIF", "CPT", "CIP")
    gom_bh = a.dieu_kien in ("CIF", "CIP")
    cuoc = 0.0 if gom_cuoc else a.cuoc
    if gom_bh:
        bh = 0.0
    elif a.bao_hiem_pct is not None:
        bh = (tong_hang_nt + cuoc) * a.bao_hiem_pct / 100
    else:
        bh = a.bao_hiem
    tt_cuoc = ty_trong(hang, a.phan_bo_cuoc) if cuoc else [0] * len(hang)
    tt_bh = ty_trong(hang, "gia-tri")
    tt_phi = ty_trong(hang, a.phan_bo_phi) if a.phi_noi_dia else [0] * len(hang)
    for i, h in enumerate(hang):
        h["gia_hang_vnd"] = h["tri_gia_nt"] * a.ty_gia
        h["cuoc_vnd"] = cuoc * tt_cuoc[i] * a.ty_gia
        h["bao_hiem_vnd"] = bh * tt_bh[i] * a.ty_gia
        h["tri_gia_tinh_thue"] = h["gia_hang_vnd"] + h["cuoc_vnd"] + h["bao_hiem_vnd"]
        h["thue_nk"] = h["tri_gia_tinh_thue"] * h["nk"] / 100
        h["thue_ttdb"] = (h["tri_gia_tinh_thue"] + h["thue_nk"]) * h["ttdb"] / 100
        h["thue_vat"] = (h["tri_gia_tinh_thue"] + h["thue_nk"] + h["thue_ttdb"]) * h["vat"] / 100
        h["phi_noi_dia_vnd"] = a.phi_noi_dia * tt_phi[i]
        h["landed_cost"] = (h["tri_gia_tinh_thue"] + h["thue_nk"] + h["thue_ttdb"] + h["phi_noi_dia_vnd"]
                            + (0 if a.vat_khau_tru else h["thue_vat"]))
        h["landed_moi_dv"] = h["landed_cost"] / h["so_luong"] if h["so_luong"] else 0
    cot = ["gia_hang_vnd", "cuoc_vnd", "bao_hiem_vnd", "tri_gia_tinh_thue", "thue_nk", "thue_ttdb",
           "thue_vat", "phi_noi_dia_vnd", "landed_cost"]
    tong = {c: sum(h[c] for h in hang) for c in cot}
    tong["tien_can_chuan_bi"] = (tong["landed_cost"] + (tong["thue_vat"] if a.vat_khau_tru else 0))
    gia_dinh = {"dieu_kien": a.dieu_kien, "ty_gia": a.ty_gia, "cuoc_nt_tinh": cuoc, "bao_hiem_nt_tinh": round(bh, 2),
                "phan_bo_cuoc": a.phan_bo_cuoc, "phan_bo_phi": a.phan_bo_phi, "vat_khau_tru": a.vat_khau_tru}
    return hang, tong, gia_dinh


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Ước tính landed cost lô hàng nhập, phân bổ theo mặt hàng")
    p.add_argument("csv", nargs="?", help="File CSV danh sách hàng (UTF-8)")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--ty-gia", type=float, help="Tỷ giá quy đổi ngoại tệ sang VND (người dùng xác nhận)")
    p.add_argument("--dieu-kien", default="FOB", type=str.upper,
                   help="Điều kiện giao hàng của đơn giá: EXW/FCA/FOB (chưa gồm cước), CFR/CPT (gồm cước), CIF/CIP (gồm cước + bảo hiểm)")
    p.add_argument("--cuoc", type=float, default=0, help="Cước quốc tế tới cảng/sân bay Việt Nam, ngoại tệ (bỏ qua nếu CFR/CIF)")
    p.add_argument("--bao-hiem", type=float, default=0, help="Phí bảo hiểm, ngoại tệ (bỏ qua nếu CIF/CIP)")
    p.add_argument("--bao-hiem-pct", type=float, help="Hoặc tính bảo hiểm = %% x (tiền hàng + cước), theo tỷ lệ người dùng đưa")
    p.add_argument("--phi-noi-dia", type=float, default=0,
                   help="Tổng phí sau khi hàng về (local charge, dịch vụ hải quan, kiểm tra, vận chuyển nội địa), VND")
    p.add_argument("--phan-bo-cuoc", default="trong-luong", choices=["gia-tri", "trong-luong", "the-tich", "so-luong"])
    p.add_argument("--phan-bo-phi", default="gia-tri", choices=["gia-tri", "trong-luong", "the-tich", "so-luong"])
    p.add_argument("--vat-khong-khau-tru", dest="vat_khau_tru", action="store_false",
                   help="Dùng khi doanh nghiệp không được khấu trừ VAT đầu vào: cộng VAT nhập khẩu vào giá vốn")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(MAU)
        print(f"Đã tạo {a.tao_mau}. Thay số liệu thật, mã HS và thuế suất đã tra từ nguồn chính thức.")
        return
    if not a.csv or a.ty_gia is None:
        p.error("cần file CSV và --ty-gia (hoặc dùng --tao-mau FILE)")

    hang, tong, gia_dinh = tinh(doc_csv(a.csv), a)
    if a.json:
        print(json.dumps({"gia_dinh": gia_dinh, "mat_hang": hang,
                          "tong": {k: round(v) for k, v in tong.items()}}, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}".replace(",", ".")
    print("Giả định:", ", ".join(f"{k}={v}" for k, v in gia_dinh.items()))
    print(f"{'Mã':<6}{'SL':>7}{'Trị giá tính thuế':>19}{'Thuế NK':>13}{'TTĐB':>11}{'VAT NK':>13}"
          f"{'Phí nội địa':>13}{'Landed cost':>15}{'Giá vốn/đv':>13}")
    for h in hang:
        print(f"{h['ma_hang']:<6}{f(h['so_luong']):>7}{f(h['tri_gia_tinh_thue']):>19}{f(h['thue_nk']):>13}"
              f"{f(h['thue_ttdb']):>11}{f(h['thue_vat']):>13}{f(h['phi_noi_dia_vnd']):>13}"
              f"{f(h['landed_cost']):>15}{f(h['landed_moi_dv']):>13}")
    print(f"Tổng tiền hàng: {f(tong['gia_hang_vnd'])} | Cước: {f(tong['cuoc_vnd'])} | Bảo hiểm: {f(tong['bao_hiem_vnd'])}")
    print(f"Tổng thuế NK: {f(tong['thue_nk'])} | TTĐB: {f(tong['thue_ttdb'])} | VAT NK: {f(tong['thue_vat'])}")
    print(f"Tổng landed cost (giá vốn nhập kho): {f(tong['landed_cost'])}"
          + ("  (VAT NK được khấu trừ nên không cộng vào)" if a.vat_khau_tru else "  (đã cộng VAT NK)"))
    print(f"Tiền mặt cần chuẩn bị (gồm cả VAT NK): {f(tong['tien_can_chuan_bi'])}")
    print("Lưu ý: thuế suất trong file phải tra từ biểu thuế hiện hành. Số chính thức theo tờ khai hải quan.")


if __name__ == "__main__":
    main()

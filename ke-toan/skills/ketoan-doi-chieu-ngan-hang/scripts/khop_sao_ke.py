#!/usr/bin/env python3
"""Khớp sao kê ngân hàng với sổ tiền gửi (TK 112) từ 2 file CSV. Chỉ dùng thư viện chuẩn.

Quy ước dấu: tiền vào tài khoản là số dương, tiền ra là số âm (cả sao kê và sổ).
Nếu file có 2 cột riêng (thu/chi, ghi có/ghi nợ) thì script tự gộp thành 1 cột số tiền.
Số tiền tính theo VND, không có phần thập phân.

Ví dụ:
  python khop_sao_ke.py --tao-mau mau/
  python khop_sao_ke.py --sao-ke mau/sao_ke.csv --so mau/so_112.csv --lech-ngay 3 \
      --so-du-sao-ke 152350000 --so-du-so 153300000 --xuat ket_qua.csv
"""
import argparse
import csv
import os
import re
import sys
from datetime import datetime

TEN_COT = {
    "ngay": ["ngay", "ngày", "ngay giao dich", "ngày giao dịch", "ngay gd", "date", "ngay chung tu", "ngày chứng từ"],
    "mo_ta": ["mo_ta", "mô tả", "noi dung", "nội dung", "dien_giai", "diễn giải", "dien giai", "description"],
    "so_tien": ["so_tien", "số tiền", "so tien", "amount", "phat sinh", "phát sinh"],
    "thu": ["thu", "tien vao", "tiền vào", "ghi co", "ghi có", "credit", "no_112", "nợ 112"],
    "chi": ["chi", "tien ra", "tiền ra", "ghi no", "ghi nợ", "debit", "co_112", "có 112"],
    "tham_chieu": ["so_tham_chieu", "số tham chiếu", "tham chieu", "ma gd", "mã gd", "ref", "so_chung_tu", "số chứng từ"],
}


def chuan_hoa(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower().replace("_", " "))


def tim_cot(header):
    h = {chuan_hoa(c): c for c in header}
    out = {}
    for khoa, ds in TEN_COT.items():
        for ten in ds:
            if chuan_hoa(ten) in h:
                out[khoa] = h[chuan_hoa(ten)]
                break
    return out


def doc_tien(s):
    s = (s or "").strip()
    if not s:
        return 0
    am = s.startswith("-") or (s.startswith("(") and s.endswith(")"))
    so = re.sub(r"[^0-9]", "", s)
    v = int(so) if so else 0
    return -v if am else v


def doc_ngay(s):
    s = (s or "").strip()
    for f in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    raise ValueError(f"Không đọc được ngày: '{s}' (dùng dd/mm/yyyy hoặc yyyy-mm-dd)")


def doc_file(duong_dan, nguon):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        cot = tim_cot(r.fieldnames or [])
        if "ngay" not in cot or ("so_tien" not in cot and not ("thu" in cot or "chi" in cot)):
            sys.exit(f"{duong_dan}: cần cột ngày và cột số tiền (hoặc cột thu/chi). Cột hiện có: {r.fieldnames}")
        dong = []
        for i, row in enumerate(r, start=2):
            if not any((v or "").strip() for v in row.values()):
                continue
            if "so_tien" in cot:
                tien = doc_tien(row.get(cot["so_tien"]))
            else:
                tien = doc_tien(row.get(cot.get("thu", ""), "")) - abs(doc_tien(row.get(cot.get("chi", ""), "")))
            dong.append({"nguon": nguon, "dong": i, "ngay": doc_ngay(row[cot["ngay"]]), "so_tien": tien,
                         "mo_ta": (row.get(cot.get("mo_ta", ""), "") or "").strip(),
                         "tham_chieu": (row.get(cot.get("tham_chieu", ""), "") or "").strip()})
        return dong


def khop(sk, so, lech_ngay):
    cap, da_dung = [], set()
    # Lượt 1: cùng số tiền và mã tham chiếu của sổ xuất hiện trong mô tả sao kê (hoặc ngược lại).
    for a in sk:
        for j, b in enumerate(so):
            if j in da_dung or a["so_tien"] != b["so_tien"]:
                continue
            ma_b, ma_a = b["tham_chieu"].lower(), a["tham_chieu"].lower()
            if (ma_b and ma_b in a["mo_ta"].lower()) or (ma_a and ma_a in b["mo_ta"].lower()) or (ma_a and ma_a == ma_b):
                cap.append((a, b, "số tiền + tham chiếu"))
                da_dung.add(j)
                a["_khop"] = True
                break
    # Lượt 2: cùng số tiền, ngày lệch trong giới hạn, chọn dòng sổ gần ngày nhất.
    for a in sk:
        if a.get("_khop"):
            continue
        ung_vien = [(abs((b["ngay"] - a["ngay"]).days), j) for j, b in enumerate(so)
                    if j not in da_dung and b["so_tien"] == a["so_tien"] and abs((b["ngay"] - a["ngay"]).days) <= lech_ngay]
        if ung_vien:
            _, j = min(ung_vien)
            cap.append((a, so[j], "số tiền + ngày gần"))
            da_dung.add(j)
            a["_khop"] = True
    chi_sk = [a for a in sk if not a.get("_khop")]
    chi_so = [b for j, b in enumerate(so) if j not in da_dung]
    return cap, chi_sk, chi_so


def tao_mau(thu_muc):
    os.makedirs(thu_muc, exist_ok=True)
    sao_ke = [
        ["ngay", "mo_ta", "ghi_no", "ghi_co", "so_tham_chieu"],
        ["01/10/2026", "KH Minh An TT HD 0000123", "", "22.000.000", "FT001"],
        ["03/10/2026", "TT NCC Hoa Phat PC015", "8.800.000", "", "FT002"],
        ["05/10/2026", "Chuyen luong T9", "35.000.000", "", "FT003"],
        ["08/10/2026", "KH Binh Duong TT", "", "15.400.000", "FT004"],
        ["15/10/2026", "Phi quan ly tai khoan", "11.000", "", "FT005"],
        ["20/10/2026", "KH Minh An TT HD 0000131", "", "5.500.000", "FT006"],
        ["31/10/2026", "Lai tien gui", "", "61.000", "FT007"],
    ]
    so = [
        ["ngay", "so_chung_tu", "dien_giai", "so_tien"],
        ["01/10/2026", "BC001", "Thu tiền KH Minh An HĐ 0000123", "22000000"],
        ["02/10/2026", "PC015", "Trả NCC Hòa Phát", "-8800000"],
        ["05/10/2026", "BN003", "Trả lương tháng 9", "-35000000"],
        ["07/10/2026", "BC004", "Thu tiền KH Bình Dương", "15400000"],
        ["20/10/2026", "BC006", "Thu tiền KH Minh An HĐ 0000131", "5500000"],
        ["30/10/2026", "BN009", "Nộp tiền thuế GTGT", "-2000000"],
        ["31/10/2026", "BC010", "Thu tiền KH Tân Phú (khách báo đã chuyển)", "3000000"],
    ]
    for ten, du_lieu in (("sao_ke.csv", sao_ke), ("so_112.csv", so)):
        with open(os.path.join(thu_muc, ten), "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(du_lieu)
    print(f"Đã tạo {thu_muc}/sao_ke.csv và {thu_muc}/so_112.csv")
    print("Chạy thử: python khop_sao_ke.py --sao-ke {0}/sao_ke.csv --so {0}/so_112.csv "
          "--so-du-sao-ke 152350000 --so-du-so 153300000".format(thu_muc.rstrip("/\\")))


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Khớp sao kê ngân hàng với sổ tiền gửi")
    p.add_argument("--sao-ke", help="File CSV sao kê ngân hàng")
    p.add_argument("--so", help="File CSV sổ tiền gửi (TK 112) xuất từ phần mềm")
    p.add_argument("--lech-ngay", type=int, default=3, help="Số ngày lệch tối đa để coi là cùng giao dịch (mặc định 3)")
    p.add_argument("--so-du-sao-ke", type=int, help="Số dư cuối kỳ theo sao kê (đ)")
    p.add_argument("--so-du-so", type=int, help="Số dư cuối kỳ theo sổ (đ)")
    p.add_argument("--xuat", help="Ghi kết quả chi tiết ra file CSV")
    p.add_argument("--tao-mau", metavar="THU_MUC", help="Tạo 2 file CSV mẫu để chạy thử")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not (a.sao_ke and a.so):
        p.error("cần --sao-ke và --so (hoặc --tao-mau để tạo dữ liệu thử)")

    sk, so = doc_file(a.sao_ke, "sao_ke"), doc_file(a.so, "so")
    cap, chi_sk, chi_so = khop(sk, so, a.lech_ngay)
    cap.sort(key=lambda t: t[0]["ngay"])
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")

    print(f"Sao kê: {len(sk)} dòng | Sổ: {len(so)} dòng | Khớp: {len(cap)} cặp")
    print("\n== Khớp ==")
    for x, y, cach in cap:
        lech = (y["ngay"] - x["ngay"]).days
        print(f"  {x['ngay']:%d/%m} {f(x['so_tien']):>15}  sao kê dòng {x['dong']} <-> sổ dòng {y['dong']} ({cach}{', lệch ' + str(lech) + ' ngày' if lech else ''})")
    print("\n== Chỉ có trên sao kê (thường cần ghi sổ: phí, lãi, khách chuyển chưa ghi) ==")
    for x in chi_sk:
        print(f"  {x['ngay']:%d/%m} {f(x['so_tien']):>15}  {x['mo_ta']}")
    print("\n== Chỉ có trên sổ (tiền đang chuyển, ghi trùng, ghi sai số tiền) ==")
    for y in chi_so:
        print(f"  {y['ngay']:%d/%m} {f(y['so_tien']):>15}  {y['mo_ta']} [{y['tham_chieu']}]")

    if a.so_du_sao_ke is not None and a.so_du_so is not None:
        tong_sk, tong_so = sum(x["so_tien"] for x in chi_sk), sum(y["so_tien"] for y in chi_so)
        so_dc = a.so_du_so + tong_sk
        sk_dc = a.so_du_sao_ke + tong_so
        print("\n== Bảng điều chỉnh số dư ==")
        print(f"  Số dư sổ {f(a.so_du_so)} + khoản chỉ có trên sao kê {f(tong_sk)} = {f(so_dc)}")
        print(f"  Số dư sao kê {f(a.so_du_sao_ke)} + khoản chỉ có trên sổ {f(tong_so)} = {f(sk_dc)}")
        print("  => KHỚP" if so_dc == sk_dc else f"  => CÒN LỆCH {f(so_dc - sk_dc)}: kiểm tra số dư đầu kỳ, dòng bị bỏ sót, sai số tiền")

    if a.xuat:
        with open(a.xuat, "w", encoding="utf-8-sig", newline="") as fo:
            w = csv.writer(fo)
            w.writerow(["trang_thai", "ngay_sao_ke", "ngay_so", "so_tien", "mo_ta_sao_ke", "dien_giai_so", "cach_khop"])
            for x, y, cach in cap:
                w.writerow(["khop", x["ngay"], y["ngay"], x["so_tien"], x["mo_ta"], y["mo_ta"], cach])
            for x in chi_sk:
                w.writerow(["chi_sao_ke", x["ngay"], "", x["so_tien"], x["mo_ta"], "", ""])
            for y in chi_so:
                w.writerow(["chi_so", "", y["ngay"], y["so_tien"], "", y["mo_ta"], ""])
        print(f"\nĐã ghi chi tiết: {a.xuat}")


if __name__ == "__main__":
    main()

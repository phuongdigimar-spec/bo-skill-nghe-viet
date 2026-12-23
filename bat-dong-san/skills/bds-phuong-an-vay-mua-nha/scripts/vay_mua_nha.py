#!/usr/bin/env python3
"""Lập lịch trả nợ vay mua nhà theo dư nợ giảm dần, lãi ưu đãi rồi thả nổi theo kịch bản.

Chỉ dùng thư viện chuẩn. Mọi lãi suất, biên độ, phí là số người dùng nhập
(lấy từ bảng tính của ngân hàng), script không tự biết lãi suất thị trường.

Ví dụ:
  python vay_mua_nha.py --so-tien-vay 2000000000 --thoi-han-thang 240 \
      --lai-uu-dai 7.5 --thang-uu-dai 24 --lai-tha-noi 10,12,14 --thu-nhap 45000000
  python vay_mua_nha.py --gia-nha 3200000000 --von-tu-co 1200000000 --thoi-han-thang 300 \
      --lai-uu-dai 8 --thang-uu-dai 12 --lai-tha-noi 11 --kieu tra-deu --csv lich.csv
  python vay_mua_nha.py --mau      (in lệnh mẫu để chạy thử)
"""
import argparse
import csv
import json
import sys

LENH_MAU = ("python vay_mua_nha.py --so-tien-vay 2000000000 --thoi-han-thang 240 "
            "--lai-uu-dai 7.5 --thang-uu-dai 24 --lai-tha-noi 10,12,14 --thu-nhap 45000000")


def lai_thang(lai_nam_pct):
    return lai_nam_pct / 100 / 12


def lap_lich(goc, n, lai_ud, thang_ud, lai_tn, kieu, an_han_goc):
    """Trả về danh sách kỳ: (ky, du_no_dau, lai, goc, tong, lai_suat_nam)."""
    lich = []
    du_no = goc
    goc_deu = None
    for ky in range(1, n + 1):
        ls_nam = lai_ud if ky <= thang_ud else lai_tn
        r = lai_thang(ls_nam)
        tien_lai = du_no * r
        con_lai = n - ky + 1
        if ky <= an_han_goc:
            tien_goc = 0.0
        elif kieu == "goc-deu":
            if goc_deu is None:
                goc_deu = du_no / (n - an_han_goc)
            tien_goc = min(goc_deu, du_no)
        else:  # tra-deu: tính lại khoản trả đều mỗi khi lãi suất đổi hoặc hết ân hạn
            if r == 0:
                tong = du_no / con_lai
            else:
                tong = du_no * r / (1 - (1 + r) ** (-con_lai))
            tien_goc = tong - tien_lai
        if ky == n:
            tien_goc = du_no
        lich.append((ky, du_no, tien_lai, tien_goc, tien_lai + tien_goc, ls_nam))
        du_no -= tien_goc
    return lich


def tom_tat(lich, thu_nhap, thang_ud):
    tong_lai = sum(k[2] for k in lich)
    tong_tra = sum(k[4] for k in lich)
    ky_dau = lich[0][4]
    ky_dau_tha_noi = lich[thang_ud][4] if 0 < thang_ud < len(lich) else None
    cao_nhat = max(k[4] for k in lich)
    out = {"tra_ky_dau": round(ky_dau), "tra_ky_dau_sau_uu_dai": round(ky_dau_tha_noi) if ky_dau_tha_noi else None,
           "tra_cao_nhat_mot_thang": round(cao_nhat), "tong_lai": round(tong_lai), "tong_tra": round(tong_tra)}
    if thu_nhap:
        out["ty_le_tra_no_tren_thu_nhap_pct_cao_nhat"] = round(cao_nhat / thu_nhap * 100, 1)
    return out


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Lịch trả nợ vay mua nhà, dư nợ giảm dần, lãi thả nổi theo kịch bản")
    p.add_argument("--so-tien-vay", type=float, help="Số tiền vay (đ)")
    p.add_argument("--gia-nha", type=float, help="Giá nhà (đ), dùng cùng --von-tu-co nếu chưa biết số vay")
    p.add_argument("--von-tu-co", type=float, default=0, help="Vốn tự có (đ)")
    p.add_argument("--thoi-han-thang", type=int, help="Thời hạn vay (tháng)")
    p.add_argument("--lai-uu-dai", type=float, default=0, help="Lãi suất ưu đãi %%/năm")
    p.add_argument("--thang-uu-dai", type=int, default=0, help="Số tháng hưởng lãi ưu đãi")
    p.add_argument("--lai-tha-noi", default="", help="Lãi sau ưu đãi %%/năm, nhiều kịch bản cách nhau dấu phẩy, ví dụ 10,12,14")
    p.add_argument("--kieu", choices=["goc-deu", "tra-deu"], default="goc-deu",
                   help="goc-deu: gốc chia đều, lãi trên dư nợ giảm dần (mặc định). tra-deu: tổng trả đều mỗi kỳ")
    p.add_argument("--an-han-goc", type=int, default=0, help="Số tháng đầu chỉ trả lãi (ân hạn gốc)")
    p.add_argument("--thu-nhap", type=float, help="Thu nhập ròng hằng tháng của hộ (đ) để tính tỷ lệ trả nợ")
    p.add_argument("--csv", help="Ghi lịch trả nợ chi tiết của kịch bản đầu tiên ra file CSV")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    p.add_argument("--mau", action="store_true", help="In lệnh mẫu để chạy thử rồi thoát")
    a = p.parse_args()

    if a.mau:
        print(LENH_MAU)
        return
    goc = a.so_tien_vay if a.so_tien_vay else (a.gia_nha - a.von_tu_co if a.gia_nha else None)
    if not goc or goc <= 0 or not a.thoi_han_thang:
        p.error("Cần --so-tien-vay (hoặc --gia-nha và --von-tu-co) và --thoi-han-thang. Chạy --mau để xem lệnh mẫu.")
    if a.an_han_goc >= a.thoi_han_thang:
        p.error("--an-han-goc phải nhỏ hơn --thoi-han-thang")
    kich_ban = [float(x) for x in a.lai_tha_noi.split(",") if x.strip()] or [a.lai_uu_dai]
    thang_ud = min(a.thang_uu_dai, a.thoi_han_thang)

    ket_qua = []
    lich_dau = None
    for ls in kich_ban:
        lich = lap_lich(goc, a.thoi_han_thang, a.lai_uu_dai, thang_ud, ls, a.kieu, a.an_han_goc)
        if lich_dau is None:
            lich_dau = lich
        r = {"lai_tha_noi_pct": ls}
        r.update(tom_tat(lich, a.thu_nhap, thang_ud))
        ket_qua.append(r)

    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["ky", "lai_suat_nam_pct", "du_no_dau_ky", "tien_lai", "tien_goc", "tong_tra"])
            for k in lich_dau:
                w.writerow([k[0], k[5], round(k[1]), round(k[2]), round(k[3]), round(k[4])])

    out = {"so_tien_vay": round(goc), "thoi_han_thang": a.thoi_han_thang, "kieu": a.kieu,
           "lai_uu_dai_pct": a.lai_uu_dai, "thang_uu_dai": thang_ud, "an_han_goc": a.an_han_goc,
           "kich_ban": ket_qua}
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    print(f"Số tiền vay: {f(goc)} | Thời hạn: {a.thoi_han_thang} tháng | Cách trả: {a.kieu}")
    print(f"Ưu đãi: {a.lai_uu_dai}%/năm trong {thang_ud} tháng | Ân hạn gốc: {a.an_han_goc} tháng")
    for r in ket_qua:
        print(f"\nKịch bản lãi thả nổi {r['lai_tha_noi_pct']}%/năm:")
        print(f"  Trả kỳ đầu: {f(r['tra_ky_dau'])}")
        if r["tra_ky_dau_sau_uu_dai"]:
            print(f"  Trả kỳ đầu sau ưu đãi: {f(r['tra_ky_dau_sau_uu_dai'])}")
        print(f"  Tháng trả cao nhất: {f(r['tra_cao_nhat_mot_thang'])}")
        print(f"  Tổng lãi: {f(r['tong_lai'])} | Tổng trả: {f(r['tong_tra'])}")
        if "ty_le_tra_no_tren_thu_nhap_pct_cao_nhat" in r:
            print(f"  Tỷ lệ trả nợ/thu nhập lúc cao nhất: {r['ty_le_tra_no_tren_thu_nhap_pct_cao_nhat']}%")
    if a.csv:
        print(f"\nĐã ghi lịch chi tiết (kịch bản {kich_ban[0]}%) vào {a.csv}")
    print("\nLưu ý: lãi tính theo tháng = dư nợ × lãi năm ÷ 12. Ngân hàng có thể tính theo số ngày thực tế,"
          " cộng phí bảo hiểm, phí trả trước hạn. Đối chiếu với bảng tính của ngân hàng.")


if __name__ == "__main__":
    main()

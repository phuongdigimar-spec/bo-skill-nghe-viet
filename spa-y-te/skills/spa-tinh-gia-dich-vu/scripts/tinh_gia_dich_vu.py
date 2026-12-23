#!/usr/bin/env python3
"""Tính giá vốn và giá bán cho một dịch vụ spa / phòng khám / dưỡng sinh. Chỉ dùng thư viện chuẩn.

Giá vốn một lượt gồm: nhân công (theo phút), vật tư, khấu hao máy (theo giờ máy chạy),
khấu hao giường + mặt bằng + điện nước + chi phí chung (theo giờ giường có khách).

Ví dụ:
  python tinh_gia_dich_vu.py --phut 60 --phut-chuan-bi 15 --luong-ktv 9000000 --gio-cong 200 \
      --vat-tu 45000 --mat-bang 30000000 --so-giuong 5 --gio-mo-cua 330 --cong-suat 55 \
      --hoa-hong 10 --phi-the 1.5 --lai-muc-tieu 35
  python tinh_gia_dich_vu.py --phut 45 --vat-tu 120000 --may-gia 250000000 --may-thang 36 \
      --may-gio-thang 60 --mat-bang 30000000 --so-giuong 5 --gio-mo-cua 330 --cong-suat 55 \
      --gia-ban 600000 --goi-so-buoi 10 --goi-giam 20 --goi-tang 1
"""
import argparse
import json
import sys


def gia_von_mot_luot(a):
    phut_chiem = a.phut + a.phut_chuan_bi
    nhan_cong = a.luong_ktv / a.gio_cong * phut_chiem / 60 if a.gio_cong else 0
    may = 0.0
    if a.may_gia and a.may_thang and a.may_gio_thang:
        may_gio = (a.may_gia / a.may_thang + a.may_bao_tri) / a.may_gio_thang
        may = may_gio * a.phut / 60
    gio_giuong_co_khach = a.gio_mo_cua * a.so_giuong * a.cong_suat / 100
    chung_thang = a.mat_bang + (a.giuong_gia / a.giuong_thang * a.so_giuong if a.giuong_thang else 0)
    mat_bang = chung_thang / gio_giuong_co_khach * phut_chiem / 60 if gio_giuong_co_khach else 0
    tong = nhan_cong + a.vat_tu + may + mat_bang
    return {"nhan_cong": round(nhan_cong), "vat_tu": round(a.vat_tu), "khau_hao_may": round(may),
            "mat_bang_giuong_chung": round(mat_bang), "gia_von_mot_luot": round(tong)}


def ty_le_bien_doi(a):
    return (a.hoa_hong + a.phi_the + a.thue) / 100


def lai_tai_gia(gia, von, a):
    bd = gia * ty_le_bien_doi(a)
    lai = gia - bd - von
    return {"gia": round(gia), "hoa_hong_phi_thue": round(bd), "gia_von": round(von), "lai": round(lai),
            "lai_tren_gia_pct": round(lai / gia * 100, 2) if gia else None}


def tinh_goi(a, von):
    so_buoi_tra = a.goi_so_buoi
    tong_buoi = so_buoi_tra + a.goi_tang
    tien_thu = a.gia_ban * so_buoi_tra * (1 - a.goi_giam / 100)
    bd = tien_thu * ty_le_bien_doi(a)
    tong_von = von * tong_buoi
    lai = tien_thu - bd - tong_von
    return {"so_buoi_tra_tien": so_buoi_tra, "so_buoi_tang": a.goi_tang, "tong_buoi_phai_lam": tong_buoi,
            "tien_thu_goi": round(tien_thu), "gia_thuc_moi_buoi": round(tien_thu / tong_buoi),
            "hoa_hong_phi_thue": round(bd), "tong_gia_von": round(tong_von), "lai_ca_goi": round(lai),
            "lai_tren_tien_thu_pct": round(lai / tien_thu * 100, 2) if tien_thu else None}


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tính giá vốn, giá bán, lãi gói liệu trình cho dịch vụ spa/phòng khám")
    p.add_argument("--phut", type=float, required=True, help="Thời gian làm dịch vụ (phút)")
    p.add_argument("--phut-chuan-bi", type=float, default=0, help="Phút chuẩn bị + dọn giường + vệ sinh")
    p.add_argument("--luong-ktv", type=float, default=0, help="Lương cứng + phụ cấp + bảo hiểm của 1 KTV (đ/tháng)")
    p.add_argument("--gio-cong", type=float, default=0, help="Số giờ làm việc được trả lương của KTV/tháng")
    p.add_argument("--vat-tu", type=float, default=0, help="Vật tư tiêu hao 1 lượt: mỹ phẩm, tinh dầu, khăn giặt, đồ dùng 1 lần (đ)")
    p.add_argument("--may-gia", type=float, default=0, help="Giá mua máy dùng cho dịch vụ (đ)")
    p.add_argument("--may-thang", type=float, default=0, help="Số tháng khấu hao máy")
    p.add_argument("--may-bao-tri", type=float, default=0, help="Chi phí bảo trì, đầu tip, linh kiện máy (đ/tháng)")
    p.add_argument("--may-gio-thang", type=float, default=0, help="Số giờ máy thực chạy/tháng")
    p.add_argument("--mat-bang", type=float, default=0, help="Thuê nhà + điện nước + lương lễ tân/quản lý + chi phí chung (đ/tháng)")
    p.add_argument("--giuong-gia", type=float, default=0, help="Giá 1 giường + trang bị phòng (đ)")
    p.add_argument("--giuong-thang", type=float, default=0, help="Số tháng khấu hao giường")
    p.add_argument("--so-giuong", type=float, default=1, help="Số giường/phòng phục vụ")
    p.add_argument("--gio-mo-cua", type=float, default=0, help="Số giờ mở cửa/tháng")
    p.add_argument("--cong-suat", type=float, default=50, help="%% giờ giường có khách (mặc định 50)")
    p.add_argument("--hoa-hong", type=float, default=0, help="%% hoa hồng tour/tư vấn tính trên giá")
    p.add_argument("--phi-the", type=float, default=0, help="%% phí cà thẻ/ví điện tử")
    p.add_argument("--thue", type=float, default=0, help="%% thuế tính trên doanh thu")
    p.add_argument("--lai-muc-tieu", type=float, help="%% lãi mong muốn trên giá bán")
    p.add_argument("--gia-ban", type=float, help="Giá lẻ 1 lượt muốn kiểm tra (đ)")
    p.add_argument("--giam-gia", type=float, help="%% giảm giá áp lên --gia-ban")
    p.add_argument("--goi-so-buoi", type=int, default=0, help="Số buổi khách trả tiền trong gói/thẻ")
    p.add_argument("--goi-giam", type=float, default=0, help="%% giảm khi mua gói so với giá lẻ")
    p.add_argument("--goi-tang", type=int, default=0, help="Số buổi tặng thêm trong gói")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    von = gia_von_mot_luot(a)
    v = von["gia_von_mot_luot"]
    bd = ty_le_bien_doi(a)
    if bd >= 1:
        sys.exit("Tổng % hoa hồng + phí thẻ + thuế >= 100%: không có giá nào có lãi.")
    out = {"gia_von": von, "tong_phan_tram_bien_doi": round(bd * 100, 2), "gia_hoa_von": round(v / (1 - bd))}
    canh_bao = []
    if not a.gio_mo_cua and a.mat_bang:
        canh_bao.append("Thiếu --gio-mo-cua nên chưa phân bổ được mặt bằng.")
    if a.luong_ktv and not a.gio_cong:
        canh_bao.append("Thiếu --gio-cong nên chưa tính được nhân công.")
    if a.lai_muc_tieu is not None:
        mau = 1 - bd - a.lai_muc_tieu / 100
        if mau <= 0:
            sys.exit("Lãi mục tiêu quá cao so với tổng % biến đổi: không đạt được.")
        out["gia_de_xuat"] = round(v / mau)
    if a.gia_ban:
        out["tai_gia_ban"] = lai_tai_gia(a.gia_ban, v, a)
        if a.giam_gia:
            out["sau_giam_gia"] = lai_tai_gia(a.gia_ban * (1 - a.giam_gia / 100), v, a)
        if a.goi_so_buoi:
            out["goi_lieu_trinh"] = tinh_goi(a, v)
            if out["goi_lieu_trinh"]["lai_ca_goi"] < 0:
                canh_bao.append("Gói đang lỗ: giảm bớt % giảm giá hoặc số buổi tặng.")
    elif a.goi_so_buoi:
        canh_bao.append("Cần --gia-ban (giá lẻ) để tính gói liệu trình.")
    out["canh_bao"] = canh_bao

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    f = lambda x: f"{x:,.0f}đ".replace(",", ".")
    print("GIÁ VỐN 1 LƯỢT")
    for k, nhan in (("nhan_cong", "Nhân công"), ("vat_tu", "Vật tư"), ("khau_hao_may", "Khấu hao máy"),
                    ("mat_bang_giuong_chung", "Mặt bằng, giường, chi phí chung")):
        print(f"  {nhan}: {f(von[k])}")
    print(f"  Tổng giá vốn: {f(v)}")
    print(f"Tổng % hoa hồng + phí thẻ + thuế: {out['tong_phan_tram_bien_doi']}%")
    print(f"Giá hòa vốn: {f(out['gia_hoa_von'])}")
    if "gia_de_xuat" in out:
        print(f"Giá đề xuất (lãi {a.lai_muc_tieu}%): {f(out['gia_de_xuat'])}")
    for k, nhan in (("tai_gia_ban", "Tại giá"), ("sau_giam_gia", "Sau giảm giá, giá")):
        if k in out:
            r = out[k]
            print(f"{nhan} {f(r['gia'])}: lãi {f(r['lai'])} ({r['lai_tren_gia_pct']}% giá)")
    if "goi_lieu_trinh" in out:
        g = out["goi_lieu_trinh"]
        print(f"GÓI {g['so_buoi_tra_tien']} buổi + tặng {g['so_buoi_tang']}: thu {f(g['tien_thu_goi'])}, "
              f"thực {f(g['gia_thuc_moi_buoi'])}/buổi, lãi cả gói {f(g['lai_ca_goi'])} ({g['lai_tren_tien_thu_pct']}%)")
    for c in canh_bao:
        print(f"Cảnh báo: {c}")


if __name__ == "__main__":
    main()

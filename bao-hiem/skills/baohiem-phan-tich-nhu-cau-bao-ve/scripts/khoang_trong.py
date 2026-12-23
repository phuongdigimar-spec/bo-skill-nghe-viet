#!/usr/bin/env python3
"""Phân tích nhu cầu bảo vệ và khoảng trống tài chính của một gia đình.
Chỉ dùng thư viện chuẩn. Mọi con số là giả định do người dùng nhập.

Ba phần:
  1. Rủi ro tử vong / thương tật toàn bộ vĩnh viễn: gia đình cần bao nhiêu
     để duy trì chi tiêu N năm, trả hết nợ, lo học phí con, chi phí khác.
  2. Rủi ro bệnh hiểm nghèo: chi phí điều trị + thu nhập bị mất khi nghỉ chữa bệnh.
  3. (Tùy chọn) Phí bảo hiểm dự kiến so với thu nhập.

Khoảng trống = Nhu cầu - tài sản sẵn có dùng được - quyền lợi bảo hiểm đang có.

Ví dụ:
  python khoang_trong.py --mau
  python khoang_trong.py --chi-tieu-nam 180000000 --so-nam 15 --no-con-lai 800000000 \
      --quy-hoc-phi 600000000 --tai-san-san-co 300000000 --bh-tu-vong-hien-co 500000000
  python khoang_trong.py --chi-tieu-nam 180000000 --so-nam 15 --lam-phat 4 --lai-suat-chiet-khau 6
"""
import argparse
import json
import sys

MAU = [
    "--thu-nhap-nam", "360000000", "--chi-tieu-nam", "180000000", "--so-nam", "15",
    "--no-con-lai", "800000000", "--quy-hoc-phi", "600000000", "--chi-phi-khac", "100000000",
    "--tai-san-san-co", "300000000", "--bh-tu-vong-hien-co", "500000000",
    "--chi-phi-dieu-tri", "500000000", "--so-nam-nghi-benh", "2", "--bh-benh-hiem-ngheo-hien-co", "200000000",
    "--quy-du-phong-y-te", "100000000", "--phi-du-kien", "30000000",
]


def gia_tri_hien_tai(chi_tieu, so_nam, lam_phat_pct, chiet_khau_pct):
    """Tổng tiền cần có ngay hôm nay để chi tiêu so_nam năm.
    Chi tiêu tăng theo lạm phát, phần tiền chưa dùng sinh lãi theo lãi suất chiết khấu.
    Chi ở đầu mỗi năm (gia đình cần tiền ngay). Cả hai bằng 0 thì = chi_tieu x so_nam."""
    g = lam_phat_pct / 100
    r = chiet_khau_pct / 100
    tong = 0.0
    for t in range(int(so_nam)):
        tong += chi_tieu * (1 + g) ** t / (1 + r) ** t
    return tong


def tinh(a):
    pv = gia_tri_hien_tai(a.chi_tieu_nam, a.so_nam, a.lam_phat, a.lai_suat_chiet_khau)
    nhu_cau_tv = pv + a.no_con_lai + a.quy_hoc_phi + a.chi_phi_khac
    da_co_tv = a.tai_san_san_co + a.bh_tu_vong_hien_co
    out = {
        "tu_vong_thuong_tat": {
            "quy_chi_tieu_gia_dinh": round(pv),
            "no_con_lai": round(a.no_con_lai),
            "quy_hoc_phi": round(a.quy_hoc_phi),
            "chi_phi_khac": round(a.chi_phi_khac),
            "tong_nhu_cau": round(nhu_cau_tv),
            "tai_san_san_co": round(a.tai_san_san_co),
            "bh_hien_co": round(a.bh_tu_vong_hien_co),
            "khoang_trong": round(max(nhu_cau_tv - da_co_tv, 0)),
            "du_thua": round(max(da_co_tv - nhu_cau_tv, 0)),
        },
        "gia_dinh": {
            "so_nam_bao_ve": a.so_nam,
            "lam_phat_pct": a.lam_phat,
            "lai_suat_chiet_khau_pct": a.lai_suat_chiet_khau,
        },
    }
    if a.chi_phi_dieu_tri or a.so_nam_nghi_benh:
        thu_nhap_mat = a.thu_nhap_nam * a.so_nam_nghi_benh
        nhu_cau_bhn = a.chi_phi_dieu_tri + thu_nhap_mat
        da_co_bhn = a.bh_benh_hiem_ngheo_hien_co + a.quy_du_phong_y_te
        out["benh_hiem_ngheo"] = {
            "chi_phi_dieu_tri": round(a.chi_phi_dieu_tri),
            "thu_nhap_mat": round(thu_nhap_mat),
            "tong_nhu_cau": round(nhu_cau_bhn),
            "bh_hien_co": round(a.bh_benh_hiem_ngheo_hien_co),
            "quy_du_phong_y_te": round(a.quy_du_phong_y_te),
            "khoang_trong": round(max(nhu_cau_bhn - da_co_bhn, 0)),
            "du_thua": round(max(da_co_bhn - nhu_cau_bhn, 0)),
        }
    if a.phi_du_kien:
        if not a.thu_nhap_nam:
            sys.exit("Cần --thu-nhap-nam để tính phí so với thu nhập.")
        pct = a.phi_du_kien / a.thu_nhap_nam * 100
        phi = {"phi_nam": round(a.phi_du_kien), "phi_tren_thu_nhap_pct": round(pct, 2)}
        if a.nguong_phi_pct is not None:
            phi["nguong_nguoi_dung_pct"] = a.nguong_phi_pct
            phi["vuot_nguong"] = pct > a.nguong_phi_pct
        out["phi_so_voi_thu_nhap"] = phi
    return out


def in_ket_qua(out):
    f = lambda v: f"{v:,.0f}đ".replace(",", ".")
    tv = out["tu_vong_thuong_tat"]
    gd = out["gia_dinh"]
    print("== 1. Rủi ro tử vong / thương tật toàn bộ vĩnh viễn ==")
    print(f"Quỹ chi tiêu gia đình ({gd['so_nam_bao_ve']} năm, lạm phát {gd['lam_phat_pct']}%, "
          f"chiết khấu {gd['lai_suat_chiet_khau_pct']}%): {f(tv['quy_chi_tieu_gia_dinh'])}")
    print(f"+ Nợ còn lại: {f(tv['no_con_lai'])}")
    print(f"+ Quỹ học phí: {f(tv['quy_hoc_phi'])}")
    print(f"+ Chi phí khác: {f(tv['chi_phi_khac'])}")
    print(f"= Tổng nhu cầu: {f(tv['tong_nhu_cau'])}")
    print(f"- Tài sản sẵn có: {f(tv['tai_san_san_co'])}")
    print(f"- Bảo hiểm đang có: {f(tv['bh_hien_co'])}")
    if tv["du_thua"]:
        print(f"=> Không có khoảng trống, dư {f(tv['du_thua'])}")
    else:
        print(f"=> KHOẢNG TRỐNG: {f(tv['khoang_trong'])}")
    if "benh_hiem_ngheo" in out:
        b = out["benh_hiem_ngheo"]
        print("\n== 2. Rủi ro bệnh hiểm nghèo ==")
        print(f"Chi phí điều trị: {f(b['chi_phi_dieu_tri'])}")
        print(f"+ Thu nhập mất khi nghỉ chữa bệnh: {f(b['thu_nhap_mat'])}")
        print(f"= Tổng nhu cầu: {f(b['tong_nhu_cau'])}")
        print(f"- Bảo hiểm đang có: {f(b['bh_hien_co'])}")
        print(f"- Quỹ dự phòng y tế: {f(b['quy_du_phong_y_te'])}")
        if b["du_thua"]:
            print(f"=> Không có khoảng trống, dư {f(b['du_thua'])}")
        else:
            print(f"=> KHOẢNG TRỐNG: {f(b['khoang_trong'])}")
    if "phi_so_voi_thu_nhap" in out:
        p = out["phi_so_voi_thu_nhap"]
        print("\n== 3. Phí dự kiến so với thu nhập ==")
        dong = f"Phí {f(p['phi_nam'])}/năm = {p['phi_tren_thu_nhap_pct']}% thu nhập"
        if "nguong_nguoi_dung_pct" in p:
            dong += f" (ngưỡng bạn đặt: {p['nguong_nguoi_dung_pct']}%"
            dong += ", VƯỢT NGƯỠNG)" if p["vuot_nguong"] else ", trong ngưỡng)"
        print(dong)
    print("\nLưu ý: kết quả chỉ đúng bằng các giả định đã nhập. Đây là ước tính tham khảo, "
          "không phải cam kết quyền lợi hay đề xuất sản phẩm.")


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Phân tích nhu cầu bảo vệ và khoảng trống tài chính (đơn vị: đồng)")
    p.add_argument("--mau", action="store_true", help="Chạy với bộ số liệu mẫu và in lệnh tương ứng")
    p.add_argument("--thu-nhap-nam", type=float, default=0, help="Thu nhập năm của người được bảo hiểm")
    p.add_argument("--chi-tieu-nam", type=float, default=0, help="Chi tiêu gia đình mỗi năm cần duy trì")
    p.add_argument("--so-nam", type=int, default=0, help="Số năm cần duy trì chi tiêu (ví dụ đến khi con tự lập)")
    p.add_argument("--lam-phat", type=float, default=0, help="%% tăng chi tiêu mỗi năm (mặc định 0)")
    p.add_argument("--lai-suat-chiet-khau", type=float, default=0, help="%% sinh lời của quỹ chưa dùng (mặc định 0)")
    p.add_argument("--no-con-lai", type=float, default=0, help="Tổng dư nợ cần trả hết")
    p.add_argument("--quy-hoc-phi", type=float, default=0, help="Tổng học phí dự kiến cho con")
    p.add_argument("--chi-phi-khac", type=float, default=0, help="Chi phí khác (hậu sự, phụng dưỡng cha mẹ...)")
    p.add_argument("--tai-san-san-co", type=float, default=0, help="Tiết kiệm, tài sản dễ chuyển thành tiền gia đình sẽ dùng")
    p.add_argument("--bh-tu-vong-hien-co", type=float, default=0, help="Số tiền bảo hiểm tử vong/TTTBVV đang có")
    p.add_argument("--chi-phi-dieu-tri", type=float, default=0, help="Chi phí điều trị bệnh hiểm nghèo ước tính")
    p.add_argument("--so-nam-nghi-benh", type=float, default=0, help="Số năm dự kiến không đi làm được khi điều trị")
    p.add_argument("--bh-benh-hiem-ngheo-hien-co", type=float, default=0, help="Quyền lợi bệnh hiểm nghèo đang có")
    p.add_argument("--quy-du-phong-y-te", type=float, default=0, help="Quỹ dự phòng dành cho y tế")
    p.add_argument("--phi-du-kien", type=float, default=0, help="Tổng phí bảo hiểm dự kiến mỗi năm")
    p.add_argument("--nguong-phi-pct", type=float, help="Ngưỡng %% phí/thu nhập do bạn hoặc khách tự đặt")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.mau:
        print("Lệnh mẫu: python khoang_trong.py " + " ".join(MAU) + "\n")
        a = p.parse_args(MAU + (["--json"] if a.json else []))
    if a.so_nam < 0 or a.chi_tieu_nam < 0:
        sys.exit("Số năm và chi tiêu không được âm.")
    if a.lai_suat_chiet_khau <= -100:
        sys.exit("Lãi suất chiết khấu phải lớn hơn -100%.")
    if not (a.chi_tieu_nam or a.no_con_lai or a.quy_hoc_phi or a.chi_phi_khac or a.chi_phi_dieu_tri):
        p.error("Chưa có nhu cầu nào. Nhập ít nhất --chi-tieu-nam và --so-nam, hoặc chạy --mau.")

    out = tinh(a)
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        in_ket_qua(out)


if __name__ == "__main__":
    main()

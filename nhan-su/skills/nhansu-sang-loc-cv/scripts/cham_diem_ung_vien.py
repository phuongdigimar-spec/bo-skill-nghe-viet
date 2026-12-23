#!/usr/bin/env python3
"""Chấm điểm ứng viên từ file CSV theo tiêu chí có trọng số. Chỉ dùng thư viện chuẩn.

Mỗi dòng CSV là một ứng viên (dùng mã, không dùng tên thật). Mỗi cột tiêu chí là điểm
người chấm đã cho theo thang (mặc định 0–5). Script quy đổi về thang 100 theo trọng số,
kiểm tra điều kiện bắt buộc, rồi xếp hạng. Kết quả chỉ để tham khảo, con người quyết định.

Ví dụ:
  python cham_diem_ung_vien.py                       # chạy thử với dữ liệu mẫu có sẵn
  python cham_diem_ung_vien.py --tao-mau ung_vien.csv
  python cham_diem_ung_vien.py ung_vien.csv \
      --tieu-chi "kinh_nghiem:30,chuyen_mon:30,giao_tiep:20,phu_hop_lich:20" \
      --bat-buoc "kinh_nghiem>=2" --top 5 --xuat ket_qua.csv
"""
import argparse
import csv
import io
import json
import re
import sys

# Cột không được dùng làm tiêu chí vì dễ dẫn tới phân biệt đối xử (xem nhansu-chong-thien-kien).
COT_CAM = {"gioi_tinh", "tuoi", "nam_sinh", "ngay_sinh", "que_quan", "hon_nhan", "tinh_trang_hon_nhan",
           "ton_giao", "dan_toc", "anh", "chieu_cao", "can_nang", "ngoai_hinh", "con_cai", "mang_thai"}

MAU = """ma_ung_vien,kinh_nghiem,chuyen_mon,giao_tiep,phu_hop_lich,gioi_tinh
UV-001,4,4,3,5,nu
UV-002,1,5,4,4,nam
UV-003,3,3,5,3,nam
UV-004,5,2,3,4,nu
UV-005,2,4,4,,nu
UV-006,3,5,2,5,nam
"""
TIEU_CHI_MAU = "kinh_nghiem:30,chuyen_mon:30,giao_tiep:20,phu_hop_lich:20"
BAT_BUOC_MAU = "kinh_nghiem>=2"


def doc_tieu_chi(chuoi):
    tc = {}
    for phan in chuoi.split(","):
        ten, _, w = phan.strip().partition(":")
        if not ten or not w:
            sys.exit(f"Tiêu chí sai dạng: '{phan}'. Dạng đúng: ten_cot:trong_so")
        if ten.lower() in COT_CAM:
            sys.exit(f"Không dùng '{ten}' làm tiêu chí: thông tin này không phản ánh năng lực làm việc.")
        tc[ten] = float(w)
    if sum(tc.values()) <= 0:
        sys.exit("Tổng trọng số phải lớn hơn 0.")
    return tc


def doc_bat_buoc(chuoi):
    dk = []
    for phan in filter(None, (p.strip() for p in (chuoi or "").split(","))):
        m = re.fullmatch(r"(\w+)\s*(>=|<=|>|<|=)\s*([\d.]+)", phan)
        if not m:
            sys.exit(f"Điều kiện bắt buộc sai dạng: '{phan}'. Ví dụ: kinh_nghiem>=2")
        dk.append((m.group(1), m.group(2), float(m.group(3))))
    return dk


def so(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None


def dat(gia_tri, op, nguong):
    if gia_tri is None:
        return False
    return {">=": gia_tri >= nguong, "<=": gia_tri <= nguong, ">": gia_tri > nguong,
            "<": gia_tri < nguong, "=": gia_tri == nguong}[op]


def cham(dong_list, tc, dk, thang, cot_ma):
    tong_w = sum(tc.values())
    kq = []
    for d in dong_list:
        thieu, diem = [], 0.0
        for ten, w in tc.items():
            v = so(d.get(ten))
            if v is None:
                thieu.append(ten)
                v = 0
            v = max(0.0, min(v, thang))
            diem += w * v / thang
        khong_dat = [f"{c}{op}{n:g}" for c, op, n in dk if not dat(so(d.get(c)), op, n)]
        kq.append({"ma": d.get(cot_ma, "?"), "diem": round(diem / tong_w * 100, 1),
                   "dat_bat_buoc": not khong_dat, "khong_dat": khong_dat, "thieu_du_lieu": thieu})
    kq.sort(key=lambda r: (r["dat_bat_buoc"], r["diem"]), reverse=True)
    for i, r in enumerate(kq, 1):
        r["hang"] = i
    return kq


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Chấm điểm ứng viên theo tiêu chí có trọng số")
    p.add_argument("csv", nargs="?", help="File CSV ứng viên (bỏ trống để chạy dữ liệu mẫu)")
    p.add_argument("--tieu-chi", help="ten_cot:trong_so, cách nhau dấu phẩy")
    p.add_argument("--bat-buoc", help="Điều kiện loại, ví dụ 'kinh_nghiem>=2,chuyen_mon>=3'")
    p.add_argument("--thang-diem", type=float, default=5, help="Điểm tối đa mỗi tiêu chí (mặc định 5)")
    p.add_argument("--cot-ma", default="ma_ung_vien", help="Tên cột mã ứng viên")
    p.add_argument("--top", type=int, default=0, help="Chỉ in N người đứng đầu")
    p.add_argument("--xuat", help="Ghi kết quả ra file CSV")
    p.add_argument("--tao-mau", metavar="DUONG_DAN", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8-sig", newline="") as f:
            f.write(MAU)
        print(f"Đã tạo file mẫu: {a.tao_mau}")
        return

    if a.csv:
        with open(a.csv, encoding="utf-8-sig", newline="") as f:
            dong_list = list(csv.DictReader(f))
        tieu_chi, bat_buoc = a.tieu_chi, a.bat_buoc
        if not tieu_chi:
            sys.exit("Cần --tieu-chi khi dùng file của bạn.")
    else:
        if not a.json:
            print("(Chạy thử với dữ liệu mẫu có sẵn)\n")
        dong_list = list(csv.DictReader(io.StringIO(MAU)))
        tieu_chi, bat_buoc = a.tieu_chi or TIEU_CHI_MAU, a.bat_buoc or BAT_BUOC_MAU

    if not dong_list:
        sys.exit("File không có dòng dữ liệu nào.")
    tc, dk = doc_tieu_chi(tieu_chi), doc_bat_buoc(bat_buoc)
    cot = set(dong_list[0].keys())
    thieu_cot = [c for c in list(tc) + [c for c, _, _ in dk] if c not in cot]
    if thieu_cot:
        sys.exit(f"File thiếu cột: {', '.join(sorted(set(thieu_cot)))}")
    bo_qua = sorted(c for c in cot if c.lower() in COT_CAM)

    kq = cham(dong_list, tc, dk, a.thang_diem, a.cot_ma)
    hien = kq[:a.top] if a.top else kq

    if a.xuat:
        with open(a.xuat, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["hang", "ma_ung_vien", "diem_100", "dat_bat_buoc", "khong_dat", "thieu_du_lieu"])
            for r in kq:
                w.writerow([r["hang"], r["ma"], r["diem"], "co" if r["dat_bat_buoc"] else "khong",
                            ";".join(r["khong_dat"]), ";".join(r["thieu_du_lieu"])])

    if a.json:
        print(json.dumps({"tieu_chi": tc, "bat_buoc": bat_buoc, "cot_bo_qua": bo_qua, "ket_qua": hien},
                         ensure_ascii=False, indent=2))
        return
    print("Tiêu chí:", ", ".join(f"{k} {v:g}" for k, v in tc.items()), f"| thang {a.thang_diem:g}")
    if dk:
        print("Bắt buộc:", bat_buoc)
    if bo_qua:
        print("Đã bỏ qua cột nhạy cảm, không dùng để chấm:", ", ".join(bo_qua))
    print(f"\n{'Hạng':<5}{'Mã':<10}{'Điểm/100':>9}  Ghi chú")
    for r in hien:
        ghi = []
        if not r["dat_bat_buoc"]:
            ghi.append("không đạt " + ", ".join(r["khong_dat"]))
        if r["thieu_du_lieu"]:
            ghi.append("thiếu điểm " + ", ".join(r["thieu_du_lieu"]) + " (tính 0)")
        print(f"{r['hang']:<5}{r['ma']:<10}{r['diem']:>9}  {'; '.join(ghi) or 'đạt'}")
    diem_list = [r["diem"] for r in kq if r["dat_bat_buoc"]]
    trung = {d for d in diem_list if diem_list.count(d) > 1}
    if trung:
        print("\nCó ứng viên bằng điểm:", ", ".join(f"{d:g}" for d in sorted(trung)), "→ xem kỹ hồ sơ.")
    if a.xuat:
        print(f"\nĐã ghi kết quả: {a.xuat}")
    print("\nĐiểm chỉ để tham khảo. Người phụ trách xem lại hồ sơ và quyết định ai được mời phỏng vấn.")


if __name__ == "__main__":
    main()

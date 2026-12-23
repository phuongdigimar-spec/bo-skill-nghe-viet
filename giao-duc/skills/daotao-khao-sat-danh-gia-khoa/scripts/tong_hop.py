#!/usr/bin/env python3
"""Tổng hợp bảng điểm và khảo sát sau khóa học từ file CSV. Chỉ dùng thư viện chuẩn.

Ví dụ:
  python tong_hop.py --tao-mau ./mau
  python tong_hop.py --diem ./mau/diem_mau.csv --cot diem --nhom lop
  python tong_hop.py --khao-sat ./mau/khao_sat_mau.csv --nhom khoa
"""
import argparse
import csv
import json
import os
import random
import statistics
import sys

NHOM_TOI_THIEU = 5  # Nhóm nhỏ hơn thì không tách báo cáo, tránh suy ra người trả lời.


def doc_csv(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def so(v):
    try:
        return float(str(v).replace(",", ".").strip())
    except ValueError:
        return None


def thong_ke(ds):
    if not ds:
        return {"n": 0}
    return {"n": len(ds), "tb": round(statistics.mean(ds), 2), "trung_vi": round(statistics.median(ds), 2),
            "do_lech_chuan": round(statistics.stdev(ds), 2) if len(ds) > 1 else 0.0,
            "thap_nhat": min(ds), "cao_nhat": max(ds)}


def phan_loai(diem, nguong, nhan):
    for muc, ten in zip(nguong, nhan):
        if diem >= muc:
            return ten
    return nhan[-1]


def tong_hop_diem(hang, cot, cot_ma, cot_nhom, nguong, nhan):
    ds, loai, can_ho_tro, bo_qua = [], {t: 0 for t in nhan}, [], 0
    for h in hang:
        d = so(h.get(cot, ""))
        if d is None:
            bo_qua += 1
            continue
        ds.append(d)
        t = phan_loai(d, nguong, nhan)
        loai[t] += 1
        if t == nhan[-1]:
            can_ho_tro.append(h.get(cot_ma, "?"))
    out = {"tong_the": thong_ke(ds), "bo_qua_dong_khong_hop_le": bo_qua,
           "phan_loai": {t: {"so_luong": c, "ty_le_pct": round(c / len(ds) * 100, 1) if ds else 0}
                         for t, c in loai.items()},
           "ma_can_ho_tro": can_ho_tro}
    if cot_nhom:
        nhom = {}
        for h in hang:
            d = so(h.get(cot, ""))
            if d is not None:
                nhom.setdefault(h.get(cot_nhom, "?"), []).append(d)
        out["theo_nhom"] = {k: thong_ke(v) for k, v in sorted(nhom.items())}
    return out


def tong_hop_cau(ds):
    r = thong_ke(ds)
    if ds:
        r["hai_long_4_5_pct"] = round(sum(1 for x in ds if x >= 4) / len(ds) * 100, 1)
        r["chua_hai_long_1_2_pct"] = round(sum(1 for x in ds if x <= 2) / len(ds) * 100, 1)
    return r


def tinh_nps(ds):
    if not ds:
        return None
    ung_ho = sum(1 for x in ds if x >= 9) / len(ds) * 100
    phan_doi = sum(1 for x in ds if x <= 6) / len(ds) * 100
    return {"n": len(ds), "ung_ho_pct": round(ung_ho, 1), "phan_doi_pct": round(phan_doi, 1),
            "nps": round(ung_ho - phan_doi, 1)}


def tong_hop_khao_sat(hang, cot_nps, cot_nhom):
    cot_likert, cot_chu = [], []
    for c in (hang[0].keys() if hang else []):
        if c in (cot_nps, cot_nhom):
            continue
        gia_tri = [so(h[c]) for h in hang if str(h.get(c, "")).strip()]
        if gia_tri and all(v is not None and 1 <= v <= 5 for v in gia_tri):
            cot_likert.append(c)
        elif gia_tri:
            cot_chu.append(c)
    out = {"so_phieu": len(hang), "cau_thang_1_5": {}, "cau_mo": {}}
    for c in cot_likert:
        out["cau_thang_1_5"][c] = tong_hop_cau([so(h[c]) for h in hang if so(h.get(c, "")) is not None])
    for c in cot_chu:
        out["cau_mo"][c] = {"so_tra_loi": sum(1 for h in hang if str(h.get(c, "")).strip())}
    if cot_nps and hang and cot_nps in hang[0]:
        out["nps"] = tinh_nps([so(h[cot_nps]) for h in hang if so(h.get(cot_nps, "")) is not None])
    xep = sorted(out["cau_thang_1_5"].items(), key=lambda kv: kv[1].get("tb", 0))
    out["cau_diem_thap_nhat"] = [k for k, _ in xep[:3]]
    if cot_nhom:
        nhom = {}
        for h in hang:
            nhom.setdefault(h.get(cot_nhom, "?"), []).append(h)
        out["theo_nhom"] = {}
        for k, ds in sorted(nhom.items()):
            if len(ds) < NHOM_TOI_THIEU:
                out["theo_nhom"][k] = f"ẩn (chỉ {len(ds)} phiếu, dưới {NHOM_TOI_THIEU})"
                continue
            out["theo_nhom"][k] = {c: tong_hop_cau([so(h[c]) for h in ds if so(h.get(c, "")) is not None])["tb"]
                                   for c in cot_likert}
    return out


def tao_mau(thu_muc):
    os.makedirs(thu_muc, exist_ok=True)
    rd = random.Random(7)
    p1 = os.path.join(thu_muc, "diem_mau.csv")
    with open(p1, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ma", "lop", "diem"])
        for i in range(1, 31):
            w.writerow([f"HV{i:02d}", "A" if i <= 15 else "B", round(min(10, max(2, rd.gauss(6.8, 1.6))), 1)])
    p2 = os.path.join(thu_muc, "khao_sat_mau.csv")
    y_kien = ["Ví dụ thực tế dễ hiểu", "Video hơi dài", "", "Muốn thêm bài tập", "", "Hỗ trợ nhanh"]
    with open(p2, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["khoa", "noi_dung_huu_ich", "giang_vien_de_hieu", "thoi_luong_hop_ly", "ho_tro_hoc_vien",
                    "nps", "gop_y"])
        for i in range(24):
            khoa = "K1" if i < 20 else "K2"
            w.writerow([khoa, rd.choice([3, 4, 4, 5, 5]), rd.choice([4, 4, 5, 5, 5]), rd.choice([2, 3, 3, 4, 5]),
                        rd.choice([3, 4, 4, 5]), rd.choice([5, 7, 8, 9, 9, 10]), rd.choice(y_kien)])
    return p1, p2


def in_dep(out, kieu):
    if kieu == "diem":
        t = out["tong_the"]
        print(f"Số bài: {t['n']} | TB {t.get('tb')} | Trung vị {t.get('trung_vi')} | "
              f"Độ lệch chuẩn {t.get('do_lech_chuan')} | Thấp {t.get('thap_nhat')} | Cao {t.get('cao_nhat')}")
        if out["bo_qua_dong_khong_hop_le"]:
            print(f"Bỏ qua {out['bo_qua_dong_khong_hop_le']} dòng không có điểm hợp lệ")
        print("Phân loại:")
        for ten, v in out["phan_loai"].items():
            print(f"  {ten}: {v['so_luong']} ({v['ty_le_pct']}%)")
        print("Mã cần hỗ trợ thêm:", ", ".join(out["ma_can_ho_tro"]) or "không có")
        for k, v in out.get("theo_nhom", {}).items():
            print(f"  Nhóm {k}: n={v['n']}, TB {v.get('tb')}, trung vị {v.get('trung_vi')}")
        return
    print(f"Số phiếu: {out['so_phieu']}")
    for c, v in out["cau_thang_1_5"].items():
        print(f"  {c}: TB {v['tb']} | hài lòng (4-5) {v['hai_long_4_5_pct']}% | chưa hài lòng (1-2) "
              f"{v['chua_hai_long_1_2_pct']}%")
    if out.get("nps"):
        n = out["nps"]
        print(f"NPS: {n['nps']} (ủng hộ {n['ung_ho_pct']}%, phản đối {n['phan_doi_pct']}%, n={n['n']})")
    print("Câu điểm thấp nhất (ưu tiên cải thiện):", ", ".join(out["cau_diem_thap_nhat"]))
    for c, v in out["cau_mo"].items():
        print(f"Câu mở '{c}': {v['so_tra_loi']} ý kiến (đọc và nhóm chủ đề riêng)")
    for k, v in out.get("theo_nhom", {}).items():
        print(f"  Nhóm {k}: {v}")


def main():
    # Console Windows mặc định không in được tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tổng hợp điểm và khảo sát khóa học từ CSV")
    p.add_argument("--tao-mau", metavar="THU_MUC", help="Tạo 2 file CSV mẫu vào thư mục này")
    p.add_argument("--diem", help="File CSV bảng điểm")
    p.add_argument("--cot", default="diem", help="Tên cột điểm (mặc định: diem)")
    p.add_argument("--cot-ma", default="ma", help="Cột mã người học (mặc định: ma). Nên dùng mã, không dùng tên")
    p.add_argument("--nguong", default="8,6.5,5", help="Ngưỡng phân loại giảm dần, thang 10 (mặc định 8,6.5,5)")
    p.add_argument("--nhan", default="Tốt,Khá,Đạt,Chưa đạt", help="Nhãn các mức, nhiều hơn ngưỡng 1 nhãn")
    p.add_argument("--khao-sat", help="File CSV khảo sát (câu thang 1-5 tự nhận diện)")
    p.add_argument("--cot-nps", default="nps", help="Cột điểm giới thiệu 0-10 (mặc định: nps)")
    p.add_argument("--nhom", help="Cột để tách theo nhóm (lớp, khóa, giảng viên)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        for duong in tao_mau(a.tao_mau):
            print("Đã tạo:", duong)
        return
    if not a.diem and not a.khao_sat:
        p.error("Cần --diem hoặc --khao-sat (hoặc --tao-mau để tạo dữ liệu mẫu)")
    nguong = [float(x) for x in a.nguong.split(",")]
    nhan = [x.strip() for x in a.nhan.split(",")]
    if len(nhan) != len(nguong) + 1:
        sys.exit("Số nhãn phải nhiều hơn số ngưỡng đúng 1.")
    ket_qua = {}
    if a.diem:
        ket_qua["diem"] = tong_hop_diem(doc_csv(a.diem), a.cot, a.cot_ma, a.nhom, nguong, nhan)
    if a.khao_sat:
        ket_qua["khao_sat"] = tong_hop_khao_sat(doc_csv(a.khao_sat), a.cot_nps, a.nhom)
    if a.json:
        print(json.dumps(ket_qua, ensure_ascii=False, indent=2))
        return
    for kieu, out in ket_qua.items():
        print(f"===== {'BẢNG ĐIỂM' if kieu == 'diem' else 'KHẢO SÁT'} =====")
        in_dep(out, kieu)


if __name__ == "__main__":
    main()

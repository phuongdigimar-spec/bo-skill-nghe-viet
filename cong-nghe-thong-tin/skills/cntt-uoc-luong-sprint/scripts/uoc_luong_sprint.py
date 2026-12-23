#!/usr/bin/env python3
"""Ước lượng sprint từ velocity lịch sử. Chỉ dùng thư viện chuẩn.

Ví dụ:
  python uoc_luong_sprint.py --velocity 21,18,24,20,17 --backlog 120
  python uoc_luong_sprint.py --velocity 21,18,24,20,17 --nguoi 5 --ngay-sprint 10 --ngay-nghi 6 --csv backlog.csv
  python uoc_luong_sprint.py --tao-mau backlog_mau.csv

File CSV backlog cần các cột: ma, ten, diem, uu_tien (số nhỏ = ưu tiên cao).
"""
import argparse
import csv
import json
import math
import statistics
import sys

MAU = [
    ("ST-101", "Đăng nhập bằng email", 5, 1),
    ("ST-102", "Quên mật khẩu", 3, 1),
    ("ST-103", "Danh sách đơn hàng", 8, 2),
    ("ST-104", "Lọc đơn theo trạng thái", 3, 2),
    ("ST-105", "Xuất đơn ra Excel", 5, 3),
    ("ST-106", "Thông báo đơn mới", 8, 3),
    ("ST-107", "Phân quyền quản trị", 13, 4),
]


def tao_mau(duong_dan):
    with open(duong_dan, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["ma", "ten", "diem", "uu_tien"])
        w.writerows(MAU)
    print(f"Đã tạo file mẫu: {duong_dan} ({len(MAU)} story, tổng {sum(r[2] for r in MAU)} điểm)")


def doc_backlog(duong_dan):
    items = []
    with open(duong_dan, newline="", encoding="utf-8-sig") as f:
        for i, r in enumerate(csv.DictReader(f)):
            try:
                diem = float(r["diem"])
            except (KeyError, ValueError):
                print(f"Bỏ qua dòng {i + 2}: thiếu hoặc sai cột 'diem'", file=sys.stderr)
                continue
            uu_tien = float(r.get("uu_tien") or 99)
            items.append({"ma": r.get("ma", ""), "ten": r.get("ten", ""), "diem": diem,
                          "uu_tien": uu_tien, "thu_tu": i})
    return items


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Ước lượng năng lực sprint và số sprint còn lại từ velocity lịch sử")
    p.add_argument("--velocity", help="Điểm hoàn thành của các sprint gần nhất, cách nhau dấu phẩy, ví dụ 21,18,24")
    p.add_argument("--backlog", type=float, help="Tổng điểm backlog còn lại (bỏ qua nếu dùng --csv)")
    p.add_argument("--csv", help="File CSV backlog: ma, ten, diem, uu_tien")
    p.add_argument("--nguoi", type=int, help="Số người trong team sprint tới")
    p.add_argument("--ngay-sprint", type=float, help="Số ngày làm việc của một sprint")
    p.add_argument("--ngay-nghi", type=float, default=0, help="Tổng ngày-người nghỉ trong sprint tới (phép, lễ, họp dài)")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV backlog mẫu rồi thoát")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not a.velocity:
        p.error("cần --velocity (hoặc --tao-mau)")
    try:
        v = [float(x) for x in a.velocity.split(",") if x.strip()]
    except ValueError:
        p.error("--velocity phải là các số cách nhau dấu phẩy")
    if not v or min(v) <= 0:
        p.error("--velocity cần ít nhất một số dương")

    he_so = 1.0
    if a.nguoi and a.ngay_sprint:
        tong = a.nguoi * a.ngay_sprint
        he_so = max(0.0, (tong - a.ngay_nghi) / tong)

    tb = statistics.mean(v)
    out = {"so_sprint_lich_su": len(v), "velocity_tb": round(tb, 2),
           "velocity_trung_vi": round(statistics.median(v), 2),
           "velocity_min": min(v), "velocity_max": max(v),
           "do_lech_chuan": round(statistics.stdev(v), 2) if len(v) > 1 else None,
           "he_so_nang_luc": round(he_so, 3),
           "nang_luc_sprint_toi": {"thap": round(min(v) * he_so, 1), "tb": round(tb * he_so, 1),
                                   "cao": round(max(v) * he_so, 1)}}
    if len(v) < 3:
        out["canh_bao"] = "Ít hơn 3 sprint lịch sử: độ tin cậy thấp."

    items = doc_backlog(a.csv) if a.csv else []
    backlog = sum(i["diem"] for i in items) if items else a.backlog
    if backlog:
        out["backlog_con_lai"] = backlog
        # Chia cho giá trị chưa làm tròn, tránh sai lệch ở ranh giới (ví dụ 45 / 14,96 = 3,008 → 4 sprint)
        thap, tb_dc, cao = min(v) * he_so, tb * he_so, max(v) * he_so
        if thap > 0:
            out["so_sprint_can"] = {"lac_quan": math.ceil(backlog / cao),
                                    "kha_di": math.ceil(backlog / tb_dc),
                                    "bi_quan": math.ceil(backlog / thap)}
    if items:
        muc_tieu = math.floor(tb * he_so)
        chon, tong_diem = [], 0
        for it in sorted(items, key=lambda x: (x["uu_tien"], x["thu_tu"])):
            if tong_diem + it["diem"] > muc_tieu:
                break  # dừng ở story đầu tiên không vừa, để giữ đúng thứ tự ưu tiên
            chon.append(it["ma"])
            tong_diem += it["diem"]
        out["de_xuat_sprint_toi"] = {"muc_tieu_diem": muc_tieu, "tong_diem": tong_diem, "story": chon}

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    print(f"Velocity {len(v)} sprint: TB {out['velocity_tb']} | trung vị {out['velocity_trung_vi']} | "
          f"min {out['velocity_min']:g} | max {out['velocity_max']:g} | độ lệch chuẩn {out['do_lech_chuan']}")
    print(f"Hệ số năng lực sprint tới: {out['he_so_nang_luc']}")
    nl = out["nang_luc_sprint_toi"]
    print(f"Năng lực sprint tới (điểm): thấp {nl['thap']} | TB {nl['tb']} | cao {nl['cao']}")
    if "canh_bao" in out:
        print("Cảnh báo:", out["canh_bao"])
    if "so_sprint_can" in out:
        s = out["so_sprint_can"]
        print(f"Backlog {backlog:g} điểm cần: lạc quan {s['lac_quan']} | khả dĩ {s['kha_di']} | bi quan {s['bi_quan']} sprint")
    if "de_xuat_sprint_toi" in out:
        d = out["de_xuat_sprint_toi"]
        print(f"Đề xuất sprint tới (mục tiêu {d['muc_tieu_diem']} điểm): {', '.join(d['story']) or '(trống)'} "
              f"= {d['tong_diem']:g} điểm")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Quét file log văn bản, gom các lỗi lặp lại thành nhóm. Chỉ dùng thư viện chuẩn.

Mỗi dòng lỗi được "chuẩn hóa": số, UUID, mã hex, email, IP, số điện thoại, chuỗi trong nháy
được thay bằng ký hiệu, để các lỗi cùng loại gộp chung một nhóm. Ví dụ đầu ra đã che
dữ liệu cá nhân, có thể dán vào ticket.

Ví dụ:
  python quet_log.py --tao-mau app_mau.log
  python quet_log.py app_mau.log
  python quet_log.py app1.log app2.log --muc "ERROR|FATAL|CRITICAL" --top 5 --json
"""
import argparse
import json
import re
import sys
from collections import OrderedDict

RE_THOI_GIAN = re.compile(r"(\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2})")
THAY_THE = [
    (re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"), "<email>"),
    (re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"), "<uuid>"),
    (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?\b"), "<ip>"),
    (re.compile(r"(?<!\d)(?:\+?84|0)\d{9,10}(?!\d)"), "<sdt>"),
    (re.compile(r"\b0x[0-9a-fA-F]+\b"), "<hex>"),
    (re.compile(r"'[^']*'|\"[^\"]*\""), "<chuoi>"),
    (re.compile(r"\b\d+(?:\.\d+)?\b"), "<so>"),
]

MAU_LOG = """2026-11-03 08:00:01 INFO  Server started on port 8080
2026-11-03 08:01:12 ERROR OrderService: Timeout after 30000 ms calling payment gateway 10.0.3.15:443
2026-11-03 08:01:15 WARN  Slow query took 2300 ms
2026-11-03 08:02:40 ERROR UserService: User not found id=1842
2026-11-03 08:03:05 ERROR OrderService: Timeout after 30000 ms calling payment gateway 10.0.3.16:443
2026-11-03 08:05:22 ERROR MailService: Failed to send to nguyen.van.a@example.com: 'mailbox full'
2026-11-03 08:06:30 ERROR UserService: User not found id=77
2026-11-03 08:07:00 INFO  Health check OK
2026-11-03 08:09:10 ERROR OrderService: Timeout after 30000 ms calling payment gateway 10.0.3.15:443
2026-11-03 08:10:45 FATAL DB: Connection pool exhausted (max=50)
2026-11-03 08:11:02 ERROR UserService: User not found id=903
2026-11-03 08:12:30 ERROR SmsService: Invalid phone 0912345678 request 3f2a9c1e-1b2d-4c3e-9f10-aa22bb33cc44
2026-11-03 08:15:00 ERROR OrderService: Timeout after 30000 ms calling payment gateway 10.0.3.15:443
"""


def chuan_hoa(dong):
    s = RE_THOI_GIAN.sub("", dong, count=1).strip()
    for re_, ky_hieu in THAY_THE:
        s = re_.sub(ky_hieu, s)
    return re.sub(r"\s+", " ", s)


def quet(cac_file, muc):
    re_muc = re.compile(rf"\b(?:{muc})\b", re.IGNORECASE)
    nhom = OrderedDict()
    tong_dong = tong_loi = 0
    for duong_dan in cac_file:
        with open(duong_dan, encoding="utf-8", errors="replace") as f:
            for so_dong, dong in enumerate(f, 1):
                tong_dong += 1
                if not re_muc.search(dong):
                    continue
                tong_loi += 1
                khoa = chuan_hoa(dong.rstrip("\n"))
                m = RE_THOI_GIAN.search(dong)
                tg = m.group(1) if m else None
                g = nhom.setdefault(khoa, {"mau": khoa, "so_lan": 0, "dau_tien": tg, "cuoi_cung": tg,
                                           "vi_tri_dau": f"{duong_dan}:{so_dong}"})
                g["so_lan"] += 1
                if tg:
                    g["dau_tien"] = min(filter(None, [g["dau_tien"], tg]))
                    g["cuoi_cung"] = max(filter(None, [g["cuoi_cung"], tg]))
    ds = sorted(nhom.values(), key=lambda g: -g["so_lan"])
    return {"tong_dong": tong_dong, "tong_dong_loi": tong_loi, "so_nhom": len(ds), "nhom": ds}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Gom lỗi lặp lại trong file log văn bản (đã che dữ liệu cá nhân)")
    p.add_argument("files", nargs="*", help="Một hoặc nhiều file log")
    p.add_argument("--muc", default="ERROR|FATAL|CRITICAL|EXCEPTION",
                   help="Biểu thức các mức cần bắt, mặc định ERROR|FATAL|CRITICAL|EXCEPTION")
    p.add_argument("--top", type=int, default=10, help="Số nhóm hiển thị (mặc định 10)")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file log mẫu rồi thoát")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8") as f:
            f.write(MAU_LOG)
        print(f"Đã tạo file log mẫu: {a.tao_mau}")
        return
    if not a.files:
        p.error("cần ít nhất một file log (hoặc --tao-mau)")

    kq = quet(a.files, a.muc)
    kq["nhom"] = kq["nhom"][: a.top]
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
        return
    print(f"Đã đọc {kq['tong_dong']} dòng, {kq['tong_dong_loi']} dòng lỗi, {kq['so_nhom']} nhóm lỗi khác nhau.")
    print(f"Top {len(kq['nhom'])} nhóm (nhiều nhất trước):")
    for i, g in enumerate(kq["nhom"], 1):
        ty_le = g["so_lan"] / kq["tong_dong_loi"] * 100
        print(f"{i:>2}. [{g['so_lan']} lần, {ty_le:.0f}%] {g['mau']}")
        print(f"    lần đầu {g['dau_tien'] or '?'} | lần cuối {g['cuoi_cung'] or '?'} | thấy đầu tiên ở {g['vi_tri_dau']}")


if __name__ == "__main__":
    main()

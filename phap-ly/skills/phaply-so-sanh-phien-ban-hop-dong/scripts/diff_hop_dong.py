#!/usr/bin/env python3
"""So sánh 2 phiên bản hợp đồng dạng văn bản (.txt, .md). Chỉ dùng thư viện chuẩn.

Ví dụ:
  python diff_hop_dong.py --tao-mau ./mau            # tạo 2 file mẫu ban_cu.txt, ban_moi.txt
  python diff_hop_dong.py mau/ban_cu.txt mau/ban_moi.txt
  python diff_hop_dong.py ban_cu.txt ban_moi.txt --html so_sanh.html
  python diff_hop_dong.py ban_cu.txt ban_moi.txt --json

File .docx/.pdf: lưu ra .txt trước (Save As Plain Text) rồi so sánh.
"""
import argparse
import difflib
import json
import os
import re
import sys

MAU_CU = """HỢP ĐỒNG CUNG CẤP DỊCH VỤ
Điều 1. Đối tượng
Bên B cung cấp dịch vụ vệ sinh văn phòng cho Bên A theo phụ lục 01.
Điều 2. Giá trị và thanh toán
Giá trị hợp đồng là 120.000.000 đồng, đã bao gồm thuế.
Bên A thanh toán trong vòng 15 ngày kể từ ngày nhận hóa đơn hợp lệ.
Điều 3. Vi phạm
Bên vi phạm chịu phạt 5% giá trị phần nghĩa vụ bị vi phạm.
Điều 4. Chấm dứt
Mỗi bên có quyền đơn phương chấm dứt với điều kiện báo trước 30 ngày.
Điều 5. Giải quyết tranh chấp
Tranh chấp được giải quyết tại Tòa án có thẩm quyền nơi Bên A đặt trụ sở.
"""

MAU_MOI = """HỢP ĐỒNG CUNG CẤP DỊCH VỤ
Điều 1. Đối tượng
Bên B cung cấp dịch vụ vệ sinh văn phòng cho Bên A theo phụ lục 01.
Điều 2. Giá trị và thanh toán
Giá trị hợp đồng là 120.000.000 đồng, chưa bao gồm thuế.
Bên A thanh toán trong vòng 7 ngày kể từ ngày nhận hóa đơn.
Điều 3. Vi phạm
Bên vi phạm chịu phạt 8% giá trị hợp đồng.
Điều 4. Chấm dứt
Bên B có quyền đơn phương chấm dứt với điều kiện báo trước 30 ngày.
Điều 5. Giải quyết tranh chấp
Tranh chấp được giải quyết tại Tòa án có thẩm quyền nơi Bên B đặt trụ sở.
Điều 6. Gia hạn
Hợp đồng tự động gia hạn 12 tháng nếu không bên nào thông báo chấm dứt.
"""

DIEU_RE = re.compile(r"^\s*(Điều\s+\d+[a-zA-Z]?)\b", re.IGNORECASE)
SO_RE = re.compile(r"\d+(?:[.,]\d+)*\s*%?")


def doc(path):
    with open(path, encoding="utf-8-sig") as f:
        return [d.rstrip() for d in f.read().splitlines() if d.strip()]


def tim_dieu(dong_list, idx):
    """Điều gần nhất phía trên dòng idx."""
    for i in range(min(idx, len(dong_list) - 1), -1, -1):
        m = DIEU_RE.match(dong_list[i])
        if m:
            return m.group(1)
    return "(đầu văn bản)"


def so_sanh(cu, moi):
    sm = difflib.SequenceMatcher(None, cu, moi, autojunk=False)
    ket_qua = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        # Tách một khối thay đổi thành từng Điều, để Điều mới thêm không dính vào Điều trước.
        nhom = {}
        for k in range(i1, i2):
            nhom.setdefault(tim_dieu(cu, k), ([], []))[0].append(cu[k])
        for k in range(j1, j2):
            nhom.setdefault(tim_dieu(moi, k), ([], []))[1].append(moi[k])
        for dieu, (a, b) in nhom.items():
            loai = "SỬA" if a and b else ("XÓA" if a else "THÊM")
            so_doi = sorted(set(SO_RE.findall(" ".join(a))) ^ set(SO_RE.findall(" ".join(b))))
            ket_qua.append({"loai": loai, "dieu": dieu, "cu": a, "moi": b,
                            "so_thay_doi": [x.strip() for x in so_doi]})
    ty_le = round(sm.ratio() * 100, 1)
    return ket_qua, ty_le


def tao_mau(thu_muc):
    os.makedirs(thu_muc, exist_ok=True)
    for ten, nd in (("ban_cu.txt", MAU_CU), ("ban_moi.txt", MAU_MOI)):
        with open(os.path.join(thu_muc, ten), "w", encoding="utf-8") as f:
            f.write(nd)
    print(f"Đã tạo {thu_muc}/ban_cu.txt và {thu_muc}/ban_moi.txt")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="So sánh 2 phiên bản hợp đồng dạng văn bản, liệt kê thay đổi theo Điều")
    p.add_argument("ban_cu", nargs="?", help="File phiên bản cũ (.txt, UTF-8)")
    p.add_argument("ban_moi", nargs="?", help="File phiên bản mới (.txt, UTF-8)")
    p.add_argument("--tao-mau", metavar="THU_MUC", help="Tạo 2 file hợp đồng mẫu để thử")
    p.add_argument("--html", metavar="FILE", help="Xuất bảng so sánh song song ra file HTML")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not (a.ban_cu and a.ban_moi):
        p.error("cần 2 file ban_cu và ban_moi, hoặc dùng --tao-mau")
    cu, moi = doc(a.ban_cu), doc(a.ban_moi)
    ket_qua, ty_le = so_sanh(cu, moi)

    if a.html:
        html = difflib.HtmlDiff(wrapcolumn=70).make_file(cu, moi, a.ban_cu, a.ban_moi, context=True, numlines=1)
        with open(a.html, "w", encoding="utf-8") as f:
            f.write(html)
    if a.json:
        print(json.dumps({"giong_nhau_pct": ty_le, "so_thay_doi": len(ket_qua), "thay_doi": ket_qua},
                         ensure_ascii=False, indent=2))
        return

    print(f"Mức giống nhau: {ty_le}% | Số chỗ thay đổi: {len(ket_qua)}")
    if a.html:
        print(f"Đã xuất bảng song song: {a.html}")
    for k, r in enumerate(ket_qua, 1):
        print(f"\n[{k}] {r['loai']} | {r['dieu']}")
        for d in r["cu"]:
            print(f"   - {d}")
        for d in r["moi"]:
            print(f"   + {d}")
        if r["so_thay_doi"]:
            print(f"   ! Số/tỷ lệ khác nhau: {', '.join(r['so_thay_doi'])}")
    if not ket_qua:
        print("Hai phiên bản giống hệt nhau (bỏ qua dòng trống).")


if __name__ == "__main__":
    main()

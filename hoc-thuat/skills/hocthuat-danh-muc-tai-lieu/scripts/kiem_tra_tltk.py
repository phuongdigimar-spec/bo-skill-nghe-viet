#!/usr/bin/env python3
"""Kiểm tra hình thức danh mục tài liệu tham khảo (kiểu tác giả, năm gần APA). Chỉ dùng thư viện chuẩn.

Mỗi tài liệu một dòng trong file .txt. Dòng trống và dòng bắt đầu bằng # bị bỏ qua.

Ví dụ:
  python kiem_tra_tltk.py --tao-mau tltk_mau.txt
  python kiem_tra_tltk.py tltk_mau.txt
  python kiem_tra_tltk.py tltk.txt --ban-thao ban_thao.txt --nguong-trung 0.85 --json

Script chỉ kiểm tra hình thức, KHÔNG xác minh tài liệu có tồn tại hay không.
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata

NAM = re.compile(r"\((\d{4}[a-z]?|n\.d\.|k\.n\.)\)")
NAM_LA = re.compile(r"\b(1[0-8]\d\d|2[1-9]\d\d)\b")
TRICH = re.compile(r"\(([^()]*?\d{4}[a-z]?)\)")
TRICH_KE = re.compile(r"([A-ZÀ-Ỹ][\wÀ-ỹ\-]+)(?:\s+(?:et al\.|và cộng sự|và\s+[A-ZÀ-Ỹ][\wÀ-ỹ\-]+|&\s+[A-ZÀ-Ỹ][\wÀ-ỹ\-]+))?\s*\((\d{4}[a-z]?)\)")

MAU = """# DỮ LIỆU GIẢ LẬP để thử script. Tên tác giả và tên bài là hư cấu.
Tran, B. C. (2019). Ten bai mau ve hanh vi tieu dung. Tap chi Mau, 3(2), 10-20.
Nguyen, A. B., & Le, D. E. (2021). Mot nghien cuu mau ve su hai long. Tap chi Mau, 5(1), 1-15.
Pham, G. H. (2020). Sach mau ve phuong phap nghien cuu. Nha xuat ban Mau.
Pham, G. H. (2020). Sách mẫu về phương pháp nghiên cứu. Nhà xuất bản Mẫu.
Vo, K. L. Bai thieu nam xuat ban. Tap chi Mau, 2(4), 33-40.
(2018). Bai thieu ten tac gia. Tap chi Mau, 1(1), 5-9.
Hoang, M. N. (n.d.). Trang web mau khong ro nam. https://example.org/mau
"""

MAU_BAN_THAO = """Nhiều nghiên cứu đã đề cập vấn đề này (Nguyen & Le, 2021; Tran, 2019).
Theo Pham (2020), phương pháp cần phù hợp. Kết quả trái ngược được nêu bởi Do (2022).
"""


def chuan_hoa(s):
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def khoa(dong):
    """(họ tác giả đầu, năm) chuẩn hóa, dùng để đối chiếu trích dẫn."""
    m = NAM.search(dong)
    tac_gia = dong[:m.start()] if m else dong
    tu = chuan_hoa(tac_gia).split()
    return (tu[0] if tu else "", m.group(1) if m else "")


def kiem_tra(dong_list, nguong):
    loi = []
    for i, d in dong_list:
        m = NAM.search(d)
        if not m:
            loi.append({"dong": i, "loi": "không thấy năm dạng (2020) hoặc (n.d.)"})
            if NAM_LA.search(d):
                loi[-1]["loi"] += ", có số giống năm bất thường"
        elif not chuan_hoa(d[:m.start()]):
            loi.append({"dong": i, "loi": "thiếu tác giả trước năm"})
        if not d.rstrip().endswith((".", "/")) and "http" not in d and "doi" not in d.lower():
            loi.append({"dong": i, "loi": "không kết thúc bằng dấu chấm"})
    trung = []
    cn = [(i, chuan_hoa(d)) for i, d in dong_list]
    for x in range(len(cn)):
        for y in range(x + 1, len(cn)):
            r = difflib.SequenceMatcher(None, cn[x][1], cn[y][1]).ratio()
            if r >= nguong:
                trung.append({"dong_a": cn[x][0], "dong_b": cn[y][0], "do_giong": round(r, 3)})
    thu_tu = None
    for x in range(1, len(cn)):
        if cn[x][1] < cn[x - 1][1]:
            thu_tu = {"dong": cn[x][0], "dung_sau": cn[x - 1][0]}
            break
    return loi, trung, thu_tu


def trich_trong_bai(van_ban):
    ds = set()
    for m in TRICH.finditer(van_ban):
        for phan in m.group(1).split(";"):
            nm = re.search(r"(\d{4}[a-z]?)\s*$", phan.strip())
            tu = re.findall(r"[A-ZÀ-Ỹ][\wÀ-ỹ\-]*", phan)
            if nm and tu:
                ds.add((chuan_hoa(tu[0]), nm.group(1)))
    for m in TRICH_KE.finditer(van_ban):
        ds.add((chuan_hoa(m.group(1)), m.group(2)))
    return ds


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Kiểm tra hình thức danh mục tài liệu tham khảo")
    p.add_argument("file", nargs="?", help="File .txt, mỗi tài liệu một dòng")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file danh mục giả lập (kèm FILE.ban_thao.txt)")
    p.add_argument("--ban-thao", help="File .txt bản thảo để đối chiếu trích dẫn trong bài")
    p.add_argument("--nguong-trung", type=float, default=0.85, help="Ngưỡng độ giống để coi là trùng (0-1, mặc định 0.85)")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        with open(a.tao_mau, "w", encoding="utf-8") as f:
            f.write(MAU)
        bt = a.tao_mau.rsplit(".", 1)[0] + ".ban_thao.txt"
        with open(bt, "w", encoding="utf-8") as f:
            f.write(MAU_BAN_THAO)
        print(f"Đã tạo {a.tao_mau} và {bt} (dữ liệu giả lập, có cố ý lỗi).")
        if not a.file:
            return
    if not a.file:
        p.error("cần file danh mục hoặc --tao-mau")

    with open(a.file, encoding="utf-8-sig") as f:
        dong_list = [(i, l.strip()) for i, l in enumerate(f, 1) if l.strip() and not l.strip().startswith("#")]
    loi, trung, thu_tu = kiem_tra(dong_list, a.nguong_trung)
    out = {"tong": len(dong_list), "loi_dinh_dang": loi, "nghi_trung": trung, "thu_tu_sai": thu_tu}

    if a.ban_thao:
        with open(a.ban_thao, encoding="utf-8-sig") as f:
            trong_bai = trich_trong_bai(f.read())
        trong_dm = {khoa(d): i for i, d in dong_list}
        out["trich_thieu_trong_danh_muc"] = sorted(f"{t} ({n})" for t, n in trong_bai if (t, n) not in trong_dm)
        out["danh_muc_khong_duoc_trich"] = sorted(i for k, i in trong_dm.items() if k not in trong_bai)

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    print(f"Tổng số tài liệu: {out['tong']}")
    print(f"\nLỗi định dạng: {len(loi)}")
    for e in loi:
        print(f"  dòng {e['dong']}: {e['loi']}")
    print(f"\nCặp nghi trùng (ngưỡng {a.nguong_trung}): {len(trung)}")
    for t in trung:
        print(f"  dòng {t['dong_a']} và {t['dong_b']}: độ giống {t['do_giong']}")
    if thu_tu:
        print(f"\nThứ tự ABC: sai từ dòng {thu_tu['dong']} (đứng sau dòng {thu_tu['dung_sau']})")
    else:
        print("\nThứ tự ABC: đúng (so sánh sau khi bỏ dấu, cần rà lại nếu trường sắp tên Việt theo quy tắc riêng)")
    if a.ban_thao:
        print("\nTrích trong bài nhưng không thấy trong danh mục:", ", ".join(out["trich_thieu_trong_danh_muc"]) or "không có")
        print("Dòng trong danh mục không được trích:", ", ".join(map(str, out["danh_muc_khong_duoc_trich"])) or "không có")
    print("\nLưu ý: script chỉ kiểm tra hình thức, không xác minh tài liệu có thật.")


if __name__ == "__main__":
    main()

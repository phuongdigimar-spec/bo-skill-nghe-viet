#!/usr/bin/env python3
"""Tổng hợp điểm báo (media monitoring) từ file CSV. Chỉ dùng thư viện chuẩn.

Đếm tin theo kênh, sắc thái, chủ đề, cơ quan báo chí, theo tuần/tháng; tính tỷ lệ
tích cực/tiêu cực, chỉ số sắc thái ròng, tỷ lệ tin mang thông điệp chính, tỷ lệ tin
nhắc chính, tỷ lệ tin trên báo hạng A, tổng lượng tiếp cận ước tính (chỉ cộng dòng
có số), và thị phần tiếng nói (share of voice) khi file có nhiều thương hiệu.

Cột CSV (dòng đầu là tên cột, mã hóa UTF-8):
  ngay        YYYY-MM-DD (bắt buộc)
  co_quan     tên báo / đài (bắt buộc)
  kenh        bao_dien_tu, bao_in, truyen_hinh, phat_thanh, mxh_bao_chi, khac
  tieu_de     tiêu đề bài
  thuong_hieu thương hiệu được nhắc (của mình hoặc đối thủ)
  sac_thai    tich_cuc / trung_tinh / tieu_cuc (viết có dấu cũng được)
  chu_de      chủ đề do người dùng tự gán
  muc_do      chinh / phu / thoang_qua (mức độ thương hiệu được nhắc trong bài)
  thong_diep  co / khong (bài có mang thông điệp chính không)
  tiep_can    lượng tiếp cận ước tính, để trống nếu không có
  hang        A / B / C (hạng ưu tiên của cơ quan báo chí)
  duong_dan   đường dẫn bài

Ví dụ:
  python diem_bao.py --tao-mau mau_diem_bao.csv
  python diem_bao.py mau_diem_bao.csv --thuong-hieu "Công ty A"
  python diem_bao.py mau_diem_bao.csv --tu 2026-10-01 --den 2026-10-31 --theo tuan --json
"""
import argparse
import csv
import json
import sys
import unicodedata
from collections import Counter, OrderedDict
from datetime import date

MAU = [
    # ngay, co_quan, kenh, tieu_de, thuong_hieu, sac_thai, chu_de, muc_do, thong_diep, tiep_can, hang
    ("2026-10-02", "Báo Điện tử 1", "bao_dien_tu", "Công ty A ra mắt dòng sản phẩm mới", "Công ty A", "tích cực", "Ra mắt sản phẩm", "chinh", "co", "120000", "A"),
    ("2026-10-02", "Báo Điện tử 2", "bao_dien_tu", "Thị trường đồ gia dụng quý III", "Công ty A", "trung tính", "Thị trường", "phu", "khong", "80000", "A"),
    ("2026-10-03", "Đài Truyền hình 1", "truyen_hinh", "Bản tin kinh tế: ra mắt sản phẩm", "Công ty A", "tích cực", "Ra mắt sản phẩm", "chinh", "co", "", "A"),
    ("2026-10-05", "Báo In 1", "bao_in", "Doanh nghiệp đầu tư dây chuyền mới", "Công ty A", "tích cực", "Đầu tư", "chinh", "co", "30000", "B"),
    ("2026-10-08", "Báo Điện tử 3", "bao_dien_tu", "Khách phản ánh giao hàng chậm", "Công ty A", "tiêu cực", "Dịch vụ khách hàng", "chinh", "khong", "60000", "B"),
    ("2026-10-09", "Trang tin ngành 1", "bao_dien_tu", "Toàn cảnh triển lãm ngành", "Công ty A", "trung tính", "Sự kiện ngành", "thoang_qua", "khong", "10000", "C"),
    ("2026-10-12", "Báo Điện tử 1", "bao_dien_tu", "Phỏng vấn tổng giám đốc Công ty A", "Công ty A", "tích cực", "Lãnh đạo", "chinh", "co", "110000", "A"),
    ("2026-10-15", "Đài Phát thanh 1", "phat_thanh", "Chuyên đề tiêu dùng xanh", "Công ty A", "trung tính", "Thị trường", "phu", "co", "", "B"),
    ("2026-10-16", "Báo Điện tử 3", "bao_dien_tu", "Công ty A phản hồi việc giao hàng chậm", "Công ty A", "trung tính", "Dịch vụ khách hàng", "chinh", "co", "50000", "B"),
    ("2026-10-20", "Fanpage báo 1", "mxh_bao_chi", "Video ra mắt sản phẩm", "Công ty A", "tích cực", "Ra mắt sản phẩm", "chinh", "co", "200000", "A"),
    ("2026-10-22", "Báo In 2", "bao_in", "Doanh nghiệp và chương trình cộng đồng", "Công ty A", "tích cực", "Cộng đồng", "phu", "co", "", "C"),
    ("2026-10-28", "Báo Điện tử 2", "bao_dien_tu", "Giá nguyên liệu tăng ảnh hưởng nhà sản xuất", "Công ty A", "tiêu cực", "Thị trường", "phu", "khong", "70000", "A"),
    ("2026-10-04", "Báo Điện tử 1", "bao_dien_tu", "Công ty B mở rộng nhà máy", "Công ty B", "tích cực", "Đầu tư", "chinh", "", "100000", "A"),
    ("2026-10-11", "Báo Điện tử 2", "bao_dien_tu", "Công ty B bị phản ánh chất lượng", "Công ty B", "tiêu cực", "Chất lượng", "chinh", "", "90000", "A"),
    ("2026-10-18", "Báo In 1", "bao_in", "Công ty B tham gia triển lãm", "Công ty B", "trung tính", "Sự kiện ngành", "phu", "", "20000", "B"),
    ("2026-10-25", "Đài Truyền hình 1", "truyen_hinh", "Công ty B công bố sản phẩm", "Công ty B", "tích cực", "Ra mắt sản phẩm", "chinh", "", "", "A"),
]
COT = ["ngay", "co_quan", "kenh", "tieu_de", "thuong_hieu", "sac_thai", "chu_de",
       "muc_do", "thong_diep", "tiep_can", "hang", "duong_dan"]


def khong_dau(s):
    s = (s or "").strip().lower().replace("đ", "d")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("-", "_").replace(" ", "_")


def chuan_sac_thai(v):
    k = khong_dau(v)
    if k in ("tich_cuc", "+", "positive", "tc"):
        return "tich_cuc"
    if k in ("tieu_cuc", "-", "negative"):
        return "tieu_cuc"
    if k in ("trung_tinh", "0", "neutral", "tt"):
        return "trung_tinh"
    return "chua_gan" if not k else "khac:" + k


def tao_mau(duong_dan):
    with open(duong_dan, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(COT)
        for r in MAU:
            w.writerow(list(r) + [""])
    print(f"Đã tạo file mẫu {duong_dan} với {len(MAU)} dòng.")


def doc_csv(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("File không có dữ liệu.")
    thieu = [c for c in ("ngay", "co_quan") if c not in rows[0]]
    if thieu:
        sys.exit(f"Thiếu cột bắt buộc: {', '.join(thieu)}")
    return rows


def ty_le(a, b):
    return round(a / b * 100, 1) if b else None


def tong_hop(rows, theo, top):
    n = len(rows)
    st = Counter(chuan_sac_thai(r.get("sac_thai")) for r in rows)
    td_co = sum(1 for r in rows if khong_dau(r.get("thong_diep")) == "co")
    td_gan = sum(1 for r in rows if khong_dau(r.get("thong_diep")) in ("co", "khong"))
    chinh = sum(1 for r in rows if khong_dau(r.get("muc_do")) == "chinh")
    hang_a = sum(1 for r in rows if khong_dau(r.get("hang")) == "a")
    tiep_can, thieu_tc = 0, 0
    for r in rows:
        v = (r.get("tiep_can") or "").replace(".", "").replace(",", "").strip()
        if v.isdigit():
            tiep_can += int(v)
        else:
            thieu_tc += 1

    def ky(r):
        d = date.fromisoformat(r["ngay"].strip())
        if theo == "ngay":
            return d.isoformat()
        if theo == "thang":
            return f"{d.year}-{d.month:02d}"
        y, w, _ = d.isocalendar()
        return f"{y}-W{w:02d}"

    return OrderedDict([
        ("so_tin", n),
        ("sac_thai", dict(st)),
        ("ty_le_tich_cuc_pct", ty_le(st["tich_cuc"], n)),
        ("ty_le_tieu_cuc_pct", ty_le(st["tieu_cuc"], n)),
        ("chi_so_sac_thai_rong", ty_le(st["tich_cuc"] - st["tieu_cuc"], n)),
        ("ty_le_mang_thong_diep_pct", ty_le(td_co, td_gan)),
        ("so_tin_da_gan_thong_diep", td_gan),
        ("ty_le_nhac_chinh_pct", ty_le(chinh, n)),
        ("ty_le_bao_hang_a_pct", ty_le(hang_a, n)),
        ("tong_tiep_can_uoc_tinh", tiep_can),
        ("so_tin_thieu_tiep_can", thieu_tc),
        ("theo_kenh", dict(Counter((r.get("kenh") or "chua_gan").strip() for r in rows).most_common())),
        ("theo_chu_de", dict(Counter((r.get("chu_de") or "chua_gan").strip() for r in rows).most_common())),
        ("top_co_quan", dict(Counter(r["co_quan"].strip() for r in rows).most_common(top))),
        ("theo_" + theo, dict(sorted(Counter(ky(r) for r in rows).items()))),
    ])


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Tổng hợp điểm báo từ file CSV (xem đầu file để biết các cột)")
    p.add_argument("csv", nargs="?", help="File CSV điểm báo")
    p.add_argument("--tao-mau", metavar="FILE", help="Tạo file CSV mẫu rồi thoát")
    p.add_argument("--thuong-hieu", help="Thương hiệu chính để phân tích chi tiết (mặc định: tất cả dòng)")
    p.add_argument("--tu", help="Từ ngày YYYY-MM-DD")
    p.add_argument("--den", help="Đến ngày YYYY-MM-DD")
    p.add_argument("--theo", choices=["ngay", "tuan", "thang"], default="tuan", help="Nhóm thời gian")
    p.add_argument("--top", type=int, default=10, help="Số cơ quan báo chí hiển thị")
    p.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    a = p.parse_args()

    if a.tao_mau:
        tao_mau(a.tao_mau)
        return
    if not a.csv:
        p.error("cần đường dẫn file CSV, hoặc dùng --tao-mau để tạo file mẫu")

    rows = doc_csv(a.csv)
    loi = []
    hop_le = []
    for i, r in enumerate(rows, start=2):
        try:
            d = date.fromisoformat((r.get("ngay") or "").strip())
        except ValueError:
            loi.append(f"dòng {i}: ngày '{r.get('ngay')}' không đúng YYYY-MM-DD, đã bỏ qua")
            continue
        if a.tu and d < date.fromisoformat(a.tu):
            continue
        if a.den and d > date.fromisoformat(a.den):
            continue
        hop_le.append(r)
    if not hop_le:
        sys.exit("Không còn dòng nào sau khi lọc.")

    out = OrderedDict()
    out["khoang_thoi_gian"] = {"tu": a.tu or min(r["ngay"].strip() for r in hop_le),
                              "den": a.den or max(r["ngay"].strip() for r in hop_le)}
    brands = Counter((r.get("thuong_hieu") or "").strip() for r in hop_le)
    if len([b for b in brands if b]) > 1:
        tong = sum(brands.values())
        out["thi_phan_tieng_noi"] = OrderedDict(
            (b or "chua_gan", {"so_tin": c, "pct": ty_le(c, tong),
                               "chi_so_sac_thai_rong": tong_hop([r for r in hop_le if (r.get("thuong_hieu") or "").strip() == b], a.theo, a.top)["chi_so_sac_thai_rong"]})
            for b, c in brands.most_common())
    chon = hop_le
    if a.thuong_hieu:
        chon = [r for r in hop_le if (r.get("thuong_hieu") or "").strip() == a.thuong_hieu]
        if not chon:
            sys.exit(f"Không có dòng nào của thương hiệu '{a.thuong_hieu}'.")
    out["thuong_hieu_phan_tich"] = a.thuong_hieu or "tất cả"
    out["chi_tiet"] = tong_hop(chon, a.theo, a.top)
    out["canh_bao"] = loi

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    c = out["chi_tiet"]
    f = lambda v: "n/a" if v is None else f"{v}%"
    print(f"Khoảng thời gian: {out['khoang_thoi_gian']['tu']} đến {out['khoang_thoi_gian']['den']}")
    print(f"Thương hiệu phân tích: {out['thuong_hieu_phan_tich']}")
    print(f"Số tin: {c['so_tin']}")
    print(f"Sắc thái: {c['sac_thai']}")
    print(f"Tích cực {f(c['ty_le_tich_cuc_pct'])} | Tiêu cực {f(c['ty_le_tieu_cuc_pct'])} | Chỉ số sắc thái ròng {c['chi_so_sac_thai_rong']}")
    print(f"Mang thông điệp chính: {f(c['ty_le_mang_thong_diep_pct'])} (trên {c['so_tin_da_gan_thong_diep']} tin đã gán)")
    print(f"Nhắc chính: {f(c['ty_le_nhac_chinh_pct'])} | Báo hạng A: {f(c['ty_le_bao_hang_a_pct'])}")
    tc = f"{c['tong_tiep_can_uoc_tinh']:,}".replace(",", ".")
    print(f"Tổng tiếp cận ước tính: {tc} ({c['so_tin_thieu_tiep_can']} tin không có số, chưa cộng)")
    for k, nhan in (("theo_kenh", "Theo kênh"), ("theo_chu_de", "Theo chủ đề"), ("top_co_quan", "Top cơ quan"), ("theo_" + a.theo, "Theo " + {"ngay": "ngày", "tuan": "tuần", "thang": "tháng"}[a.theo])):
        print(f"\n{nhan}:")
        for kk, vv in c[k].items():
            print(f"  {kk}: {vv}")
    if "thi_phan_tieng_noi" in out:
        print("\nThị phần tiếng nói (trong toàn bộ file sau lọc ngày):")
        for b, v in out["thi_phan_tieng_noi"].items():
            print(f"  {b}: {v['so_tin']} tin ({v['pct']}%), sắc thái ròng {v['chi_so_sac_thai_rong']}")
    for x in loi:
        print("Cảnh báo:", x)


if __name__ == "__main__":
    main()

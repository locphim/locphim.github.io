# -*- coding: utf-8 -*-
"""Ghép dữ liệu phim vào mẫu HTML -> một file app chạy độc lập.
Cách chạy: python3 dong_goi.py <file-danh-sach.txt> <mau.html> <file-ra.html> [--khong-phim-moi | --phim-moi <file.json>]
Phim mới cập nhật tự động: phim_moi.json (danh sách 6). Phim được yêu thích: phim_yeu_thich.json (danh sách 7).
Bộ sưu tập theo chủ đề: bo_suu_tap.json. --khong-phim-moi bỏ qua cả ba file (bản để kiểm thử gốc).
"""
import json, re, sys, collections, os, unicodedata, datetime
sys.path.insert(0, __import__("os").path.dirname(__file__))
from du_lieu import PHIM, KY_VONG
from tom_tat import TOM_TAT
from canh import CANH, CANH_HOP_LE, MAU_HOP_LE
from san_pham import SAN_PHAM

nguon, mau, ra = sys.argv[1], sys.argv[2], sys.argv[3]
BO_PHIM_MOI = "--khong-phim-moi" in sys.argv[4:]
THU_MUC = os.path.dirname(os.path.abspath(__file__))

# Đọc dòng gốc trong file của anh Hải: mỗi tiêu đề mở một danh sách mới
dong_goc, ds = {}, 0
for dong in open(nguon, encoding="utf-8"):
    s = dong.strip()
    if not s:
        continue
    m = re.match(r"^(\d+)\.\s*(.+)$", s)
    if m:
        dong_goc[(ds, int(m.group(1)))] = s
    else:
        ds += 1

ds_dem = collections.Counter(p[0] for p in PHIM)
nhom_dem = collections.Counter(p[5] for p in PHIM)
assert len(PHIM) == 130, len(PHIM)
assert dict(ds_dem) == KY_VONG["ds"], ds_dem
assert dict(nhom_dem) == KY_VONG["nhom"], nhom_dem
assert len({(p[0], p[1]) for p in PHIM}) == 130, "trùng số thứ tự"

assert set(TOM_TAT) == {f"d{p[0]}-{p[1]:02d}" for p in PHIM}, "thiếu hoặc thừa tóm tắt"
assert all(len(v) > 60 and v.count(".") >= 1 for v in TOM_TAT.values())
def cau_dau(t):
    """Câu đầu tiên, không cắt sau chữ viết tắt kiểu J. / Mr. / Dr."""
    for m in re.finditer(r"\.\s", t):
        truoc = t[:m.start()].split()[-1] if t[:m.start()].split() else ""
        if re.fullmatch(r"[A-Z]|Mr|Dr|Mrs|Vol", truoc):
            continue
        return t[:m.start() + 1]
    return t

assert set(CANH) == set(TOM_TAT), "thiếu hoặc thừa bối cảnh"
assert all(c in CANH_HOP_LE and m in MAU_HOP_LE for c, m in CANH.values()), "bối cảnh hoặc màu không có trong thư viện"
NHOM_HOP_LE = set(KY_VONG["nhom"]) | {"all"}
for sp in SAN_PHAM:
    assert sp["loai"] in ("shop", "aff"), sp
    assert sp["id"] and sp["ten"] and sp["san"], sp
    assert sp["nhom"] and set(sp["nhom"]) <= NHOM_HOP_LE, sp
    if sp.get("het_han"):
        datetime.date.fromisoformat(sp["het_han"])
    if sp["loai"] == "aff":
        assert sp["link"].startswith("https://"), ("link tiếp thị liên kết phải là https", sp["id"])
    else:
        assert re.fullmatch(r"[0-9. ]{9,14}", sp["dien_thoai"]), sp
assert len({sp["id"] for sp in SAN_PHAM}) == len(SAN_PHAM), "trùng id sản phẩm"

ds_phim = []
for (d, r, vi, en, nam, g, sub, nuoc, ht, them) in PHIM:
    so = [int(x) for x in re.findall(r"\d{4}", nam)]
    assert so, (d, r, nam)
    goc = dong_goc.get((d, r))
    assert goc, ("không thấy dòng gốc", d, r)
    ds_phim.append({
        "id": f"d{d}-{r:02d}", "ds": d, "r": r, "vi": vi, "en": en, "y": nam,
        "y1": min(so), "y2": max(so), "g": g, "sub": sub, "nuoc": nuoc, "ht": ht,
        "note": them.get("note", ""), "award": them.get("award", ""), "s": them.get("s", ""),
        "raw": goc, "sum": TOM_TAT[f"d{d}-{r:02d}"], "hook": cau_dau(TOM_TAT[f"d{d}-{r:02d}"]),
        "c": CANH[f"d{d}-{r:02d}"][0], "cm": CANH[f"d{d}-{r:02d}"][1],
    })

# Phim mới cập nhật tự động (danh sách 6)
def gon(t):
    t = unicodedata.normalize("NFD", str(t)).replace("đ", "d").replace("Đ", "D")
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in t if unicodedata.category(c) != "Mn").lower())

TEN_HT = {"L": "Phim lẻ", "S": "Loạt phim", "B": "Phim bộ"}
NHOM_CON = {(p[5], p[6]) for p in PHIM}
da_co = {gon(p[3]) for p in PHIM if p[3]} | {gon(p[2]) for p in PHIM if p[2]}
def nap(tep, ds, tien_to, xep_theo_ngay):
    """Đọc một file phim thêm (JSON), kiểm tra kỹ từng mục rồi gắn vào ds_phim với danh sách ds."""
    if not os.path.exists(tep):
        return []
    ds_moi = json.load(open(tep, encoding="utf-8"))
    assert isinstance(ds_moi, list)
    ids = set()
    for x in ds_moi:
        loi = f"{os.path.basename(tep)} {x.get('id')}"
        assert re.fullmatch(tien_to + r"-[a-z0-9-]{3,60}", x["id"]) and x["id"] not in ids, loi + ": id sai hoặc trùng"
        ids.add(x["id"])
        assert x["en"].strip() or x["vi"].strip(), loi + ": thiếu tên"
        for ten in (x["en"], x["vi"]):
            if ten.strip():
                assert gon(ten) not in da_co, loi + f": trùng phim đã có ({ten})"
        for ten in {x["en"], x["vi"]}:
            if ten.strip():
                da_co.add(gon(ten))
        so = [int(v) for v in re.findall(r"\d{4}", x["y"])]
        assert so and all(1900 <= v <= 2100 for v in so), loi + ": năm sai"
        assert (x["g"], x["sub"]) in NHOM_CON, loi + f": nhóm con không có trong thể loại ({x['g']}, {x['sub']})"
        assert x["ht"] in TEN_HT.values(), loi + ": hình thức sai"
        assert x["nuoc"].strip(), loi + ": thiếu quốc gia"
        assert 80 <= len(x["sum"]) <= 600 and x["sum"].count(".") >= 1, loi + ": tóm tắt quá ngắn hoặc quá dài"
        assert x["c"] in CANH_HOP_LE and x["cm"] in MAU_HOP_LE, loi + ": bối cảnh hoặc màu không có trong thư viện"
        datetime.date.fromisoformat(x["them"])
        assert x["nguon"].startswith("https://"), loi + ": thiếu link nguồn"
    thu_tu = sorted(ds_moi, key=lambda x: x["them"], reverse=True) if xep_theo_ngay else ds_moi
    for r, x in enumerate(thu_tu, 1):
        so = [int(v) for v in re.findall(r"\d{4}", x["y"])]
        ds_phim.append({
            "id": x["id"], "ds": ds, "r": r, "vi": x["vi"], "en": x["en"], "y": x["y"],
            "y1": min(so), "y2": max(so), "g": x["g"], "sub": x["sub"], "nuoc": x["nuoc"], "ht": x["ht"],
            "note": "", "award": x.get("award", ""), "s": x.get("s", ""), "raw": "",
            "sum": x["sum"], "hook": cau_dau(x["sum"]), "c": x["c"], "cm": x["cm"], "them": x["them"],
        })
    return ds_moi

tep_moi = os.path.join(THU_MUC, "phim_moi.json")
if "--phim-moi" in sys.argv:
    tep_moi = sys.argv[sys.argv.index("--phim-moi") + 1]
phim_moi, phim_yt, bo_suu_tap = [], [], []
if not BO_PHIM_MOI:
    phim_yt = nap(os.path.join(THU_MUC, "phim_yeu_thich.json"), 7, "y", False)
    phim_moi = nap(tep_moi, 6, "m", True)
    tep_bst = os.path.join(THU_MUC, "bo_suu_tap.json")
    if os.path.exists(tep_bst):
        co_id = {x["id"] for x in ds_phim}
        for b in json.load(open(tep_bst, encoding="utf-8")):
            assert re.fullmatch(r"[a-z0-9-]{3,40}", b["id"]) and b["ten"].strip(), b
            thieu = [i for i in b["ids"] if i not in co_id]
            assert not thieu, f"bộ sưu tập {b['id']}: không có phim {thieu}"
            assert len(set(b["ids"])) == len(b["ids"]) >= 3, f"bộ sưu tập {b['id']}: trùng hoặc quá ít phim"
            bo_suu_tap.append({"id": b["id"], "ten": b["ten"], "mo_ta": b.get("mo_ta", ""), "nav": b.get("nav", ""), "ids": b["ids"]})

html = open(mau, encoding="utf-8").read()
assert "/*__DATA__*/[]" in html
du_lieu = json.dumps(ds_phim, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = html.replace("/*__DATA__*/[]", du_lieu)
assert "/*__SP__*/[]" in html
sp_json = json.dumps([{k: sp.get(k, "") for k in ("id", "loai", "ten", "mo_ta", "san", "gia", "dien_thoai", "link", "nhom", "nut", "het_han")} for sp in SAN_PHAM], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = html.replace("/*__SP__*/[]", sp_json)
assert "/*__BST__*/[]" in html
html = html.replace("/*__BST__*/[]", json.dumps(bo_suu_tap, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
open(ra, "w", encoding="utf-8").write(html)
print("OK", len(ds_phim), "phim (", len(phim_moi), "phim mới,", len(phim_yt), "phim yêu thích,", len(bo_suu_tap), "bộ sưu tập ) ->", ra, len(html), "byte")

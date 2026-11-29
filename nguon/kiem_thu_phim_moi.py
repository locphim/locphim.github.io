# -*- coding: utf-8 -*-
"""Kiểm thử bản app có phim mới cập nhật (danh sách 6).
Cách chạy: python3 kiem_thu_phim_moi.py <file-app.html> <phim_moi.json> <thư-mục-ảnh>
Chạy cùng kiem_thu.py (kiểm thử đầy đủ trên bản gốc 130 phim, đóng gói với --khong-phim-moi)."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
MOI = json.load(open(sys.argv[2], encoding="utf-8"))
ANH = pathlib.Path(sys.argv[3]).resolve(); ANH.mkdir(parents=True, exist_ok=True)
N = len(MOI)
ket_qua, loi_js = [], []

def kt(ten, dk, chi_tiet=""):
    ket_qua.append((ten, bool(dk), chi_tiet))
    print(("ĐẠT " if dk else "LỖI ") + ten + (f"  [{chi_tiet}]" if chi_tiet and not dk else ""))

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for ten_may, kich in (("may-tinh", {"width": 1366, "height": 900}), ("dien-thoai", {"width": 390, "height": 844})):
        ctx = b.new_context(viewport=kich)
        ctx.route(lambda u: not u.startswith("file:"), lambda r: r.abort())
        p = ctx.new_page(); p.on("pageerror", lambda e: loi_js.append(str(e)))
        p.goto(APP, wait_until="domcontentloaded"); p.wait_for_timeout(900)
        if ten_may == "may-tinh":
            if N:
                kt("Trang chủ có hàng 'Phim mới cập nhật' đứng đầu các danh sách", p.locator("#h-d6").count() == 1 and p.evaluate("document.querySelector('#rows .row h2').id") in ("h-d6", "h-fav", "h-xem"))
                kt(f"Hàng phim mới ghi đúng {N} phim", f"{N} phim" in p.inner_text("#h-d6"))
                kt("Phim mới có nhãn 'Mới'", p.locator('#rows .pc[data-id^="m-"] .bd .nw').count() >= 1)
            p.click('#nav [data-nav="all"]'); p.wait_for_timeout(250)
            tong = int(p.inner_text("#rcount").split()[0])
            kt(f"Kho phim có đủ {130 + N} phim", tong == 130 + N, str(tong))
            if N:
                p.select_option("#f-ds", "6"); p.wait_for_timeout(200)
                kt(f"Lọc danh sách 'Phim mới cập nhật' ra {N} phim", int(p.inner_text("#rcount").split()[0]) == N)
                moi_nhat = sorted(MOI, key=lambda x: x["them"], reverse=True)[0]
                canh = p.evaluate(f"document.querySelector('#grid .pc[data-id=\"{moi_nhat['id']}\"] .art')?.dataset.canh")
                kt("Phim mới nhất đứng đầu, ảnh đúng bối cảnh", p.evaluate("document.querySelector('#grid .pc').dataset.id") == moi_nhat["id"] and canh == moi_nhat["c"], str(canh))
                p.click(f'#grid .pc-p[data-id="{moi_nhat["id"]}"]'); p.wait_for_timeout(300)
                t = p.inner_text("#dlg-film")
                kt("Chi tiết phim mới có tóm tắt, 10 nút tìm link, ngày thêm", moi_nhat["sum"][:40] in t and p.locator("#dlg-film a.site").count() == 10 and "thêm ngày" in t)
                kt("Chi tiết phim mới có nút poster và ô gợi ý mua sắm", p.locator("#dlg-film a.pst").count() == 1 and p.locator("#dlg-film section.ad").count() == 1)
                p.screenshot(path=str(ANH / "phim-moi-chi-tiet.png"))
                p.keyboard.press("Escape"); p.wait_for_timeout(100)
                p.fill("#q", (moi_nhat["vi"] or moi_nhat["en"]).lower()); p.wait_for_timeout(300)
                kt("Tìm được phim mới theo tên", p.locator(f'#grid .pc[data-id="{moi_nhat["id"]}"]').count() == 1)
            p.click('#nav [data-nav="home"]'); p.wait_for_timeout(300)
            p.screenshot(path=str(ANH / "phim-moi-trang-chu.png"))
        else:
            kt("Điện thoại: trang chủ không tràn ngang", p.evaluate("document.documentElement.scrollWidth") <= 390)
            if N:
                p.click('#rows .pc-p[data-id^="m-"] >> nth=0'); p.wait_for_timeout(300)
                kt("Điện thoại: chi tiết phim mới không tràn ngang", p.evaluate("(d=>d.scrollWidth<=d.clientWidth)(document.querySelector('#dlg-film'))"))
        ctx.close()
    kt("Không có lỗi JavaScript", not loi_js, "; ".join(loi_js))
    b.close()

dat = sum(1 for _, ok, _ in ket_qua if ok)
print(f"\nKẾT QUẢ: {dat}/{len(ket_qua)} đạt")
(ANH / "ket-qua-phim-moi.txt").write_text("\n".join(("ĐẠT  " if ok else "LỖI  ") + t + (f" [{c}]" if c and not ok else "") for t, ok, c in ket_qua) + f"\n\nKẾT QUẢ: {dat}/{len(ket_qua)} đạt\n", encoding="utf-8")
sys.exit(0 if dat == len(ket_qua) else 1)

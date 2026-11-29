# -*- coding: utf-8 -*-
"""Kiểm thử tự động Lọc Phim v1.4.0 trên bản gốc 130 phim (đóng gói với --khong-phim-moi); phần phim mới xem kiem_thu_phim_moi.py.
Các phần: (ảnh bối cảnh từng phim, nút poster chính thức, gợi ý mua sắm / tiếp thị liên kết, cùng mọi phần của v1.2.0).
Cách chạy: python3 kiem_thu.py <file-app.html> <thư-mục-ảnh>"""
import sys, json, pathlib
from urllib.parse import unquote
from playwright.sync_api import sync_playwright

APP = pathlib.Path(sys.argv[1]).resolve().as_uri()
ANH = pathlib.Path(sys.argv[2]).resolve(); ANH.mkdir(parents=True, exist_ok=True)
ket_qua, loi_js, mang = [], [], []

def kt(ten, dk, chi_tiet=""):
    ket_qua.append((ten, bool(dk), chi_tiet))
    print(("ĐẠT " if dk else "LỖI ") + ten + (f"  [{chi_tiet}]" if chi_tiet and not dk else ""))

def so(p):
    return int(p.locator("#rcount").inner_text().split()[0])

def kho(p, **chon):
    """Vào Kho phim, xoá lọc, rồi chọn các ô lọc."""
    p.click('#nav [data-nav="all"]'); p.wait_for_timeout(120)
    for k, v in chon.items():
        p.select_option(f"#f-{k}", v); p.wait_for_timeout(100)

def luu(p):
    return p.evaluate("JSON.parse(localStorage.getItem('loc-phim-v1'))")

def gom_anh(p):
    """Lấy ảnh thu nhỏ của cả 130 phim qua 6 trang Kho phim, rồi về trang chủ."""
    p.click('#nav [data-nav="all"]'); p.wait_for_timeout(150); kq = {}
    for so_trang in range(1, 7):
        if so_trang > 1:
            p.click(f'#pages [data-pg="{so_trang}"]'); p.wait_for_timeout(120)
        for d in p.evaluate("[...document.querySelectorAll('#grid .pc .art')].map(e=>[e.closest('.pc').dataset.id,e.dataset.canh,e.dataset.mau,e.getAttribute('style')+e.querySelector('svg.sc').innerHTML])"):
            kq[d[0]] = d[1:]
    p.click('#pages [data-pg="1"]'); p.wait_for_timeout(100)
    p.click('#nav [data-nav="home"]'); p.wait_for_timeout(200)
    return kq

def toi(p):
    s = luu(p); return s["profiles"][s["cur"]]

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1366, "height": 900})
    ctx.route("**/fonts.*/**", lambda r: r.abort())
    ctx.route(lambda u: not u.startswith("file:"), lambda r: (mang.append(r.request.url), r.abort()))
    p = ctx.new_page()
    p.on("pageerror", lambda e: loi_js.append(str(e)))
    p.goto(APP, wait_until="domcontentloaded"); p.wait_for_timeout(600)
    # Dữ liệu kiểu bản cũ (v1.0-v1.1) phải được giữ khi lên bản mới
    p.evaluate("localStorage.setItem('loc-phim-v1',JSON.stringify({seen:{'d4-20':1},fav:{},links:{},f:{}}))")
    p.reload(wait_until="domcontentloaded"); p.wait_for_timeout(1000)

    # Chuyển dữ liệu cũ
    kt("Dữ liệu bản cũ (Vincenzo đã xem) chuyển sang hồ sơ Khách", "d4-20" in luu(p)["profiles"]["khach"]["seen"] and luu(p)["cur"] == "khach")
    kt("Chưa đăng nhập thì nút ghi 'Đăng nhập'", p.inner_text("#acc-name") == "Đăng nhập")
    kt("Có hàng 'Phim đã xem gần đây'", p.locator("#h-xem").count() == 1)
    p.click('#grid .pc-fav >> nth=0') if p.locator('#grid .pc-fav').count() else None
    p.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('loc-phim-v1'));s.profiles.khach.seen={};localStorage.setItem('loc-phim-v1',JSON.stringify(s))})()")
    p.reload(wait_until="domcontentloaded"); p.wait_for_timeout(800)

    # Trang chủ
    kt("Mở app vào trang chủ", p.is_visible("#v-home") and not p.is_visible("#v-all"))
    kt("Slide phim nổi bật có 8 phim, đánh số 1-8", p.locator("#hero .slide").count() == 8 and p.locator("#hero-pg button").count() == 8)
    kt("Có 4 hàng phim theo danh sách", p.locator("#rows .row").count() == 4, str([e.get_attribute("id") for e in p.locator("#rows h2").all()]))
    kt("Bảng xếp hạng có 10 phim, số 01 là Chúa tể", p.locator("#rank li").count() == 10 and "Chúa tể" in p.locator("#rank li").first.inner_text())
    kt("Cột thể loại có 9 nhóm", p.locator("#side-g li").count() == 9)
    kt("Mỗi phim có ảnh thu nhỏ tự vẽ", p.locator("#rows .pc .art").count() == p.locator("#rows .pc").count() > 0)
    anh = gom_anh(p)
    kt("Đủ 130 phim có ảnh bối cảnh", len(anh) == 130 and all(a[0] and a[1] for a in anh.values()), str(len(anh)))
    kt("Ảnh thu nhỏ vẽ theo bối cảnh: đủ 29 kiểu cảnh, 11 bảng màu", len({a[0] for a in anh.values()}) == 29 and len({a[1] for a in anh.values()}) == 11, f"{len({a[0] for a in anh.values()})} cảnh, {len({a[1] for a in anh.values()})} màu")
    kt("Mỗi phim một ảnh riêng, không trùng hình", len({a[2] for a in anh.values()}) == 130, str(len({a[2] for a in anh.values()})))
    dc = {k: tuple(a[:2]) for k, a in anh.items()}
    kt("Đúng bối cảnh: Oppenheimer khu thử bom, Vincenzo toà án, Ma trận màn hình máy tính", dc.get("d2-03") == ("nguyen-tu", "lua") and dc.get("d4-20") == ("toa-an", "vang") and dc.get("d1-05") == ("man-hinh", "dem"), str([dc.get(x) for x in ("d2-03", "d4-20", "d1-05")]))
    kt("Không dùng ảnh poster hay ảnh tải từ mạng", p.locator("img").count() == 0 and p.locator("svg image").count() == 0 and not [u for u in mang if not u.startswith("https://fonts.")], str(mang[:3]))
    kt("Trang chủ có ô Gợi ý mua sắm ghi rõ Quảng cáo", p.locator("#side-ad .box.ad .adtag").count() == 1 and "Máy Tính Hoàng Hải" in p.inner_text("#side-ad"))
    kt("Slide nổi bật có đoạn giới thiệu", "Oppenheimer" in p.inner_text("#hero .slide.on") and len(p.inner_text("#hero .slide.on .hook")) > 30)
    p.screenshot(path=str(ANH / "01-trang-chu.png"))
    p.click('[data-act="hero"][data-dir="1"]'); p.wait_for_timeout(700)
    kt("Bấm mũi tên sang slide 2", p.get_attribute("#hero-pg button:nth-child(2)", "aria-current") == "true")
    p.click('#hero-pg [data-hp="4"]'); p.wait_for_timeout(700)
    kt("Bấm số 5 sang slide 5", p.get_attribute("#hero-pg button:nth-child(5)", "aria-current") == "true")
    p.click('[data-act="sl"][data-row="d1"][data-dir="1"]'); p.wait_for_timeout(700)
    kt("Nút cuộn hàng phim hoạt động", p.evaluate("document.querySelector('.strip[data-row=d1]').scrollLeft") > 0)

    # Kho phim + phân trang
    p.click('#nav [data-nav="all"]'); p.wait_for_timeout(200)
    kt("Bấm Kho phim: hiện đủ 130 phim", p.is_visible("#v-all") and so(p) == 130)
    kt("Trang 1 có 24 poster", p.locator("#grid .pc").count() == 24)
    kt("Có 6 trang", p.locator('#pages [data-pg]:not([aria-label])').count() == 6)
    p.click('#pages [data-pg="6"]'); p.wait_for_timeout(150)
    kt("Trang 6 có 10 poster", p.locator("#grid .pc").count() == 10)
    p.click('#pages [aria-label="Trang trước"]'); p.wait_for_timeout(150)
    kt("Nút trang trước về trang 5", p.get_attribute('#pages [data-pg="5"]', "aria-current") == "true")
    p.screenshot(path=str(ANH / "02-kho-phim.png"))
    p.go_back(); p.wait_for_timeout(300)
    kt("Nút Back của trình duyệt về trang chủ", p.is_visible("#v-home"))

    # Tìm kiếm (gõ ở trang chủ tự chuyển sang Kho phim)
    p.fill("#q", "ke danh cap"); p.wait_for_timeout(150)
    kt("Gõ tìm ở trang chủ tự sang Kho phim", p.is_visible("#v-all"))
    for tu, mong in [("ke danh cap", 1), ("Kẻ đánh cắp", 1), ("inception", 1), ("nguoi nhen", 2), ("JOHN WICK", 2), ("han quoc xuyen", 20)]:
        p.fill("#q", tu); p.wait_for_timeout(120)
        kt(f'Tìm "{tu}" ra {mong} phim', so(p) == mong, str(so(p)))
    p.fill("#q", "zzzz"); p.wait_for_timeout(120)
    kt("Không khớp thì báo trống + nút xoá lọc", p.locator(".empty").count() == 1)
    p.click(".empty [data-act=clear]"); p.wait_for_timeout(150)
    kt("Xoá lọc về 130", so(p) == 130 and p.input_value("#q") == "")

    # Thể loại qua menu
    dem = {"hd": 23, "xk": 20, "xhd": 20, "ck": 19, "sah": 16, "kh": 12, "st": 7, "ht": 7, "sm": 6}
    for g, n in dem.items():
        p.click("#nav-g"); p.wait_for_timeout(80)
        p.click(f'#menu-g [data-g="{g}"]'); p.wait_for_timeout(120)
        kt(f"Menu thể loại {g} = {n} phim", so(p) == n, str(so(p)))
    kt("Menu thể loại được tô sáng khi đang lọc nhóm", p.get_attribute("#nav-g", "aria-current") == "true")
    p.click("#nav-g"); p.wait_for_timeout(100)
    p.screenshot(path=str(ANH / "03-menu-the-loai.png"))
    p.keyboard.press("Escape"); p.wait_for_timeout(80)
    kt("Esc đóng menu thể loại", p.locator("#menu-g").is_hidden())

    # Thanh lọc
    kho(p, g="xk", sub="Thế giới song song");  kt("Xuyên không > Thế giới song song = 3", so(p) == 3)
    kho(p, ds="4");                            kt("Danh sách xã hội đen = 20", so(p) == 20)
    p.select_option("#f-ht", "Phim bộ"); p.wait_for_timeout(100)
    kt("Xã hội đen + Phim bộ = 6", so(p) == 6)
    kho(p, ds="3", ht="Phim lẻ");              kt("Xuyên không + Phim lẻ = 2", so(p) == 2)
    kho(p, nuoc="Hàn Quốc");                   kt("Quốc gia Hàn Quốc = 42", so(p) == 42, str(so(p)))
    kho(p, nam="0");                           kt("Trước 1990 = 7 phim", so(p) == 7, str(so(p)))
    kho(p, nam="2020");                        kt("Từ 2020 = 52 phim", so(p) == 52, str(so(p)))
    kt("Đường dẫn ghi rõ đang lọc gì", "Từ 2020" in p.inner_text("#crumb"))
    kho(p); p.select_option("#f-sort", "old"); p.wait_for_timeout(100)
    kt("Cũ nhất trước: đầu tiên là 7 võ sĩ đạo", "7 võ sĩ đạo" in p.locator("#grid .pc").first.inner_text())
    p.select_option("#f-sort", "new"); p.wait_for_timeout(100)
    kt("Mới nhất trước: đầu tiên kéo tới 2024", "2024" in p.locator("#grid .pc-bar").first.inner_text())
    p.select_option("#f-sort", "rank"); p.wait_for_timeout(100)

    # Menu nhanh
    for key, n in [("le", 82), ("bo", 24), ("loat", 24), ("han", 42)]:
        p.click(f'#nav [data-nav="{key}"]'); p.wait_for_timeout(120)
        kt(f"Menu {key} = {n} phim và được tô sáng", so(p) == n and p.get_attribute(f'#nav [data-nav="{key}"]', "aria-current") == "true", str(so(p)))

    # Yêu thích trên poster
    p.click('#nav [data-nav="all"]'); p.wait_for_timeout(120)
    p.click('#grid .pc-fav[data-id="d1-04"]'); p.wait_for_timeout(120)
    kt("Ngôi sao trên poster lưu yêu thích", "d1-04" in toi(p)["fav"])
    kt("Ngôi sao giữ focus sau khi vẽ lại", p.evaluate("document.activeElement.dataset.k") == "f-d1-04", str(p.evaluate("[document.activeElement.tagName,document.activeElement.className,document.activeElement.dataset.k,location.hash]")))
    p.click('#nav [data-nav="fav"]'); p.wait_for_timeout(120)
    kt("Menu Yêu thích = 1 phim", so(p) == 1)

    # Chi tiết + tìm link
    p.click('#grid .pc-p[data-id="d1-04"]'); p.wait_for_timeout(250)
    kt("Bấm poster mở chi tiết", p.locator("#dlg-film[open]").count() == 1)
    h = [unquote(x) for x in p.eval_on_selector_all("#dlg-film a.site", "els=>els.map(e=>e.href)")]
    kt("Có 10 nút tìm link, chia 3 nhóm", len(h) == 10 and p.locator("#dlg-film .sgrp").count() == 3, str(len(h)))
    kt("Nút đầu tiên: thuyết minh miễn phí (YouTube, tên Việt + năm)", h[0] == "https://www.youtube.com/results?search_query=Kẻ đánh cắp giấc mơ 2010 thuyết minh", h[0])
    kt("Có nút lồng tiếng và Vietsub", h[1].endswith("2010 lồng tiếng") and h[2].endswith("2010 vietsub"))
    kt("Nút thuyết minh trên app Việt", "Kẻ đánh cắp giấc mơ thuyết minh site:vieon.vn" in h[3], h[3])
    kt("Nút bản quyền VN đúng", "Inception" in h[4] and "site:fptplay.vn" in h[4])
    kt("Nút Netflix đúng", h[5] == "https://www.netflix.com/search?q=Inception", h[5])
    kt("Nút Google có tên, năm, tên Việt", "Inception 2010 Kẻ đánh cắp giấc mơ" in h[6], h[6])
    kt("Có tóm tắt đầy đủ", "Dom Cobb" in p.inner_text("#dlg-film .sum") and "Ranh giới" in p.inner_text("#dlg-film .sum"))
    kt("Link mở thẻ mới, an toàn", all(x == "noopener noreferrer" for x in p.eval_on_selector_all("#dlg-film a.site", "els=>els.map(e=>e.rel)")))
    kt("Hiện dòng gốc trong file", "4. Kẻ đánh cắp giấc mơ - Inception (2010)" in p.inner_text("#dlg-film"))
    pst = p.locator("#dlg-film .dban a.pst"); ph = unquote(pst.get_attribute("href") or "")
    kt("Nút 'Xem poster chính thức' mở Google Hình ảnh đúng phim, ở thẻ mới", pst.count() == 1 and "google.com/search?tbm=isch&q=Inception 2010 official poster" in ph and pst.get_attribute("target") == "_blank", ph)
    kt("Ảnh trong chi tiết ghi rõ là ảnh minh hoạ", "minh hoạ" in p.inner_text("#dlg-film .dban .minh"))
    kt("Có ô Gợi ý mua sắm, nhãn Quảng cáo", p.locator("#dlg-film section.ad .adtag").count() == 1 and p.inner_text("#dlg-film section.ad .adtag").strip().lower() == "quảng cáo")
    kt("Quảng cáo nằm sau phần tìm link, trước Link đã lưu", p.evaluate("(()=>{const s=[...document.querySelectorAll('#dlg-film .db > section')];const i=s.findIndex(x=>x.classList.contains('ad'));return i>0&&!!s[i-1].querySelector('.sgrp')&&/Link đã lưu/.test(s[i+1].textContent)})()"))
    kt("Quảng cáo cửa hàng Máy Tính Hoàng Hải gọi đúng số", p.locator('#dlg-film .adc a[href="tel:0934393404"]').count() == 1 and "Máy Tính Hoàng Hải" in p.inner_text("#dlg-film .ad"))
    kt("Gợi ý có 2 link tiếp thị liên kết (Shopee Mall, ngân hàng, TikTok Shop) kèm lời báo hoa hồng", p.locator('#dlg-film a.adc[rel^="sponsored"]').count() == 2 and p.locator('#dlg-film a.adc[href^="https://s.shopee.vn/"], #dlg-film a.adc[href^="https://shorten.asia/"]').count() == 2 and "hoa hồng" in p.inner_text("#dlg-film .ad"))
    kt("Quảng cáo có nút tắt một lần bấm và số để báo quảng cáo sai", p.locator('#dlg-film .ad [data-act="adoff"]').count() == 1 and p.locator('#dlg-film .ad .hint a[href="tel:0934393404"]').count() == 1)
    kt("Mở chi tiết phim không tự mở trang nào khác", len(ctx.pages) == 1 and p.url.startswith("file:"))
    p.click('#dlg-film [data-act="seen"]'); p.wait_for_timeout(120)
    kt("Bấm Đã xem trong chi tiết (có lưu thời điểm)", toi(p)["seen"].get("d1-04", 0) > 1000)
    p.fill("#l-u", "abc"); p.click('#f-link button[type=submit]'); p.wait_for_timeout(100)
    kt("Link sai bị báo lỗi", "chưa đúng" in p.inner_text("#l-err"))
    p.fill("#l-u", "https://www.youtube.com/watch?v=abc"); p.select_option("#l-k", "vs"); p.click('#f-link button[type=submit]'); p.wait_for_timeout(150)
    p.fill("#l-u", "fptplay.vn/xem-phim/inception"); p.fill("#l-t", "FPT Play"); p.select_option("#l-k", "tm"); p.click('#f-link button[type=submit]'); p.wait_for_timeout(150)
    kt("Link thuyết minh xếp trên link Vietsub", p.locator("#dlg-film .links li").first.inner_text().startswith("Thuyết minh"))
    kt("Lưu link tự thêm https", p.locator('#dlg-film .links a[href="https://fptplay.vn/xem-phim/inception"]').count() == 1)
    p.fill("#l-u", "https://fptplay.vn/xem-phim/inception"); p.click('#f-link button[type=submit]'); p.wait_for_timeout(100)
    kt("Không lưu trùng link", "đã lưu rồi" in p.inner_text("#l-err"))
    p.screenshot(path=str(ANH / "04-chi-tiet-phim.png"))
    p.keyboard.press("Escape"); p.wait_for_timeout(150)
    kt("Esc đóng chi tiết", p.locator("#dlg-film[open]").count() == 0)
    t = p.locator('#grid .pc[data-id="d1-04"]').inner_text()
    kt("Poster hiện nhãn Link thuyết minh và Đã xem", "Link thuyết minh" in t and "Đã xem" in t, t)
    p.select_option("#f-tt", "tm"); p.wait_for_timeout(120)
    kt("Lọc 'Có link thuyết minh' = 1", so(p) == 1)
    p.select_option("#f-tt", "all"); p.wait_for_timeout(120)
    p.hover('#grid .pc-p[data-id="d1-04"]'); p.wait_for_timeout(500)
    kt("Rê chuột hiện đoạn giới thiệu", p.evaluate("getComputedStyle(document.querySelector('#grid .pc-p[data-id=\\'d1-04\\'] .pv')).opacity") == "1" and "Dom Cobb" in p.inner_text('#grid .pc-p[data-id="d1-04"] .pv'))
    p.screenshot(path=str(ANH / "08-re-chuot-gioi-thieu.png"))

    # Tải lại trang
    p.reload(wait_until="domcontentloaded"); p.wait_for_timeout(800)
    kt("Tải lại vẫn ở Kho phim", p.is_visible("#v-all"))
    p.click('.logo'); p.wait_for_timeout(200)
    st = p.inner_text("#stats").replace("\n", " ")
    kt("Tải lại vẫn còn đã xem, yêu thích, link", "1 đã xem" in st and "1 yêu thích" in st and "1 phim có link" in st, st)
    kt("Có hàng Phim anh yêu thích trên trang chủ", p.locator("#h-fav").count() == 1)
    p.click('#stats [data-tt="link"]'); p.wait_for_timeout(150)
    kt("Bấm ô 'phim có link' lọc ra 1 phim", so(p) == 1)

    # Trang tìm kiếm tự thêm
    p.click("#btn-set"); p.wait_for_timeout(200)
    p.fill("#s-n", "Thử"); p.fill("#s-u", "ftp://x/{goc}"); p.click('#f-site button[type=submit]'); p.wait_for_timeout(100)
    kt("Mẫu link không phải https bị từ chối", "https" in p.inner_text("#s-err"))
    p.fill("#s-u", "https://example.com/tim?q={goc}&y={nam}"); p.click('#f-site button[type=submit]'); p.wait_for_timeout(150)
    kt("Thêm trang tìm kiếm mới", p.locator("#dlg-set .srow input[data-site]").count() == 11)
    p.uncheck("#st-nf"); p.wait_for_timeout(100)
    p.click('#dlg-set [data-act="close"]'); p.wait_for_timeout(100)
    p.click('#grid .pc-p[data-id="d1-04"]'); p.wait_for_timeout(250)
    h = [unquote(x) for x in p.eval_on_selector_all("#dlg-film a.site", "els=>els.map(e=>e.href)")]
    kt("Tắt Netflix thì nút Netflix biến mất", not any("netflix.com/search" in x for x in h))
    kt("Trang tự thêm ghép đúng tên và năm", "https://example.com/tim?q=Inception&y=2010" in h)
    p.keyboard.press("Escape"); p.wait_for_timeout(100)

    # Sao lưu / xoá / khôi phục
    p.click("#btn-set"); p.wait_for_timeout(200)
    sao_luu = p.input_value("#bk"); d = json.loads(sao_luu)
    kt("Dữ liệu sao lưu đủ phần (có hồ sơ)", d.get("app") == "loc-phim" and "d1-04" in d["profiles"]["khach"]["seen"] and "d1-04" in d["links"] and len(d["sites"]) == 1)
    p.click('#dlg-set [data-act="wipe"]'); p.wait_for_timeout(80)
    kt("Xoá hết cần bấm 2 lần", len(toi(p)["seen"]) == 1)
    p.click('#dlg-set [data-act="wipe"]'); p.wait_for_timeout(150)
    kt("Bấm lần 2 thì xoá hết", len(toi(p)["seen"]) == 0 and not luu(p)["links"])
    p.fill("#bk", "không phải json"); p.click('#dlg-set [data-act="restore"]'); p.wait_for_timeout(80)
    kt("Dán sai thì báo lỗi", "không phải" in p.inner_text("#bk-msg"))
    p.fill("#bk", sao_luu); p.click('#dlg-set [data-act="restore"]'); p.wait_for_timeout(80)
    p.click('#dlg-set [data-act="restore"]'); p.wait_for_timeout(150)
    s = luu(p); m0 = s["profiles"]["khach"]
    kt("Khôi phục lại đủ dữ liệu", "d1-04" in m0["seen"] and "d1-04" in m0["fav"] and "d1-04" in s["links"] and len(s["sites"]) == 1)
    p.click('#dlg-set [data-act="close"]'); p.wait_for_timeout(100)

    # Thêm / xoá phim
    p.click("#btn-add"); p.wait_for_timeout(200)
    p.click('#f-add button[type=submit]'); p.wait_for_timeout(80)
    kt("Thêm phim thiếu tên bị báo", "tên" in p.inner_text("#a-err"))
    p.fill("#a-vi", "Lật mặt 7"); p.fill("#a-en", "Face Off 7"); p.fill("#a-y", "2024"); p.fill("#a-nuoc", "Việt Nam")
    p.select_option("#a-g", "ck"); p.click('#f-add button[type=submit]'); p.wait_for_timeout(250)
    kt("Thêm phim: tổng 131, đang lọc phim tự thêm = 1", "131" in p.inner_text("#rcount") and so(p) == 1)
    p.locator("#grid .pc-p").first.click(); p.wait_for_timeout(250)
    p.click('#dlg-film [data-act="delfilm"]'); p.wait_for_timeout(80)
    p.click('#dlg-film [data-act="delfilm"]'); p.wait_for_timeout(250)
    kt("Xoá phim tự thêm (bấm 2 lần) về 130", "/ 130" in p.inner_text("#rcount"))

    # Phím tắt
    p.click('.logo'); p.wait_for_timeout(200)
    p.mouse.click(5, 880); p.keyboard.press("/")
    kt("Phím / đưa con trỏ vào ô tìm", p.evaluate("document.activeElement.id") == "q")

    # Lịch sử tìm kiếm
    p.click('.logo'); p.wait_for_timeout(200)
    p.fill("#q", "inception"); p.wait_for_timeout(1800)
    kt("Gõ tìm tự lưu lịch sử", toi(p)["hist"][0]["q"] == "inception")
    p.fill("#q", "vincenzo"); p.press("#q", "Enter"); p.wait_for_timeout(200)
    kt("Bấm Tìm kiếm lưu lịch sử ngay", toi(p)["hist"][0]["q"] == "vincenzo")
    p.fill("#q", ""); p.wait_for_timeout(100); p.focus("#q"); p.wait_for_timeout(150)
    kt("Ô tìm trống thì hiện 'Tìm gần đây'", p.is_visible("#q-hist") and "inception" in p.inner_text("#q-hist"))
    p.screenshot(path=str(ANH / "09-tim-gan-day.png"))
    p.click('#q-hist [data-qh="1"]'); p.wait_for_timeout(200)
    kt("Bấm mục lịch sử thì tìm lại", p.input_value("#q") == "inception" and so(p) == 1)

    # Đăng nhập bằng hồ sơ
    p.click("#btn-acc"); p.wait_for_timeout(200)
    kt("Mở bảng đăng nhập", p.locator("#dlg-acc[open]").count() == 1)
    p.fill("#acc-nn", "Anh Hải"); p.fill("#acc-np", "12"); p.click('[data-accf="new"] button[type=submit]'); p.wait_for_timeout(200)
    kt("Mã PIN sai dạng bị báo", "4 đến 6" in p.inner_text("#dlg-acc"))
    p.fill("#acc-nn", "Anh Hải"); p.fill("#acc-np", "1234")
    if p.locator("#acc-mv").count(): p.check("#acc-mv")
    p.click('[data-accf="new"] button[type=submit]'); p.wait_for_timeout(300)
    s = luu(p)
    kt("Tạo hồ sơ Anh Hải và đăng nhập", s["profiles"][s["cur"]]["name"] == "Anh Hải" and p.inner_text("#acc-name") == "Anh Hải")
    kt("Dữ liệu Khách chuyển sang hồ sơ mới", "d1-04" in toi(p)["seen"] and toi(p)["hist"][0]["q"] == "inception" and not s["profiles"]["khach"]["seen"])
    kt("Mã PIN không lưu dạng chữ thường", toi(p)["pin"] and "1234" not in json.dumps(s))
    kt("Bảng hồ sơ liệt kê phim đã xem và lịch sử tìm", "Kẻ đánh cắp giấc mơ" in p.inner_text("#dlg-acc") and "vincenzo" in p.inner_text("#dlg-acc"))
    p.screenshot(path=str(ANH / "10-ho-so-dang-nhap.png"))
    p.click('#dlg-acc [data-acc="out"]'); p.wait_for_timeout(200)
    kt("Đăng xuất về Khách", luu(p)["cur"] == "khach" and p.inner_text("#acc-name") == "Đăng nhập")
    p.click('#dlg-acc [data-acc="use"]'); p.wait_for_timeout(200)
    p.fill("#acc-in", "9999"); p.click('[data-accf="in"] button[type=submit]'); p.wait_for_timeout(200)
    kt("Sai mã PIN không vào được", luu(p)["cur"] == "khach" and "chưa đúng" in p.inner_text("#dlg-acc"))
    p.fill("#acc-in", "1234"); p.click('[data-accf="in"] button[type=submit]'); p.wait_for_timeout(250)
    kt("Đúng mã PIN thì đăng nhập lại", p.inner_text("#acc-name") == "Anh Hải")
    p.keyboard.press("Escape"); p.wait_for_timeout(100)
    p.reload(wait_until="domcontentloaded"); p.wait_for_timeout(800)
    kt("Tải lại vẫn giữ đăng nhập", p.inner_text("#acc-name") == "Anh Hải")
    p.click('#nav [data-nav="all"]'); p.wait_for_timeout(150)
    p.click('#grid .pc-p[data-id="d1-05"]'); p.wait_for_timeout(250)
    p.fill("#l-u", "https://www.youtube.com/watch?v=matrix"); p.select_option("#l-k", "tm"); p.click('#f-link button[type=submit]'); p.wait_for_timeout(150)
    with ctx.expect_page() as moi:
        p.click('#dlg-film .links a[data-saved]')
    moi.value.close(); p.wait_for_timeout(300)
    kt("Bấm link đã lưu thì tự đánh dấu đã xem", toi(p)["seen"].get("d1-05", 0) > 1000)
    p.keyboard.press("Escape"); p.wait_for_timeout(100)

    # Tiếp thị liên kết: bản thử có link sàn (sản phẩm giả, chỉ để kiểm tra cách hiện)
    goc = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    sp_goc = goc.split("const SP=", 1)[1].split(";\n", 1)[0]
    sp_thu = json.loads(sp_goc) + [
        {"id": "t-tv", "loai": "aff", "ten": "Tivi thử 43 inch", "mo_ta": "Sản phẩm thử", "san": "Shopee", "gia": "5.990.000đ", "dien_thoai": "", "link": "https://s.shopee.vn/thu-tv", "nhom": ["all"]},
        {"id": "t-loa", "loai": "aff", "ten": "Loa thử", "mo_ta": "", "san": "Lazada", "gia": "", "dien_thoai": "", "link": "https://c.lazada.vn/thu-loa", "nhom": ["all"]},
        {"id": "t-kh", "loai": "aff", "ten": "Mô hình tàu vũ trụ thử", "mo_ta": "", "san": "TikTok Shop", "gia": "", "dien_thoai": "", "link": "https://vt.tiktok.com/thu-kh", "nhom": ["kh"]},
        {"id": "t-het", "loai": "aff", "ten": "Ưu đãi đã hết hạn", "mo_ta": "", "san": "Shopee", "gia": "", "dien_thoai": "", "link": "https://s.shopee.vn/thu-het", "nhom": ["all"], "het_han": "2020-01-01"}]
    ban_thu = ANH / "ban-thu-tiep-thi.html"
    ban_thu.write_text(goc.replace("const SP=" + sp_goc + ";", "const SP=" + json.dumps(sp_thu, ensure_ascii=False) + ";", 1), encoding="utf-8")
    t = ctx.new_page(); t.on("pageerror", lambda e: loi_js.append(str(e)))
    t.add_init_script("window.__mo=0;const __o=window.open;window.open=function(){window.__mo++;return __o.apply(this,arguments)}")
    t.goto(ban_thu.as_uri(), wait_until="domcontentloaded"); t.wait_for_timeout(900)
    kt("Trang chủ: gợi ý có link sàn kèm lời báo hoa hồng", t.locator("#side-ad a.adc").count() >= 1 and "hoa hồng" in t.inner_text("#side-ad"))
    t.fill("#q", "vincenzo"); t.wait_for_timeout(300); t.click('#grid .pc-p[data-id="d4-20"]'); t.wait_for_timeout(300)
    ids = t.eval_on_selector_all("#dlg-film .adc", "els=>els.map(e=>e.dataset.ad||e.querySelector('[data-ad]').dataset.ad)")
    kt("Chi tiết phim hiện tối đa 3 gợi ý, có cả cửa hàng", len(ids) == 3 and "mthh" in ids, str(ids))
    rel = t.eval_on_selector_all("#dlg-film a.adc", "els=>els.map(e=>e.rel+'|'+e.target)")
    kt("Link sàn gắn nhãn sponsored và mở ở thẻ mới", rel and all(x.startswith("sponsored") and x.endswith("|_blank") for x in rel), str(rel))
    kt("Có lời báo hoa hồng, quyền lợi khách không đổi, chỉ mở khi tự bấm", all(k in t.inner_text("#dlg-film .ad") for k in ("hoa hồng", "quyền lợi của bạn không đổi", "tự bấm")))
    kt("Sản phẩm theo thể loại chỉ hiện ở phim đúng thể loại", "t-kh" not in ids and "t-kh" in t.evaluate("adPick({id:'a',g:'kh'},9).map(p=>p.id)") and "t-kh" not in t.evaluate("adPick({id:'a',g:'xhd'},9).map(p=>p.id)"))
    kt("Mở phim không tự bật cửa sổ hay chuyển trang sàn", t.evaluate("window.__mo") == 0 and len(ctx.pages) == 2 and t.url.startswith("file:") and not [u for u in mang if "shopee" in u or "lazada" in u or "tiktok" in u or "shorten.asia" in u])
    t.screenshot(path=str(ANH / "11-goi-y-mua-sam.png"))
    with ctx.expect_page() as moi:
        t.click("#dlg-film a.site >> nth=0")
    moi.value.close(); t.wait_for_timeout(200)
    kt("Bấm link xem phim chỉ mở trang xem, không kèm trang sàn", len(ctx.pages) == 2 and any("youtube.com" in u for u in mang) and not [u for u in mang if "shopee" in u or "lazada" in u or "tiktok" in u or "shorten.asia" in u])
    href = t.get_attribute("#dlg-film a.adc >> nth=0", "href")
    with ctx.expect_page() as moi:
        t.click("#dlg-film a.adc >> nth=0")
    moi.value.close(); t.wait_for_timeout(200)
    kt("Khách tự bấm gợi ý thì mới mở trang sàn", any(u.startswith(href) for u in mang), str(mang[-2:]))
    kt("Gợi ý đã hết hạn tự ẩn", "t-het" not in t.evaluate("adPick({id:'a',g:'kh'},99).map(p=>p.id)") and "t-tv" in t.evaluate("adPick({id:'a',g:'kh'},99).map(p=>p.id)"))
    t.click('#dlg-film .ad [data-act="adoff"]'); t.wait_for_timeout(200)
    kt("Bấm 'Tắt gợi ý' thì ẩn quảng cáo ở chi tiết và trang chủ", t.locator("#dlg-film .ad").count() == 0 and t.locator("#side-ad .ad").count() == 0 and t.locator("#dlg-film[open]").count() == 1)
    t.keyboard.press("Escape"); t.wait_for_timeout(100); t.reload(wait_until="domcontentloaded"); t.wait_for_timeout(700)
    kt("Tải lại vẫn giữ trạng thái tắt gợi ý", t.locator("#side-ad .ad").count() == 0)
    t.click("#btn-set"); t.wait_for_timeout(200)
    kt("Trong Nguồn tìm & sao lưu có ô bật lại gợi ý (đang tắt)", t.locator("#ad-on").count() == 1 and not t.is_checked("#ad-on"))
    t.check("#ad-on"); t.wait_for_timeout(150); t.keyboard.press("Escape"); t.wait_for_timeout(150)
    kt("Bật lại thì gợi ý hiện trở lại", t.locator("#side-ad .ad").count() == 1)
    t.close()

    # Điện thoại
    m = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    m.route("**/fonts.*/**", lambda r: r.abort())
    q = m.new_page(); q.on("pageerror", lambda e: loi_js.append(str(e)))
    q.goto(APP, wait_until="domcontentloaded"); q.wait_for_timeout(1200)
    kt("Điện thoại: trang chủ không tràn ngang", q.evaluate("document.documentElement.scrollWidth") <= 390, str(q.evaluate("document.documentElement.scrollWidth")))
    q.screenshot(path=str(ANH / "05-dien-thoai-trang-chu.png"))
    q.click('#nav [data-nav="all"]'); q.wait_for_timeout(250)
    kt("Điện thoại: Kho phim không tràn ngang", q.evaluate("document.documentElement.scrollWidth") <= 390)
    kt("Điện thoại: poster 2 cột", q.evaluate("getComputedStyle(document.querySelector('#grid')).gridTemplateColumns.split(' ').length") == 2)
    q.screenshot(path=str(ANH / "06-dien-thoai-kho-phim.png"))
    q.click('#grid .pc-p >> nth=0'); q.wait_for_timeout(300)
    kt("Điện thoại: chi tiết không tràn ngang", q.evaluate("(d=>d.scrollWidth<=d.clientWidth)(document.querySelector('#dlg-film'))"))
    q.screenshot(path=str(ANH / "07-dien-thoai-chi-tiet.png"))
    kt("Điện thoại: nút poster không đè nhãn thể loại", q.evaluate("(()=>{const a=document.querySelector('#dlg-film .pst').getBoundingClientRect(),b=document.querySelector('#dlg-film .dban .tags2').getBoundingClientRect(),c=document.querySelector('#dlg-film .dban .minh').getBoundingClientRect();const x=(u,v)=>u.left<v.right&&v.left<u.right&&u.top<v.bottom&&v.top<u.bottom;return !x(a,b)&&!x(a,c)})()"))
    q.keyboard.press("Escape"); q.wait_for_timeout(100)
    q.click("#btn-acc"); q.wait_for_timeout(200)
    kt("Điện thoại: bảng đăng nhập không tràn ngang", q.evaluate("(d=>d.scrollWidth<=d.clientWidth)(document.querySelector('#dlg-acc'))"))

    kt("Không có lỗi JavaScript", not loi_js, "; ".join(loi_js))
    b.close()

dat = sum(1 for _, ok, _ in ket_qua if ok)
print(f"\nKẾT QUẢ: {dat}/{len(ket_qua)} đạt")
(ANH / "ket-qua.txt").write_text("\n".join(("ĐẠT  " if ok else "LỖI  ") + t + (f" [{c}]" if c and not ok else "") for t, ok, c in ket_qua) + f"\n\nKẾT QUẢ: {dat}/{len(ket_qua)} đạt\n", encoding="utf-8")
sys.exit(0 if dat == len(ket_qua) else 1)

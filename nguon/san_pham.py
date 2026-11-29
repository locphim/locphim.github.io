# -*- coding: utf-8 -*-
"""Gợi ý mua sắm hiện trong app (quảng cáo công khai, chỉ mở khi khách tự bấm).
loai: "shop" = cửa hàng của anh Hải, "aff" = link tiếp thị liên kết (Shopee/Lazada/TikTok Shop).
nhom: mã thể loại phim để hiện đúng chỗ (hd, xk, xhd, ck, sah, kh, st, ht, sm) hoặc "all".
Không ghi giá vì giá trên sàn thay đổi liên tục; khách bấm vào xem giá thật.
"nut" (không bắt buộc): chữ trên nút, mặc định "Xem trên <sàn>". Dùng cho chiến dịch trả tiền theo lượt mở tài khoản (CPA),
ví dụ {"id": "cpa-vpbank-neo", "loai": "aff", "ten": "Mở tài khoản VPBank NEO", "mo_ta": "...", "san": "VPBank NEO",
"nut": "Mở tài khoản", "link": "<link từ Ecomobi/AccessTrade>", "nhom": ["all"]}.
Không đưa app vay tiền vào gợi ý.
"het_han" (không bắt buộc, dạng YYYY-MM-DD): qua ngày này app tự ẩn gợi ý.
Link MB Bank, VPBank NEO, TikTok Shop lấy ngày 29/11/2026 trong tài khoản ACCESSTRADE của anh Hải (shorten.asia).
Link Shopee lấy ngày 29/11/2026 trong trang Tiếp thị liên kết của anh Hải (Hoa hồng Sản phẩm, lọc Shopee Mall).
"""

SAN_PHAM = [
    {
        "id": "mthh",
        "loai": "shop",
        "ten": "Máy Tính Hoàng Hải",
        "mo_ta": "Laptop cũ giá tốt để xem phim, học tập, làm việc. Nhận sửa máy tính, cài đặt phần mềm.",
        "san": "Cửa hàng của Lọc Phim",
        "dien_thoai": "0934.393.404",
        "link": "",
        "nhom": ["all"],
    },
    {
        "id": "cpa-mb-bank",
        "loai": "aff",
        "ten": "Mở tài khoản MB Bank miễn phí",
        "mo_ta": "Ngân hàng Quân đội. Tải app MB Bank và mở tài khoản ngay trên điện thoại, không cần ra quầy.",
        "san": "MB Bank",
        "nut": "Mở tài khoản MB Bank",
        "link": "https://shorten.asia/z8GeucD9",
        "nhom": ["all"],
    },
    {
        "id": "cpa-vpbank-neo",
        "loai": "aff",
        "ten": "Mở tài khoản VPBank NEO",
        "mo_ta": "Ngân hàng số của VPBank. Tải app, mở tài khoản và xác thực khuôn mặt trong vài phút.",
        "san": "VPBank NEO",
        "nut": "Mở tài khoản VPBank NEO",
        "link": "https://shorten.asia/gb6B3eqJ",
        "nhom": ["all"],
    },
    {
        "id": "tts-hang-moi-mua-ngay",
        "loai": "aff",
        "ten": "TikTok Shop: Hàng mới mua ngay",
        "mo_ta": "Chương trình ưu đãi hàng mới trên TikTok Shop, đến hết 31/12/2026.",
        "san": "TikTok Shop",
        "link": "https://shorten.asia/cCAUnmYy",
        "het_han": "2026-12-31",
        "nhom": ["all"],
    },
    {
        "id": "sp-tivi-xiaomi-s-55",
        "loai": "aff",
        "ten": "Tivi Xiaomi TV S Mini LED 55 inch 2026",
        "mo_ta": "Màn 4K Mini LED, Google TV, bảo hành tại nhà 24 tháng. Hàng Shopee Mall.",
        "san": "Shopee",
        "link": "https://s.shopee.vn/8KrSYXEmUX",
        "nhom": ["all"],
    },
    {
        "id": "sp-may-chieu-xiaomi-l1",
        "loai": "aff",
        "ten": "Máy chiếu Xiaomi Smart Projector L1",
        "mo_ta": "Chiếu phim lên tường như rạp tại nhà. Hàng chính hãng, bảo hành 12 tháng.",
        "san": "Shopee",
        "link": "https://s.shopee.vn/7pvBxZ5ai4",
        "nhom": ["all"],
    },
    {
        "id": "sp-tv-box-xiaomi-s3",
        "loai": "aff",
        "ten": "Xiaomi TV Box S (thế hệ 3)",
        "mo_ta": "Biến tivi thường thành tivi thông minh để xem YouTube, Netflix, FPT Play.",
        "san": "Shopee",
        "link": "https://s.shopee.vn/20xP0rrrSC",
        "nhom": ["all"],
    },
    {
        "id": "sp-loa-robot-rb120",
        "loai": "aff",
        "ten": "Loa Bluetooth mini ROBOT RB120",
        "mo_ta": "Nhỏ gọn, bass mạnh, cắm được thẻ nhớ và USB, dùng được cho máy tính.",
        "san": "Shopee",
        "link": "https://s.shopee.vn/6fjEZMpvua",
        "nhom": ["all"],
    },
    {
        "id": "sp-tai-nghe-redmi-buds-6-play",
        "loai": "aff",
        "ten": "Tai nghe Bluetooth Xiaomi Redmi Buds 6 Play",
        "mo_ta": "Pin tới 36 giờ, xem phim đêm không làm phiền người bên cạnh.",
        "san": "Shopee",
        "link": "https://s.shopee.vn/3g5czs3liA",
        "nhom": ["all"],
    },
]

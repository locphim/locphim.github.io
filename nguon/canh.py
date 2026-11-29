# -*- coding: utf-8 -*-
"""Bối cảnh + bảng màu cho ảnh thu nhỏ từng phim (hình vẽ minh hoạ, không phải poster gốc).
Cảnh: nui, thanh-pho-dem, vien-tay, ky-ao, man-hinh, vu-tru, duong-pho, lang-que, cung-dien, thanh-co,
thap-cao, sa-mac, nha-tu, bien, tuyet, song-bac, khu-o-chuot, rung-nhiet-doi, rung, chien-truong,
truong-hoc, nguyen-tu, gia-dinh, cau, bep, day-bien, mua, duong-ham, toa-an.
Màu: dem, hoang-hon, ngay, lua, xanh, vang, lanh, hong, bien, xam, tim."""

CANH = {
# DS1
"d1-01": ("nui", "hoang-hon"), "d1-02": ("thanh-pho-dem", "dem"), "d1-03": ("vien-tay", "vang"),
"d1-04": ("ky-ao", "xam"), "d1-05": ("man-hinh", "dem"), "d1-06": ("vu-tru", "dem"),
"d1-07": ("thanh-pho-dem", "hong"), "d1-08": ("duong-pho", "lua"), "d1-09": ("lang-que", "xam"),
"d1-10": ("cung-dien", "xam"), "d1-11": ("thanh-co", "vang"), "d1-12": ("thanh-pho-dem", "xam"),
"d1-13": ("sa-mac", "vang"), "d1-14": ("thap-cao", "hoang-hon"), "d1-15": ("vu-tru", "lanh"),
"d1-16": ("nha-tu", "xam"), "d1-17": ("lang-que", "vang"), "d1-18": ("thap-cao", "lua"),
"d1-19": ("thanh-pho-dem", "lua"), "d1-20": ("nui", "xam"), "d1-21": ("thanh-co", "hoang-hon"),
"d1-22": ("thap-cao", "ngay"), "d1-23": ("sa-mac", "lua"), "d1-24": ("nui", "xanh"),
"d1-25": ("tuyet", "lanh"), "d1-26": ("vu-tru", "hong"), "d1-27": ("song-bac", "dem"),
"d1-28": ("thanh-pho-dem", "lanh"), "d1-29": ("khu-o-chuot", "hoang-hon"), "d1-30": ("rung-nhiet-doi", "bien"),
"d1-31": ("thap-cao", "lua"), "d1-32": ("thanh-pho-dem", "lanh"), "d1-33": ("vu-tru", "ngay"),
"d1-34": ("rung", "xanh"), "d1-35": ("duong-pho", "xam"), "d1-36": ("rung-nhiet-doi", "xanh"),
"d1-37": ("thap-cao", "xam"), "d1-38": ("mua", "dem"), "d1-39": ("thanh-pho-dem", "vang"),
"d1-40": ("sa-mac", "hoang-hon"), "d1-41": ("cung-dien", "vang"), "d1-42": ("rung", "xam"),
"d1-43": ("thap-cao", "dem"), "d1-44": ("thanh-pho-dem", "lua"), "d1-45": ("thap-cao", "hong"),
"d1-46": ("ky-ao", "hong"), "d1-47": ("rung", "hong"), "d1-48": ("lang-que", "lua"),
"d1-49": ("duong-pho", "hoang-hon"), "d1-50": ("duong-pho", "xam"), "d1-51": ("nui", "tim"),
"d1-52": ("chien-truong", "vang"), "d1-53": ("thanh-pho-dem", "vang"), "d1-54": ("duong-pho", "dem"),
"d1-55": ("chien-truong", "lua"),
# DS2
"d2-01": ("truong-hoc", "vang"), "d2-02": ("thanh-pho-dem", "tim"), "d2-03": ("nguyen-tu", "lua"),
"d2-04": ("ky-ao", "hong"), "d2-05": ("gia-dinh", "dem"), "d2-06": ("cau", "hoang-hon"),
"d2-07": ("gia-dinh", "xam"), "d2-08": ("vu-tru", "tim"), "d2-09": ("gia-dinh", "lanh"),
"d2-10": ("man-hinh", "xam"), "d2-11": ("vien-tay", "hoang-hon"), "d2-12": ("thanh-pho-dem", "tim"),
"d2-13": ("ky-ao", "xanh"), "d2-14": ("thanh-co", "vang"), "d2-15": ("bep", "vang"),
"d2-16": ("sa-mac", "vang"), "d2-17": ("bien", "ngay"), "d2-18": ("gia-dinh", "ngay"),
"d2-19": ("ky-ao", "tim"), "d2-20": ("man-hinh", "ngay"), "d2-21": ("ky-ao", "ngay"),
"d2-22": ("ky-ao", "lua"), "d2-23": ("thanh-pho-dem", "vang"), "d2-24": ("gia-dinh", "hong"),
"d2-25": ("gia-dinh", "hoang-hon"), "d2-26": ("rung", "xam"), "d2-27": ("bien", "hoang-hon"),
"d2-28": ("rung-nhiet-doi", "hoang-hon"), "d2-29": ("cau", "xam"), "d2-30": ("duong-ham", "tim"),
"d2-31": ("thanh-co", "hoang-hon"), "d2-32": ("sa-mac", "hong"), "d2-33": ("thap-cao", "vang"),
"d2-34": ("day-bien", "bien"), "d2-35": ("duong-pho", "lua"),
# DS3
"d3-01": ("cung-dien", "hoang-hon"), "d3-02": ("cung-dien", "lua"), "d3-03": ("cung-dien", "xam"),
"d3-04": ("cung-dien", "hong"), "d3-05": ("thanh-pho-dem", "ngay"), "d3-06": ("nui", "lanh"),
"d3-07": ("thanh-pho-dem", "xam"), "d3-08": ("mua", "ngay"), "d3-09": ("cung-dien", "dem"),
"d3-10": ("truong-hoc", "hoang-hon"), "d3-11": ("man-hinh", "tim"), "d3-12": ("thanh-pho-dem", "dem"),
"d3-13": ("duong-ham", "xam"), "d3-14": ("cung-dien", "vang"), "d3-15": ("mua", "xanh"),
"d3-16": ("thanh-pho-dem", "lanh"), "d3-17": ("cung-dien", "tim"), "d3-18": ("bep", "tim"),
"d3-19": ("truong-hoc", "ngay"), "d3-20": ("thap-cao", "lanh"),
# DS4
"d4-01": ("thanh-pho-dem", "lua"), "d4-02": ("thanh-pho-dem", "xam"), "d4-03": ("thanh-pho-dem", "vang"),
"d4-04": ("truong-hoc", "xam"), "d4-05": ("nha-tu", "xanh"), "d4-06": ("mua", "dem"),
"d4-07": ("bien", "hoang-hon"), "d4-08": ("mua", "lua"), "d4-09": ("thanh-pho-dem", "lanh"),
"d4-10": ("bien", "vang"), "d4-11": ("song-bac", "vang"), "d4-12": ("toa-an", "xam"),
"d4-13": ("thap-cao", "dem"), "d4-14": ("nha-tu", "xam"), "d4-15": ("duong-ham", "lua"),
"d4-16": ("duong-pho", "dem"), "d4-17": ("mua", "lua"), "d4-18": ("man-hinh", "dem"),
"d4-19": ("nha-tu", "tim"), "d4-20": ("toa-an", "vang"),
}

CANH_HOP_LE = {"nui", "thanh-pho-dem", "vien-tay", "ky-ao", "man-hinh", "vu-tru", "duong-pho", "lang-que",
    "cung-dien", "thanh-co", "thap-cao", "sa-mac", "nha-tu", "bien", "tuyet", "song-bac", "khu-o-chuot",
    "rung-nhiet-doi", "rung", "chien-truong", "truong-hoc", "nguyen-tu", "gia-dinh", "cau", "bep",
    "day-bien", "mua", "duong-ham", "toa-an"}
MAU_HOP_LE = {"dem", "hoang-hon", "ngay", "lua", "xanh", "vang", "lanh", "hong", "bien", "xam", "tim"}

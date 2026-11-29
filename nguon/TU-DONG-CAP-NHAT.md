# Quy trình tự động cập nhật phim mới cho Lọc Phim

Người chạy: Claude, theo lịch mỗi tuần (tác vụ "Lọc Phim: tự cập nhật phim mới").
Chủ trang là anh Hoàng Hải. Anh đã yêu cầu chạy ngầm, **không gửi báo cáo hay thông báo cho anh**.

Thư mục này chứa toàn bộ mã nguồn của https://locphim.github.io. File `index.html` ở thư mục gốc kho là bản đóng gói.

## Nguyên tắc

- Chỉ lấy tin phim mới từ **nguồn hợp pháp**: bảng xếp hạng Netflix, nền tảng có bản quyền, báo chí chính thống, Wikipedia, IMDb.
  - **Không** đọc hay dùng các trang phim lậu (motchill, coiphim, phimmoi và các trang tương tự). Các trang này tự chuyển người xem sang trang cờ bạc. Gắn trang với chúng cũng làm hỏng tài khoản tiếp thị liên kết.
- Mỗi lần thêm **tối đa 4 phim**. Mỗi phim phải xác minh được tên gốc, năm, quốc gia và hình thức qua ít nhất một nguồn đáng tin.
  - Không xác minh được thì bỏ qua phim đó. Không tự bịa tên tiếng Việt.
- Tóm tắt: tự viết 2 đến 3 câu tiếng Việt.
  - Câu đầu giới thiệu ngắn, vì app dùng câu này làm đoạn hiện khi rê chuột.
  - Không tiết lộ kết phim. Không chép nguyên văn từ nguồn.
- Ảnh phim là tranh vẽ bối cảnh có sẵn trong app (chọn `c` và `cm`). Không dùng poster hay ảnh diễn viên.
- **Chỉ sửa `phim_moi.json`, `nhat-ky.md` và `../index.html`.**
  - Không sửa `mau.html`, `dong_goi.py`, `kiem_thu*.py`, `du_lieu.py`, `tom_tat.py`, `canh.py`.
  - Không sửa `san_pham.py`, vì đó là quảng cáo của anh Hải.
- Mục `phim_moi.json` giữ tối đa 40 phim. Khi vượt, xoá phim có ngày `them` cũ nhất.
- `phim_yeu_thich.json` (danh sách 7 "Phim được nhiều người yêu thích") và `bo_suu_tap.json` (bộ sưu tập theo chủ đề, ví dụ "Tài phiệt, trùng sinh & báo thù") do Claude soạn theo yêu cầu của anh Hải. Lần chạy hằng tuần **không sửa** hai file này.
  - Phim đã có trong hai file này thì không thêm lại vào `phim_moi.json`. `dong_goi.py` cũng báo trùng.

## Các bước

1. **Lấy mã nguồn.**
   - Gọi `add_repo(owner="locphim", repo="locphim.github.io", access="push")`.
   - Clone theo hướng dẫn công cụ trả về, rồi `cd <kho>/nguon`.
   - Nếu thiếu Playwright thì cài: `pip install playwright --break-system-packages && python3 -m playwright install chromium`.
2. **Tìm phim đang được xem nhiều ở Việt Nam.**
   - Netflix Top 10 Việt Nam:
     - phim lẻ: https://www.netflix.com/tudum/top10/vietnam
     - phim bộ: https://www.netflix.com/tudum/top10/vietnam/tv
     - Nếu hai địa chỉ trên không đọc được, dùng bản https://www.netflix.com/tudum/top10/es/vietnam/films (tên phim bằng tiếng Tây Ban Nha, cần đối chiếu tên gốc).
   - Có thể thêm tin phim chiếu rạp hoặc phim Hàn đang hot từ báo chính thống (vnexpress.net, tuoitre.vn, thanhnien.vn).
3. **Chọn phim** hợp với 9 thể loại của app.
   - Ưu tiên phim hành động, phim Hàn (xuyên không, xã hội đen), siêu anh hùng, khoa học viễn tưởng, sử thi và phim Việt nổi bật.
   - Bỏ qua chương trình thực tế, phim tài liệu, talkshow, phim người lớn.
   - Bỏ qua phim đã có trong app. `dong_goi.py` cũng tự báo lỗi nếu trùng.
4. **Xác minh và viết mục mới** vào cuối `phim_moi.json`, đúng mẫu:

```json
{"id": "m-ten-phim-khong-dau-nam", "vi": "Tên tiếng Việt chính thức hoặc để trống", "en": "Tên gốc", "y": "2026",
 "g": "hd", "sub": "Điệp viên", "nuoc": "Hàn Quốc", "ht": "Phim bộ",
 "sum": "Câu giới thiệu ngắn. Câu thứ hai. Câu thứ ba (tuỳ).", "award": "", "c": "thanh-pho-dem", "cm": "dem",
 "them": "YYYY-MM-DD (ngày chạy)", "nguon": "https://link-nguon-da-doi-chieu"}
```

   - `ht`:
     - "Phim lẻ": một phim điện ảnh;
     - "Phim bộ": phim truyền hình nhiều tập;
     - "Loạt phim": nhiều phần điện ảnh.
   - `g` và `sub` phải là một cặp có sẵn trong app:
     - hd: Điệp viên | Sát thủ & báo thù | Đánh đấm, cháy nổ, đua xe | Quân sự, đặc nhiệm, ma túy
     - xk: Quay ngược thời gian | Thế giới song song | Xuyên qua lại thời xưa
     - xhd: Băng đảng, cảnh sát nằm vùng | Cảnh sát đấm xã hội đen | Giật gân, trinh thám | Luật sư đấu mafia | Sát thủ đơn độc | Trộm cướp, âm mưu
     - ck: Giật gân | Nghệ thuật, phong cách lạ | Tiểu sử, lịch sử | Tình cảm, tâm lý
     - sah: DC | Marvel | Hoạt hình siêu anh hùng
     - kh: Hậu tận thế | Không gian | Máy móc, thực tại, giấc mơ
     - st: Giả tưởng sử thi | Phiêu lưu | Sử thi lịch sử
     - ht: Gia đình, giải trí | Hoạt hình
     - sm: Cao bồi viễn Tây | Samurai Nhật Bản | Võ hiệp Hoa ngữ
   - `c` (bối cảnh) chọn trong:
     - nui, thanh-pho-dem, vien-tay, ky-ao, man-hinh, vu-tru, duong-pho, lang-que, cung-dien, thanh-co
     - thap-cao, sa-mac, nha-tu, bien, tuyet, song-bac, khu-o-chuot, rung-nhiet-doi, rung, chien-truong
     - truong-hoc, nguyen-tu, gia-dinh, cau, bep, day-bien, mua, duong-ham, toa-an
   - `cm` (màu) chọn trong: dem, hoang-hon, ngay, lua, xanh, vang, lanh, hong, bien, xam, tim.
5. **Đóng gói và kiểm thử.** Phải đạt hết mới được đăng.

```
python3 dong_goi.py danh-sach-goc.txt mau.html /tmp/goc.html --khong-phim-moi
python3 kiem_thu.py /tmp/goc.html /tmp/anh-goc
python3 dong_goi.py danh-sach-goc.txt mau.html /tmp/index.html
python3 kiem_thu_phim_moi.py /tmp/index.html phim_moi.json /tmp/anh-moi
```

   - Lỗi do dữ liệu phim mới (trùng phim, sai nhóm con, tóm tắt quá ngắn...): sửa mục đó hoặc bỏ phim đó, rồi chạy lại.
   - Lỗi ở bản gốc (`kiem_thu.py`) hoặc lỗi không sửa được: **không đăng**. Ghi một dòng lỗi vào `nhat-ky.md`, commit riêng file đó rồi dừng.
6. **Đăng.**
   - `cp /tmp/index.html ../index.html`.
   - Thêm một dòng vào `nhat-ky.md`: ngày, tên các phim đã thêm, nguồn.
   - Commit với thông điệp `Tự cập nhật phim mới YYYY-MM-DD: <tên phim>`, rồi push lên nhánh main. GitHub Pages tự dựng lại sau 1 đến 3 phút.
   - Không có phim mới hợp lệ thì không commit gì, kết thúc.
7. **Không** gửi tin nhắn, thông báo hay báo cáo cho anh Hải.

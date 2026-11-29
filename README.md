# Lọc Phim Hoàng Hải

App lọc 130 phim từ 4 danh sách (Top 55 phim hành động, 35 phim nên xem 2023, 20 phim xuyên không Hàn Quốc, 20 phim xã hội đen Hàn Quốc), chia 9 thể loại.

- Tìm tên phim không cần dấu, lọc theo danh sách, thể loại, quốc gia, năm, hình thức.
- Rê chuột lên ảnh để đọc giới thiệu, bấm vào để xem tóm tắt và các nút tìm link: ưu tiên bản thuyết minh, lồng tiếng, Vietsub miễn phí, rồi tới các trang bản quyền (FPT Play, Galaxy Play, VieON, TV360, Danet, Netflix).
- Đăng nhập bằng hồ sơ (có thể đặt mã PIN) để lưu phim đã xem, yêu thích và lịch sử tìm kiếm. Dữ liệu nằm trong trình duyệt của từng người xem.
- Ảnh thu nhỏ là tranh vẽ bối cảnh riêng cho từng phim (sa mạc, thành phố đêm, cung điện, nhà tù...), không dùng poster gốc hay ảnh diễn viên. Muốn xem poster thật thì bấm "Xem poster chính thức" (mở Google Hình ảnh ở thẻ mới).
- Ô "Gợi ý mua sắm" có nhãn Quảng cáo: chỉ mở trang bán hàng khi người xem tự bấm, không bật cửa sổ, không tự chuyển trang, có nút tắt một lần bấm.

- Hàng "Phim được nhiều người yêu thích" (36 phim chọn từ phim Việt ăn khách, phim Hàn được xem nhiều trên Netflix, top IMDb) và bộ sưu tập "Tài phiệt, trùng sinh & báo thù" (có mục riêng trên menu).
- Hàng "Phim mới cập nhật": mỗi tuần Claude tự tìm phim đang được xem nhiều ở Việt Nam từ nguồn hợp pháp (Netflix Top 10 Việt Nam, báo chí), kiểm thử rồi mới đăng. Quy trình: nguon/TU-DONG-CAP-NHAT.md, nhật ký: nguon/nhat-ky.md.

App không chứa phim, chỉ mở trang tìm kiếm.

Thư mục `nguon/` là mã nguồn: sửa dữ liệu rồi chạy `python3 dong_goi.py danh-sach-goc.txt mau.html ../index.html`.

Xem trang: https://locphim.github.io/

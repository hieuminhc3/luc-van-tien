# [TÊN PHIM]

Claude tự đọc file này mỗi khi mở phiên trong thư mục này. Quy trình: `quy-trinh/QUY-TRINH.md`. Kỹ thuật: `quy-trinh/DUNG-CANH-REMOTION.md`. Quy tắc vẽ: `quy-tac/`.

## Đề bài (duyệt trước khi viết kịch bản)

| Câu hỏi | Đã chọn |
|---|---|
| Kể chuyện gì, cho ai nghe | Truyện thơ *Lục Vân Tiên* của Nguyễn Đình Chiểu. Cho người lớn phổ thông: biết tên truyện, nhớ mang máng vài đoạn ở trường. Kể trọn cốt truyện, giải nghĩa chữ cổ vừa đủ, có góc nhìn riêng |
| Thời lượng | Khoảng 45 phút: chừng 9.000 âm tiết, 8–10 hồi, 12 điểm lặng |
| Tên kênh | Coder Kể Chuyện |
| Cách kể (theo trình tự, hay có trục riêng) | Theo trình tự thuần, từ đầu tới cuối như nguyên tác. Không có trục riêng. Lời chào rút còn khoảng 1 phút 15 giây (chừng 300 âm tiết), thay cho 3 phút trong khung mẫu. Lời bình cuối phim khoảng 2 phút 30 giây. Tác giả kể ở hai chỗ đó, theo mục "Thông tin về tác giả" bên dưới |
| Điều không được nhắc tới | Không cấm gì |
| Người kể xưng gì, gọi người xem là gì | Xưng "tôi", gọi người xem là "các bạn" |
| Bản gốc để đối chiếu | Bản chính: quốc ngữ 2082 câu trên Wikisource, đã kiểm đủ câu, lưu ở `tham-khao/ban-goc/`. Chỗ nghi ngờ tra bản Nôm 1916. Chi tiết: `tham-khao/nghien-cuu.md` |
| Truyện xảy ra ở đâu, thời nào | Trung Hoa cổ, đúng bối cảnh ghi trong nguyên tác (vua Sở, giặc Ô Qua). Trang phục dùng kho có sẵn |
| Video tham khảo, những nét phải khác họ | Không có. Dùng phong cách, chữ và nhịp kể sẵn trong `quy-tac/` và quy trình |
| Ai vẽ bối cảnh, đồ vật, nhân vật | Claude vẽ hết cả ba bộ, bằng mã, theo `quy-tac/` |
| Giọng đọc: dịch vụ, model, tên giọng | ElevenLabs, model Eleven v4. Kiểu đọc thơ: kiểu một, `[soft, slow voice, reciting poetry, measured pace]` (chốt 23-12-2026). **Tên giọng: chờ chủ kênh báo** khi gửi file thu |

### Thông tin về tác giả

**Trong lời chào** (chào và giới thiệu 15 giây, tác giả 60 giây):

- Nguyễn Đình Chiểu, người Gia Định, đỗ tú tài năm 21 tuổi.
- Ra Huế học chờ khoa thi, cuối năm 1848 nghe tin mẹ mất, bỏ thi về chịu tang. Dọc đường ốm nặng, vừa bệnh vừa khóc thương mẹ, mù cả hai mắt.
- Mở trường dạy học, làm thuốc chữa bệnh, viết *Lục Vân Tiên* trong quãng này (khoảng 1851–1854).

**Trong lời bình cuối phim** (thêm khoảng 1 phút, nối đời ông với Vân Tiên):

- Nhà sa sút, bị nhà vị hôn thê họ Võ bội ước. Trong truyện, nhà bội hôn Vân Tiên cũng họ Võ.
- Năm 1854 cưới bà Lê Thị Điền. Con gái là nữ sĩ Sương Nguyệt Anh.
- Pháp chiếm Nam Kỳ, ông dời về Cần Giuộc rồi Ba Tri, Bến Tre, không hợp tác với Pháp. Mất năm 1888 ở Ba Tri.

**Để tra khi cần:** sinh ngày 1-7-1822 ở làng Tân Thới, Gia Định; đỗ tú tài năm 1843; mất ngày 3-7-1888.

**Đã kiểm ở bước 1:** năm mù, năm viết truyện, chuyện bội ước. Nguồn và những chỗ dễ nói sai ở `tham-khao/nghien-cuu.md`.

## Quy định

- Nói với chủ kênh bằng tiếng Việt.
- Không qua bước sau khi bước trước còn mục chờ duyệt.
- Vẽ hoặc dựng một mẫu, duyệt rồi mới làm hàng loạt.
- Chỉ commit khi được bảo.

## Đang ở bước nào

- [x] 0. Chốt đề bài (duyệt 23-12-2026)
- [x] 1. Nghiên cứu (duyệt 23-12-2026)
- [x] 2. Kịch bản (duyệt bản nháp 1 ngày 23-12-2026)
- [x] 3. Rà soát (duyệt bản nháp 2 ngày 23-12-2026)
- [x] 4. Storyboard (duyệt 23-12-2026)
- [ ] 5. Giọng đọc
- [x] 6. Hình vẽ (duyệt 23-12-2026)
  - [x] Nhân vật mẫu: Lục Vân Tiên, mã `van-tien` (duyệt 23-12-2026)
  - [x] Bảng trang phục các nhân vật còn lại: `nhan-vat/bang-trang-phuc.md` (duyệt 23-12-2026)
  - [x] Con vật mẫu `cop`, đồ vật mẫu `buc-tuong` (duyệt 23-12-2026)
  - [x] Bảng đồ vật, con vật còn lại: `do-vat/bang-do-vat-con-vat.md` (duyệt 23-12-2026)
  - [x] Cả bộ 90 đồ vật, con vật: `do-vat/_bang-tong-hop.png`, `con-vat/_bang-tong-hop.png` (duyệt 23-12-2026)
  - [x] Cả bộ 79 nhân vật: `nhan-vat/_bang-tong-hop.png` (duyệt 23-12-2026)
  - [x] Cả bộ 37 bối cảnh, 70 ảnh: `boi-canh/_bang-soat/` (duyệt 23-12-2026)
- [ ] 7. Dựng cảnh
- [ ] 8. Âm thanh
- [ ] 9. Xuất phim
- [ ] 10. Đăng

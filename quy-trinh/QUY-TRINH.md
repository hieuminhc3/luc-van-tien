# Quy trình làm một phim kể chuyện

Dùng cho phim hoạt hình kể chuyện có người đọc, dài từ vài phút tới một giờ.

| Trong bộ này | Dùng khi |
|---|---|
| **QUY-TRINH.md** (file này) | Đi từ ý tưởng tới lúc đăng: làm gì, theo thứ tự nào, duyệt gì |
| [DUNG-CANH-REMOTION.md](DUNG-CANH-REMOTION.md) | Viết cảnh, soát, xuất phim, tra lỗi |
| `mo_du_an_moi.py` | Lệnh mở thư mục cho phim mới |
| `khung/` | Bộ khung được chép sang phim mới: công cụ vẽ, dự án Remotion, quy tắc vẽ, các file mẫu |

Bộ này tự đứng một mình, chép cả thư mục đi đâu cũng dùng được. "Anh" là chủ kênh, người duyệt. "Claude" là người làm. Mọi đường dẫn bên dưới tính từ thư mục của phim.

---

## Toàn cảnh

| Bước | Đầu ra | Anh duyệt gì trước khi đi tiếp |
|---|---|---|
| 0. Mở dự án, chốt đề bài | Thư mục mới, `CLAUDE.md` | **Cả bảng** |
| 1. Nghiên cứu | `tham-khao/` | Những nét cần học, cần tránh |
| 2. Kịch bản | `kich-ban/kich-ban-loi-doc.md` | **Cách kể, giọng văn, từng ý bình luận** |
| 3. Rà soát sự thật và câu chữ | Phụ lục trong kịch bản | **Danh sách lỗi và cách sửa** |
| 4. Storyboard | `kich-ban/storyboard.md` | Lướt danh sách hình cần vẽ |
| 5. Giọng đọc | `kich-ban/loi-doc-tach/`, `giong-doc/` | **File nghe thử, rồi từng file giọng** |
| 6. Hình vẽ | `boi-canh/`, `nhan-vat/`, `do-vat/`, `con-vat/` | **Một mẫu của mỗi loại**, rồi bảng tổng hợp |
| 7. Khớp giọng, dựng cảnh | `remotion/` | **Phần mở đầu và một hồi**, rồi cả phim |
| 8. Âm thanh | `remotion/am-thanh/` | Nghe trong Studio |
| 9. Xuất phim | `remotion/out/*.mp4` | **Xem hết một lượt** |
| 10. Đăng | `dang-video/` | **Tiêu đề, thumbnail, mô tả** |

Bước 5 và bước 6 làm song song được. Bước 7 chỉ cần giọng đọc thật của phần đang dựng, vì mọi mốc hình đều bám theo lời đọc. Thu giọng **theo thứ tự trong phim**: mở đầu trước, rồi phần 1, hồi 1…

**Ba nguyên tắc tiết kiệm nhiều công nhất**

1. **Một mẫu trước, hàng loạt sau.** Vẽ một bối cảnh, một nhân vật, dựng một hồi, duyệt xong mới làm phần còn lại.
2. **Sửa lời trước khi thu giọng, sửa hình trước khi dựng.** Đổi một câu sau khi thu thì phải tạo lại giọng, khớp lại giờ và soát lại cảnh.
3. **Hình vẽ bằng mã, không vẽ tay.** Mỗi hình có một file nguồn (`ve.py` hoặc SVG), nên đổi màu áo hay thêm bản đêm chỉ cần chạy lại lệnh.

---

## 0. Mở dự án và chốt đề bài

**Mở thư mục** bằng một lệnh. Đứng trong thư mục chứa bộ quy trình này rồi chạy, thay tên thư mục, mã phim (chữ không dấu, viết liền) và tên kênh. Thư mục mới đặt ở đâu cũng được, miễn nằm ngoài bộ quy trình:

```powershell
python mo_du_an_moi.py ../../ten-phim TenPhim "Tên kênh"
```

Từ đây mở Claude trong thư mục mới. Ghi nhớ của Claude gắn với từng thư mục, nên phiên ở thư mục mới **không biết** những gì đã dặn ở phim trước. Điều gì cần giữ thì ghi vào `CLAUDE.md`, file này Claude tự đọc mỗi phiên.

**Điền bảng đề bài** trong `CLAUDE.md` trước khi làm bất cứ thứ gì:

| Câu hỏi | Vì sao phải chốt sớm |
|---|---|
| Kể chuyện gì, cho ai nghe | Quyết định giải thích sâu tới đâu |
| Thời lượng | Quyết định số hồi, số cảnh, số hình phải vẽ |
| **Cách kể**: theo trình tự, hay có trục riêng | Đổi giữa chừng là viết lại cả kịch bản |
| **Điều không được nhắc tới** | Như trên |
| Xưng hô | Phải thống nhất cả phim |
| Bản gốc để đối chiếu | Không có thì bước 3 không làm được |
| **Truyện xảy ra ở đâu, thời nào** | Quyết định trang phục, nhà cửa, đồ vật. Chốt sai là vẽ lại toàn bộ nhân vật |
| Video tham khảo, và những nét phải khác họ | Tránh vẽ xong mới thấy giống |
| Ai vẽ bối cảnh, đồ vật, nhân vật | Mỗi bộ hình nên do một bên vẽ |
| Giọng đọc: dịch vụ, model, tên giọng | Đổi giọng là thu lại từ đầu |

Ba dòng in đậm gây tốn công nhất khi chốt muộn.

---

## 1. Nghiên cứu

**Việc làm**

1. Tải video tham khảo và phụ đề do kênh đó tự đăng. Phụ đề tự đăng là nguồn lời đọc nhanh và đúng nhất.
2. Phân tích lời đọc: tốc độ, cấu trúc theo thời gian, chỗ nghỉ, kỹ thuật kể, điểm yếu.
3. Phân tích hình: phong cách vẽ có số đo, chữ trên hình, danh sách bối cảnh và nhân vật.
4. Tìm bản gốc đáng tin của câu chuyện để đối chiếu ở bước 3.

**Đầu ra:** `tham-khao/`. Phong cách vẽ, chữ và nhịp kể đã có sẵn trong bộ này (`quy-tac/`, bước 2, bước 5, bước 7). Chỉ phân tích lại khi muốn đổi phong cách.

**Giới hạn:** học cấu trúc và kỹ thuật, không chép câu chữ, bố cục hay tạo hình của kênh khác. File video tham khảo không đưa lên git (đã chặn trong `.gitignore`).

---

## 2. Viết kịch bản

**Đầu ra:** `kich-ban/kich-ban-loi-doc.md`

### Khung

| Phần | Thời lượng | Nội dung |
|---|---|---|
| Mở đầu | 45 giây | Đặt **trước** lời chào. Đời nhân vật chính trong vài câu dồn dập, kết bằng tên truyện |
| Lời chào, tác giả | Khoảng 3 phút | Chào, hứa hẹn cách kể, vài nét về tác giả và nguồn gốc |
| Các hồi | 8–10 hồi, mỗi hồi 2–6 phút | Kết mỗi hồi bằng một câu thơ (hoặc một câu đắt) và 10–15 giây lặng |
| Lời bình | 1,5 phút | Góc nhìn riêng của người kể |
| Kết | 30 giây | 2–3 câu hỏi gây tranh luận, mời đăng ký |

### Mỗi tình tiết đi theo bốn nhịp

1. Kể bằng văn xuôi, câu ngắn, động từ mạnh.
2. Trích nguyên văn đúng lúc cảm xúc lên cao.
3. Diễn nghĩa sang lời nói hằng ngày.
4. Một câu bình của người kể.

### Quy tắc viết

- Viết cho tai nghe: không nhìn màn hình vẫn hiểu.
- Chỗ đảo chiều phải có từ báo trước: "Nhưng không", "Trớ trêu thay", "Đúng lúc ấy".
- Chỉ dùng những chi tiết báo trước có sẵn trong nguyên tác, không tự bày ra.
- Liên hệ hiện đại dùng ít, lấy từ đời thường.
- Câu hỏi gây tranh luận trả lời theo thứ tự: nguyên tác nói gì, rồi góc nhìn của tôi.

### Ước lượng thời lượng

- Lời kể khoảng 235 âm tiết/phút, thơ khoảng 150 âm tiết/phút.
- Cộng thêm thời gian các điểm lặng, rồi cộng chừng 5% cho thẻ mở hồi và khoảng nghỉ.
- Phim 45 phút cần khoảng 9.000 âm tiết và 12 điểm lặng.

### Ký hiệu trong file

Đoạn thường là lời đọc. `> *in nghiêng*` là thơ. `[HÌNH: …]` là gợi ý hình. `[ĐIỂM LẶNG …]` là chỗ dừng lời.

**Lời giao việc mẫu**

> Đọc `quy-trinh/QUY-TRINH.md` và bảng đề bài trong `CLAUDE.md`. Viết kịch bản lời đọc cho video *[tên]*, đúng khung ở bước 2, lưu vào `kich-ban/kich-ban-loi-doc.md`. Chưa làm storyboard.

---

## 3. Rà soát trước khi thu giọng

Bước này hầu như lần nào cũng tìm ra chỗ kể sai nguyên tác và câu trích chép lệch. Luôn làm trước khi tạo giọng.

- [ ] Đối chiếu từng câu trích với bản gốc. Chỗ các bản không thống nhất thì ghi rõ chọn cách đọc nào và vì sao.
- [ ] Đối chiếu tình tiết: ai làm gì, trước hay sau, ở đâu.
- [ ] Kiểm tiểu sử tác giả, năm tháng, địa danh.
- [ ] Tìm câu tự mâu thuẫn giữa các hồi ("không có câu nào hay" rồi lại khen câu rất hay).
- [ ] Đọc lại các con số (nói "bốn chữ" mà thật ra hai chữ).
- [ ] Tìm chữ khó đọc với máy. Năm tháng viết thành chữ.

Kết quả ghi thành phụ lục cuối kịch bản, kèm số câu hoặc nguồn, để tra khi người xem hỏi. Sửa kịch bản xong thì sửa luôn storyboard và bản đọc trơn cho khớp.

**Lời giao việc mẫu**

> Rà soát `kich-ban/kich-ban-loi-doc.md` trước khi anh tạo giọng đọc. Lập bảng: đang nói gì, nguyên tác nói gì, đề xuất sửa. Chưa sửa file.

---

## 4. Storyboard

**Đầu ra:** `kich-ban/storyboard.md`, sửa từ file mẫu có sẵn ở đó.

Storyboard vừa là bản mô tả hình, vừa là dữ liệu cho các lệnh, nên phải giữ đúng định dạng:

| Chỗ | Định dạng | Lệnh nào đọc |
|---|---|---|
| Đầu cảnh | `### H1-05 · 04:20–04:42 (22s)` | `kiem-tra` soát đủ cảnh |
| Dòng thơ | `  > *Dòng thơ thứ nhất,*` (mỗi dòng thơ một dòng) | `can-gio` lấy chữ hiện trên hình |
| Bảng bối cảnh | Mã, mô tả, biến thể, số cảnh, dùng ở | `goi_codex.py` |

**Chia cảnh**

- Mã phần: `MD` mở đầu, `P1` lời chào, `H1`…`H10` các hồi, `LB` lời bình, `KT` kết.
- Một cảnh trong storyboard là một ý, thường 5–45 giây. Khi dựng, cảnh dài được cắt thành nhiều khuôn hình `H1-05a`, `H1-05b`…, trung bình khoảng 6 giây một khuôn hình.
- Mỗi cảnh ghi: nền và biến thể, nhân vật kèm biểu cảm, con vật, đồ vật, hình, ghi chú, chữ trên hình, lời đọc nguyên văn.

**Đặt điểm lặng ở cuối hồi.** Nếu bắt buộc nằm giữa hồi thì phải tách file giọng tại đó (như `04a_…`, `04b_…`), vì Remotion chỉ chèn được cảnh lặng giữa hai file giọng.

**Từ storyboard rút ra bốn danh sách cần vẽ:** bối cảnh, nhân vật và biểu cảm, con vật, đồ vật. Đồ vật chỉ tính thứ được cầm, được dùng hoặc quay cận; thứ đứng yên thì vẽ luôn vào nền.

---

## 5. Giọng đọc

### 5.1 Tách file

- `kich-ban/loi-doc-tron.txt`: toàn bộ lời đọc, không ký hiệu.
- `kich-ban/loi-doc-tach/NN_ten-phan.txt`: mỗi phần một file. Đây là bản dán vào ElevenLabs.
- Từ lúc thêm dấu ngắt và chỉ dẫn giọng thì `loi-doc-tach/` là bản gốc. Không tách lại từ bản trơn, sẽ mất hết công đánh nhịp.

### 5.2 Đánh nhịp và chỉ dẫn giọng (Eleven v4)

Máy đọc theo dấu câu. Thơ để nguyên thì nghe ngang, nên phải đánh nhịp tay:

- Dấu phẩy là ngắt nhẹ. Dấu "…" là ngắt lâu, chỉ dùng ở vài câu cần lắng.
- Câu 8 chữ thường ngắt 4/4, nhưng ưu tiên ngắt theo nghĩa.

| Chỉ dẫn | Đặt ở đâu |
|---|---|
| `[natural, warm storytelling voice]` | Đầu file, và đoạn kể ngay sau thơ |
| `[soft, slow voice, reciting poetry, measured pace]` | Trước mỗi đoạn thơ |
| `[light, playful voice]` | Chỗ pha trò |
| `[quiet, sorrowful voice]` | Chỗ đau nhất |
| `[pause]` | Trước câu đảo chiều |

**Giữ nguyên cụm `reciting poetry`** trong chỉ dẫn thơ: lệnh `can-gio` dựa vào đó để biết đâu là thơ.

Lưu bảng nhịp vào `kich-ban/nhip-tho.md` để nghe và đối chiếu.

### 5.3 Tạo giọng (anh làm trên web)

1. Tạo thử một file ngắn chứa thơ và vài đoạn đổi giọng (`00_thu-nhip-tho.txt`), so các kiểu chỉ dẫn, chọn một. File `00_` không phải lời của phim, đừng để trong `giong-doc/`.
2. Giữ nguyên một giọng, một model, một bộ thông số cho mọi file. Tạo mỗi phần một lần, không tạo từng câu.
3. Tải **MP3**, 44,1 kHz, 128 kbps trở lên, chỉ có giọng. Các lệnh dựng hiện chỉ đọc `.mp3`.
4. Đặt tên trùng file lời: `03_hoi-1_ten-hoi.txt` thành `giong-doc/03_hoi-1_ten-hoi.mp3`.
5. Nghe lại từng file: đọc sai chữ, đọc cả chữ trong ngoặc vuông, giọng trôi nhanh về cuối. Hỏng chỗ nào thì tạo lại **cả đoạn văn** đó.

ElevenLabs trừ ký tự theo mỗi lượt tạo. Phim 45 phút cần khoảng 42.000 ký tự lời đọc, tính cả chỉ dẫn giọng là 47.000, chưa kể những lần tạo lại.

---

## 6. Hình vẽ

Chung cho mọi loại:

- Tên thư mục là mã trong storyboard, chữ thường không dấu, nối gạch ngang. Biến thể đặt sau gạch dưới: `san-dinh_dem.png`.
- Vẽ lại lớn thì chép bản cũ sang `_ban-cu/` trước. Thư mục bắt đầu bằng `_` không bị đưa vào phim.
- Xong hình nào gửi anh xem hình đó, không đợi đủ bộ.
- Ghép thử nhân vật lên nền sớm. Hình đẹp khi đứng riêng vẫn có thể lệch khi đặt chung.

### 6.1 Bối cảnh

**Quy tắc:** `quy-tac/quy-tac-ve-boi-canh.md`. Những số cần nhớ:

| Mục | Giá trị |
|---|---|
| Khung | 1920×1080 PNG, không người, không chữ |
| Viền | 4–6 px màu `#332922`, chi tiết bên trong 2–3 px |
| Tô | Phẳng, bóng hai tông cạnh cứng, tông bóng bằng 70% tông sáng |
| Điểm tụ | x khoảng 50%, y khoảng 38–45% |
| Chân tường / chân trời | 50–65% / 30–45% chiều cao |
| Vùng để trống cho nhân vật | 22–78% ngang, 45–88% dọc |
| Vùng chữ thơ | 25–75% ngang, 5–22% dọc: tránh chi tiết gắt và tránh đặt trăng |

**Cách làm**

1. Chọn bối cảnh dùng nhiều nhất, vẽ một bản mẫu có ngày và đêm. Sửa tới khi anh duyệt. Bản mẫu này quyết định chất của cả bộ.
2. Vẽ hàng loạt. Dùng Codex thì xem trước danh sách rồi mới chạy thật:

   ```powershell
   python boi-canh/cong-cu/goi_codex.py --thu
   python boi-canh/cong-cu/goi_codex.py
   ```

   Mỗi bối cảnh một phiên Codex, 4 phiên cùng lúc, tự bỏ qua hình đã có nên đứt giữa chừng thì chạy lại là tiếp tục. Tên model và bối cảnh làm mẫu khai ở đầu file đó. Không dùng Codex thì Claude vẽ theo đúng quy tắc và bối cảnh mẫu.
3. Các bản sáng, chiều, đêm dùng chung một bản vẽ, chỉ khác ánh sáng.
4. Ghép cả bộ thành một bảng, soát cho đồng đều.

**Tên biến thể điều khiển ánh sáng nhân vật.** Remotion nhìn tên file để chỉnh tông nhân vật cho hợp nền, nên dùng đúng các đuôi sau:

| Đuôi trong tên | Nhân vật được chỉnh |
|---|---|
| `_dem`, `dem-trang`, `suong-mu` | Tối, hơi lạnh |
| `u-am`, `hoang-tan` | Hơi tối, nhạt màu |
| `_chieu`, `hoang-hon`, `binh-minh`, `_chay` | Ngả vàng |
| `_ngay` hoặc tên khác | Giữ nguyên |

Cảnh đêm phải có `_dem` trong tên. Đặt kiểu `rung-dem` hay `ben-do-khuya` thì máy coi như ban ngày, nhân vật sẽ sáng rực giữa nền tối.

### 6.2 Nhân vật

**Quy tắc:** `quy-tac/quy-tac-ve-nhan-vat.md`. Tóm tắt:

- Dáng chibi khoảng hai đầu, không cổ, không chân.
- Đứng nghiêng 3/4, file vẽ hướng phải. Vào cảnh thì lật theo nhu cầu.
- **Không có cánh tay.** Bàn tay lơ lửng cạnh thân, chỉ hiện khi thao tác.
- Đủ 7 biểu cảm: `bt` `vui` `buon` `gian` `ngac-nhien` `so` `khoc`. Phản diện thêm `gian-xao`.
- Trang phục đúng nơi và thời của truyện, không giống kênh tham khảo.

**Cách làm**

1. Lập bảng trang phục cho từng nhóm nhân vật, anh duyệt **trước khi vẽ**.
2. Khai báo mỗi người một dòng `them(…)` trong `nhan-vat/cong-cu/danh_sach.py`: dáng thân, màu da, màu áo, kiểu áo, kiểu tóc hoặc mũ, râu. Cách nhanh nhất là xem bảng `_kho-trang-phuc.jpg` (37 kiểu người vẽ sẵn), chọn mẫu gần giống, chép dòng đó từ `kho_trang_phuc.py` sang rồi đổi mã, tên, màu áo, tóc. Kho hiện có đồ Trung Hoa cổ và một mẫu đồ Việt; truyện ở nơi khác thì phải vẽ thêm kiểu áo, mũ trong `trang_phuc.py`, `toc_mu.py`.
3. `python nhan-vat/cong-cu/ve.py <mã>` để vẽ vài người, `python nhan-vat/cong-cu/ve.py` để vẽ hết.
4. Ai có bàn tay nữ, già, sạm thì ghi vào `DA_TAY` trong `remotion/src/cau-hinh.ts`. Không ghi thì là tay nam.
5. Soát trên `_bang-tong-hop.png`: phân biệt được từng người khi thu nhỏ, tóc khớp đầu, biểu cảm rõ.

Nhân vật đổi trang phục theo truyện thì mỗi bộ là một mã riêng (`ten-nguoi`, `ten-nguoi-ao-cuoi`). Ghi bảng "bản nào dùng ở cảnh nào" vào storyboard.

### 6.3 Đồ vật và con vật

- Mỗi món một thư mục trong `do-vat/` hoặc `con-vat/`, ảnh nền trong suốt, cạnh dài 1400 px.
- `ti-le.json` ghi hệ số cỡ so với nhân vật. Món vẽ ngoài kho thì tự thêm vào; món nào không có trong đó thì phim dùng hệ số 1, tức là to bất thường.
- **Xem kho có sẵn trước khi vẽ mới.** Bảng `do-vat/cong-cu/_kho-do-vat.jpg` có 52 đồ vật, 5 con ngựa và chim én, kèm mã. Cần món nào thì gọi mã món đó, không kèm phần sau gạch dưới:

  ```powershell
  python do-vat/cong-cu/ve.py chen-ruou ngua-trang
  python do-vat/cong-cu/ve.py bang
  ```

  Lệnh thứ hai cập nhật `ti-le.json`, luôn chạy sau khi vẽ.
- Vài món có chữ viết sẵn (tờ giấy, tờ thề, đồng tiền, ấn, cân). Quay cận thì kiểm tra chữ có hợp với truyện không. Sách và bài vị để trống nhãn.
- Món mới: vẽ năm món làm chuẩn trước (kim loại, gỗ, giấy, sứ, vải), duyệt rồi mới vẽ cả bộ.
- Con vật đi lại được cần bốn dáng `dung`, `buoc-1`, `buoc-2`, `phi`, như ngựa trong kho.

---

## 7. Dựng cảnh

Kỹ thuật nằm ở [DUNG-CANH-REMOTION.md](DUNG-CANH-REMOTION.md). Trình tự:

1. `npm run can-gio` khớp từng tiếng trong lời đọc với file giọng, rồi `npm run chuan-bi` gom hình và tiếng. Có thêm giọng hoặc hình mới thì chạy lại.
2. Dựng phần **mở đầu**, soát, anh duyệt. Phần này quyết định người xem ở lại hay không nên làm kỹ nhất.
3. Dựng **một hồi**, anh duyệt nhịp cắt, cỡ nhân vật, chữ thơ.
4. Dựng các hồi còn lại, mỗi hồi một file.
5. `npm run kiem-tra` không còn lỗi và không còn dòng "Phần chưa dựng", rồi xem bảng ảnh thử từng hồi.

### Ngôn ngữ hình của kênh

- **Hình minh hoạ đúng câu đang đọc.** Nhắc đến ai thì người đó có mặt, nhắc đến vật gì thì vật đó hiện ra đúng tiếng ấy.
- **Máy quay gần như đứng yên.** Mỗi khuôn hình chỉ phóng tối đa 4%, lia tối đa 40 px. Cảm giác động đến từ nhân vật và nhịp cắt.
- **Hoà** giữa các cảnh cùng mạch, **cắt thẳng** khi dồn dập hay bất ngờ, **qua màn đen** khi sang chương buồn hoặc nhảy thời gian.
- **Hai người đối thoại quay mặt vào nhau.** Lên đường và trở về đi ngược hướng nhau.
- **Đổi biểu cảm giữa câu**, đúng tiếng làm nhân vật đổi cảm xúc.
- **Hồi tưởng và lời kể gián tiếp** đặt trong khung tròn ngả xám.
- **Ý trừu tượng** (so sánh, lời hứa, tên sách) dùng trang giấy dó thay cho bối cảnh.
- **Người kể chuyện** ngồi trong phòng đọc sách, chỉ xuất hiện khi nói thẳng với người xem: chào, dặn dò, hỏi, kết.
- **Thơ trên hình:** phông Playball trên vệt cọ màu giấy, tối đa hai dòng, chữ đang đọc màu đỏ son rồi ngả mực.
- **Thẻ tên** hiện một lần, ở lần đầu nhân vật xuất hiện.
- **Điểm lặng** vẫn có chuyển động nhẹ: cánh hoa, sương, ánh nước.

---

## 8. Âm thanh

| Lớp | Âm lượng đang dùng | Ghi chú |
|---|---|---|
| Giọng đọc | 0,75 | Hạ sẵn khoảng 2,5 dB để cộng nhạc không bị rè |
| Nhạc phần mở đầu | 0,06–0,08 | Ba đoạn: êm, dồn dập, vắng. Tắt hẳn trước câu đắt nhất |
| Nhạc điểm lặng | 0,42 | Ba bài xoay vòng |
| Thẻ mở hồi | 0,4 | |
| Tiếng nền (dế, lửa) | 0,3 | Chạy liền qua các cảnh liên tiếp |
| Tiếng động | 0,5 | Ngựa, chiêng, gõ mõ, nước |

- Nhạc hiện có do `npm run am-thanh` tạo ra nên không vướng bản quyền, nhưng là **bản tạm**. Có nhạc tốt hơn thì thay file cùng tên trong `remotion/am-thanh/`, và lưu lại nguồn cùng giấy phép.
- Nghe thử bằng cả tai nghe và loa điện thoại. Giọng phải luôn rõ hơn nhạc.

---

## 9. Xuất phim

Lệnh ở mục 7 của [DUNG-CANH-REMOTION.md](DUNG-CANH-REMOTION.md). Xuất thử một phần ngắn trước, rồi mới xuất cả phim.

Xem **hết** bản đã xuất một lượt, ghi lại mốc giờ của từng lỗi:

- [ ] Hình có khớp câu đang đọc không
- [ ] Có khung đen, hình thiếu, nhân vật đứng lơ lửng không
- [ ] Chữ thơ có đè lên mặt nhân vật hoặc mặt trăng không, chính tả đúng không
- [ ] Nhạc có lấn giọng, có đoạn nào rè hay đứt không
- [ ] Đầu và cuối phim có bị cắt cụt không

---

## 10. Đăng

**Đầu ra:** `dang-video/tieu-de-va-mo-ta.md`, `thumbnail-a.jpg`, `thumbnail-b.jpg`.

- **Tiêu đề:** có tên truyện và từ khoá người xem hay tìm ("Tóm tắt … dễ hiểu"), thêm một chi tiết gây tò mò. Chuẩn bị 2–3 phương án.
- **Thumbnail:** 1920×1080. Một nhân vật chính lớn, mặt đang có cảm xúc mạnh, sáng hơn hẳn nền. Tối đa ba khối chữ. Thu nhỏ còn cỡ ngón tay vẫn đọc được. Làm hai mẫu.
- **Mô tả:** hai câu tóm tắt, một đoạn nêu chuyện hấp dẫn nhất, mục lục, câu hỏi mời bình luận, nguồn trích dẫn, 3 thẻ hashtag.
- **Mục lục** lấy từ bản dựng thật (cách lấy ở mục 7 của tài liệu dựng cảnh). Bắt đầu ở `00:00`. Đổi giọng đọc hay thời lượng cảnh thì tính lại.
- **Bình luận ghim:** một trong các câu hỏi tranh luận ở phần kết.

Sau khi đăng, commit cả dự án. Điều gì nên làm khác ở phim sau thì ghi vào bảng dưới đây, **trong bộ quy trình gốc**, vì phim kế tiếp chép tài liệu từ đó.

---

## Bài học đã rút ra

| Chuyện hay xảy ra | Làm khác đi |
|---|---|
| Viết xong kịch bản mới thấy cách kể không hợp kênh | Chốt cách kể và điều cấm ở bước 0 |
| Vẽ cả bộ nhân vật rồi mới biết sai trang phục, hoặc giống kênh tham khảo | Duyệt bảng trang phục trước khi vẽ |
| Máy đọc thơ ngang | Đánh nhịp tay và thêm chỉ dẫn giọng trước khi tạo cả bài |
| Công cụ vẽ hết hạn mức giữa chừng | Lệnh phải bỏ qua hình đã có, chạy lại được |
| Hai bên cùng vẽ một bộ hình, nét lệch nhau | Một bộ hình do một bên vẽ, luôn đưa bản mẫu đã duyệt làm chuẩn |
| Mã biểu cảm trong storyboard và trong file vẽ hiểu khác nhau | `gian` là giận, `gian-xao` là gian xảo |
| Nhiều phiên Claude cùng sửa một thư mục | Mỗi phiên một thư mục con, không dọn dẹp khi phiên khác đang chạy |

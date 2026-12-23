# Dựng cảnh bằng Remotion

Phần kỹ thuật của [QUY-TRINH.md](QUY-TRINH.md). Mọi đường dẫn tính từ thư mục của phim.

1. [Chuẩn bị máy](#1-chuẩn-bị-máy)
2. [Lần chạy đầu tiên](#2-lần-chạy-đầu-tiên)
3. [Các lệnh](#3-các-lệnh)
4. [Viết một cảnh](#4-viết-một-cảnh)
5. [Kho thành phần](#5-kho-thành-phần)
6. [Soát và tra lỗi](#6-soát-và-tra-lỗi)
7. [Xuất phim, thumbnail, mục lục](#7-xuất-phim-thumbnail-mục-lục)

---

## 1. Chuẩn bị máy

Cần có Node.js, Python 3.11 trở lên kèm Pillow và NumPy, ffmpeg, Google Chrome. Vẽ bối cảnh bằng Codex thì cần thêm Codex CLI.

Các lệnh tự tìm Chrome (hoặc Edge) đã cài. Trình duyệt nằm ở chỗ khác thường thì đặt biến môi trường `CHROME` trỏ tới nó.

---

## 2. Lần chạy đầu tiên

Sau khi mở dự án bằng `mo_du_an_moi.py`, vào thư mục `remotion/` và chạy lần lượt:

```powershell
npm ci
```

```powershell
npm run can-gio
```

```powershell
npm run chuan-bi
```

```powershell
npm run kiem-tra
```

Dự án mới có sẵn một phần mẫu dài khoảng 20 giây: hai nhân vật, một bối cảnh, một đồ vật và một đoạn giọng đọc. Kết quả đúng là `2 cảnh storyboard, dựng thành 3 khuôn hình … 0 lỗi`, nghĩa là máy đã đủ đồ. Sau đó thay dần phần mẫu bằng nội dung thật.

**Khai báo riêng của phim** nằm ở `remotion/src/cau-hinh.ts`: mã phim, tên kênh, chữ trên thẻ tiêu đề, hình trên áo người kể, màu da bàn tay.

**Thay phần mẫu**

| Mẫu | Thay bằng |
|---|---|
| `giong-doc/01_mo-dau.mp3`, `kich-ban/loi-doc-tach/01_mo-dau.txt` | Giọng và lời thật, giữ hay đổi tên đều được, miễn hai file trùng tên |
| `kich-ban/storyboard.md` | Storyboard của phim, giữ định dạng |
| `remotion/src/canh/mo-dau.tsx` | Phần mở đầu thật. Thêm phần khác thì khai vào `TAT_CA` trong `index.ts` |
| Hai dòng `them(…)` trong `nhan-vat/cong-cu/danh_sach.py` và hai thư mục `nu-mau`, `nam-mau` | Nhân vật của phim. Xoá ai thì xoá cả dòng lẫn thư mục |
| `boi-canh/san-vuon-mau/` | Giữ tới khi có bối cảnh mẫu của phim, vì lệnh gọi Codex lấy nó làm chuẩn |

Vài thành phần cần vẽ sẵn đồ vật trong kho: `RotRuou` cần `binh-ruou`, `chen-ruou`; `TayViet` cần `but-long`; `ChimEn` cần `chim-en`; `Ngua` cần con ngựa được gọi tên.

---

## 3. Các lệnh

Chạy trong thư mục `remotion/`.

| Lệnh | Việc | Chạy khi |
|---|---|---|
| `npm run can-gio` | Khớp lời đọc với file giọng, ghi `src/du-lieu/gio-doc.json` | Đổi file trong `giong-doc/`, sửa `loi-doc-tach/` hoặc sửa thơ trong storyboard |
| `npm run chuan-bi` | Gom hình, giọng, nhạc mới nhất vào `public/` | Vẽ lại hình, đổi giọng, đổi nhạc |
| `npm run xem` | `chuan-bi` rồi mở Studio ở http://localhost:3000 | Xem thử |
| `npm run kiem-tra` | Soát mã, soát đủ cảnh trong storyboard, vẽ thử khung giữa của mọi cảnh | Trước khi giao anh xem, trước khi xuất phim. Chạy `can-gio` và `chuan-bi` trước |
| `npm run anh-thu -- H5 H6-02b` | Chụp ảnh tĩnh ghép thành bảng trong `out/anh-thu/` | Soát hình. `H6-02b@0.5` là một ảnh cỡ lớn ở giữa cảnh |
| `npm run am-thanh` | Tạo nhạc và tiếng động tạm, không đè file đã có | Dự án chưa có âm thanh |

Phần chưa dựng thì `kiem-tra` chỉ nhắc, không tính là lỗi. Cả phim 450 khuôn hình có thể mất tới 8 phút trên máy ít bộ nhớ trống. Nên đóng bớt chương trình nặng trước khi chạy, và khi đang dựng thì chỉ dùng `anh-thu` cho hồi đang làm.

---

## 4. Viết một cảnh

### 4.1 Thời gian bám theo lời đọc

Không gõ số giây. Mọi mốc là **mấy tiếng trong lời đọc**, máy tra ra giờ thật. Nhờ vậy đổi giọng đọc chỉ cần chạy lại `can-gio`, không phải sửa cảnh.

| Mốc | Nghĩa |
|---|---|
| `'liễu phải hờn'` | Đúng lúc giọng đọc tới ba tiếng này |
| `0.5` | 0,5 giây sau khi cảnh bắt đầu |
| `-0.7` | 0,7 giây trước khi cảnh kết thúc |

- Chép chữ từ `loi-doc-tach/`, không phải từ storyboard, vì năm tháng ở đó viết thành chữ. Dấu câu và chữ hoa không quan trọng.
- Lấy 3–4 tiếng liền nhau. Máy chọn **chỗ khớp đầu tiên** tính từ đầu cảnh, nên một tiếng lẻ dễ trúng nhầm.
- Mốc phải nằm trong lời của chính cảnh đó.

### 4.2 Khai báo một phần

```tsx
export const HOI_1: Hoi = {
  ma: 'H1', so: 'Hồi 1', ten: 'Tên hồi', giong: ['03_hoi-1_ten'], dau: 3, the: true,
  canh: [ … ],
};
```

`the: true` hiện thẻ mở hồi trong `dau` giây đầu. Không có thẻ thì để `dau` khoảng 0,8.

**Thuộc tính của một cảnh**

| Thuộc tính | Nghĩa |
|---|---|
| `id` | Mã trong storyboard cộng chữ cái: `H1-05a` |
| `tu` | Mấy tiếng đầu của cảnh. Cảnh kéo dài tới cảnh kế |
| `vao` | `'hoa'` (mặc định), `'cat'` cắt thẳng, `'den'` qua màn đen |
| `lang`, `langTho`, `nhac` | Cảnh lặng: số giây, câu thơ giữ trên hình, và bài nhạc. Có thơ mà không khai `nhac` thì tự lấy lần lượt ba bài `nhac-lang-1` → `3` |
| `tho: {x, y}` | Dời chữ thơ để tránh mặt người, mặt trăng. Mặc định `x: 960, y: 160` |
| `am: ['de-dem']` | Tiếng nền: `de-dem`, `lua-chay` |
| `them` | Giữ hình thêm mấy giây sau khi file giọng hết |

**Quy tắc ghép giọng:** mỗi đoạn cảnh liền nhau dùng đúng một file giọng, cảnh `lang` là chỗ ngăn giữa hai file. Muốn lặng ở giữa hồi thì phải có hai file giọng, ví dụ `giong: ['04a_…', '04b_…']`.

### 4.3 Máy quay

```tsx
<Canh nen="san-dinh_dem" may={[[960, 560, 1.1], [960, 620, 1.35]]}>
```

Mỗi điểm là `[tâm x, tâm y, độ phóng]`. Máy **không** đi hết đường này: nó chọn khung chứa đủ các điểm rồi chỉ nhích nhẹ. Muốn cận mặt thì cho mọi điểm cùng phóng lớn (1,5–2). Muốn cả phim động hơn hoặc tĩnh hơn thì sửa hằng số `MAY` trong `Canh.tsx`.

`loc`: `xam` hồi tưởng, `mo` mơ, `toi`, `den`.

### 4.4 Nhân vật

```tsx
<N ai="nam-mau" bc="vui" x={1230} y={915} huong="trai" vao="phai" luc="gặp chàng"
   doi={[['nghe xong', {bc: 'buon'}], ['quay đi', {huong: 'phai', x: 1500}]]}
   tay={{dang: 'cam', vat: 'but-long', dy: -60, luc: 'cầm bút'}} the="Tên nhân vật" theLuc="chàng trai" />
```

| Thuộc tính | Nghĩa |
|---|---|
| `x`, `y`, `co` | Chỗ đặt chân và cỡ. Một người: `x` 960. Hai người: khoảng 700 và 1220. `y` 915–945, `co` khoảng 1 |
| `huong` | `phai` (mặc định) hoặc `trai` |
| `doi` | Danh sách thay đổi theo mốc: biểu cảm, hướng, chỗ đứng, cỡ, `nghieng` |
| `vao`, `luc` | Vào cảnh: `trai`, `phai` (bước vào), `hien` (mờ dần hiện), `roi` |
| `ra` | Rời cảnh: `['trai', mốc]`, `['phai', mốc]`, `['mo', mốc]` |
| `tay` | `nam` `mo` `chi` `cam` `ngua` `gay-dan`; `vat` là đồ đang cầm; `dong` là chuyển động `gay`, `viet`, `phay` |
| `the`, `theLuc` | Thẻ tên |
| `bongDen`, `khongBong` | Chỉ hiện bóng đen / bỏ bóng dưới chân (ngồi, cưỡi ngựa, trên thuyền) |
| `dung` | Đứng im hẳn, không thở, không chớp mắt |

Người ở xa thì giảm `co` và giảm `y` cùng lúc. Nhân vật tự thở, chớp mắt, run khi sợ, nấc khi khóc, không cần khai báo.

### 4.5 Đồ vật

```tsx
<D ten="den-dau_sang" x={1100} y={955} co={1} luc="thắp đèn" kieu="nay" />
```

- `co` là cỡ so với nhân vật; quay cận thì dùng `rong` (số px) và `giua` để đặt theo tâm.
- `kieu`: `hien`, `nay` (nảy lên), `roi` (rơi xuống), `trai`, `phai`.
- `ra` để biến mất, `di` để di chuyển, `noi` để dập dềnh, `quang` để phát sáng.

---

## 5. Kho thành phần

Nhập tất cả từ `./chung`.

| Nhóm | Thành phần |
|---|---|
| Khung hình | `Canh` cảnh thường · `Giay` trang giấy dó · `ChiaDoi` chia đôi · `HoiTuong` khung tròn hồi tưởng · `MatBan` mặt bàn quay cận · `Hien` cho bất kỳ phần nào hiện hoặc tắt theo mốc |
| Người, vật | `N` nhân vật · `TayCan` bàn tay cận · `D` đồ vật · `Ngua` ngựa, có hoặc không người cưỡi · `ChimEn` · `LopPhu` dây trói, mũi tên trên người |
| Trang đồ hoạ | `TuDien` trang từ điển (`tu`, `nghia`) · `TrangDoi` vầng trăng xẻ đôi · `BeDau` biển rút thành ruộng dâu · `TayViet` bàn tay cầm bút · `RotRuou` rót rượu · `CanhDao`, `CanhLieu` cành cây rung |
| Chữ | `ChuTo` chữ khái niệm lớn · `GhiChu` năm tháng, địa danh · `TheTen` · `OGiay` ô giấy nhỏ mang vài chữ · `TieuDe` · `KhungBinhLuan`, `NutDangKy` |
| Bầu không khí | `Hat` (`hoa-dao` `hoa-le` `la-phong` `la-tre` `tan-lua` `bui` `dom-dom` `mua-ten`) · `Suong` sương, khói · `QuangDen` quầng đèn, trăng · `LapLanh` ánh trăng trên nước · `GonSong` · `SongVo` · `May` · `VienToi` |
| Chuyển đoạn | `ManDen` · `DenDan` tối dần · `NangTroi` thời gian trôi · `TuaNguoc` tua ngược |
| Người kể | `PhongKe` cả căn phòng · `NguoiKe` riêng người trên giấy dó · `BienKenh`. Miệng tự nhép theo lời đọc. `tenSach` là chữ trên cuốn sách đặt trên bàn |
| Tiếng | `Tieng` một tiếng động đặt theo mốc |

Chữ thơ khi giọng đang đọc hiện **tự động**, không phải viết gì trong cảnh.

**Cách dựng những kiểu cảnh hay gặp**

| Muốn dựng | Cách làm |
|---|---|
| Mở đầu dồn dập | Nhiều cảnh 2–4 giây, `vao: 'cat'`, mỗi cảnh một hình đúng câu đang đọc. Nhạc khai ở `nhac` của phần, tắt trước câu đắt nhất |
| Đoàn người ngựa đi xa dần | Vài `Ngua` với `di={{toi, toiY, toiCo, giay}}`: `toiY` nhỏ hơn `y`, `toiCo` nhỏ hơn `co` |
| Người kể nói với khán giả | `PhongKe`, thêm `bien` để hiện tên kênh, `tay` để vẫy hoặc mời |
| Đối thoại | Hai `N` quay vào nhau, `doi` đổi nét mặt đúng tiếng. Cảnh sau `vao: 'cat'` cận mặt người nghe |
| Nhớ về người khác | `HoiTuong` đặt trong `Canh`, bên trong là một `Canh` nhỏ có `rong`, `cao` |
| Lời hứa, điều kiện | Vài `OGiay` hiện lần lượt theo mốc |
| Điểm lặng | `lang` kèm `langTho`, hình ít người, `Hat` hoặc `Suong` để còn chuyển động |

---

## 6. Soát và tra lỗi

### 6.1 Soát hình

Chụp từng hồi rồi xem bảng ảnh:

```powershell
npm run anh-thu -- H1
```

- [ ] Người và vật đúng với câu đang đọc
- [ ] Hai người nói chuyện quay vào nhau
- [ ] Chân chạm đất, không ai lơ lửng hay bị cắt đầu
- [ ] Cỡ nhân vật và đồ vật hợp nhau
- [ ] Chữ thơ không đè mặt người, mặt trăng
- [ ] Trang phục đúng giai đoạn trong truyện
- [ ] Hai khuôn hình liền nhau không giống hệt nhau

Ảnh tĩnh không cho biết nhịp. Chỗ nào có chuyển động hoặc tiếng động thì phải xem trong Studio.

### 6.2 Lỗi hay gặp

| Thông báo | Nguyên nhân và cách sửa |
|---|---|
| `KeyError: 'toc'`, `KeyError: 'vien'`… khi vẽ nhân vật | Dòng `them(…)` thiếu mục đó. Chép từ một nhân vật mặc cùng kiểu áo |
| `Cannot find module '../du-lieu/…json'` | Chưa chạy `can-gio` và `chuan-bi` |
| `Không tìm thấy Google Chrome` | Cài Chrome, hoặc đặt biến `CHROME` |
| `Cảnh …: không thấy "…" trong …` | `tu` không khớp lời đọc, hoặc các cảnh sai thứ tự |
| `Cảnh …: không thấy mốc "…"` | Chữ không có trong file giọng của cảnh, hoặc đã đọc trước khi cảnh bắt đầu |
| `mốc "…" rơi ra ngoài cảnh` | Chữ đó thuộc cảnh sau, hoặc máy khớp nhầm chỗ. Lấy thêm vài tiếng |
| `Cảnh … quá ngắn` | Dưới nửa giây. Gộp vào cảnh bên cạnh |
| `thiếu file giọng cho cảnh …` | Có cảnh `lang` ở giữa mà `giong` chỉ có một file |
| `còn file giọng chưa dùng` | `giong` khai báo thừa file, hoặc thiếu cảnh `lang` ngăn giữa |
| `Không có nền …`, `Không có đồ vật …` | Sai mã, hoặc chưa chạy `chuan-bi` sau khi vẽ |
| `… không có biểu cảm …` | Nhân vật đó không có nét mặt này, thường là `gian-xao` |
| `Thơ lệch giữa storyboard và file giọng` | Chữ thơ hai nơi khác nhau, hoặc thu giọng nhảy cóc (có hồi 3 mà chưa có hồi 1). Sửa cho giống từng chữ, hoặc tạm cất file giọng nhảy cóc, rồi chạy lại `can-gio` |
| `Còn … dòng thơ trong storyboard chưa khớp` | Đủ file giọng mà vẫn thừa thơ: đoạn thơ trong `loi-doc-tach/` thiếu chỉ dẫn `reciting poetry` |
| `? 9.2 tiếng/giây @…` khi `can-gio` | Cảnh báo: chỗ đó có thể khớp sai. Nghe lại, thường do giọng đọc thiếu hoặc thừa chữ |
| `Failed to fetch`, `ERR_EMPTY_RESPONSE` | Máy quá tải lúc tải ảnh. Chụp riêng cảnh đó bằng `anh-thu`; nếu ổn thì bỏ qua |

---

## 7. Xuất phim, thumbnail, mục lục

### Xuất phim

Chạy trong thư mục `remotion/`, sau `npm run chuan-bi`. Xuất thử 5 giây đầu của phần mở đầu, mở lên nghe và xem:

```powershell
npx remotion render MD out/thu.mp4 --frames=0-149
```

Ổn rồi thì xuất cả phim, thay `TenPhim` bằng mã phim trong `cau-hinh.ts`:

```powershell
npx remotion render TenPhim out/phim.mp4
```

Thay mã phim bằng mã phần (`MD`, `P1`, `H1`…) để xuất riêng một phần. Nên xuất một hồi trước để ước lượng thời gian, đóng chương trình nặng và chừa trống ổ đĩa.

Xem file xuất ra từ đầu tới cuối trước khi đăng: tiếng có khớp hình, nhạc có át lời, chỗ chuyển hồi có hụt không.

### Thumbnail

Mẫu nằm ở `dang-video/nguon/thumbnail-a.html`. Đổi ảnh, chữ, cỡ chữ; muốn thêm mẫu thì chép thành `thumbnail-b.html`. Xuất mọi mẫu ra JPG, chạy ở thư mục gốc của phim:

```powershell
python dang-video/xuat.py
```

### Mục lục cho phần mô tả

Lệnh này in độ dài từng phần, chạy trong `remotion/`:

```powershell
npx remotion compositions
```

Cộng dồn độ dài các phần đứng trước thì ra lúc bắt đầu của mỗi phần, phần đầu là `00:00`. Ví dụ mở đầu dài 46,5 giây thì phần 1 bắt đầu ở `00:46`; phần 1 dài 179,4 giây thì hồi 1 bắt đầu ở `03:45`.

Độ dài đổi mỗi khi thay giọng đọc, nên chỉ làm mục lục sau khi đã chốt bản xuất.

# Quy tắc vẽ nhân vật

**Đơn vị chuẩn: `H` là chiều cao đầu**, tính từ đỉnh sọ (đỉnh tóc hoặc đỉnh mũ, không tính búi và trâm) xuống đến cằm. `W` là bề rộng đầu. Mọi kích thước khác đều quy về hai số này nên dùng được ở mọi độ phân giải.

| Xem hình | Nội dung |
|---|---|
| `nhan-vat/nu-mau/_nu-mau_bang.png`, `nhan-vat/nam-mau/_nam-mau_bang.png` | Hai nhân vật mẫu, đủ 7 biểu cảm |
| `nhan-vat/cong-cu/_kho-trang-phuc.jpg` | 37 kiểu người: dáng thân, tóc, mũ, áo, râu |
| `nhan-vat/ban-tay/_ban-tay_bang.png` | Các dáng bàn tay |

Các số liệu này đã nằm sẵn trong mã vẽ (`nhan-vat/cong-cu/khung.py`). Đọc để hiểu và để kiểm tra, không phải đo lại khi thêm nhân vật.

---

## Bốn quy tắc bắt buộc

### A. Mọi nhân vật đứng nghiêng góc 3/4; hướng mặt theo từng cảnh

**Hướng phải chỉ là chuẩn của file vẽ, không phải của cảnh.** File gốc luôn vẽ mặt hướng phải để dùng chung một khung. Khi dựng cảnh thì chọn hướng cho hợp, cần hướng trái thì lật ngang cả nhân vật (kèm bàn tay và đồ đang cầm):

- Hai người nói chuyện, thề nguyền, đối mặt: quay vào nhau.
- Nhóm đông: quay về phía người đang nói hoặc việc đang xảy ra.
- Đi đường, cưỡi ngựa: quay về hướng đang đi. Ra đi và trở về thì ngược hướng nhau.
- Quay lưng lại nhau chỉ khi cảnh cần: chia tay, giận, giấu giếm.
- Đứng một mình: quay về phía có khoảng trống hoặc vật đang nhìn.
- Đồ vật có chữ thì không lật cùng nhân vật, vì chữ sẽ bị ngược.

Các số liệu dưới đây tính cho bản vẽ hướng phải.


**Cách đo:** `W` là chiều rộng khối đầu. "Mép trước" là mép phía mặt hướng tới, tức mép **phải**.

| Mốc | Tính từ mép trước (phải) | Tính từ mép trái | Ghi chú |
|---|---|---|---|
| Mắt xa | 0.16 – 0.21 W | 0.79 – 0.84 W | Rộng khoảng 90 % mắt gần |
| Mũi | 0.30 – 0.33 W | 0.67 – 0.70 W | Nét móc nhỏ, nằm sát phía trước |
| Miệng (tâm) | 0.39 W | 0.61 W | |
| Mắt gần | 0.56 W | 0.44 W | |
| Tai (chỉ thấy 1 tai) | 0.86 – 0.92 W | 0.08 – 0.14 W | Nằm phía sau đầu, ngang tâm mắt |

- **Khoảng cách hai tâm mắt là 0.35 – 0.40 W** (dùng 0.37 W, tức khoảng 0.41 H). Con số này gần bằng góc thẳng (0.34 W). Tính theo W chứ không theo H. Cả cụm mắt, mũi, miệng chỉ dời về phía phải chứ không bị bóp hẹp.
- **Lông mày xa** dài khoảng 90 % lông mày gần.
- **Vị trí theo chiều dọc** của mày, mắt, mũi, miệng và cằm giữ nguyên như mục 4.
- **Hình khối đầu** vẫn rộng 1.10 H và gần tròn. Phía trái (sau gáy) có thêm khối tóc.
- **Má hồng**: chỉ vẽ 1 bên, bên má gần, dưới mắt gần. Má xa bị khuất.
- **Thân:** hình dáng ngoài giữ nguyên như mục 3. Đường chéo vạt áo giao lĩnh đi từ cổ **xuống phía sau**, tức sang trái. Đai áo nằm ngang.
- **Tóc, búi, trâm, mũ**: dời theo hướng đầu. Búi tóc lệch về phía sau đỉnh đầu khoảng 0.1 W.
- **Tóc búi chải ngược:**
  - Chân tóc là một vòm cong, không cắt ngang. Đỉnh vòm ở 0.36 H tính từ đỉnh sọ, nằm khoảng 0.46 W từ mép trước. Vòm chạm mép trước của mặt ở 0.47 H, xuống thái dương ở 0.50 H rồi thành tóc mai ngay trước tai.
  - Khối tóc phồng ra ngoài viền sọ khoảng 0.02 H, nhiều hơn ở phía sau.
  - Vẽ 4–6 sợi tóc bằng nét trong 1.1 % H. Các sợi cong theo đầu, chải ngược và trải đều dưới chân búi, không bắt chéo nhau.
  - Có 1 vệt sáng cong trên đỉnh tóc, cùng tông màu nhưng sáng hơn, độ mờ khoảng 55 %.
  - Tai vẽ đè lên tóc.

### B. Không vẽ cánh tay; bàn tay lơ lửng cạnh thân, chỉ hiện khi cần thao tác

| Hạng mục | Giá trị |
|---|---|
| Cánh tay, ống tay, cổ tay | **Không vẽ.** Thân là một khối liền, không có tay áo |
| Bàn tay nắm | **0.40 H rộng × 0.35 H cao** |
| Bàn tay mở | 0.25 – 0.30 H |
| Khoảng cách tới viền thân | **0.03 – 0.05 H**, không chạm thân |
| Độ cao | Tâm bàn tay ngang đai áo, lệch tối đa ±0.15 H. Khi cầm đồ vật thì được đưa cao đến ngang cằm |
| Bên mặc định | **Tay trước ở bên phải** (phía mặt hướng tới). Thao tác hai tay thì thêm tay sau ở bên trái |
| Viền | 2 % H, mảnh hơn viền thân (2.5 % H). Đốt ngón vẽ bằng nét trong 1.5 % H |
| Hình dạng | Mập, tròn, 4 ngón và 1 ngón cái. Các dáng tay: nắm, mở, chỉ, cầm đồ vật |
| Màu | Cùng màu da mặt của nhân vật |
| Khi nào hiện | **Chỉ khi thao tác** (cầm, chỉ, đánh đàn, giơ nắm tay…). Đứng yên thì không có tay |
| Đồ vật đang cầm | Vẽ phía trước thân. Bàn tay nằm trên đồ vật |
| Nắm tay (chi tiết) | Vẽ theo mẫu trong `cong-cu/ban_tay.py`: mép trên có 1 bậc vai và 2 khớp gồ; 3 nét ngón dọc, đầu ngón thành chữ U ở hàng dưới; dưới cùng là thuỳ đốt ngón gập; ngón cái phồng ra bên phải và vắt ngang. Nét trong 1.7 % H. Tô chuyển sắc nhẹ: trên sáng hơn da, dưới tối hơn khoảng 8 % |
| Cầm cán, gậy, phất trần | **Giữ nguyên hướng nắm tay mẫu**, không xoay. Cán vẽ sau bàn tay, xuyên chéo khoảng 60° so với phương ngang: đầu cán thò ra ở vòng ngón cái – ngón trỏ (trên, bên phải), chuôi lòi ra dưới đáy nắm tay 0.12 H |

### C. Mọi nhân vật dáng người đều có đủ 7 biểu cảm

Các biểu cảm bắt buộc là **bình thường, vui, buồn, giận, ngạc nhiên, sợ hãi, khóc**. Bảng thông số ở mục 7.

- Mỗi nhân vật có 7 file, đặt tên theo mẫu `<tên-nhân-vật>_<mã>.svg/png`. Bảy mã là `bt`, `vui`, `buon`, `gian`, `ngac-nhien`, `so`, `khoc`.
- Chỉ thay lớp mặt (mắt, mày, miệng, má) và lớp hiệu ứng. Thân, tóc và đạo cụ giữ nguyên để ghép chuyển động không bị giật.
- Hồn ma vẫn có đủ 7 biểu cảm.

### D. Tóc và trang phục đúng nơi và thời của truyện

- Lập bảng trang phục theo nhóm (quan, dân, lính, nhà tu, giàu, nghèo…) và duyệt trước khi vẽ.
- Không vẽ giống kênh tham khảo: ghi rõ những nét của họ cần tránh.
- **Tóc gọn cho cả bộ:** tóc là một khối liền với đầu. Mỗi mái tóc có một vệt sáng và 2–3 nét sợi. Khung tóc chung là `re_ngoi` (nữ) và `chai_nguoc` (nam) trong `cong-cu/toc_mu.py`.
- Người lương thiện dùng màu nhạt, sáng; phản diện và người già dùng màu tối, xỉn hoặc gắt.
- Hai người hay đứng cạnh nhau phải khác hẳn màu áo và dáng tóc, thu nhỏ vẫn phân biệt được.

---

## 1. Tổng quan phong cách

- **Chibi kiểu "con lật đật / búp bê gỗ"**: đầu to, ngồi thẳng lên thân hình chuông hoặc hình trụ. **Không có cổ, không thấy chân.** Đáy thân phẳng và bo góc.
- **Không có cánh tay.** Bàn tay chỉ hiện ra, lơ lửng cạnh thân, khi nhân vật thao tác (xem quy tắc B).
- **Nét viền đen ấm, dày đều**, không thay đổi độ dày theo lực tay.
- **Tô màu phẳng**, phủ một lớp nhiễu giấy rất nhẹ. Gần như không có bóng đổ trên quần áo; tóc chỉ có vài đường nét sợi tối màu hơn.
- **Bóng dưới chân**: một hình elip mờ màu tối, giúp nhân vật "đứng" trên nền.
- **Luôn đứng góc 3/4.** File vẽ hướng phải, vào cảnh thì quay trái hoặc phải tuỳ cảnh (xem quy tắc A). Các số đo ở mục 2 và 4 tính cho góc thẳng, khi vẽ thì quy đổi sang góc 3/4 theo quy tắc A.

## 2. Tỉ lệ cơ thể (chuẩn H = 100)

| Hạng mục | Chuẩn | Khoảng dao động | Ghi chú |
|---|---|---|---|
| **Tổng chiều cao** | **1.92 H** | 1.80 – 2.13 H | Tức là khoảng **2 đầu** |
| Đầu chiếm bao nhiêu phần tổng cao | 52 % | 47 – 55 % | |
| Thân (từ cằm xuống đất) | 0.92 H | 0.80 – 1.00 H | Thân luôn **thấp hơn hoặc bằng** đầu |
| **Chiều rộng đầu** | **1.10 H** | 0.99 – 1.10 H | Đầu hơi bè ngang, gần tròn |
| Búi tóc nhô lên trên đỉnh sọ | +0.10 H | 0.08 – 0.17 H | Võ tướng búi cao nhất |
| Vai (chỗ thân nối với cằm) | ≈ 0.50 rộng đầu | | Phần vai bị đầu che khuất |
| Đáy thân | 0.85 H (= 0.77 rộng đầu) | Xem mục 3 | |
| Đai áo (đo từ cằm xuống) | 37 % chiều cao thân | Nữ trẻ: 35–40 %. Nam/người lớn tuổi: 50–57 % | |
| Độ dày đai | 0.06 H | | |

## 3. Năm kiểu dáng thân

Tỉ lệ "đáy thân" bên dưới tính theo **chiều rộng đầu**.

| Kiểu | Đáy thân | Hình dạng | Nhân vật |
|---|---|---|---|
| Nữ trẻ: chữ A | 0.77 – 0.81 | Hình thang loe dần xuống, eo cao | Tiểu thư, thiếu nữ, hầu gái |
| Nam văn / thường dân: trụ bo góc | 0.82 – 1.05 | Gần như thẳng đứng, loe nhẹ ở dưới | Thư sinh, thương nhân, ông chủ nhà |
| Người già / tu hành: trụ thon | ≈ 0.77 | Hẹp, thẳng | Ni cô, bà mối, bà già |
| Võ tướng: thân to | ≈ 1.20 | Vai rộng, thân dày; đầu chiếm 55 % tổng cao | Võ tướng |
| Bà chủ: dáng chuông | ≈ 1.37 | Mái vòm tròn phủ kín, không thấy đai | Bà chủ quán |

## 4. Khuôn mặt

Mọi số đo dưới đây tính theo H, **đo từ đỉnh sọ xuống**.

| Bộ phận | Vị trí theo chiều dọc | Kích thước | Mô tả |
|---|---|---|---|
| Đường chân tóc (mái) | 0.45 – 0.50 H | | Mái chia giữa (nữ), hoặc vành mũ (nam) |
| Lông mày | **0.55 H** | Dài 0.11 H, nét 3 px | Cung mảnh; nhân vật nam/võ tướng có mày dày hơn |
| **Tâm mắt** | **0.65 H** (0.58 – 0.67) | Tròng đen hình oval **0.08 H rộng × 0.10 H cao** | Mắt nằm **dưới** đường giữa của đầu |
| Khoảng cách hai tâm mắt | **0.37 H** (0.30 – 0.37) | | |
| Lòng trắng | | Toàn bộ mắt rộng 0.13 H | Lòng trắng nằm phía ngoài tròng đen |
| Mũi | 0.74 H | Khoảng 0.03 H | Chỉ là một nét móc nhỏ hình chữ "c", không tô |
| Miệng | 0.83 H | Rộng 0.13 H | Một nét cung đơn giản; chỉ tô màu khi mở miệng |
| Cằm | 1.00 H | | Đường cong rộng, đáy hơi phẳng |
| Tai | Ngang tâm mắt | Cao 0.15 H | Hình bán nguyệt. Ở góc 3/4 chỉ thấy 1 tai, phía sau đầu (quy tắc A) |
| Má hồng (thường) | Thấp hơn tâm mắt 0.12 H | Đường kính 0.16 H | Gradient mềm `#EBB29F`, đặt dưới mép ngoài của mắt |
| Má hồng trát phấn | Như trên | Đường kính 0.19 H | Hình tròn **viền cứng**, màu cam `#E67A53` |

**Các khoảng cách tính từ tâm mắt:**
- Lên lông mày: 0.10 H
- Xuống mũi: 0.09 H
- Xuống miệng: 0.18 H
- Xuống cằm: 0.35 H

## 5. Nét vẽ

| Loại nét | Tỉ lệ theo H | Ở H = 195 px | Màu |
|---|---|---|---|
| Viền ngoài (đầu, thân, tóc) | 2.5 % | **5 px** | `#1C1210` |
| Nét trong (cổ áo, đai, nếp áo, nét sợi tóc) | 1.5 – 2 % | 3 – 4 px | `#1C1210` |
| Nét mặt (lông mày, mũi, miệng) | 1.5 % | 3 px | `#1C1210` |

- Đầu nét luôn bo tròn, các góc đều bo; không có góc nhọn.
- Mắt là khối tô đặc màu `#241619`, có thêm 1 chấm sáng trắng nhỏ.

## 6. Bảng màu

**Màu chung**

| Vai trò | Mã màu |
|---|---|
| Viền | `#1C1210` |
| Tròng mắt | `#241619` |
| Da nữ | `#E5BFA8`, `#EFBFA8` |
| Da nam | `#E5BEAF` |
| Da sạm (võ tướng) | `#CFAF99` |
| Da người già | `#D8A89F` |
| Mặt trát phấn | `#F2E5DC` |
| Tóc đen ấm | `#443A40` |
| Tóc nâu | `#5A3E3B` |
| Tóc đen đậm | `#363032` |
| Tóc bạc | `#88787B` |
| Má hồng | `#EBB29F` |
| Môi đỏ | `#BF513B` |

## 7. Biểu cảm

### 7.1. Bảy biểu cảm bắt buộc (quy tắc C)

Mọi kích thước tính theo H. Trong bảng, "mày" là lông mày và "mắt" là tròng đen, trừ khi ghi rõ có lòng trắng.

| Mã | Biểu cảm | Lông mày | Mắt | Miệng | Hiệu ứng |
|---|---|---|---|---|---|
| `bt` | Bình thường | Cung nhẹ, nằm ngang ở 0.55 H | Oval 0.08 × 0.10 H | Gạch ngắn hoặc cung rất nhẹ, rộng 0.08 H | Má hồng nhạt |
| `vui` | Vui | Cung, nâng 0.01 H | Oval, hoặc híp thành nét cung ^ rộng 0.10 H | Cung cong lên, rộng 0.13 H, sâu 0.03 H. Cười lớn thì há miệng thấy lưỡi | Má hồng đậm hơn |
| `buon` | Buồn | Đầu trong nhướn lên 15–20° | Oval, mí trên sụp che 30 % | Cung cong xuống, rộng 0.10 H | |
| `gian` | Giận | Chữ V nghiêng 25–30°, dày gấp 1.5 lần | Hạ chiều cao còn 0.07 H, mí trên phẳng | Nghiến răng: khối 0.14 × 0.05 H, răng trắng có vạch dọc | Gân trán 0.08 H, màu `#77AED4`, ở góc trán phía sau |
| `ngac-nhien` | Ngạc nhiên | Nâng lên 0.04 H | Lòng trắng tròn 0.12 H, tròng đen 0.06 H | Chữ O, đường kính 0.05 H | |
| `so` | Sợ hãi | Nhướn lên, đầu trong cao hơn | Lòng trắng tròn 0.11 H, chấm đen 0.04 H | Méo, há nhỏ 0.08 × 0.04 H | Giọt mồ hôi 0.08 H, màu `#B8E3F1`, trên trán phía trước |
| `khoc` | Khóc | Nhướn lên 20° | Nhắm thành nét cung cong xuống | Há to 0.14 × 0.08 H, thấy lưỡi | 2 dòng lệ rộng 0.06 H, màu `#8FCADF`, từ mắt xuống tới cằm |

- **Ở góc 3/4:** mắt xa dùng cùng biểu cảm nhưng rộng bằng 90 % mắt gần. Dòng lệ bên mắt xa ngắn hơn và nằm sát mép trước.

### 7.2. Biểu cảm phụ (không bắt buộc)

| Biểu cảm | Lông mày | Mắt | Miệng |
|---|---|---|---|
| Nhếch mép / gian | Một bên nhướn | Mí sụp nửa mắt | Lệch về một bên |
| Lạnh nhạt | Thẳng | Mí sụp nửa mắt | Một gạch ngang thẳng |

**Hồn ma:** giữ nguyên tạo hình nhân vật, giảm độ đục còn khoảng 50–60 %, phủ tông xanh lạnh và thêm viền sáng mờ.

## 8. Cách đặt nhân vật trong khung hình (1080p)

| Cỡ cảnh | Chiều cao nhân vật | H | Đường mặt đất (tính từ mép trên khung) |
|---|---|---|---|
| Toàn cảnh nhóm | 375 px (35 % chiều cao khung) | 195 px | y = 880 (81 %) |
| Trung cảnh | 445 – 460 px (42 %) | 236 px | y = 940 (87 %) |

- Khi xếp hàng ngang, các nhân vật cách nhau (tính từ tâm) khoảng **1.2 – 1.3 H**; thân người này cách thân người kia chỉ 0.15 – 0.3 H.
- Mọi nhân vật trong cùng một cảnh **đứng chung một đường mặt đất**.
- Bóng dưới chân là hình elip rộng khoảng 1.2 lần đáy thân, cao khoảng 0.08 H, độ mờ khoảng 30 %.

## 9. Cách dựng một nhân vật mới (theo 8 bước)

1. **Chọn H.** Ví dụ H = 195 px cho cảnh toàn ở 1080p.
2. **Vẽ đầu** là một hình gần tròn rộng 1.10 H, cao 1 H.
3. **Đặt các đường mốc ngang trên mặt:** lông mày ở 0.55 H, mắt ở 0.65 H, mũi ở 0.74 H, miệng ở 0.83 H.
4. **Xoay mặt sang góc 3/4 hướng phải** (quy tắc A). Tính từ mép phải của đầu:
   - mắt xa ở 0.19 W, mũi ở 0.31 W, miệng ở 0.39 W, mắt gần ở 0.56 W
   - 1 tai ở 0.88 W, tức phía sau đầu
   - má hồng chỉ vẽ ở bên má gần
5. **Vẽ thân** cao 0.92 H, đáy rộng theo kiểu dáng đã chọn ở mục 3.
   - Không vẽ tay áo.
   - Kẻ đai ở 37 % (nữ) hoặc 53 % (nam) chiều cao thân.
   - Vạt áo chéo từ cổ xuống phía sau (sang trái).
6. **Viền ngoài** dày 2.5 % H, nét trong 1.5–2 % H, dùng màu `#1C1210`.
7. **Tô phẳng** theo bảng màu, thêm bóng elip dưới chân.
8. **Làm đủ 7 biểu cảm** theo mục 7.1 (quy tắc C). Nếu nhân vật có thao tác thì thêm **lớp bàn tay lơ lửng** riêng theo quy tắc B.

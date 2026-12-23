# Hướng dẫn thu giọng

Làm trên web ElevenLabs, model **Eleven v4**, ngôn ngữ tiếng Việt.

## 1. Chọn giọng bằng ba file thử

Nằm trong `loi-doc-tach/`, tên bắt đầu bằng `00_`. Cả ba khoảng 2.900 ký tự mỗi giọng.

| File | Dán vào để nghe | Chọn khi |
|---|---|---|
| `00_thu-nhip-tho.txt` | Kể thường, thơ, đoạn buồn, đoạn pha trò | Dùng cho mọi giọng định thử. Kể và thơ khác nhau rõ, đoạn buồn không gào, đoạn vui không lố |
| `00_so-chi-dan-tho.txt` | Cùng bốn câu thơ, đọc theo ba kiểu chỉ dẫn | Đã chốt **kiểu một**, không cần chạy nữa |
| `00_chu-kho.txt` | Chữ cổ, tiếng Nam Bộ, tên người, tên đất | Chỉ chạy với giọng đã chọn. Ghi lại chữ nào đọc sai |

Khi nghe, để ý thêm:

- Tiếng "Coder" trong tên kênh có đọc đúng ý anh không.
- Có đọc luôn chữ tiếng Anh trong ngoặc vuông không.
- Dấu hỏi, dấu ngã có rõ không.
- Nghe liền hai phút có mệt tai không. Phim dài hơn 46 phút.

Cả 15 file đã dùng kiểu một, thu được ngay. Nếu `00_chu-kho.txt` có chữ đọc sai thì báo em sửa cách viết trước khi thu.

Khi gửi file thu, anh kèm **tên giọng** và mức Stability, Similarity đã dùng, để sau này thu bù cho khớp.

## 2. Thông số

- Eleven v4 có hai thanh chỉnh: **Stability** và **Similarity**. Stability thấp thì giàu cảm xúc nhưng dễ lệch giữa các lần tạo, cao thì đều hơn.
- Bắt đầu ở mức giữa. Giọng trôi hoặc quá kịch thì tăng Stability, giọng phẳng thì giảm.
- Tài liệu của ElevenLabs nói không thống nhất về thanh tốc độ trên v4. Nếu có thì để nguyên 1.0.
- Chọn được mức ưng thì ghi lại và giữ nguyên cho cả phim.

## 3. Thu thật, sau khi chốt giọng

1. Mỗi file `.txt` tạo một lần, không tạo từng câu. File dài nhất khoảng 5.700 ký tự, cả phim khoảng 50.000 ký tự, chưa kể tạo lại.
2. Tải MP3 44,1 kHz, 128 kbps trở lên.
3. Đặt tên trùng file lời, bỏ vào `giong-doc/`. Ví dụ `03_hoi-1_tieng-khoc-ben-duong.mp3`. File thử `00_` không bỏ vào đây.
4. Nghe lại từng file. Hỏng chỗ nào thì tạo lại cả đoạn văn đó.

Nên thu `01_mo-dau` trước, nghe ổn mới thu tiếp. Thu theo đúng thứ tự, không nhảy hồi, vì lệnh khớp giờ đếm thơ từ đầu phim.

// Những gì riêng của từng phim. Đổi tên phim, tên kênh, màu da bàn tay thì sửa ở đây.
import type {DaTay} from './lib/tai-nguyen';

/** Tên bản dựng cả phim trong Remotion: chữ không dấu, viết liền. */
export const MA_PHIM = 'LucVanTien';
/** Hiện trên biển tên kênh và thẻ tiêu đề. */
export const TEN_KENH = "Coder Kể Chuyện";
/** Nét vẽ trên ngực áo người kể chuyện: đường SVG quanh điểm (922, 1226), rộng chừng 110. Để trống thì áo trơn. */
export const HINH_AO: string = '';
/** Ba dòng trên thẻ tiêu đề. Dòng giữa chữ lớn, vừa khoảng 12 ký tự. */
export const TIEU_DE = {tren: 'TÓM TẮT', chinh: 'Lục Vân Tiên', duoi: 'truyện thơ Nguyễn Đình Chiểu'};
/** Màu da bàn tay theo mã nhân vật. Ai không ghi ở đây thì dùng `nam`. */
export const DA_TAY: Record<string, DaTay> = {
  'nu-mau': 'nu',
  'nguyet-nga': 'nu', 'nguyet-nga-cong': 'nu', 'nguyet-nga-vai': 'nu', 'nguyet-nga-cuoi': 'nu', 'kim-lien': 'nu', 'kim-lien-cong': 'nu', 'quynh-trang': 'nu', 'the-loan': 'nu', 'the-nu': 'nu', 'dan-lang-nu': 'nu', 'co-gai': 'nu', 'tho-det': 'nu', 'tho-det-2': 'nu', 'tho-det-3': 'nu', 'quan-am': 'nu', 'ba-dien': 'nu', 'nguyet-anh': 'nu', 'dan-viet-2': 'nu',
  'vo-cong': 'gia', 'thai-su': 'gia', 'luc-ong': 'gia', 'luc-ba': 'gia', 'bui-ong': 'gia', 'thay-hoc': 'gia', 'ong-quan': 'gia', 'ba-chai': 'gia', 'ba-lao': 'gia', 'ba-hang': 'gia', 'thay-boi': 'gia', 'nha-giau': 'gia', 'kieu-cong-ngheo': 'gia',
  'phong-lai': 'sam', 'lau-la': 'sam', 'ong-chai': 'sam', 'con-chai': 'sam', 'ong-tieu': 'sam', 'giac-o-qua': 'sam', 'cot-dot': 'sam', 'dan-lang': 'sam', 'nguoi-dua-thu': 'sam', 'nguoi-thuyen': 'sam', 'gia-nhan': 'sam', 'linh': 'sam', 'nguoi-noi-tho': 'sam', 'dan-viet': 'sam',
  'hon-minh': 'den', 'hon-minh-giap': 'den',
};

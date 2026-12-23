// Kết: hai câu hỏi và lời chào.
import {Canh, D, Giay, KhungBinhLuan, LopPhu, N, NutDangKy, OGiay, PhongKe, type Hoi} from './chung';
import {cam, vao, Nho} from './ghep';

export const KET: Hoi = {
  ma: 'KT', ten: 'Kết', giong: ['13_ket'], dau: 0.8,
  canh: [
    {id: 'KT-01a', tu: 'trước khi chia tay', vao: 'den', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(970, 540, 1.08)} tay={{dang: 'chi', luc: 'hai điều'}} />},
    {id: 'KT-01b', tu: 'một Nguyệt Nga nguyện', hinh: (
      <Giay><Nho that nen="nha-luc_hoang-tan" x={600} y={550} r={360} z={0.84} luc={0}><N ai="nguyet-nga" bc="buon" x={960} y={945} tay={cam('buc-tuong_moi', 1, -30, {dy: -40})} /></Nho><OGiay chu="Một" x={1340} y={330} rong={210} co={60} luc={0.1} xoay={-3} /><OGiay chu="đẹp hay dại?" x={1340} y={600} rong={600} co={78} luc="đó là đẹp" xoay={2} /></Giay>)},
    {id: 'KT-01c', tu: 'hai Nếu là Vân', hinh: (
      <Giay><Nho that nen="dinh-quan_ngay" x={600} y={550} r={360} z={0.84} luc={0}><N ai="trinh-ham" bc="so" x={960} y={945} phu={<LopPhu ten="day-troi-quan-nguoi" />} /></Nho><OGiay chu="Hai" x={1340} y={330} rong={210} co={60} luc={0.1} xoay={3} /><OGiay chu="tha hay không tha?" x={1340} y={600} rong={680} co={72} luc="có tha cho" xoay={-2} /></Giay>)},
    {id: 'KT-02a', tu: 'các bạn viết câu', hinh: (
      <Giay><D ten="den-dau_sang" x={470} y={900} co={2.6} /><KhungBinhLuan cau={[[0.3, 'Giữ trọn đời: đẹp hay dại?'], [0.9, 'Tha hay không tha Trịnh Hâm?']]} /><NutDangKy luc="xin bấm đăng" /></Giay>)},
    {id: 'KT-02b', tu: 'để lần sau', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(970, 540, 1.1)} />},
    {id: 'KT-02c', tu: 'đây là Coder', vao: 'cat', them: 3, hinh: <PhongKe bien="Coder Kể Chuyện" tenSach="Lục Vân Tiên" tay={{dang: 'vay', luc: 'chào các bạn'}} />},
  ],
};
void Canh;

// Mở đầu: đời Vân Tiên trong bốn mươi giây.
import {Canh, D, DenDan, GonSong, Giay, Hat, LapLanh, N, Suong, Tieng, TieuDe, VienToi, type Hoi} from './chung';
import {lui, MatMo, Mua, Rung, Thuyen, vao, VetDon, Xe} from './ghep';

const GAY = {dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210, dy: -60} as const;
export const MO_DAU: Hoi = {
  ma: 'MD', ten: 'Mở đầu', giong: ['01_mo-dau'], dau: 0.9,
  nhac: [
    {ten: 'md-1-em-dem', tu: ['MD-01a', 0], den: ['MD-02a', 'thư tới'], to: 0.08, vao: 0.6, ra: 1.2},
    {ten: 'nhan-manh', tu: ['MD-02b', 0], giay: 4, to: 0.3},
    {ten: 'md-2-don-dap', tu: ['MD-03a', 0.2], den: ['MD-03e', -0.1], to: 0.08, vao: 0.8, ra: 0.8},
    {ten: 'md-3-di-tim', tu: ['MD-04a', 0.4], den: ['MD-04b', -0.1], to: 0.08, vao: 1, ra: 1},
    {ten: 'chieng-trong', tu: ['MD-06', 'chuyện Lục Vân'], giay: 5, to: 0.42},
  ],
  canh: [
    {id: 'MD-01a', tu: 'Mười sáu tuổi', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1040, 600, 1.25)}>
        <N ai="van-tien" bc="bt" x={960} y={925} doi={[['bẻ một cành', {bc: 'gian'}]]} tay={{...GAY, luc: 'cành cây bên'}} />
        <Tieng ten="vut" luc="bẻ một cành" to={0.35} />
      </Canh>)},
    {id: 'MD-01b', tu: 'một mình đánh tan', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={lui(960, 560, 1.08)}>
        <Rung luc="đánh tan cả" manh={9}>
          <N ai="lau-la" bc="gian" x={360} y={900} co={0.9} doi={[['đánh tan cả', {bc: 'so', x: 190, nghieng: -24, giay: 0.5}]]} tay={{dang: 'nam', vat: 'binh-khi_giao', vco: 0.9, vy: -60}} />
          <N ai="lau-la" bc="gian" x={1560} y={900} co={0.9} huong="trai" doi={[['cả đảng', {bc: 'so', x: 1740, nghieng: 24, giay: 0.5}]]} tay={{dang: 'nam', vat: 'binh-khi_dai-dao', vco: 0.9, vy: -60}} />
          <N ai="lau-la" bc="so" x={620} y={790} co={0.66} doi={[['cả đảng', {x: 480, nghieng: -16, giay: 0.5}]]} />
          <N ai="lau-la" bc="so" x={1310} y={790} co={0.66} huong="trai" doi={[['đảng cướp', {x: 1450, nghieng: 16, giay: 0.5}]]} />
          <N ai="van-tien" bc="gian" x={960} y={950} doi={[['đánh tan cả', {nghieng: -10, giay: 0.2}], ['đảng cướp', {nghieng: 8, huong: 'phai', giay: 0.25}]]} tay={{...GAY, dong: 'phay'}} />
          <VetDon x={560} y={690} luc="đánh tan cả" /><VetDon x={1370} y={690} luc="đảng cướp" xoay={150} />
        </Rung>
        <Tieng ten="vut" luc="đánh tan cả" /><Tieng ten="vut" luc="đảng cướp" />
      </Canh>)},
    {id: 'MD-01c', tu: 'cứu một cô gái', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1010, 610, 1.3)}>
        <Xe x={1180} y={930} co={0.78} mo ai="nguyet-nga" bc="ngac-nhien" />
        <N ai="van-tien" bc="bt" x={560} y={940} co={0.95} tay={GAY} />
      </Canh>)},
    {id: 'MD-01d', tu: 'Văn giỏi võ giỏi', vao: 'cat', hinh: (
      <Canh nen="san-truong_ngay" may={vao(960, 600, 1.3)}>
        <N ai="van-tien" bc="vui" x={960} y={935} tay={[{dang: 'cam', vat: 'sach-co', vy: -110, vco: 0.9, dy: -70, ra: 'võ giỏi cha'}, {...GAY, luc: 'võ giỏi cha'}]} />
      </Canh>)},
    {id: 'MD-01e', tu: 'cha mẹ còn đủ', vao: 'cat', hinh: (
      <Canh nen="nha-luc_ngay" may={vao(960, 600, 1.22)}>
        <N ai="luc-ong" bc="vui" x={770} y={925} /><N ai="luc-ba" bc="vui" x={1150} y={925} huong="trai" />
      </Canh>)},
    {id: 'MD-01f', tu: 'vợ đã hứa hôn', vao: 'cat', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 600, 1.35)}><N ai="the-loan" bc="vui" x={960} y={930} /><Hat loai="hoa-dao" so={14} /></Canh>)},
    {id: 'MD-01g', tu: 'trường thi ngay trước', vao: 'cat', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 500, 1.02)}>
        <N ai="van-tien" bc="vui" x={960} y={960} co={0.86} vao="trai" luc={0} />
        <N ai="si-tu" bc="vui" x={560} y={820} co={0.6} /><N ai="si-tu-2" bc="vui" x={1400} y={840} co={0.62} huong="trai" />
      </Canh>)},

    {id: 'MD-02a', tu: 'Rồi một lá thư', vao: 'den', hinh: (
      <Canh nen="kinh-do_u-am" may={vao(960, 560, 1.2)} loc="mo"><D ten="la-thu" x={960} y={330} rong={420} giua xoay={-14} di={{luc: 0, y: 600, xoay: 9, giay: 2.4}} noi={5} bong /></Canh>)},
    {id: 'MD-02b', tu: 'Mẹ mất chàng', vao: 'cat', them: 0, hinh: (
      <Canh nen="kinh-do_u-am" may={vao(960, 640, 1.85)}><N ai="van-tien" bc="ngac-nhien" x={960} y={950} doi={[[0.75, {bc: 'khoc'}]]} /><VienToi manh={0.7} /></Canh>)},

    {id: 'MD-03a', tu: 'chàng bỏ thi', hinh: (
      <MatMo luc="đến mù hai" giay={1.1}><Canh nen="duong-lang_u-am" may={vao(960, 620, 1.35)}><Mua /><N ai="van-tien-tang" bc="khoc" x={960} y={945} /></Canh></MatMo>)},
    {id: 'MD-03b', tu: 'Thầy thuốc lừa', vao: 'cat', hinh: (
      <Canh nen="nha-thuoc_ngay" may={vao(960, 620, 1.45)}><N ai="trieu-ngang" bc="gian-xao" x={960} y={940} tay={{dang: 'cam', vat: 'bac-nen', vy: -90, dy: -90}} /></Canh>)},
    {id: 'MD-03c', tu: 'Thầy pháp lừa', vao: 'cat', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 620, 1.45)}><N ai="thay-phap" bc="gian-xao" x={960} y={940} tay={{dang: 'nam', vat: 'kiem-go', vy: -230, vx: 70, dy: -70, dong: 'phay'}} /><Suong mau="214,190,160" manh={0.35} /></Canh>)},
    {id: 'MD-03d', tu: 'Bạn thi xô', vao: 'cat', hinh: (
      <Canh nen="giua-song_dem" may={vao(1010, 640, 1.3)}>
        <LapLanh x={1530} y={520} />
        <Thuyen x={860} y={960} co={1.05} nguoi={[{ai: 'van-tien-mu', bc: 'so', o: 0.29, co: 0.7, doi: [['xuống nước giữa', {x: 1540, y: 960, nghieng: 75, mo: 0, giay: 0.8}]]}, {ai: 'trinh-ham', bc: 'gian-xao', o: 0.15, co: 0.7}]} />
        <GonSong x={1500} y={930} luc="giữa đêm" r={340} />
        <Tieng ten="nuoc-chay" luc="xuống nước giữa" to={0.4} giay={2} />
      </Canh>)},
    {id: 'MD-03e', tu: 'Cha vợ dắt chàng', vao: 'cat', hinh: (
      <Canh nen="cua-hang_dem" may={vao(860, 600, 1.2)}>
        <N ai="van-tien-mu" bc="buon" x={900} y={890} co={0.85} huong="trai" doi={[['bỏ vào hang', {x: 790, y: 800, co: 0.6}]]} tay={{dang: 'cam', vat: 'gay', vy: 40}} />
        <N ai="vo-cong" bc="gian-xao" x={1210} y={930} huong="trai" />
        <DenDan luc="cho chết rồi" giay={0.9} />
      </Canh>)},

    {id: 'MD-04a', tu: 'rồi ở một nơi', vao: 'den', hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(1060, 560, 1.12)}>
        <LapLanh x={1285} y={480} h={170} />
        <N ai="nguyet-nga-cong" bc="buon" x={1090} y={930} doi={[['vẽ mặt chàng', {bc: 'khoc'}]]} tay={{dang: 'cam', vat: 'buc-tuong_cuon', vy: -40, dy: -60}} />
        <Hat loai="hoa-le" so={12} />
      </Canh>)},
    {id: 'MD-04b', tu: 'gieo mình xuống dòng', vao: 'den', hinh: (
      <Canh nen="giua-song_dem" may={lui(960, 640, 1.2)}>
        <LapLanh x={1530} y={520} /><GonSong x={900} y={800} r={620} so={5} /><D ten="buc-tuong_moi" x={980} y={800} rong={200} giua xoay={-74} noi={8} luc="Cô không chịu" />
        <Tieng ten="nuoc-chay" to={0.35} giay={4} />
      </Canh>)},

    {id: 'MD-05a', tu: 'nhưng chàng chưa chết', vao: 'den', hinh: (
      <Canh nen="bai-vang_binh-minh" may={vao(900, 700, 1.5)}>
        <N ai="van-tien-mu" bc="bt" x={1130} y={810} co={0.8} huong="phai" nghieng={-84} khongBong doi={[['chưa chết', {nghieng: -78, giay: 0.8}]]} />
        <GonSong x={520} y={700} r={300} />
      </Canh>)},
    {id: 'MD-05b', tu: 'và những kẻ', hinh: (
      <Giay may={vao(960, 560, 1.04)}>
        <N ai="van-tien-trang-nguyen" bongDen x={1390} y={985} co={1.22} huong="trai" dung />
        <N ai="trinh-ham" bc="gian-xao" x={330} y={905} co={0.76} huong="trai" doi={[['phải đứng trước', {bc: 'so', huong: 'phai'}]]} />
        <N ai="the-loan" bc="bt" x={600} y={935} co={0.76} huong="trai" doi={[['đứng trước mặt', {bc: 'so', huong: 'phai'}]]} />
        <N ai="vo-cong" bc="gian-xao" x={860} y={965} co={0.8} huong="trai" doi={[['trước mặt chàng', {bc: 'so', huong: 'phai'}]]} />
      </Giay>)},
    {id: 'MD-06', tu: 'Đây là chuyện', them: 3.4, hinh: <TieuDe />},
  ],
};

// Hồi 3: Tiền mất, tật còn.
import {Canh, ChuTo, D, Giay, GhiChu, Hat, MatBan, N, OGiay, PhongKe, QuangDen, Suong, TayCan, VienToi, type Hoi} from './chung';
import {cam, GAY_MU, lia, lui, MatMo, Nho, vao} from './ghep';

const T = vao(960, 600, 1.2);
const KIEM = {dang: 'nam', vat: 'kiem-go', vy: -230, vx: 70, dy: -70, dong: 'phay'} as const;
export const HOI_3: Hoi = {
  ma: 'H3', so: 'Hồi ba', ten: 'Tiền mất, tật còn', giong: ['05a_hoi-3_la-thu', '05b_hoi-3_tien-mat-tat-con'], dau: 3.2, the: true,
  canh: [
    {id: 'H3-01a', tu: 'kẻ mang thùng người', hinh: (
      <Canh nen="kinh-do_ngay" may={lui(960, 540, 1.04)}>{([['si-tu', 760, 800, 0.5], ['hoc-tro', 1230, 830, 0.58], ['si-tu-2', 520, 900, 0.76], ['si-tu', 1500, 930, 0.84]] as const).map(([a, x, y, c], i) => <N key={i} ai={a} bc="vui" x={x} y={y} co={c} huong={x < 960 ? 'phai' : 'trai'} doi={[[0, {x: 960 + (x - 960) * 0.4, y: y - 110, co: c * 0.62, giay: 6}]]} tay={i % 2 ? cam('goi-khan_day', 0.9, 30, {dy: 20}) : undefined} />)}</Canh>)},
    {id: 'H3-01b', tu: 'Vân Tiên vừa bước', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 560, 1.14)}><N ai="van-tien" bc="vui" x={520} y={950} doi={[[0, {x: 830, giay: 3}]]} /><N ai="si-tu-2" bc="vui" x={1180} y={760} co={0.42} /><N ai="si-tu" x={1010} y={750} co={0.4} /></Canh>)},
    {id: 'H3-01c', tu: 'đúng lúc ấy có', vao: 'cat', hinh: (
      <Canh nen="kinh-do_ngay" may={T}><N ai="van-tien" bc="ngac-nhien" x={690} y={950} /><N ai="nguoi-dua-thu" bc="so" x={1850} y={940} huong="trai" doi={[[0, {x: 1190, giay: 1.1}]]} tay={cam('la-thu', 1.4, -30)} /></Canh>)},
    {id: 'H3-02a', tu: 'Chàng mở ra đọc', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 620, 1.45)}><N ai="van-tien" bc="ngac-nhien" x={960} y={945} khongBong tay={cam('la-thu', 1.5, -40, {ra: 'ngã vật xuống'})} doi={[['rồi chàng ngã', {bc: 'khoc'}], ['ngã vật xuống', {nghieng: 74, y: 850, x: 760, giay: 0.6}]]} /></Canh>)},
    {id: 'H3-02b', tu: 'mẹ chàng đã mất', vao: 'cat', hinh: (
      <Canh nen="kinh-do_u-am" may={vao(960, 620, 1.35)}><N ai="van-tien" bc="khoc" x={900} y={1000} catY={960} khongBong /><VienToi manh={0.65} /></Canh>)},
    {id: 'H3-02c', tu: 'hai hàng lụy ngọc', hinh: (
      <Canh nen="kinh-do_u-am" may={lui(960, 560, 1.06)}><N ai="van-tien" bc="khoc" x={960} y={985} catY={950} khongBong /><D ten="la-thu" x={1230} y={960} co={0.8} xoay={-14} /><Suong manh={0.3} /></Canh>)},
    {id: 'H3-03', lang: 10, nhac: 'nhac-lang-1', hinh: (
      <Canh nen="kinh-do_u-am" may={lia(930, 1010, 640, 1.22)}>
        {[0, 1, 2, 3, 4].map((i) => <N key={i} ai={(['si-tu', 'hoc-tro', 'si-tu-2'] as const)[i % 3]} x={250 - i * 210} y={800} co={0.62} nhoe={2} doi={[[0, {x: 1900 - i * 210, giay: 13}]]} />)}
        <D ten="la-thu" x={960} y={960} co={1.5} xoay={-10} /><Hat loai="bui" so={16} /></Canh>)},

    {id: 'H3-04a', tu: 'theo lễ ngày xưa', vao: 'den', hinh: (
      <Giay><OGiay chu="công danh" x={560} y={430} rong={380} co={60} xoay={-2} ra="phải bỏ hết" /><D ten="ao-tang" x={1320} y={700} rong={420} luc={0.8} /><ChuTo chu="ba năm" x={1320} y={360} co={120} luc="chịu tang ba" /></Giay>)},
    {id: 'H3-04b', tu: 'Vân Tiên không đắn', hinh: (
      <Canh nen="quan-tro_ngay" loc="u-am" may={T}><N ai="tu-truc" bc="buon" x={1220} y={940} huong="trai" tay={cam('chen-thuoc_day', 1.1, -70)} /><N ai="van-tien-tang" bc="buon" x={740} y={950} /><N ai="tho-may" bc="buon" x={330} y={935} co={0.95} vao="trai" luc="nhờ thợ may" tay={cam('ao-tang', 0.9, -30)} /></Canh>)},
    {id: 'H3-04c', tu: 'còn Vân Tiên chỉ', hinh: <Canh nen="quan-tro_ngay" loc="u-am" may={vao(960, 620, 1.5)}><N ai="van-tien-tang" bc="khoc" x={960} y={950} /></Canh>},
    {id: 'H3-04d', tu: 'mẹ một nơi con', hinh: (
      <Giay may={vao(960, 560, 1.05)}><N ai="luc-ba" bc="buon" x={360} y={930} co={0.86} mo={0.6} /><N ai="van-tien-tang" bc="khoc" x={1540} y={940} co={0.9} huong="trai" /><D ten="chim-hong_luon" x={960} y={480} rong={300} luc="muốn về cũng" mo={0.45} /></Giay>)},
    {id: 'H3-05a', tu: 'thương thay chín chữ', hinh: (
      <Giay><Nho nen="nha-luc_ngay" x={960} y={690} r={330} z={0.76} luc={0.2}><N ai="luc-ba" bc="vui" x={840} y={930} /><N ai="van-tien-nho" bc="vui" x={1130} y={940} co={0.66} huong="trai" /></Nho></Giay>)},
    {id: 'H3-05b', tu: 'cù lao là công', hinh: (
      <Giay may={vao(960, 560, 1.05)}><ChuTo chu="cù lao" x={560} y={430} co={150} /><GhiChu chu="công cha mẹ sinh thành, nuôi nấng" x={560} y={590} luc="công cha mẹ" /><Nho nen="nha-luc_ngay" x={1370} y={560} r={320} z={0.9} luc={0}><N ai="luc-ba" bc="vui" x={840} y={930} /><N ai="van-tien-nho" bc="vui" x={1130} y={940} co={0.66} huong="trai" /></Nho></Giay>)},
    {id: 'H3-06a', tu: 'ông quán đứng nhìn', hinh: (
      <Canh nen="quan-tro_ngay" loc="u-am" may={vao(960, 570, 1.14)}><N ai="ong-quan" bc="buon" x={620} y={950} /><N ai="van-tien-tang" bc="khoc" x={1250} y={955} /></Canh>)},
    {id: 'H3-06b', tu: 'báo hiếu thì muộn', hinh: (
      <Giay><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><g stroke="#B98A54" strokeWidth={52} fill="none" strokeLinecap="round"><path d="M900 900 C800 760 690 700 600 620" /><path d="M480 520 C430 470 400 420 380 360" /><path d="M1020 900 C1120 760 1230 700 1320 620" /><path d="M1440 520 C1490 470 1520 420 1540 360" /></g></svg>
        <OGiay chu="báo hiếu" x={390} y={270} rong={320} co={54} xoay={-3} /><OGiay chu="lập thân" x={1530} y={270} rong={320} co={54} luc="lập thân thì" xoay={3} /><N ai="van-tien-tang" bc="khoc" x={960} y={1000} co={0.7} /></Giay>)},

    {id: 'H3-07a', tu: 'bạn bè ra tiễn', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 580, 1.1)}><N ai="tieu-dong" bc="buon" x={330} y={960} co={0.78} tay={cam('goi-khan_day', 1, 30, {dy: 20})} /><N ai="van-tien-tang" bc="khoc" x={630} y={950} co={0.96} /><N ai="tu-truc" bc="buon" x={1040} y={930} co={0.94} huong="trai" /><N ai="bui-kiem" bc="buon" x={1600} y={930} co={0.94} huong="trai" /><N ai="trinh-ham" bc="buon" x={1310} y={950} co={0.96} huong="trai" vao="phai" luc="Trịnh Hâm cũng" /></Canh>)},
    {id: 'H3-07b', tu: 'hắn nói lời an', vao: 'cat', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 660, 1.95)}><N ai="trinh-ham" bc="khoc" x={960} y={950} huong="trai" doi={[['nhớ giọt nước', {bc: 'gian-xao', huong: 'phai'}]]} /></Canh>)},
    {id: 'H3-08a', tu: 'đi được một dặm', hinh: (
      <Canh nen="duong-lang_chieu" may={T}><N ai="tieu-dong" x={1480} y={955} co={0.78} /><N ai="van-tien-tang" bc="buon" x={1160} y={945} doi={[['tiếng chân đuổi', {huong: 'trai', bc: 'ngac-nhien'}]]} /><N ai="ong-quan" x={-100} y={945} doi={[['là ông quán', {x: 640, giay: 0.9}]]} /></Canh>)},
    {id: 'H3-08b', tu: 'ông đưa cho chàng', vao: 'cat', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 430, 1.3)}><TayCan dang="ngua" da="gia" x={960} y={600} co={0.9} tu={[-260, 0]} /><D ten="vien-thuoc_ba" x={970} y={470} rong={220} giua luc={0.4} kieu="nay" quang="rgba(255,226,150,.9)" noi={3} /></Canh>)},
    {id: 'H3-08c', tu: 'rồi ông quay đi', hinh: (
      <Canh nen="duong-lang_chieu" may={T}><N ai="van-tien-tang" bc="ngac-nhien" x={1080} y={945} huong="trai" /><N ai="ong-quan" x={650} y={945} huong="trai" ra={['trai', 0.2]} /></Canh>)},
    {id: 'H3-08d', tu: 'hai đạo bùa của', hinh: (
      <Giay may={vao(960, 560, 1.08)}><D ten="bua" x={690} y={540} rong={270} giua kieu="nay" luc={0.1} quang="rgba(255,226,150,.9)" noi={4} /><D ten="vien-thuoc_ba" x={1250} y={570} rong={330} giua kieu="nay" luc="ba viên thuốc" quang="rgba(255,226,150,.9)" noi={4} /><GhiChu chu="của thầy" x={690} y={830} luc="bùa của thầy" co={46} /><GhiChu chu="của ông quán" x={1250} y={830} luc="của ông quán" co={46} /></Giay>)},
    {id: 'H3-09a', tu: 'trên đường chàng khóc', hinh: (
      <Canh nen="rung_binh-minh" may={lia(900, 1020, 600, 1.2)}><N ai="van-tien-tang" bc="khoc" x={640} y={945} doi={[[0, {x: 1010, giay: 7}]]} /><N ai="tieu-dong" bc="so" x={350} y={955} co={0.78} doi={[[0, {x: 720, giay: 7}]]} /></Canh>)},
    {id: 'H3-09b', tu: 'nhưng đã muộn', hinh: (
      <MatMo luc="đi được mười" giay={5} toi={0.3} nhoe={5}><Canh nen="duong-lang_u-am" may={vao(960, 610, 1.3)}><N ai="van-tien-tang" bc="khoc" x={900} y={945} doi={[['chàng dừng lại', {bc: 'so'}]]} tay={{dang: 'mo', luc: 'đưa tay quờ', dy: -130, dong: 'phay'}} /><N ai="tieu-dong" bc="so" x={1310} y={955} co={0.78} huong="trai" /></Canh></MatMo>)},
    {id: 'H3-10a', tu: 'Tiên rằng khô héo', hinh: <Canh nen="duong-lang_u-am" may={vao(960, 570, 1.18)}><N ai="van-tien-tang" bc="khoc" x={960} y={960} /></Canh>},
    {id: 'H3-10b', tu: 'mịt mù nào thấy', hinh: <MatMo luc={0} giay={2.6} toi={0.03} nhoe={26}><Canh nen="duong-lang_u-am" may={lui(960, 560, 1.06)} /></MatMo>},
    {id: 'H3-10c', tu: 'chàng không còn thấy', vao: 'den', hinh: (
      <Canh nen="duong-lang_u-am" may={vao(960, 620, 1.45)}><N ai="van-tien-mu" bc="khoc" x={840} y={950} /><N ai="tieu-dong" bc="khoc" x={1190} y={960} co={0.78} huong="trai" /><Suong manh={0.3} /></Canh>)},

    {id: 'H3-11', tu: 'từ đây tiểu đồng', hinh: (
      <Canh nen="duong-lang_ngay" may={lia(880, 1040, 590, 1.16)}><N ai="van-tien-mu" bc="buon" x={420} y={945} tay={GAY_MU} doi={[[0, {x: 900, giay: 9}]]} /><N ai="tieu-dong" x={760} y={960} co={0.78} doi={[[0, {x: 1240, giay: 9}]]} tay={cam('goi-khan_day', 1, 30, {dy: 20})} /></Canh>)},
    {id: 'H3-12a', tu: 'thầy thứ nhất là', hinh: (
      <Canh nen="nha-thuoc_ngay" may={T}><N ai="trieu-ngang" bc="vui" x={1230} y={935} huong="trai" the="Triệu Ngang" theLuc="tên Triệu Ngang" tay={{dang: 'chi', luc: 'gặp ta là', dy: -130}} /><N ai="van-tien-mu" bc="buon" x={700} y={945} vao="trai" luc={0} /><N ai="tieu-dong" bc="vui" x={400} y={955} co={0.78} vao="trai" luc={0} /></Canh>)},
    {id: 'H3-12b', tu: 'rồi hỏi liền trong', vao: 'cat', hinh: (
      <Canh nen="nha-thuoc_ngay" may={vao(960, 610, 1.5)}><N ai="trieu-ngang" bc="gian-xao" x={1100} y={940} huong="trai" /><D ten="goi-khan_day" x={680} y={790} rong={300} giua noi={3} /></Canh>)},
    {id: 'H3-12c', tu: 'ông khoe ba đời', hinh: (
      <Canh nen="nha-thuoc_ngay" may={vao(960, 600, 1.3)}><N ai="trieu-ngang" bc="vui" x={1080} y={940} huong="trai" tay={cam('sach-co', 1, -110, {dong: 'phay'})} />{['Nội kinh', 'Y học', 'Mạch quyết'].map((c, i) => <OGiay key={c} chu={c} x={560 + i % 2 * 90} y={390 + i * 130} rong={250} luc={0.8 + i * 0.5} xoay={i % 2 ? 3 : -3} />)}</Canh>)},
    {id: 'H3-12d', tu: 'bắt mạch xong ông', vao: 'cat', hinh: (
      <Canh nen="nha-thuoc_ngay" may={vao(960, 420, 1.3)} phu={<MatBan y={620}><D ten="bac-nen_hai" x={720} y={830} rong={300} giua luc="rồi lấy hai" di={{luc: 'hai lạng bạc', x: 1150, giay: 1}} /><TayCan dang="cam" da="nam" x={1500} y={850} co={0.8} lat luc="rồi lấy hai" tu={[400, 0]} /></MatBan>}><N ai="trieu-ngang" bc="vui" x={960} y={690} huong="trai" doi={[['làm phúc', {bc: 'gian-xao'}]]} /></Canh>)},
    {id: 'H3-13a', tu: 'mười ngày sau mắt', vao: 'den', hinh: (
      <Canh nen="nha-thuoc_ngay" may={vao(900, 610, 1.3)}><GhiChu chu="mười ngày sau" x={960} y={330} co={44} luc={0.1} /><N ai="van-tien-mu" bc="khoc" x={760} y={950} doi={[['bụng lại đau', {nghieng: 16}]]} /><N ai="tieu-dong" bc="buon" x={1130} y={955} co={0.78} huong="trai" /><D ten="chen-thuoc_can" x={1330} y={950} co={1.1} /></Canh>)},
    {id: 'H3-13b', tu: 'hỏi thì ông ta', hinh: (
      <Canh nen="nha-thuoc_ngay" may={T}><N ai="trieu-ngang" bc="gian-xao" x={1230} y={935} huong="trai" tay={{dang: 'chi', luc: 'phải đi xem', dy: -60}} /><N ai="tieu-dong" bc="buon" x={760} y={955} co={0.8} doi={[['đụng phải quỷ', {bc: 'ngac-nhien'}]]} /></Canh>)},
    {id: 'H3-14a', tu: 'thầy thứ hai là', hinh: (
      <Canh nen="cho_ngay" may={T}><N ai="thay-boi" x={1200} y={930} huong="trai" /><N ai="tieu-dong" x={720} y={955} co={0.8} /><D ten="que-boi" x={970} y={980} co={0.9} /></Canh>)},
    {id: 'H3-14b', tu: 'đặt tiền xong ông', vao: 'cat', hinh: (
      <Canh nen="cho_ngay" may={vao(960, 420, 1.3)} phu={<MatBan y={600}><D ten="que-boi" x={620} y={780} rong={480} giua /><D ten="dong-tien_mot-dong" x={1240} y={790} rong={180} giua luc={0.2} kieu="nay" di={{luc: 0.6, xoay: 1080, x: 1160, giay: 3}} /></MatBan>}><N ai="thay-boi" x={960} y={690} huong="trai" /></Canh>)},
    {id: 'H3-14c', tu: 'nhà mới có tang', vao: 'cat', hinh: (
      <Canh nen="cho_ngay" may={vao(960, 610, 1.35)}><N ai="tieu-dong" bc="ngac-nhien" x={740} y={950} co={0.86} doi={[['chú bé càng', {bc: 'bt'}]]} /><N ai="thay-boi" x={1200} y={935} huong="trai" /></Canh>)},
    {id: 'H3-14d', tu: 'phán xong ông bảo', hinh: (
      <Canh nen="cho_ngay" may={vao(1040, 610, 1.4)}><N ai="thay-boi" x={1180} y={940} huong="trai" tay={{dang: 'chi', luc: 'phải tìm thầy', dy: -90}} /><N ai="tieu-dong" bc="so" x={740} y={955} co={0.84} /></Canh>)},
    {id: 'H3-15a', tu: 'thầy thứ ba là', hinh: (
      <Canh nen="dan-phap_u-am" may={T}><N ai="thay-phap" bc="gian-xao" x={1090} y={930} huong="trai" tay={KIEM} /><N ai="tieu-dong" bc="ngac-nhien" x={600} y={955} co={0.8} /></Canh>)},
    {id: 'H3-15b', tu: 'qua sông cá thấy', hinh: (
      <Giay><N ai="thay-phap" bc="gian-xao" x={960} y={960} co={0.92} tay={KIEM} />{[0, 1, 2].map((i) => <D key={i} ten="ca_lon" x={330 + i % 2 * 70} y={540 + i * 150} rong={300} giua luc={0.2 + i * 0.25} noi={5} />)}<D ten="cop_quy" x={1530} y={960} co={0.82} lat luc="vào rừng cọp" kieu="nay" /></Giay>)},
    {id: 'H3-15c', tu: 'cá thấy ông thì', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(1000, 600, 1.35)}><N ai="thay-phap" bc="gian-xao" x={1010} y={935} huong="trai" tay={[{...KIEM, ra: 'ông đòi ba'}, {dang: 'ngua', luc: 'ông đòi ba', dy: -80}]} /></Canh>)},
    {id: 'H3-15d', tu: 'tiểu đồng thưa người', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 600, 1.24)}><N ai="tieu-dong" bc="buon" x={700} y={955} co={0.84} doi={[['người nằm đây', {bc: 'ngac-nhien'}]]} /><N ai="thay-phap" bc="gian-xao" x={1190} y={935} huong="trai" tay={{dang: 'chi', luc: 'người nằm đây', dy: 60}} /></Canh>)},
    {id: 'H3-16a', tu: 'tiểu đồng ngơ ngác', vao: 'cat', hinh: <Canh nen="dan-phap_u-am" may={vao(960, 640, 1.7)}><N ai="tieu-dong" bc="ngac-nhien" x={960} y={950} co={0.92} doi={[['sao lại chữa', {nghieng: 8}]]} /></Canh>},
    {id: 'H3-16b', tu: 'pháp rằng ta biết', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 570, 1.16)}><N ai="thay-phap" bc="gian-xao" x={1130} y={950} huong="trai" tay={{dang: 'chi', dy: -120, dong: 'phay'}} /><N ai="tieu-dong" bc="ngac-nhien" x={640} y={960} co={0.8} /></Canh>)},
    {id: 'H3-16c', tu: 'người đau ở phía', hinh: (
      <Giay><GhiChu chu="nam" x={430} y={250} co={56} /><GhiChu chu="bắc" x={1490} y={250} co={56} luc="ta chữa ở" /><N ai="van-tien-mu" bc="buon" x={430} y={930} co={0.95} /><N ai="thay-phap" bc="gian-xao" x={1490} y={930} co={0.95} vao="hien" luc="ta chữa ở" tay={KIEM} />
        <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d="M700 640 H1210" stroke="#8C5A2E" strokeWidth={6} strokeDasharray="22 18" /></svg></Giay>)},
    {id: 'H3-16d', tu: 'chú bé thật thà', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 640, 1.26)}><N ai="thay-phap" bc="gian-xao" x={1250} y={920} huong="trai" tay={KIEM} /><N ai="tieu-dong" x={760} y={950} co={0.85} khongBong doi={[['nằm dài ra', {nghieng: -86, x: 960, y: 905, giay: 0.8}]]} /></Canh>)},
    {id: 'H3-16e', tu: 'thầy hét lên mời', vao: 'cat', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 580, 1.2)}><N ai="thay-phap" bc="gian" x={960} y={935} tay={KIEM} />{(['ong-tien', 'quan-am'] as const).map((a, i) => <N key={a} ai={a} bongDen mo={0.4} x={i ? 1490 : 430} y={760} co={0.7} vao="hien" luc={0.8 + i} khongBong />)}
        <GhiChu chu="Bàn Cổ" x={470} y={300} luc="Bàn Cổ" ra={-0.2} co={40} /><GhiChu chu="Tề Thiên Đại Thánh" x={1420} y={300} luc="tới Tề Thiên" ra={-0.2} co={40} /><GhiChu chu="Võ Hậu" x={1440} y={860} luc="mời luôn cả" ra={-0.2} co={40} /><Suong manh={0.35} y={420} /></Canh>)},
    {id: 'H3-16f', tu: 'rồi đưa ba lá', vao: 'cat', them: 0.4, hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 430, 1.3)}><TayCan dang="ngua" da="nam" x={960} y={600} co={0.9} /><D ten="bua-phap" x={960} y={470} rong={230} giua kieu="roi" luc={0.1} /></Canh>)},
    {id: 'H3-17a', tu: 'tới đây người nghe', hinh: (
      <Canh nen="dan-phap_u-am" may={vao(960, 630, 1.5)}><N ai="tieu-dong" bc="vui" x={960} y={950} co={0.92} tay={cam('bua-phap', 1.3, -60)} doi={[['cười xong thì', {bc: 'buon'}]]} /></Canh>)},
    {id: 'H3-17b', tu: 'vì chú bé ấy', hinh: (
      <Canh nen="dan-phap_u-am" loc="u-am" may={lui(960, 590, 1.12)}><N ai="tieu-dong" bc="buon" x={960} y={950} co={0.8} tay={cam('bua-phap', 1.3, -60)} /><Suong manh={0.35} /></Canh>)},
    {id: 'H3-17c', tu: 'Nguyễn Đình Chiểu làm', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={T}><N ai="do-chieu" bc="buon" x={760} y={940} /><N ai="dan-viet" bc="buon" x={1210} y={945} huong="trai" /><QuangDen x={1290} y={650} r={320} manh={0.4} /></Canh>)},
    {id: 'H3-17d', tu: 'tôi nghĩ ông viết', hinh: <PhongKe may={vao(985, 530, 1.25)} tenSach="Lục Vân Tiên" />},
    {id: 'H3-18a', tu: 'tiểu đồng cầm bùa', hinh: (
      <Canh nen="nha-thuoc_ngay" may={T}><N ai="trieu-ngang" bc="gian-xao" x={1250} y={935} huong="trai" doi={[['đổi giọng', {bc: 'gian'}]]} tay={{dang: 'chi', luc: 'rồi đuổi hai', dy: -60, dong: 'phay'}} /><N ai="van-tien-mu" bc="buon" x={430} y={945} /><N ai="tieu-dong" x={760} y={955} co={0.8} vao="trai" luc={0} tay={cam('bua-phap', 1.3, -60)} doi={[['chú nói hết', {bc: 'buon'}], ['rồi đuổi hai', {bc: 'khoc'}]]} /></Canh>)},
    {id: 'H3-18b', tu: 'hai lạng dành để', vao: 'den', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 760, 1.55)}><D ten="goi-khan_rong" x={960} y={940} rong={470} /><Hat loai="bui" so={14} /></Canh>)},
    {id: 'H3-18c', tu: 'tiểu đồng lau nước', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 620, 1.35)}><N ai="tieu-dong" bc="khoc" x={1150} y={955} co={0.84} huong="trai" doi={[['thôi ta đi', {bc: 'bt'}]]} tay={{dang: 'mo', luc: 'đỡ chủ dậy', dy: -40}} /><N ai="van-tien-mu" bc="buon" x={760} y={950} nghieng={-10} doi={[['đỡ chủ dậy', {nghieng: 0, giay: 0.8}]]} tay={{...GAY_MU, luc: 'thôi ta đi'}} /></Canh>)},
    {id: 'H3-18d', tu: 'thương thay tiền mất', hinh: (
      <Canh nen="duong-lang_chieu" may={lui(960, 570, 1.08)}><N ai="van-tien-mu" bc="buon" x={800} y={945} co={0.86} tay={GAY_MU} /><N ai="tieu-dong" bc="buon" x={1110} y={955} co={0.68} /><Hat loai="la-phong" so={12} /></Canh>)},
    {id: 'H3-19', lang: 12, nhac: 'nhac-lang-3', hinh: (
      <Canh nen="duong-lang_chieu" may={lui(960, 540, 1.05)}><N ai="van-tien-mu" bc="buon" x={860} y={900} co={0.72} tay={GAY_MU} doi={[[0, {x: 950, y: 560, co: 0.13, giay: 14}]]} /><N ai="tieu-dong" bc="buon" x={1090} y={905} co={0.56} doi={[[0, {x: 990, y: 562, co: 0.1, giay: 14}]]} /><Hat loai="la-phong" so={12} /></Canh>)},
  ],
};


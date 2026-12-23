// Hồi 8: Người bước ra từ bức tranh.
import {Canh, ChuTo, D, Giay, GhiChu, Hat, N, Ngua, OGiay, PhongKe, QuangDen, Suong, TayCan, Tieng, VienToi, type Hoi} from './chung';
import {cam, KhungCui, lia, lui, MoMat, Nho, OTranh, Rung, vao, VetDon, VK} from './ghep';

const T = vao(960, 600, 1.2);
/** Gian nhà dệt ban đêm: tranh trên vách, đèn dưới tranh. */
const TRANH = <D ten="buc-tuong_cu" x={960} y={400} rong={190} giua />;
const DEN = <><D ten="den-dau_sang" x={960} y={930} co={1.25} /><QuangDen x={985} y={745} r={360} manh={0.5} /></>;
export const HOI_8: Hoi = {
  ma: 'H8', so: 'Hồi tám', ten: 'Người bước ra từ bức tranh', giong: ['10a_hoi-8_mo-me', '10b_hoi-8_nguoi-buoc-ra-tu-buc-tranh'], dau: 3.2, the: true,
  canh: [
    {id: 'H8-01a', tu: 'trong ngôi chùa trên', hinh: <Canh nen="chua_ngay" may={vao(960, 550, 1.05)}><N ai="van-tien-mu" x={960} y={930} co={0.74} /><GhiChu chu="sáu năm" x={960} y={990} co={46} luc="sáu năm đã" /></Canh>},
    {id: 'H8-01b', tu: 'nửa đêm nằm thấy', am: ['de-dem'], hinh: (
      <Canh nen="phong-chua_dem" may={vao(960, 570, 1.12)}><N ai="van-tien-mu" x={760} y={905} nghieng={-86} co={0.86} khongBong /><QuangDen x={1200} y={560} r={480} mau="255,240,190" manh={0.5} /><N ai="ong-tien" bc="vui" x={1200} y={930} huong="trai" vao="hien" luc="thấy ông tiên" tay={cam('chen-thuoc_day', 1.3, -90, {luc: 'cho chén thuốc'})} /></Canh>)},
    {id: 'H8-01c', tu: 'sáu năm tối mịt', vao: 'den', hinh: (
      <Canh nen="phong-chua_ngay" may={vao(960, 540, 1.1)}><TayCan dang="mo" da="nam" x={960} y={700} co={2.4} /><MoMat /></Canh>)},
    {id: 'H8-01d', tu: 'sáng dậy chàng nhìn', vao: 'cat', hinh: <Canh nen="phong-chua_ngay" may={vao(960, 620, 1.5)}><N ai="van-tien" bc="ngac-nhien" x={960} y={950} tay={{dang: 'mo', luc: 0.3, dy: -130}} doi={[['nghe thì đúng', {bc: 'vui'}]]} /></Canh>},
    {id: 'H8-01e', tu: 'nhưng tôi nghĩ tới', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 600, 1.26)}><N ai="do-chieu" x={760} y={945} tay={cam('but-long', 1, 20, {dong: 'viet'})} /><Nho that nen="phong-chua_ngay" x={1270} y={550} r={230} z={0.75} luc="ông cho Vân"><N ai="van-tien" bc="vui" x={960} y={945} /></Nho></Canh>)},
    {id: 'H8-01f', tu: 'ngoài đời mắt ông', hinh: <Canh nen="lop-hoc-viet_dem" may={vao(960, 630, 1.7)}><N ai="do-chieu" bc="bt" x={960} y={955} doi={[[1, {bc: 'buon'}]]} /><VienToi manh={0.6} /></Canh>},
    {id: 'H8-02a', tu: 'Vân Tiên từ biệt', hinh: <Canh nen="chua_ngay" may={T}><N ai="hon-minh" bc="vui" x={620} y={945} co={1.18} tay={{dang: 'mo', dy: -90, dong: 'phay'}} /><N ai="van-tien" bc="vui" x={1130} y={950} huong="trai" doi={[['về quê', {huong: 'phai', x: 1500, giay: 1.2}]]} /></Canh>},
    {id: 'H8-02b', tu: 'người cha già ngỡ', hinh: (
      <Canh nen="cong-nha-luc_ngay" may={T}><GhiChu chu="sáu năm sau" x={960} y={250} co={46} luc={0.2} /><N ai="luc-ong" bc="buon" x={640} y={940} tay={{dang: 'cam', vat: 'choi', vy: 40, vco: 0.9, ra: 'nay thấy con'}} doi={[['nay thấy con', {bc: 'ngac-nhien'}], ['nước mắt tuôn', {bc: 'khoc'}]]} /><D ten="choi" x={840} y={920} co={0.75} xoay={80} giua luc="nay thấy con" kieu="roi" /><N ai="van-tien" bc="khoc" x={1240} y={945} huong="trai" vao="phai" luc="ngỡ con đã" /></Canh>)},
    {id: 'H8-02c', tu: 'bà con lối xóm', hinh: (
      <Canh nen="nha-luc_ngay" may={vao(960, 580, 1.1)}><N ai="dan-lang" bc="vui" x={230} y={900} co={0.9} vao="trai" luc={0} /><N ai="dan-lang-nu" bc="vui" x={460} y={930} co={0.92} vao="trai" luc={0.1} /><N ai="ba-hang" bc="vui" x={1650} y={910} co={0.9} huong="trai" vao="phai" luc={0} /><N ai="luc-ong" bc="khoc" x={1180} y={940} huong="trai" /><N ai="van-tien" bc="khoc" x={790} y={950} /></Canh>)},
    {id: 'H8-02d', tu: 'câu đầu tiên chàng', hinh: <Canh nen="nha-luc_ngay" may={vao(960, 620, 1.5)}><N ai="van-tien" bc="buon" x={860} y={950} /><N ai="luc-ong" bc="buon" x={1290} y={945} huong="trai" /></Canh>},
    {id: 'H8-03a', tu: 'suối vàng hồn mẹ', vao: 'den', hinh: <Canh nen="mo-me_chieu" may={vao(1000, 570, 1.14)}><N ai="van-tien" bc="khoc" x={760} y={985} catY={950} khongBong doi={[['chứng cho con', {nghieng: 13}]]} /><D ten="nen-huong" x={1040} y={960} co={0.85} /></Canh>},
    {id: 'H8-03b', tu: 'tưởng bề nguồn nước', hinh: <Canh nen="mo-me_chieu" may={lui(960, 560, 1.05)}><N ai="van-tien" bc="khoc" x={820} y={970} catY={935} co={0.86} khongBong nghieng={13} /><D ten="nen-huong" x={1040} y={940} co={0.8} /><Nho nen="nha-luc_ngay" x={350} y={640} r={230} z={0.62} luc={0.4}><N ai="luc-ba" bc="vui" x={840} y={930} /><N ai="van-tien-nho" bc="vui" x={1130} y={940} co={0.66} huong="trai" /></Nho></Canh>},
    {id: 'H8-03c', tu: 'sáu năm trước chàng', hinh: (
      <Giay><OTranh nen="kinh-do_ngay" x={370} y={500} rong={400} cao={520} z={0.7} chu="bỏ thi" xoay={-2} luc={0}><N ai="van-tien-tang" bc="khoc" x={960} y={940} /></OTranh><OTranh nen="giua-song_dem" x={960} y={500} rong={400} cao={520} z={0.7} chu="sông nước" luc="qua sông nước"><N ai="van-tien-mu" bc="so" x={960} y={930} nghieng={20} /></OTranh><OTranh nen="hang-da_dem" x={1550} y={500} rong={400} cao={520} z={0.7} chu="hang đá" luc="qua hang đá" xoay={2}><N ai="van-tien-mu" bc="buon" x={960} y={940} /></OTranh></Giay>)},
    {id: 'H8-03d', tu: 'hôm nay chàng mới', hinh: <Canh nen="mo-me_chieu" may={vao(860, 640, 1.45)}><N ai="van-tien" bc="khoc" x={800} y={990} catY={955} khongBong doi={[[0.3, {nghieng: 22, giay: 1}]]} /><D ten="nen-huong" x={1070} y={955} co={0.85} /></Canh>},
    {id: 'H8-04', lang: 10, nhac: 'nhac-lang-1', hinh: <Canh nen="mo-me_chieu" may={lui(1000, 550, 1.03)}><N ai="van-tien" bc="buon" x={860} y={940} catY={905} co={0.66} khongBong /><D ten="nen-huong" x={1030} y={920} co={0.62} /><Hat loai="la-phong" so={14} /></Canh>},

    {id: 'H8-05a', tu: 'tế mẹ xong chàng', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="nha-luc_dem" may={T}><N ai="van-tien" x={650} y={945} /><N ai="luc-ong" bc="buon" x={1270} y={940} huong="trai" />{DEN}</Canh>)},
    {id: 'H8-05b', tu: 'ông đáp may nhờ', am: ['de-dem'], hinh: <Canh nen="nha-luc_dem" may={vao(1010, 610, 1.4)}><N ai="luc-ong" bc="buon" x={1180} y={945} huong="trai" /><N ai="van-tien" x={700} y={950} doi={[['Nguyệt Nga giúp', {bc: 'ngac-nhien'}]]} /></Canh>},
    {id: 'H8-05c', tu: 'Nguyệt Nga cô gái', am: ['de-dem'], hinh: <Canh nen="nha-luc_dem" may={vao(960, 570, 1.12)}><N ai="van-tien" bc="ngac-nhien" x={560} y={950} /><Nho nen="duong-nui_ngay" x={1280} y={540} r={330} z={0.8} luc="cô gái trong"><N ai="nguyet-nga" bc="vui" x={960} y={940} huong="trai" /></Nho></Canh>},
    {id: 'H8-05d', tu: 'ông kể hết bức', hinh: (
      <Giay><Nho nen="khue-phong_dem" x={370} y={540} r={265} z={0.62} luc="Bức tranh"><N ai="nguyet-nga" bc="khoc" x={960} y={945} tay={cam('buc-tuong_moi', 1, -30, {dy: -40})} /></Nho><Nho nen="nha-luc_hoang-tan" x={960} y={540} r={265} z={0.62} luc="bảy ngày chay"><D ten="huong-an" x={1120} y={930} co={0.8} /><N ai="nguyet-nga" bc="buon" x={760} y={945} /></Nho><Nho nen="ben-song_chieu" x={1550} y={540} r={265} z={0.62} luc="chuyến thuyền sang"><D ten="thuyen-lon" x={1130} y={800} co={0.5} /><N ai="nguyet-nga-cong" bc="buon" x={840} y={945} /></Nho></Giay>)},
    {id: 'H8-05e', tu: 'Vân Tiên lặng đi', am: ['de-dem'], hinh: <Canh nen="nha-luc_dem" may={vao(960, 630, 1.65)}><N ai="van-tien" bc="ngac-nhien" x={960} y={955} doi={[[0.8, {bc: 'buon'}]]} /><VienToi manh={0.5} /></Canh>},
    {id: 'H8-05f', tu: 'ngày xưa chàng bảo', hinh: <Giay may={vao(960, 560, 1.05)}><Nho nen="duong-nui_ngay" x={960} y={560} r={390} z={0.86} luc={0}><N ai="van-tien" bc="vui" x={740} y={945} tay={{dang: 'mo', dy: -60, dong: 'phay'}} /><N ai="nguyet-nga" bc="ngac-nhien" x={1180} y={940} huong="trai" /></Nho></Giay>},
    {id: 'H8-05g', tu: 'có lẽ chàng đã', am: ['de-dem'], hinh: <Canh nen="nha-luc_dem" may={vao(860, 620, 1.4)}><N ai="van-tien" bc="buon" x={690} y={950} />{DEN}<VienToi manh={0.5} /></Canh>},
    {id: 'H8-06a', tu: 'chàng tìm tới thăm', hinh: (
      <Canh nen="nha-tranh_ngay" may={T}><GhiChu chu="Tây Xuyên" x={960} y={250} co={46} luc="về Tây Xuyên" /><N ai="kieu-cong-ngheo" bc="buon" x={1220} y={940} huong="trai" doi={[['ông già mất', {bc: 'ngac-nhien'}]]} /><N ai="van-tien" x={680} y={945} vao="trai" luc={0} /></Canh>)},
    {id: 'H8-06b', tu: 'hai người cùng khóc', vao: 'cat', hinh: <Canh nen="nha-tranh_ngay" may={vao(960, 610, 1.4)}><N ai="van-tien" bc="khoc" x={750} y={950} /><N ai="kieu-cong-ngheo" bc="khoc" x={1190} y={945} huong="trai" /></Canh>},
    {id: 'H8-06c', tu: 'Vân Tiên ở lại', hinh: <Canh nen="nha-tranh_ngay" may={T}><N ai="van-tien" x={760} y={945} tay={cam('sach-co', 1, -110)} /><N ai="kieu-cong-ngheo" bc="vui" x={1250} y={940} huong="trai" tay={cam('chen-tra', 1.7, -115)} /></Canh>},
    {id: 'H8-07a', tu: 'năm sau triều đình', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 560, 1.12)}><N ai="van-tien" bc="vui" x={620} y={960} co={0.92} doi={[['lần này không', {x: 940, y: 800, co: 0.55, giay: 3.4}]]} /><N ai="si-tu-2" x={1350} y={930} co={0.8} huong="trai" doi={[['lần này không', {x: 1100, y: 780, co: 0.46, giay: 3.4}]]} /></Canh>)},
    {id: 'H8-07b', tu: 'Lục Vân Tiên đỗ', vao: 'cat', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 560, 1.12)}><D ten="bang-vang" x={600} y={920} co={1.15} /><N ai="van-tien-trang-nguyen" bc="vui" x={1220} y={950} huong="trai" vao="hien" luc="đỗ đầu" /></Canh>)},
    {id: 'H8-07c', tu: 'năm ấy là năm', hinh: <Giay><D ten="lich" x={640} y={900} co={2} /><D ten="chuot" x={1330} y={830} rong={420} luc="Tý là con" kieu="nay" /></Giay>},
    {id: 'H8-07d', tu: 'nhớ lời thầy nói', tho: {x: 960}, hinh: (
      <Giay><Nho nen="san-truong_dem-trang" x={600} y={650} r={340} z={0.78} luc={0.1}><N ai="thay-hoc" x={760} y={940} tay={{dang: 'chi', dy: -400, dx: -20}} /><N ai="van-tien" bc="ngac-nhien" x={1160} y={950} huong="trai" /></Nho><D ten="chuot" x={1370} y={860} rong={440} luc="gặp chuột" kieu="nay" /></Giay>)},
    {id: 'H8-07e', tu: 'lời thầy dặn dưới', hinh: <Canh nen="kinh-do_ngay" may={vao(960, 610, 1.45)}><N ai="van-tien-trang-nguyen" bc="bt" x={960} y={950} doi={[['mới hiểu', {bc: 'vui'}]]} /></Canh>},
    {id: 'H8-08a', tu: 'chưa kịp về nhà', vao: 'cat', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(960, 580, 1.1)}><Rung luc={0.4} manh={6}>{[0, 1, 2, 3].map((i) => <N key={i} ai="giac-o-qua" bc="gian" x={1500 + i * 210} y={880 + i % 2 * 60} co={0.8} huong="trai" doi={[[0, {x: 860 + i * 230, giay: 3}]]} tay={VK(i % 2 ? 'giao' : 'dai-dao')} />)}</Rung></Canh>)},
    {id: 'H8-08b', tu: 'vua sai trạng nguyên', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 580, 1.14)}><N ai="vua-so" x={1190} y={920} co={0.98} huong="trai" tay={cam('an-trieu-dinh', 1.3, -90)} /><N ai="van-tien-trang-nguyen" x={660} y={950} doi={[['chàng tâu xin', {nghieng: 13}]]} /></Canh>)},
    {id: 'H8-08c', tu: 'Hớn Minh đang trốn', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 570, 1.08)}><N ai="van-tien-trang-nguyen" x={540} y={950} /><Nho that nen="chua_ngay" x={1310} y={550} r={330} z={0.8} luc={0}><N ai="hon-minh" bc="ngac-nhien" x={960} y={945} co={1.15} doi={[['vua tha tội', {bc: 'vui'}]]} /></Nho></Canh>)},
    {id: 'H8-08d', tu: 'làm trai ơn nước', hinh: <Canh nen="trieu-dinh_ngay" may={vao(960, 560, 1.1)}><N ai="van-tien-giap" x={690} y={960} co={0.96} /><N ai="hon-minh-giap" x={1240} y={960} co={1.1} huong="trai" /></Canh>},
    {id: 'H8-09a', tu: 'ra trận Hớn Minh', vao: 'cat', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(960, 580, 1.08)}><Rung luc="hạ liền hai" manh={9}><N ai="giac-o-qua" bc="so" x={1330} y={930} co={0.86} huong="trai" khongBong doi={[['hạ liền hai', {nghieng: 60, y: 880, giay: 0.4}]]} /><N ai="giac-o-qua" bc="so" x={1580} y={900} co={0.82} huong="trai" khongBong doi={[['hai tướng giặc', {nghieng: 60, y: 860, giay: 0.4}]]} /><Ngua ngua="ngua-hong" ai="hon-minh-giap" bc="gian" x={250} y={950} co={0.8} phi di={{luc: 0, toi: 900, giay: 2.2}} /><VetDon x={1240} y={690} luc="hạ liền hai" /><VetDon x={1500} y={670} luc="hai tướng giặc" /></Rung><Tieng ten="nhac-ngua" to={0.45} giay={3} /><Tieng ten="vut" luc="hạ liền hai" /></Canh>)},
    {id: 'H8-09b', tu: 'tướng thứ ba là', vao: 'cat', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(1040, 600, 1.3)}><N ai="cot-dot" bc="gian" x={1130} y={955} co={1.1} huong="trai" tay={{dang: 'nam', vat: 'vu-khi-tran_bua', vco: 0.7, vy: -190}} the="Cốt Đột" theLuc="là Cốt Đột" /><Suong mau="30,22,34" manh={0.75} y={420} /></Canh>)},
    {id: 'H8-09c', tu: 'Hớn Minh phải lui', hinh: (
      <Canh nen="chien-truong_chieu" may={T}><Suong mau="30,22,34" manh={0.8} /><Ngua ngua="ngua-hong" ai="hon-minh-giap" bc="so" x={960} y={950} co={0.76} huong="trai" di={{luc: 0, toi: 460, giay: 2}} /></Canh>)},
    {id: 'H8-09d', tu: 'Vân Tiên cho lấy', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(960, 560, 1.1)}><D ten="co-tran_do" x={740} y={960} co={0.95} /><N ai="van-tien-giap" bc="gian" x={1190} y={955} tay={{dang: 'chi', dy: -90, luc: 'phép tà tan'}} /><QuangDen x={740} y={450} r={420} mau="255,220,130" manh={0.4} /></Canh>)},
    {id: 'H8-09e', tu: 'hai người đánh nhau', vao: 'cat', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(960, 590, 1.12)}><Rung luc={0.6} manh={8}><Ngua ngua="ngua-chien" ai="van-tien-giap" bc="gian" x={560} y={950} co={0.8} di={{luc: 0, toi: 680, giay: 0.6}} /><Ngua ngua="ngua-vang" ai="cot-dot" bc="gian" x={1390} y={950} co={0.8} huong="trai" di={{luc: 0, toi: 1270, giay: 0.6}} /><VetDon x={970} y={540} luc={0.6} /></Rung><Tieng ten="vut" luc={0.6} /></Canh>)},
    {id: 'H8-09f', tu: 'Cốt Đột bỏ chạy', vao: 'cat', hinh: (
      <Canh nen="duong-nui_chieu" may={lia(860, 1060, 570, 1.12)}><Ngua ngua="ngua-vang" ai="cot-dot" bc="so" x={900} y={910} co={0.6} phi di={{luc: 0, toi: 1900, giay: 4.4}} /><Ngua ngua="ngua-chien" ai="van-tien-giap" bc="gian" x={250} y={950} co={0.7} phi di={{luc: 0, toi: 1330, giay: 4.4}} /><Tieng ten="nhac-ngua" to={0.45} giay={4} /></Canh>)},
    {id: 'H8-09g', tu: 'tới tận núi Ô', vao: 'cat', hinh: <Canh nen="o-sao_chieu" may={vao(960, 560, 1.1)}><Rung luc="chém được" manh={10}><D ten="co-tran_do" x={900} y={950} co={0.8} ra="chém được" /><D ten="co-tran_dung" x={900} y={950} co={0.8} xoay={70} luc="chém được" /></Rung><Tieng ten="vut" luc="chém được" /></Canh>},
    {id: 'H8-10a', tu: 'Ô Sào Các bạn', vao: 'den', hinh: <Canh nen="o-sao_chieu" may={vao(960, 540, 1.05)}><ChuTo chu="Ô Sào" x={800} y={215} co={170} luc={0} /></Canh>},
    {id: 'H8-10b', tu: 'giặc đã chết thì', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={lia(900, 1020, 590, 1.14)}><Ngua ngua="ngua-chien" x={540} y={950} co={0.8} di={{luc: 0, toi: 800, giay: 7}} /><N ai="van-tien-giap" x={930} y={955} co={0.9} doi={[[0, {x: 1190, giay: 7}]]} /></Canh>)},
    {id: 'H8-10c', tu: 'tới canh ba chàng', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={vao(960, 600, 1.25)}><N ai="van-tien-giap" x={680} y={955} doi={[['ánh đèn', {bc: 'ngac-nhien'}]]} /><QuangDen x={1290} y={600} r={210} manh={0.85} /><QuangDen x={1290} y={600} r={60} mau="255,226,150" manh={1} /></Canh>)},
    {id: 'H8-11a', tu: 'trong nhà ấy một', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={vao(960, 590, 1.14)}>{TRANH}<N ai="nguyet-nga-vai" bc="buon" x={640} y={950} />{DEN}<KhungCui x={1440} y={960} co={0.66} dung /></Canh>},
    {id: 'H8-11b', tu: 'phải chi hỏi đặng', am: ['de-dem'], tho: {x: 1180}, hinh: <Canh nen="nha-det_dem" may={vao(830, 580, 1.2)}>{TRANH}<N ai="nguyet-nga-vai" bc="buon" x={640} y={955} />{DEN}</Canh>},
    {id: 'H8-11c', tu: 'đêm nay cho tới', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={vao(860, 620, 1.55)}><N ai="nguyet-nga-vai" bc="buon" x={860} y={950} doi={[['tiếng nhạc ngựa', {bc: 'ngac-nhien', huong: 'trai'}]]} /><Tieng ten="nhac-ngua" luc="tiếng nhạc ngựa" to={0.5} giay={3} /></Canh>},
    {id: 'H8-12a', tu: 'một viên tướng bước', vao: 'cat', am: ['de-dem'], hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 590, 1.14)}>{TRANH}<N ai="van-tien-giap" x={560} y={950} vao="trai" luc={0} /><N ai="ba-lao" bc="so" x={1230} y={945} huong="trai" vao="phai" luc="bà lão chạy" /></Canh>)},
    {id: 'H8-12b', tu: 'Vân Tiên ngồi xuống', am: ['de-dem'], hinh: (
      <Canh nen="nha-det_dem" may={[[900, 560, 1.3], [940, 540, 1.6]]}><D ten="buc-tuong_cu" x={1160} y={530} rong={300} giua /><N ai="van-tien-giap" x={730} y={860} doi={[['khuôn mặt của', {bc: 'ngac-nhien'}]]} /><QuangDen x={1160} y={530} r={330} manh={0.4} /></Canh>)},
    {id: 'H8-12c', tu: 'chàng hỏi tranh ai', am: ['de-dem'], hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 580, 1.14)}><D ten="buc-tuong_cu" x={960} y={430} rong={220} giua /><N ai="van-tien-giap" bc="ngac-nhien" x={560} y={955} tay={{dang: 'chi', dy: -190}} /><N ai="ba-lao" x={1120} y={960} co={0.92} huong="trai" tay={{dang: 'mo', luc: 'đó là chồng', dy: -40}} /><N ai="nguyet-nga-vai" bc="bt" x={1520} y={945} huong="trai" vao="hien" luc="cô ngồi kia" /></Canh>)},
    {id: 'H8-13a', tu: 'Nguyệt Nga cũng nhìn', vao: 'cat', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={vao(960, 620, 1.55)}><N ai="nguyet-nga-vai" bc="ngac-nhien" x={960} y={950} huong="trai" /></Canh>},
    {id: 'H8-13b', tu: 'nàng lấy tay áo', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={vao(960, 600, 1.3)}><N ai="nguyet-nga-vai" bc="buon" x={1190} y={950} huong="trai" tay={{dang: 'mo', luc: 0.2, dx: -150, dy: -250}} doi={[[0.3, {nghieng: -8}]]} /><N ai="van-tien-giap" x={720} y={955} /></Canh>},
    {id: 'H8-13c', tu: 'Vân Tiên hỏi thêm', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={vao(880, 610, 1.45)}><N ai="van-tien-giap" x={820} y={955} doi={[['vợ tên chi', {bc: 'ngac-nhien'}]]} /><N ai="nguyet-nga-vai" bc="buon" x={1280} y={950} huong="trai" /></Canh>},
    {id: 'H8-13d', tu: 'nàng nói tên mình', vao: 'cat', them: 0.8, hinh: <Canh nen="nha-det_dem" may={vao(960, 640, 1.8)}><N ai="nguyet-nga-vai" bc="buon" x={960} y={955} huong="trai" /></Canh>},
    {id: 'H8-14a', tu: 'và vị trạng nguyên', hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 590, 1.2)}>{TRANH}<N ai="nguyet-nga-vai" bc="ngac-nhien" x={1230} y={945} huong="trai" /><N ai="van-tien-giap" bc="bt" x={690} y={950} khongBong catY={955} doi={[['quỳ xuống trước', {y: 1040, giay: 0.8}], ['chàng xin lạy', {nghieng: 22, giay: 0.8}], ['rồi mới nói', {nghieng: 0, giay: 0.7}]]} /></Canh>)},
    {id: 'H8-14b', tu: 'Vân Tiên vốn thiệt', hinh: <Canh nen="nha-det_dem" may={vao(960, 570, 1.18)}><N ai="van-tien-giap" bc="khoc" x={700} y={1030} catY={960} khongBong /><N ai="nguyet-nga-vai" bc="ngac-nhien" x={1220} y={955} huong="trai" /></Canh>},
    {id: 'H8-14c', tu: 'Nguyệt Nga bảng lảng', hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 560, 1.12)}><N ai="nguyet-nga-vai" bc="ngac-nhien" x={960} y={960} doi={[['nửa tin rằng', {huong: 'trai'}], ['nửa ngờ', {huong: 'phai'}]]} /><D ten="buc-tuong_cu" x={1390} y={640} rong={270} giua /><N ai="van-tien-giap" bc="khoc" x={520} y={1030} catY={960} khongBong /></Canh>)},
    {id: 'H8-14d', tu: 'nàng cứ đứng ngẩn', hinh: <Canh nen="nha-det_dem" may={vao(960, 630, 1.65)}><N ai="nguyet-nga-vai" bc="ngac-nhien" x={960} y={950} huong="trai" doi={[['nàng khóc người', {bc: 'buon'}]]} /></Canh>},
    {id: 'H8-14e', tu: 'tới khi chàng kể', hinh: (
      <Giay><Nho nen="duong-nui_ngay" x={960} y={555} r={400} z={0.86} luc={0}><N ai="van-tien" bc="gian" x={720} y={945} tay={{dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210, dy: -60}} /><N ai="nguyet-nga" bc="so" x={1190} y={940} huong="trai" /></Nho></Giay>)},
    {id: 'H8-14f', tu: 'nàng mới òa lên', vao: 'cat', them: 1.2, hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 600, 1.35)}><N ai="nguyet-nga-vai" bc="ngac-nhien" x={1130} y={950} huong="trai" doi={[[0.2, {bc: 'khoc'}]]} /><N ai="van-tien-giap" bc="khoc" x={790} y={955} /></Canh>)},
    {id: 'H8-15a', tu: 'ân tình càng kể', hinh: <Canh nen="nha-det_dem" may={vao(960, 570, 1.14)}><N ai="van-tien-giap" bc="vui" x={620} y={955} /><N ai="nguyet-nga-vai" bc="vui" x={1300} y={950} huong="trai" />{DEN}</Canh>},
    {id: 'H8-15b', tu: 'kể mãi kể mãi', hinh: <Canh nen="nha-det_ngay" may={vao(960, 600, 1.2)}><N ai="van-tien-giap" bc="vui" x={620} y={955} /><N ai="nguyet-nga-vai" bc="vui" x={1300} y={950} huong="trai" /><D ten="den-dau_tat" x={960} y={930} co={1.25} /><GhiChu chu="lần thứ hai" x={960} y={300} co={48} luc="lần thứ hai" /></Canh>},
    {id: 'H8-16a', tu: 'sáng ra Hớn Minh', hinh: (
      <Canh nen="o-sao_ngay" may={vao(960, 570, 1.08)}><Ngua ngua="ngua-hong" ai="hon-minh-giap" bc="vui" x={150} y={950} co={0.76} di={{luc: 0, toi: 520, giay: 2}} /><N ai="van-tien-giap" bc="vui" x={1080} y={955} huong="trai" /><N ai="nguyet-nga-vai" bc="vui" x={1420} y={950} huong="trai" /></Canh>)},
    {id: 'H8-16b', tu: 'nhưng Nguyệt Nga chưa', hinh: <Canh nen="nha-det_ngay" may={vao(960, 600, 1.28)}><N ai="nguyet-nga-vai" x={1190} y={950} huong="trai" doi={[['còn mang tội', {bc: 'buon'}], ['hãy về tâu', {bc: 'bt'}]]} /><N ai="van-tien-giap" bc="vui" x={720} y={955} doi={[['còn mang tội', {bc: 'bt'}]]} /></Canh>},
    {id: 'H8-16c', tu: 'Vân Tiên gỡ bức', hinh: (
      <Canh nen="nha-det_ngay" may={vao(960, 580, 1.2)}><D ten="buc-tuong_cu" x={1130} y={500} rong={220} giua ra="đem theo mình" /><N ai="van-tien-giap" x={820} y={955} tay={[{dang: 'mo', dy: -260, ra: 'đem theo mình'}, cam('buc-tuong_cuon', 1, -40, {luc: 'đem theo mình'})]} /></Canh>)},
    {id: 'H8-17', lang: 12, nhac: 'nhac-lang-3', hinh: (
      <Canh nen="o-sao_ngay" may={lui(960, 560, 1.06)}><Ngua ngua="ngua-chien" ai="van-tien-giap" x={900} y={900} co={0.5} huong="trai" di={{luc: 0, toi: 330, toiY: 960, toiCo: 0.42, giay: 11}} /><Ngua ngua="ngua-hong" ai="hon-minh-giap" x={650} y={890} co={0.48} huong="trai" di={{luc: 0, toi: 20, toiY: 970, toiCo: 0.42, giay: 11}} /><N ai="nguyet-nga-vai" x={1370} y={950} co={0.9} huong="trai" /></Canh>)},
  ],
};
void [OGiay, PhongKe];

// Hồi 9: Bát nước đổ đi.
import {Canh, D, Giay, GhiChu, GonSong, Hat, LapLanh, LopPhu, N, OGiay, QuangDen, Suong, Tieng, type Hoi} from './chung';
import {Bong, cam, Chim, lia, lui, Mua, Nho, Rung, Thuyen, vao} from './ghep';

const T = vao(960, 600, 1.2);
const TROI = <LopPhu ten="day-troi-quan-nguoi" />;
const RUOU = cam('chen-ruou_day', 1.7, -115);
const NUOC = <LapLanh x={1530} y={760} w={420} h={420} so={30} />;
/** Bàn thờ bày bên mộ: hương án, bài vị. */
const BanTho = ({x, y = 950, co = 0.8, do_}: {x: number; y?: number; co?: number; do_?: string}) => <><D ten="huong-an" x={x} y={y} co={co} />{do_ ? <><D ten="bai-vi" x={x} y={y - 395 * co} co={0.8 * co} ra={do_} /><D ten="bai-vi" x={x + 40} y={y - 365 * co} co={0.8 * co} xoay={78} luc={do_} /></> : <D ten="bai-vi" x={x} y={y - 395 * co} co={0.8 * co} />}</>;
export const HOI_9: Hoi = {
  ma: 'H9', so: 'Hồi chín', ten: 'Bát nước đổ đi', giong: ['11_hoi-9_bat-nuoc-do-di'], dau: 3.2, the: true,
  canh: [
    {id: 'H9-01a', tu: 'Vua Sở bước xuống', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 590, 1.12)}><N ai="vua-so" bc="vui" x={960} y={760} co={0.62} huong="trai" doi={[[0.2, {x: 1190, y: 935, co: 0.98, giay: 2.4}]]} tay={RUOU} /><N ai="van-tien-trang-nguyen" x={650} y={950} doi={[['mừng trạng nguyên', {nghieng: 12}]]} /></Canh>)},
    {id: 'H9-01b', tu: 'phải chi có trạng', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 580, 1.14)}><N ai="vua-so" bc="vui" x={560} y={940} tay={RUOU} /><Nho nen="ben-song_chieu" x={1310} y={550} r={320} z={0.8} luc="đem Nguyệt Nga"><N ai="nguyet-nga-cong" bc="buon" x={960} y={945} huong="trai" /></Nho></Canh>)},
    {id: 'H9-01c', tu: 'Vân Tiên quỳ tâu', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 580, 1.1)}><N ai="quan-trieu" x={280} y={890} co={0.84} doi={[['cả triều', {bc: 'ngac-nhien'}]]} /><N ai="quan-trieu" x={1640} y={890} co={0.84} huong="trai" doi={[['cả triều', {bc: 'ngac-nhien'}]]} /><N ai="vua-so" x={1190} y={930} co={0.98} huong="trai" doi={[['sự thật', {bc: 'ngac-nhien'}]]} /><N ai="van-tien-trang-nguyen" x={680} y={1010} catY={960} khongBong /></Canh>)},
    {id: 'H9-01d', tu: 'Thái sư chớp ngay', vao: 'cat', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 600, 1.3)}><N ai="thai-su" bc="gian-xao" x={700} y={950} tay={{dang: 'chi', luc: 'nàng dối vua', dy: -90}} /><N ai="vua-so" bc="ngac-nhien" x={1230} y={935} huong="trai" /></Canh>)},
    {id: 'H9-01e', tu: 'Trạng nguyên mặt đỏ', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 570, 1.16)}><N ai="van-tien-trang-nguyen" bc="gian" x={740} y={955} tay={cam('buc-tuong_cu', 1, -30, {dy: -40, luc: 'đem bức tượng'})} doi={[['quì dâng', {bc: 'bt', nghieng: 12}]]} /><N ai="vua-so" bc="ngac-nhien" x={1250} y={945} huong="trai" /></Canh>)},
    {id: 'H9-02a', tu: 'bức tranh từng xuống', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 560, 1.06)}><D ten="buc-tuong_cu" x={960} y={560} rong={430} giua /><Nho nen="day-nuoc_dem" x={370} y={600} r={225} z={0.7} luc="xuống nước"><N ai="nguyet-nga-cong" bc="buon" x={960} y={930} nghieng={24} khongBong /></Nho><Nho nen="rung_dem" x={1550} y={600} r={225} z={0.7} luc="từng băng rừng"><N ai="nguyet-nga-vai" bc="so" x={960} y={945} /></Nho></Canh>)},
    {id: 'H9-02b', tu: 'vua xem rồi nói', vao: 'cat', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 600, 1.35)}><N ai="vua-so" bc="ngac-nhien" x={1090} y={945} huong="trai" nghieng={-5} doi={[['trong truyện xưa', {bc: 'buon'}]]} /><D ten="buc-tuong_cu" x={700} y={640} rong={270} giua /></Canh>)},
    {id: 'H9-02c', tu: 'Ngay gian sao cũng', hinh: <Canh nen="trieu-dinh_ngay" may={vao(960, 570, 1.18)}><N ai="vua-so" bc="buon" x={960} y={955} doi={[['vì trẫm nghe', {huong: 'trai'}]]} /></Canh>},
    {id: 'H9-03a', tu: 'việc này vì ta', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 600, 1.25)}><N ai="vua-so" bc="buon" x={1240} y={935} huong="trai" /><N ai="thai-su" bc="so" x={700} y={950} doi={[[-1.4, {huong: 'trai', x: 480, giay: 1.6}]]} /></Canh>)},
    {id: 'H9-03b', tu: 'thái sư bị cách', vao: 'cat', hinh: (
      <Giay><D ten="mu-thai-su" x={960} y={620} rong={720} giua di={{luc: 'bị cách chức', x: 960, y: 830, xoay: 24, giay: 0.8, co: 0.8}} /><OGiay chu="cách chức" x={960} y={250} rong={460} co={62} luc="bị cách chức" /></Giay>)},
    {id: 'H9-03c', tu: 'Nguyệt Nga được phong', hinh: (
      <Giay><Nho that nen="nha-det_ngay" x={370} y={530} r={270} z={0.66} luc={0}><N ai="nguyet-nga-vai" bc="vui" x={960} y={945} /></Nho><Nho that nen="nha-tranh_ngay" x={960} y={530} r={270} z={0.66} luc="Kiều công được"><N ai="kieu-cong" bc="vui" x={960} y={945} /></Nho><Nho that nen="trieu-dinh_ngay" x={1550} y={530} r={270} z={0.66} luc="còn Trịnh Hâm"><N ai="trinh-ham" bc="so" x={960} y={945} phu={TROI} /></Nho><GhiChu chu="quận chúa" x={370} y={870} co={46} luc="quận chúa" /><GhiChu chu="phục chức" x={960} y={870} co={46} luc="phục chức" /><GhiChu chu="chờ xử" x={1550} y={870} co={46} luc="cho trạng nguyên" /></Giay>)},
    {id: 'H9-04a', tu: 'trong dinh đủ mặt', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 590, 1.08)}><N ai="van-tien-trang-nguyen" x={390} y={945} co={0.96} /><N ai="tu-truc-quan" x={720} y={955} co={0.96} tay={RUOU} /><N ai="hon-minh-giap" x={1180} y={955} co={1.1} huong="trai" /><N ai="bui-kiem" bc="so" x={1560} y={950} co={0.96} huong="trai" /></Canh>)},
    {id: 'H9-04b', tu: 'lính dẫn Trịnh Hâm', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="linh" x={1380} y={920} huong="trai" vao="phai" luc={0} /><N ai="trinh-ham" bc="so" x={1060} y={950} huong="trai" vao="phai" luc={0.1} phu={TROI} doi={[['nhìn quanh', {huong: 'phai'}], ['rồi cất tiếng', {huong: 'trai', bc: 'vui'}]]} /><N ai="van-tien-trang-nguyen" x={560} y={955} /></Canh>)},
    {id: 'H9-04c', tu: 'Hớn Minh quát', vao: 'cat', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 600, 1.3)}><Rung luc={0.1} manh={9}><N ai="hon-minh-giap" bc="gian" x={690} y={955} co={1.15} tay={{dang: 'chi', dy: -80}} /><N ai="trinh-ham" bc="so" x={1260} y={950} huong="trai" phu={TROI} /></Rung><Tieng ten="vut" /></Canh>)},
    {id: 'H9-04d', tu: 'Tử Trực thì cười', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 620, 1.5)}><N ai="tu-truc-quan" bc="vui" x={960} y={950} tay={RUOU} /></Canh>},
    {id: 'H9-05a', tu: 'Trực rằng Minh nóng', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 570, 1.16)}><N ai="tu-truc-quan" bc="vui" x={690} y={955} tay={RUOU} /><N ai="hon-minh-giap" bc="gian" x={1240} y={960} co={1.08} huong="trai" /></Canh>},
    {id: 'H9-05b', tu: 'giết ruồi ai dụng', hinh: (
      <Giay><D ten="kiem-vang" x={760} y={950} co={1.25} /><D ten="ruoi" x={1360} y={730} rong={90} giua noi={16} /></Giay>)},
    {id: 'H9-05c', tu: 'giết ruồi ai lại', vao: 'cat', hinh: (
      <Giay><D ten="kiem-vang" x={820} y={960} co={1.4} xoay={12} /><D ten="ruoi" x={1330} y={600} rong={150} giua noi={16} /><GhiChu chu="ruồi" x={1330} y={760} co={46} luc={0.4} /></Giay>)},
    {id: 'H9-05d', tu: 'Trịnh Hâm run rẩy', vao: 'cat', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 630, 1.5)}><N ai="trinh-ham" bc="so" x={960} y={1010} catY={965} khongBong phu={TROI} /></Canh>},
    {id: 'H9-06a', tu: 'một lần Hắn trói', vao: 'den', hinh: (
      <Giay dem><Nho nen="rung_dem" x={540} y={550} r={330} z={0.82} luc="hắn trói một"><N ai="tieu-dong" bc="so" x={960} y={945} co={0.86} phu={TROI} /></Nho><Nho nen="giua-song_dem" x={1380} y={550} r={330} z={0.82} luc="rồi xô một"><Thuyen x={960} y={870} co={0.62} nguoi={[{ai: 'van-tien-mu', bc: 'so', o: 0.3, co: 0.8}]} /></Nho></Giay>)},
    {id: 'H9-06b', tu: 'hắn gọi đó', vao: 'cat', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 640, 1.65)}><N ai="trinh-ham" bc="so" x={960} y={955} phu={TROI} /></Canh>},
    {id: 'H9-06c', tu: 'cả bàn tiệc nhìn', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 590, 1.14)}><N ai="tu-truc-quan" x={380} y={945} co={0.92} /><N ai="hon-minh-giap" x={680} y={955} co={1.02} /><N ai="van-tien-trang-nguyen" x={1040} y={950} huong="trai" doi={[[1, {huong: 'phai'}]]} /><N ai="bui-kiem" bc="so" x={1480} y={945} co={0.92} huong="trai" /></Canh>)},
    {id: 'H9-06d', tu: 'chàng nghĩ một lúc', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 610, 1.36)}><N ai="van-tien-trang-nguyen" x={740} y={950} tay={{dang: 'mo', luc: 'rồi bảo lính', dy: -70, dong: 'phay'}} /><N ai="trinh-ham" bc="so" x={1230} y={950} huong="trai" phu={TROI} ra={['mo', -0.6]} /></Canh>)},
    {id: 'H9-07a', tu: 'Trịnh Hâm mừng quýnh', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="van-tien-trang-nguyen" x={560} y={945} /><N ai="trinh-ham" bc="vui" x={1080} y={955} huong="trai" doi={[[0.3, {nghieng: -20, giay: 0.3}], [0.8, {nghieng: 0, giay: 0.3}]]} ra={['phai', 1.2]} /></Canh>)},
    {id: 'H9-07b', tu: 'Bùi Kiệm ngồi đó', hinh: (
      <Giay><N ai="bui-kiem" bc="so" x={640} y={940} /><D ten="trau_mat" x={1300} y={930} co={0.95} luc="như sề thịt" kieu="nay" lat /></Giay>)},
    {id: 'H9-07c', tu: 'hắn hổ thẹn', hinh: <Canh nen="dinh-quan_ngay" may={T}><N ai="bui-kiem" bc="so" x={860} y={950} huong="trai" doi={[[0.3, {x: 480, giay: 2.6}]]} /></Canh>},
    {id: 'H9-08a', tu: 'người tha Nhưng trời', vao: 'den', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_dem" may={vao(960, 560, 1.06)}>{NUOC}<Thuyen x={880} y={880} co={0.5} nguoi={[{ai: 'trinh-ham', bc: 'bt', o: 0.17, co: 0.72, doi: [[-1.2, {bc: 'ngac-nhien'}]]}]} /></Canh>)},
    {id: 'H9-08b', tu: 'thuyền Trịnh Hâm tới', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_dem" may={vao(960, 580, 1.12)} phu={<Mua />}><Rung luc="sóng nổi" manh={14}><Chim x={880} y={884} luc="sóng nổi" giay={1.9}><Thuyen x={880} y={880} co={0.5} nguoi={[{ai: 'trinh-ham', bc: 'so', o: 0.17, co: 0.72}]} /></Chim></Rung><GonSong x={900} y={880} luc="sóng nổi" r={520} /><Tieng ten="gio" to={0.3} giay={5} /></Canh>)},
    {id: 'H9-08c', tu: 'hắn bị cá nuốt', vao: 'den', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_dem" may={lui(960, 560, 1.05)}>{NUOC}<Bong mo={0.4}><D ten="ca_lon" x={520} y={880} rong={560} giua di={{luc: 0.2, x: 1330, y: 850, giay: 5}} /></Bong><GonSong x={900} y={860} luc={0} r={420} /></Canh>)},
    {id: 'H9-08d', tu: 'hắn chết đúng', am: ['nuoc-chay'], hinh: (
      <Giay dem><Nho nen="giua-song_dem" x={960} y={550} r={380} z={0.86} luc={0}><Thuyen x={930} y={880} co={0.6} nguoi={[{ai: 'trinh-ham', bc: 'gian-xao', o: 0.12, co: 0.74}, {ai: 'van-tien-mu', bc: 'so', o: 0.36, co: 0.74, nghieng: 14}]} /></Nho></Giay>)},
    {id: 'H9-08e', tu: 'Trịnh Hâm bị cá', tho: {x: 860}, am: ['nuoc-chay'], hinh: <Canh nen="giua-song_dem" may={lui(960, 548, 1.03)}>{NUOC}<GonSong x={900} y={860} luc={0} r={360} /><Suong mau="190,205,240" manh={0.45} /></Canh>},
    {id: 'H9-09a', tu: 'trên đường vinh quy', vao: 'den', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 580, 1.08)}><D ten="leu" x={1560} y={760} co={0.32} /><D ten="vong-long_long-xanh" x={1480} y={930} co={0.8} /><N ai="linh" x={1330} y={910} co={0.84} huong="trai" /><N ai="linh" x={1640} y={925} co={0.86} huong="trai" /><D ten="ngua-trang_dung" x={1120} y={940} co={0.72} lat /><N ai="van-tien-trang-nguyen" bc="buon" x={830} y={955} co={0.94} huong="trai" /></Canh>)},
    {id: 'H9-09b', tu: 'bày lễ tế tiểu', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 590, 1.14)}><BanTho x={620} /><N ai="van-tien-trang-nguyen" bc="buon" x={1140} y={955} huong="trai" /></Canh>)},
    {id: 'H9-09c', tu: 'Tiểu đồng hồn bậu', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 570, 1.12)}><BanTho x={620} /><N ai="van-tien-trang-nguyen" bc="buon" x={1140} y={955} huong="trai" tay={cam('giay-viet_viet-do', 1, -60)} doi={[['thỏa tình thầy', {bc: 'khoc'}]]} /></Canh>)},
    {id: 'H9-10a', tu: 'đọc tới đó chàng', vao: 'cat', hinh: <Canh nen="mo-hoang_ngay" may={vao(960, 620, 1.5)}><N ai="van-tien-trang-nguyen" bc="khoc" x={960} y={950} huong="trai" /></Canh>},
    {id: 'H9-10b', tu: 'giữa lúc ấy', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 590, 1.14)}><N ai="tieu-dong-rach" bongDen x={1180} y={930} co={0.8} huong="trai" vao="phai" luc={0.2} doi={[['người ấy ngó', {nghieng: 14}], ['ngó ngửa', {nghieng: -14}]]} /><N ai="linh" x={1000} y={965} co={0.96} huong="trai" /><N ai="linh" x={1450} y={965} co={0.96} huong="trai" /><N ai="van-tien-trang-nguyen" bc="khoc" x={480} y={950} huong="trai" /></Canh>)},
    {id: 'H9-10c', tu: 'rồi lẩm bẩm', vao: 'cat', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 610, 1.35)}><N ai="tieu-dong-rach" bongDen x={1260} y={950} co={0.88} huong="trai" /><N ai="van-tien-trang-nguyen" bc="khoc" x={730} y={945} huong="trai" /></Canh>)},
    {id: 'H9-10d', tu: 'Ông nào mất xuống', hinh: (
      <Giay><Nho nen="mo-hoang_hoang-hon" x={560} y={620} r={310} tam={[530, 690]} z={0.9} luc={0} chu="ông dưới mồ?" /><Nho that nen="trieu-dinh_ngay" x={1360} y={620} r={310} z={0.8} luc="ông nào còn" chu="ông làm quan?"><N ai="van-tien-trang-nguyen" x={960} y={945} /></Nho></Giay>)},
    {id: 'H9-10e', tu: 'vậy ông nào nằm', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(960, 600, 1.2)}><N ai="tieu-dong-rach" bc="ngac-nhien" x={1250} y={950} co={0.86} huong="trai" /><N ai="van-tien-trang-nguyen" bc="khoc" x={690} y={950} huong="trai" doi={[['còn ông nào', {huong: 'phai', bc: 'ngac-nhien'}]]} /></Canh>)},
    {id: 'H9-11a', tu: 'là chú tiểu đồng', vao: 'cat', hinh: <Canh nen="mo-hoang_ngay" may={vao(960, 650, 1.6)}><N ai="tieu-dong-rach" bc="khoc" x={960} y={950} co={0.92} huong="trai" /></Canh>},
    {id: 'H9-11b', tu: 'chú vẫn ở đó', hinh: (
      <Canh nen="mo-hoang_hoang-hon" may={vao(900, 580, 1.12)}><D ten="leu" x={1130} y={900} co={0.5} /><N ai="tieu-dong-rach" bc="buon" x={760} y={940} co={0.8} huong="trai" /></Canh>)},
    {id: 'H9-11c', tu: 'chủ tế tớ', hinh: (
      <Giay><Nho that nen="mo-hoang_ngay" x={540} y={550} r={340} tam={[680, 670]} z={0.84} luc={0} chu="chủ tế tớ"><N ai="van-tien-trang-nguyen" bc="khoc" x={860} y={945} huong="trai" /></Nho><Nho nen="mo-hoang_hoang-hon" x={1380} y={550} r={340} tam={[680, 670]} z={0.84} luc="tớ giữ mồ" chu="tớ giữ mồ chủ"><N ai="tieu-dong-rach" bc="buon" x={840} y={945} co={0.86} huong="trai" /></Nho></Giay>)},
    {id: 'H9-11d', tu: 'mà cả hai đều', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(1000, 600, 1.24)}><BanTho x={540} do_="đều còn sống" /><N ai="van-tien-trang-nguyen" bc="khoc" x={980} y={950} doi={[[0.1, {x: 1030, giay: 0.5}]]} /><N ai="tieu-dong-rach" bc="khoc" x={1330} y={955} co={0.84} huong="trai" doi={[[0.1, {x: 1235, giay: 0.5}]]} /></Canh>)},
    {id: 'H9-11e', tu: 'trong cả truyện đây', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(1100, 620, 1.45)}><N ai="van-tien-trang-nguyen" bc="khoc" x={1000} y={950} doi={[[1, {bc: 'vui'}]]} /><N ai="tieu-dong-rach" bc="khoc" x={1215} y={955} co={0.84} huong="trai" doi={[[0.6, {bc: 'vui'}]]} /></Canh>)},
    {id: 'H9-12a', tu: 'tới Hàn Giang chàng', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 580, 1.1)}><GhiChu chu="Hàn Giang" x={960} y={230} co={46} luc={0.4} /><N ai="van-tien-trang-nguyen" bc="vui" x={490} y={950} /><D ten="ruong-vang" x={860} y={965} co={0.95} luc="đem vàng bạc" kieu="nay" /><N ai="ong-chai" bc="vui" x={1220} y={945} huong="trai" /><N ai="ong-tieu" bc="vui" x={1540} y={945} huong="trai" /></Canh>)},
    {id: 'H9-12b', tu: 'hai ông xưa nay', hinh: (
      <Canh nen="ben-song_ngay" may={vao(1060, 610, 1.36)}><D ten="ruong-vang" x={740} y={965} co={0.95} /><N ai="ong-chai" bc="bt" x={1090} y={945} huong="trai" tay={{dang: 'mo', dy: -50, dong: 'phay'}} /><N ai="ong-tieu" bc="bt" x={1430} y={945} huong="trai" /></Canh>)},
    {id: 'H9-12c', tu: 'nhưng ơn thì chàng', hinh: (
      <Canh nen="ben-song_ngay" may={T}><N ai="van-tien-trang-nguyen" bc="bt" x={500} y={1010} catY={960} khongBong doi={[[0.3, {nghieng: 22, giay: 0.8}]]} /><N ai="ong-chai" bc="vui" x={1120} y={945} huong="trai" /><N ai="ong-tieu" bc="vui" x={1430} y={945} huong="trai" /></Canh>)},
    {id: 'H9-13a', tu: 'rồi có hai người', hinh: (
      <Canh nen="ben-song_ngay" may={T}><N ai="van-tien-trang-nguyen" x={560} y={950} /><N ai="the-loan" bc="vui" x={1130} y={950} huong="trai" vao="phai" luc={0} /><N ai="quynh-trang" bc="gian-xao" x={1460} y={945} huong="trai" vao="phai" luc={0.4} /></Canh>)},
    {id: 'H9-13b', tu: 'Võ Thể Loan và', vao: 'cat', hinh: <Canh nen="ben-song_ngay" may={vao(960, 620, 1.45)}><N ai="the-loan" bc="vui" x={760} y={950} /><N ai="quynh-trang" bc="gian-xao" x={1170} y={945} huong="trai" /></Canh>},
    {id: 'H9-13c', tu: 'hai mẹ con đã', hinh: (
      <Giay><Nho nen="nha-vo_ngay" x={960} y={550} r={400} z={0.86} luc={0}><D ten="guong" x={960} y={940} co={1.25} /><N ai="the-loan" bc="vui" x={690} y={945} /><N ai="quynh-trang" bc="gian-xao" x={1230} y={940} huong="trai" /></Nho></Giay>)},
    {id: 'H9-13d', tu: 'lỡ chàng nhắc', hinh: (
      <Giay><N ai="the-loan" bc="so" x={420} y={940} doi={[['cho người đã', {bc: 'vui'}]]} /><Nho nen="cua-hang_dem" x={960} y={520} r={270} z={0.7} luc="chuyện cái hang" /><N ai="vo-cong" bongDen mo={0.75} x={1500} y={940} huong="trai" vao="hien" luc="đổ hết cho" /></Giay>)},
    {id: 'H9-13e', tu: 'Vân Tiên nghe xong', hinh: <Canh nen="ben-song_ngay" may={vao(960, 630, 1.6)}><N ai="van-tien-trang-nguyen" x={960} y={950} /></Canh>},
    {id: 'H9-14a', tu: 'Trạng rằng bưng bát', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 570, 1.16)}><N ai="van-tien-trang-nguyen" x={660} y={955} tay={cam('bat-nuoc_day', 1.3, -75)} /><N ai="the-loan" bc="ngac-nhien" x={1240} y={955} huong="trai" /></Canh>)},
    {id: 'H9-14b', tu: 'đổ ngay xuống đất', hinh: (
      <Giay><D ten="bat-nuoc_day" x={960} y={620} rong={330} giua ra={0.7} di={{luc: 0.2, x: 960, y: 610, xoay: -18, giay: 0.5}} /><D ten="bat-nuoc_do" x={960} y={760} rong={620} giua luc={0.7} /><Tieng ten="nuoc-chay" luc={0.6} to={0.3} giay={2} /></Giay>)},
    {id: 'H9-14c', tu: 'bưng bát nước đầy đổ ụp', vao: 'cat', hinh: (
      <Giay may={vao(960, 620, 1.2)}><D ten="bat-nuoc_do" x={960} y={740} rong={620} giua /></Giay>)},
    {id: 'H9-14d', tu: 'không mắng không nhắc', vao: 'cat', hinh: <Canh nen="ben-song_ngay" may={vao(960, 630, 1.6)}><N ai="the-loan" bc="ngac-nhien" x={960} y={950} huong="trai" doi={[['một hình ảnh', {bc: 'so'}]]} /></Canh>},
    {id: 'H9-14e', tu: 'bạn bè đứng bên', hinh: <Canh nen="ben-song_ngay" may={vao(960, 600, 1.3)}><N ai="tu-truc-quan" bc="vui" x={740} y={950} /><N ai="hon-minh-giap" bc="vui" x={1180} y={955} co={1.1} huong="trai" /></Canh>},
    {id: 'H9-15a', tu: 'Ca ca sao chẳng', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 570, 1.08)}><N ai="hon-minh-giap" bc="vui" x={330} y={960} co={1.04} /><N ai="tu-truc-quan" bc="vui" x={670} y={955} co={0.94} tay={{dang: 'mo', dy: -50, luc: 'về cho tẩu'}} /><N ai="the-loan" bc="so" x={1220} y={955} co={0.94} huong="phai" /><N ai="quynh-trang" bc="so" x={1530} y={955} co={0.94} huong="phai" /></Canh>)},
    {id: 'H9-15b', tu: 'sao anh không nhận', vao: 'cat', hinh: <Canh nen="ben-song_ngay" may={vao(960, 610, 1.4)}><N ai="the-loan" bc="so" x={760} y={950} nghieng={5} /><N ai="quynh-trang" bc="so" x={1170} y={945} huong="trai" nghieng={-5} /></Canh>},
    {id: 'H9-16a', tu: 'hai mẹ con thẹn', hinh: <Canh nen="ben-song_ngay" may={T}><N ai="the-loan" bc="so" x={860} y={955} ra={['phai', 1.2]} /><N ai="quynh-trang" bc="so" x={1180} y={945} ra={['phai', 1]} /></Canh>},
    {id: 'H9-16b', tu: 'chưa kịp tới nhà', vao: 'cat', hinh: (
      <Canh nen="duong-nui_chieu" may={vao(960, 590, 1.12)}><Rung luc="hai con cọp" manh={10}><N ai="the-loan" bc="so" x={420} y={945} co={0.86} /><N ai="quynh-trang" bc="so" x={690} y={955} co={0.86} /><D ten="cop_gam" x={1180} y={940} co={0.78} lat luc="hai con cọp" kieu="nay" /><D ten="cop_dung" x={1600} y={900} co={0.72} lat luc="con cọp nhảy" kieu="nay" /></Rung></Canh>)},
    {id: 'H9-16c', tu: 'tha họ đem bỏ', vao: 'den', hinh: <Canh nen="cua-hang_chieu" may={lui(960, 560, 1.06)}><D ten="cop_buoc-1" x={560} y={930} co={0.62} /><D ten="cop_dung" x={1380} y={930} co={0.62} lat /></Canh>},
    {id: 'H9-16d', tu: 'Hang Thương Tòng', hinh: (
      <Canh nen="cua-hang_chieu" may={vao(960, 540, 1.08)}><Rung luc="Đá lấp kín" manh={10}><D ten="da-lap" x={960} y={850} co={1.12} luc="đá lấp kín" kieu="roi" /></Rung><Nho nen="cua-hang_dem" x={1580} y={320} r={215} z={0.6} luc={0.4}><N ai="vo-cong" bc="gian-xao" x={960} y={940} /></Nho></Canh>)},
    {id: 'H9-16e', tu: 'năm xưa cọp cõng', hinh: (
      <Giay><Nho nen="rung_dem" x={540} y={550} r={340} z={0.84} luc={0} chu="rừng → đường"><D ten="cop_buoc-1" x={960} y={930} co={0.9} /><N ai="tieu-dong" x={930} y={650} co={0.56} khongBong /></Nho><Nho that nen="cua-hang_chieu" x={1380} y={550} r={340} z={0.84} luc="hôm nay cọp" chu="đường → hang"><D ten="cop_buoc-1" x={960} y={930} co={0.9} /></Nho></Giay>)},
    {id: 'H9-16f', tu: 'kết cục ấy nặng', hinh: <Giay><D ten="sach-co_luc-van-tien" x={960} y={600} co={2.5} giua /><OGiay chu="để răn đời" x={960} y={960} rong={460} co={54} luc="răn đời" /></Giay>},
    {id: 'H9-17a', tu: 'Làm người cho biết', hinh: (
      <Giay><N ai="van-tien-mu" bc="vui" x={960} y={960} co={0.92} /><N ai="tieu-dong" bc="vui" x={640} y={955} co={0.74} vao="hien" luc={1} /><N ai="ong-chai" bc="vui" x={320} y={940} co={0.88} vao="hien" luc="gặp cơn hoạn" /><N ai="ong-tieu" bc="vui" x={1300} y={940} co={0.88} huong="trai" vao="hien" luc="hoạn nạn" /><N ai="nguyet-nga-vai" bc="vui" x={1610} y={945} co={0.88} huong="trai" vao="hien" luc="cùng nhau cho" /></Giay>)},
    {id: 'H9-17b', tu: 'gặp cơn hoạn nạn cùng nhau cho tròn hơn', vao: 'cat', hinh: (
      <Giay may={lui(960, 580, 1.12)}><QuangDen x={960} y={640} r={820} mau="255,226,150" manh={0.4} /><N ai="ong-chai" bc="vui" x={430} y={920} co={0.86} /><N ai="ong-tieu" bc="vui" x={1490} y={920} co={0.86} huong="trai" /><N ai="tieu-dong" bc="vui" x={690} y={955} co={0.76} /><N ai="nguyet-nga-vai" bc="vui" x={1220} y={955} co={0.9} huong="trai" /><N ai="van-tien-mu" bc="vui" x={950} y={965} co={0.92} /></Giay>)},
    {id: 'H9-18a', tu: 'về tới Đông Thành', hinh: (
      <Canh nen="cong-nha-luc_ngay" may={vao(960, 580, 1.1)}><GhiChu chu="Đông Thành" x={960} y={240} co={46} luc={0.4} /><N ai="luc-ong" bc="vui" x={480} y={945} /><N ai="kieu-cong" bc="vui" x={870} y={950} /><D ten="le-vat" x={1330} y={960} co={0.9} luc="sáu lễ đã" kieu="nay" /></Canh>)},
    {id: 'H9-18b', tu: 'Lục Vân Tiên cưới', hinh: (
      <Canh nen="nha-luc_cuoi" may={vao(960, 600, 1.26)}><D ten="buc-tuong_cu" x={960} y={400} rong={170} giua /><N ai="van-tien-cuoi" bc="vui" x={760} y={950} /><N ai="nguyet-nga-cuoi" bc="vui" x={1160} y={945} huong="trai" /></Canh>)},
    {id: 'H9-18c', tu: 'Trăm năm biết mấy', hinh: (
      <Canh nen="nha-luc_cuoi" may={vao(960, 566, 1.06)}><N ai="tu-truc-quan" bc="vui" x={200} y={900} co={0.84} /><N ai="luc-ong" bc="vui" x={440} y={945} co={0.88} /><N ai="kieu-cong" bc="vui" x={1480} y={945} co={0.88} huong="trai" /><N ai="hon-minh-giap" bc="vui" x={1740} y={905} co={0.92} huong="trai" /><N ai="van-tien-cuoi" bc="vui" x={790} y={960} co={0.94} /><N ai="nguyet-nga-cuoi" bc="vui" x={1130} y={955} co={0.94} huong="trai" /><Hat loai="hoa-dao" so={20} /></Canh>)},
    {id: 'H9-19', lang: 12, nhac: 'nhac-lang-1', hinh: (
      <Canh nen="nha-luc_cuoi" may={lui(960, 580, 1.08)}><D ten="buc-tuong_cu" x={960} y={400} rong={170} giua /><D ten="nen-do" x={420} y={945} co={1.1} /><D ten="nen-do" x={1500} y={945} co={1.1} /><N ai="van-tien-cuoi" bc="vui" x={780} y={1000} catY={960} khongBong /><N ai="nguyet-nga-cuoi" bc="vui" x={1140} y={995} catY={960} khongBong huong="trai" /><Hat loai="hoa-dao" so={16} /></Canh>)},
  ],
};
void lia;

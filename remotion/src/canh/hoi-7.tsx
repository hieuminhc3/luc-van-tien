// Hồi 7: Đêm đom đóm.
import {Canh, ChuTo, D, Giay, GhiChu, GonSong, Hat, LapLanh, MatBan, N, OGiay, PhongKe, QuangDen, Suong, TayViet, Tieng, VienToi, type Hoi} from './chung';
import {cam, KhungCui, lia, lui, Nho, vao} from './ghep';

const T = vao(960, 600, 1.2);
const TRANH = cam('buc-tuong_moi', 1, -30, {dy: -40});
/** Bức tranh cuộn đeo trên vai, vẽ trước người để nằm sau lưng. */
const Vai = ({x, y, co = 1, huong = 'phai', di}: {x: number; y: number; co?: number; huong?: 'trai' | 'phai'; di?: {luc: number; x: number; y?: number; giay: number}}) => <D ten="buc-tuong_cuon" x={x + (huong === 'phai' ? -90 : 90) * co} y={y - 200 * co} co={0.95 * co} xoay={huong === 'phai' ? -24 : 24} giua di={di && {luc: di.luc, x: di.x + (huong === 'phai' ? -90 : 90) * co, y: (di.y ?? y) - 200 * co, giay: di.giay}} />;
const DOM = [[180, 700], [330, 520], [470, 820], [620, 600], [1240, 560], [1400, 760], [1560, 480], [1700, 680], [860, 460], [1090, 850]] as const;
const Dom = ({r = 120}: {r?: number}) => <>{DOM.map(([x, y], i) => <QuangDen key={i} x={x} y={y} r={r + i % 3 * 40} mau="232,236,120" manh={0.26} />)}<Hat loai="dom-dom" so={60} co={1.5} /></>;
export const HOI_7: Hoi = {
  ma: 'H7', so: 'Hồi bảy', ten: 'Đêm đom đóm', giong: ['09_hoi-7_dem-dom-dom'], dau: 3.2, the: true,
  canh: [
    {id: 'H7-01a', tu: 'Kim Liên thức dậy', hinh: (
      <Canh nen="boong-thuyen_binh-minh" may={T}><D ten="rem-chau_ven" x={480} y={860} co={0.95} /><N ai="kim-lien" x={860} y={945} doi={[['không thấy chủ', {bc: 'so'}]]} /><D ten="goi-khan_day" x={1250} y={950} co={0.9} /></Canh>)},
    {id: 'H7-01b', tu: 'cô và đám thể', vao: 'cat', hinh: (
      <Canh nen="boong-thuyen_binh-minh" may={vao(960, 610, 1.3)}><N ai="the-nu" bc="so" x={560} y={940} /><N ai="kim-lien" bc="so" x={960} y={950} /><N ai="the-nu" bc="so" x={1350} y={940} huong="trai" /></Canh>)},
    {id: 'H7-01c', tu: 'để mất người đem', hinh: (
      <Canh nen="boong-thuyen_binh-minh" may={vao(960, 600, 1.2)}><N ai="quan-trieu" bongDen mo={0.7} x={300} y={840} co={0.86} doi={[[0, {x: 1500, giay: 7}]]} /><N ai="the-nu" bc="so" x={640} y={965} /><N ai="kim-lien" bc="so" x={1020} y={970} huong="trai" /><N ai="the-nu" bc="so" x={1380} y={965} huong="trai" /></Canh>)},
    {id: 'H7-01d', tu: 'họ thì thầm bàn', hinh: (
      <Canh nen="boong-thuyen_binh-minh" may={vao(960, 620, 1.42)}><N ai="the-nu" bc="so" x={620} y={945} nghieng={8} /><N ai="kim-lien" bc="so" x={960} y={955} doi={[['lấy Kim Liên', {bc: 'ngac-nhien'}]]} /><N ai="the-nu" bc="so" x={1300} y={945} huong="trai" nghieng={-8} /></Canh>)},
    {id: 'H7-01e', tu: 'nước người xa lạ', hinh: <Giay><N ai="kim-lien" bc="buon" x={620} y={940} /><N ai="kim-lien-cong" bc="buon" x={1300} y={940} huong="trai" vao="hien" luc={0.5} /><ChuTo chu="→" x={960} y={600} co={200} luc={0.3} /></Giay>},
    {id: 'H7-02a', tu: 'vậy là cô hầu', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 570, 1.08)}><D ten="vong-long_long-phuong" x={1480} y={910} co={0.9} /><D ten="kieu" x={1180} y={920} co={0.86} /><N ai="giac-o-qua" x={330} y={920} co={0.9} /><N ai="kim-lien-cong" bc="buon" x={680} y={955} co={0.96} /></Canh>)},
    {id: 'H7-02b', tu: 'truyện nói về cô', hinh: <Canh nen="ben-song_ngay" may={vao(960, 620, 1.55)}><N ai="kim-lien-cong" bc="buon" x={960} y={950} doi={[['tôi cứ nghĩ', {huong: 'trai'}]]} /></Canh>},
    {id: 'H7-02c', tu: 'chủ thì được khen', hinh: (
      <Giay><OGiay chu="tiết liệt" x={560} y={210} rong={360} co={62} luc="là tiết liệt" xoay={-2} /><N ai="nguyet-nga-cong" x={560} y={940} /><N ai="kim-lien-cong" bc="buon" x={1360} y={940} huong="trai" vao="hien" luc="còn cô hầu" /><ChuTo chu="?" x={1360} y={240} co={230} luc="cô có muốn" /></Giay>)},
    {id: 'H7-03a', tu: 'Nguyệt Nga không chết', vao: 'den', am: ['nuoc-chay'], hinh: (
      <Canh nen="bai-vang_dem" may={vao(960, 600, 1.1)}><N ai="nguyet-nga-cong" bc="bt" x={1200} y={905} nghieng={-86} co={0.86} khongBong ngu={0} /><D ten="buc-tuong_cuon" x={1290} y={900} co={0.9} xoay={70} giua /><Suong mau="190,205,240" manh={0.4} /></Canh>)},
    {id: 'H7-03b', tu: 'xiết bao sương tuyết', am: ['nuoc-chay'], hinh: (
      <Canh nen="bai-vang_dem" may={lui(960, 560, 1.04)}><N ai="nguyet-nga-cong" bc="bt" x={1160} y={900} nghieng={-86} co={0.7} khongBong ngu={0} /><D ten="buc-tuong_cuon" x={1230} y={895} co={0.75} xoay={70} giua /><Suong mau="190,205,240" manh={0.65} /></Canh>)},
    {id: 'H7-03c', tu: 'Phật Quan Âm thương', am: ['nuoc-chay'], hinh: (
      <Canh nen="bai-vang_dem" may={vao(960, 570, 1.08)}><QuangDen x={1330} y={480} r={560} mau="255,240,190" manh={0.55} /><N ai="quan-am" x={1330} y={800} co={1} khongBong vao="hien" luc={0} huong="trai" the="Phật Quan Âm" theLuc={0.4} /><N ai="nguyet-nga-cong" bc="bt" x={900} y={920} nghieng={-86} co={0.8} khongBong ngu={0} /></Canh>)},
    {id: 'H7-03d', tu: 'ráng tìm nơi nương', hinh: (
      <Giay><QuangDen x={560} y={520} r={460} mau="255,226,150" manh={0.4} /><N ai="quan-am" x={560} y={930} khongBong /><Nho nen="nha-luc_cuoi" x={1330} y={550} r={330} z={0.8} luc="vợ chồng sẽ"><N ai="van-tien-cuoi" bongDen x={740} y={945} /><N ai="nguyet-nga-cuoi" bongDen x={1180} y={940} huong="trai" /></Nho></Giay>)},
    {id: 'H7-03e', tu: 'nàng tỉnh dậy không', hinh: (
      <Canh nen="vuon-hoa_binh-minh" may={vao(960, 610, 1.3)}><Vai x={960} y={945} /><N ai="nguyet-nga-cong" bc="ngac-nhien" x={960} y={945} doi={[['nàng lấm lem', {bc: 'buon'}]]} /><Hat loai="hoa-dao" so={12} /></Canh>)},
    {id: 'H7-04a', tu: 'chủ vườn là một', hinh: (
      <Canh nen="vuon-hoa_binh-minh" may={T}><Vai x={650} y={945} /><N ai="nguyet-nga-cong" bc="buon" x={650} y={945} /><N ai="bui-ong" bc="vui" x={1230} y={940} huong="trai" vao="phai" luc={0} the="Bùi ông" theLuc="ông họ Bùi" /></Canh>)},
    {id: 'H7-04b', tu: 'bèn đưa về nhà', hinh: (
      <Canh nen="nha-bui_ngay" may={T}><N ai="bui-ong" bc="vui" x={640} y={940} tay={{dang: 'mo', luc: 'nhà ta chỉ', dy: -60}} /><N ai="nguyet-nga-vai" x={1210} y={945} huong="trai" doi={[['nhận làm con', {bc: 'vui'}]]} /></Canh>)},
    {id: 'H7-05a', tu: 'nghe thì tưởng đã', vao: 'cat', hinh: <PhongKe may={vao(985, 535, 1.2)} tenSach="Lục Vân Tiên" tay={{dang: 'chi', luc: 'các bạn đoán'}} />},
    {id: 'H7-05b', tu: 'Bùi Kiệm Anh chàng', vao: 'cat', hinh: (
      <Canh nen="nha-bui_ngay" may={vao(960, 570, 1.1)}><N ai="bui-kiem" bc="vui" x={620} y={945} /><Nho nen="quan-tro_ngay" x={1330} y={540} r={320} z={1.05} luc="anh chàng ngồi"><N ai="bui-kiem" bc="ngac-nhien" x={960} y={945} tay={cam('but-long', 1, 20)} /></Nho></Canh>)},
    {id: 'H7-06a', tu: 'Bùi Kiệm về vừa', hinh: (
      <Canh nen="nha-bui_ngay" may={T}><N ai="nguyet-nga-vai" x={1240} y={945} huong="trai" /><N ai="bui-kiem" bc="vui" x={640} y={945} vao="trai" luc={0} doi={[['vừa thấy Nguyệt', {bc: 'ngac-nhien'}]]} /></Canh>)},
    {id: 'H7-06b', tu: 'rồi hắn thấy bức', vao: 'cat', hinh: (
      <Canh nen="nha-bui_ngay" may={vao(960, 600, 1.32)}><D ten="buc-tuong_moi" x={1190} y={640} rong={320} giua noi={2} /><N ai="bui-kiem" bc="ngac-nhien" x={720} y={950} tay={{dang: 'chi', luc: 'sao giống Vân', dy: -110}} doi={[['thờ người chết', {bc: 'vui'}]]} /></Canh>)},
    {id: 'H7-06c', tu: 'nàng đáp nàng chỉ', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 600, 1.35)}><N ai="nguyet-nga-vai" bc="buon" x={1180} y={945} huong="trai" tay={TRANH} /><N ai="bui-kiem" bc="bt" x={720} y={950} doi={[['hắn cười', {bc: 'vui'}]]} /></Canh>},
    {id: 'H7-07a', tu: 'Kiệm rằng nàng nói', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 570, 1.18)}><N ai="bui-kiem" bc="vui" x={690} y={960} tay={cam('quat', 1, -60, {dong: 'phay'})} /><N ai="nguyet-nga-vai" bc="gian" x={1210} y={955} huong="phai" /></Canh>},
    {id: 'H7-07b', tu: 'hàng đang được giá', hinh: (
      <Canh nen="cho_ngay" may={vao(960, 600, 1.16)}><N ai="ba-hang" x={960} y={930} /><D ten="quang-ganh" x={1380} y={960} co={0.8} /><GhiChu chu="chợ trưa" x={960} y={280} luc="tới chợ trưa" co={48} /></Canh>)},
    {id: 'H7-07c', tu: 'hắn nói nàng như', hinh: <Canh nen="nha-bui_ngay" may={vao(1040, 620, 1.5)}><N ai="nguyet-nga-vai" bc="gian" x={1150} y={950} doi={[['rồi hắn thao', {huong: 'phai'}]]} huong="trai" /><N ai="bui-kiem" bc="vui" x={690} y={955} tay={cam('quat', 1, -60, {dong: 'phay'})} /></Canh>},
    {id: 'H7-07d', tu: 'ai từng mặc áo', hinh: (
      <Giay><D ten="ao-khong-co" x={430} y={880} rong={470} luc={0.2} kieu="nay" /><D ten="com-khong-dua" x={1000} y={880} rong={360} luc="ăn cơm không" kieu="nay" /><D ten="trau-khong-cau" x={1510} y={880} rong={400} luc="ăn trầu không" kieu="nay" /></Giay>)},
    {id: 'H7-07e', tu: 'áo nào mà không', vao: 'cat', hinh: <Giay><D ten="ao-khong-co" x={960} y={920} rong={680} /><GhiChu chu="bâu = cổ áo" x={960} y={170} luc="tức là cổ" co={56} /></Giay>},
    {id: 'H7-07f', tu: 'ăn cơm phải có', hinh: (
      <Giay><D ten="com-khong-dua" x={420} y={790} rong={350} /><D ten="trau-khong-cau" x={960} y={790} rong={380} luc="ăn trầu phải" kieu="nay" /><N ai="nguyet-nga-vai" bc="gian" x={1520} y={900} huong="phai" vao="hien" luc="đàn bà thì" /><GhiChu chu="thiếu đũa" x={420} y={250} luc="phải có đũa" co={46} /><GhiChu chu="thiếu cau" x={960} y={250} luc="phải có cau" co={46} /><GhiChu chu="thiếu… chồng?" x={1520} y={250} luc="phải có chồng" co={46} /></Giay>)},
    {id: 'H7-07g', tu: 'phải công nhận một', vao: 'cat', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 610, 1.45)}><N ai="bui-kiem" bc="vui" x={960} y={955} tay={cam('quat', 1, -60, {dong: 'phay'})} />{['chữ', 'nghĩa', 'thơ', 'lời'].map((c, i) => <OGiay key={c} chu={c} x={[610, 1330, 680, 1290][i]} y={[340, 330, 560, 580][i]} rong={150} luc={`tán gái thì` as const} xoay={[-6, 5, 4, -5][i]} />)}</Canh>},
    {id: 'H7-07h', tu: 'Nguyệt Nga chỉ đáp', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 620, 1.55)}><N ai="nguyet-nga-vai" bc="gian" x={960} y={950} huong="trai" doi={[[0.6, {bc: 'bt'}]]} /></Canh>},
    {id: 'H7-08a', tu: 'nàng rằng xưa học', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 570, 1.18)}><N ai="nguyet-nga-vai" x={1130} y={955} huong="trai" doi={[['chữ trinh làm', {huong: 'phai'}]]} /><N ai="bui-kiem" bc="bt" x={650} y={960} /></Canh>},
    {id: 'H7-08b', tu: 'hắn vẫn không thôi', hinh: (
      <Giay><D ten="sach_mo" x={960} y={820} rong={740} giua />{[330, 660, 1260, 1590].map((x, i) => <N key={x} ai={i % 2 ? 'nguyet-nga-cong' : 'quynh-trang'} bongDen mo={0.7} x={x} y={i === 0 || i === 3 ? 900 : 660} co={0.72} huong={i < 2 ? 'phai' : 'trai'} vao="hien" luc={1.2 + i * 0.5} khongBong />)}</Giay>)},
    {id: 'H7-08c', tu: 'ai ai cũng ở', hinh: <Canh nen="nha-bui_ngay" may={vao(960, 570, 1.18)}><N ai="bui-kiem" bc="vui" x={730} y={960} tay={cam('sach-co', 1, -110)} /><N ai="nguyet-nga-vai" bc="gian" x={1230} y={955} /></Canh>},
    {id: 'H7-08d', tu: 'đứng đắn hay lăng', vao: 'cat', hinh: <PhongKe may={vao(985, 530, 1.28)} tenSach="Lục Vân Tiên" tay={{dang: 'moi', luc: 'các bạn thấy'}} />},
    {id: 'H7-09a', tu: 'tệ hơn nữa tới', hinh: (
      <Canh nen="nha-bui_chieu" may={T}><N ai="bui-ong" bc="vui" x={690} y={985} catY={950} khongBong tay={{dang: 'mo', luc: 'xuân đi không', dy: -60}} /><N ai="nguyet-nga-vai" bc="buon" x={1230} y={945} huong="trai" /></Canh>)},
    {id: 'H7-09b', tu: 'lúc này Nguyệt Nga', hinh: <Canh nen="nha-bui_chieu" may={vao(960, 620, 1.55)}><N ai="nguyet-nga-vai" bc="buon" x={960} y={950} doi={[['là không thoát', {bc: 'bt'}]]} /><VienToi manh={0.5} /></Canh>},
    {id: 'H7-09c', tu: 'cái ơn nuôi dưỡng', hinh: (
      <Giay><ChuTo chu="ơn" x={600} y={500} co={300} luc={0.1} /><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d="M760 620 C900 760 980 640 1120 700 S1290 760 1370 740" fill="none" stroke="#1C1210" strokeWidth={26} strokeLinecap="round" /><path d="M760 620 C900 760 980 640 1120 700 S1290 760 1370 740" fill="none" stroke="#C39A62" strokeWidth={17} strokeDasharray="26 6" /></svg><N ai="nguyet-nga-vai" bc="buon" x={1430} y={950} /><D ten="day-troi" x={1430} y={840} rong={250} luc="sợi dây trói" /></Giay>)},
    {id: 'H7-09d', tu: 'mà nàng thì một', hinh: <Canh nen="nha-bui_chieu" may={lui(960, 560, 1.05)}><N ai="nguyet-nga-vai" bc="buon" x={960} y={940} co={0.7} /><VienToi manh={0.7} /></Canh>},
    {id: 'H7-10a', tu: 'nhưng nàng không khóc', hinh: (
      <Canh nen="nha-bui_chieu" may={vao(960, 600, 1.26)}><N ai="nguyet-nga-vai" x={760} y={945} doi={[['nàng mỉm cười', {bc: 'vui'}], ['trăm năm', {huong: 'trai', bc: 'bt'}]]} /><N ai="bui-ong" x={1220} y={940} huong="trai" doi={[['trăm năm', {bc: 'vui'}]]} /></Canh>)},
    {id: 'H7-10b', tu: 'hai cha con mừng', hinh: (
      <Canh nen="nha-bui_chieu" may={vao(960, 590, 1.14)}><N ai="bui-ong" bc="vui" x={560} y={935} doi={[[0.4, {x: 700, giay: 2}]]} /><N ai="bui-kiem" bc="vui" x={1330} y={940} huong="trai" doi={[[0.4, {x: 1220, giay: 2}]]} /><D ten="gam-voc-vang-bac" x={960} y={970} co={0.9} luc="bày đồ quý" kieu="nay" /><D ten="nen-do" x={330} y={940} co={1} luc="sửa soạn động" /><D ten="nen-do" x={1590} y={940} co={1} luc="sửa soạn động" /></Canh>)},
    {id: 'H7-11a', tu: 'canh ba đêm ấy', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="nha-bui_dem" may={vao(960, 600, 1.2)}><N ai="nguyet-nga-vai" bongDen mo={0.35} x={650} y={840} co={1.35} khongBong /><N ai="nguyet-nga-vai" x={960} y={945} tay={cam('but-long', 1, 20, {dong: 'viet'})} /><D ten="den-dau_sang" x={1260} y={940} co={1.2} /><QuangDen x={1285} y={760} r={340} manh={0.5} /><Tieng ten="go-mo" to={0.22} giay={3} /></Canh>)},
    {id: 'H7-11b', tu: 'đề mấy câu thơ', vao: 'cat', am: ['de-dem'], hinh: (
      <Canh nen="nha-bui_dem" may={vao(960, 420, 1.3)} phu={<MatBan toi y={600}><D ten="giay-viet_viet-do" x={940} y={800} rong={680} giua xoay={-2} /><TayViet x={1130} y={760} co={1.1} /></MatBan>} />)},
    {id: 'H7-11c', tu: 'rồi nàng đeo bức', am: ['de-dem'], hinh: (
      <Canh nen="nha-bui_dem" may={vao(960, 590, 1.14)}><D ten="giay-viet_viet-do" x={760} y={520} rong={170} giua /><Vai x={900} y={945} /><N ai="nguyet-nga-vai" bc="bt" x={900} y={945} /><VienToi manh={0.75} /></Canh>)},
    {id: 'H7-11d', tu: 'lần trước nàng nhảy', hinh: (
      <Giay dem><Nho nen="boong-thuyen_dem-trang" x={540} y={560} r={330} z={0.82} luc={0}><N ai="nguyet-nga-cong" bc="buon" x={960} y={945} /></Nho><Nho that nen="duong-nui_dem" x={1380} y={560} r={330} z={0.82} luc="lần này nàng"><N ai="nguyet-nga-vai" x={960} y={945} /></Nho><GhiChu chu="để chết" x={540} y={950} co={46} luc="để chết" /><GhiChu chu="để sống" x={1380} y={950} co={46} luc="để sống" /></Giay>)},
    {id: 'H7-11e', tu: 'tôi thấy đây mới', am: ['de-dem'], hinh: <Canh nen="duong-lang_dem" may={vao(960, 610, 1.4)}><Vai x={960} y={950} /><N ai="nguyet-nga-vai" x={960} y={950} /><Suong mau="190,205,240" manh={0.3} /></Canh>},
    {id: 'H7-12a', tu: 'lạ chừng đường sá', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 580, 1.14)}><Vai x={700} y={955} co={0.86} di={{luc: 0, x: 940, giay: 7}} /><N ai="nguyet-nga-vai" bc="so" x={700} y={955} co={0.86} doi={[[0, {x: 940, giay: 7}], ['có bầy đôm', {bc: 'ngac-nhien'}]]} /><Hat loai="dom-dom" so={36} luc="có bầy đôm" co={1.5} /></Canh>)},
    {id: 'H7-12b', tu: 'qua truông rồi lại', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 560, 1.06)}><Dom /><Vai x={720} y={930} co={0.62} di={{luc: 0, x: 930, y: 800, giay: 9}} /><N ai="nguyet-nga-vai" x={720} y={930} co={0.62} doi={[[0, {x: 930, y: 800, giay: 9}]]} /><Suong mau="190,205,240" manh={0.3} /></Canh>)},
    {id: 'H7-12c', tu: 'trăng mờ đường lạ', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={lia(860, 1060, 600, 1.2)}><Dom /><Vai x={680} y={945} di={{luc: 0, x: 1060, giay: 6}} /><N ai="nguyet-nga-vai" bc="so" x={680} y={945} doi={[[0, {x: 1060, giay: 6}], ['chỉ có một', {bc: 'ngac-nhien'}]]} /></Canh>)},
    {id: 'H7-12d', tu: 'soi cho nàng từng', am: ['de-dem'], hinh: <Canh nen="rung_dem" may={vao(960, 620, 1.5)}><Dom r={150} /><Vai x={960} y={950} /><N ai="nguyet-nga-vai" x={960} y={950} doi={[[1, {bc: 'vui'}]]} /></Canh>},
    {id: 'H7-12e', tu: 'qua truông rồi lên', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={lui(960, 550, 1.03)}><Dom /><Vai x={900} y={760} co={0.4} di={{luc: 0, x: 960, y: 600, giay: 8}} /><N ai="nguyet-nga-vai" x={900} y={760} co={0.4} doi={[[0, {x: 960, y: 600, co: 0.26, giay: 8}]]} /></Canh>)},
    {id: 'H7-13a', tu: 'trong truyện này bao', hinh: (
      <Giay><N ai="van-tien-mu" bc="buon" x={800} y={950} co={0.86} /><N ai="nguyet-nga-vai" bc="buon" x={1090} y={950} co={0.86} huong="trai" />{(['trinh-ham', 'vo-cong', 'bui-kiem', 'thai-su'] as const).map((a, i) => <N key={a} ai={a} bongDen mo={0.75} x={[210, 470, 1430, 1700][i]} y={i % 2 ? 950 : 920} co={0.86} huong={i < 2 ? 'phai' : 'trai'} nghieng={i < 2 ? 9 : -9} />)}</Giay>)},
    {id: 'H7-13b', tu: 'còn cọp giao long', hinh: (
      <Giay><D ten="cop_dung" x={380} y={940} co={0.78} luc={0.1} kieu="nay" /><D ten="giao-long_boi" x={1480} y={900} co={0.6} luc="giao long" kieu="nay" lat /><N ai="van-tien-mu" bc="vui" x={820} y={950} co={0.8} /><N ai="nguyet-nga-vai" bc="vui" x={1080} y={950} co={0.8} huong="trai" /><Hat loai="dom-dom" so={40} luc="đom đóm" co={2} /></Giay>)},
    {id: 'H7-13c', tu: 'tôi không nghĩ đó', vao: 'cat', hinh: <PhongKe may={vao(985, 530, 1.3)} tenSach="Lục Vân Tiên" />},
    {id: 'H7-14a', tu: 'trời sáng nàng ngồi', vao: 'den', hinh: (
      <Canh nen="rung_binh-minh" may={vao(1000, 600, 1.2)}><N ai="nguyet-nga-vai" x={1390} y={905} catY={840} khongBong huong="trai" /><svg viewBox="0 0 400 200" style={{position: 'absolute', left: 1210, top: 790, width: 370, height: 185}}><path d="M10 170 Q20 60 110 44 Q210 10 300 50 Q390 80 392 170 Q300 196 200 194 Q80 194 10 170Z" fill="#A99B94" stroke="#1C1210" strokeWidth={7} /></svg><N ai="ba-lao" bc="vui" x={760} y={945} vao="trai" luc="từ trong rừng" tay={{dang: 'cam', vat: 'gay-ba-lao', vy: 60}} the="Bà lão dệt vải" theLuc="một bà lão" /></Canh>)},
    {id: 'H7-14b', tu: 'cháu có phải là', hinh: (
      <Canh nen="rung_binh-minh" may={vao(960, 610, 1.35)}><N ai="ba-lao" bc="vui" x={730} y={945} tay={{dang: 'cam', vat: 'gay-ba-lao', vy: 60}} /><N ai="nguyet-nga-vai" bc="ngac-nhien" x={1200} y={945} huong="trai" /></Canh>)},
    {id: 'H7-14c', tu: 'đêm qua bà nằm', hinh: (
      <Canh nen="rung_binh-minh" may={vao(960, 580, 1.1)}><N ai="ba-lao" bc="vui" x={620} y={950} tay={{dang: 'cam', vat: 'gay-ba-lao', vy: 60}} /><Nho that nen="nha-det_dem" x={1330} y={500} r={300} z={0.85} luc={0.3}><QuangDen x={960} y={560} r={480} mau="255,236,180" manh={0.6} /><N ai="quan-am" x={960} y={920} khongBong /></Nho></Canh>)},
    {id: 'H7-14d', tu: 'nàng nửa tin nửa', hinh: <Canh nen="rung_binh-minh" may={vao(960, 620, 1.55)}><N ai="nguyet-nga-vai" bc="buon" x={960} y={950} huong="trai" /></Canh>},
    {id: 'H7-14e', tu: 'vừa bị một ông', hinh: (
      <Giay><N ai="bui-ong" bc="vui" x={520} y={940} /><N ai="ba-lao" bc="vui" x={1400} y={940} huong="trai" vao="hien" luc="giờ lại một" /><N ai="nguyet-nga-vai" bc="buon" x={960} y={960} co={0.86} /><ChuTo chu="?" x={1400} y={230} co={210} luc="bà già tử" /></Giay>)},
    {id: 'H7-14f', tu: 'nhưng còn đường nào', hinh: <Canh nen="rung_binh-minh" may={T}><N ai="ba-lao" bc="vui" x={1130} y={940} doi={[[0.4, {x: 1420, giay: 3}]]} tay={{dang: 'cam', vat: 'gay-ba-lao', vy: 60}} /><Vai x={690} y={945} di={{luc: 1.2, x: 1000, giay: 2.6}} /><N ai="nguyet-nga-vai" x={690} y={945} doi={[[1.2, {x: 1000, giay: 2.6}]]} ngu="nhắm mắt" /></Canh>},
    {id: 'H7-15a', tu: 'tới nơi nàng thấy', hinh: (
      <Canh nen="nha-det_ngay" may={vao(960, 590, 1.12)}><N ai="tho-det" bc="vui" x={420} y={930} co={0.92} /><N ai="tho-det-2" bc="vui" x={1480} y={930} co={0.92} huong="trai" /><N ai="tho-det-3" bc="vui" x={1200} y={900} co={0.84} huong="trai" /><Vai x={760} y={960} /><N ai="nguyet-nga-vai" bc="ngac-nhien" x={760} y={960} /></Canh>)},
    {id: 'H7-15b', tu: 'không có người đàn', hinh: <Canh nen="nha-det_ngay" may={vao(960, 620, 1.5)}><N ai="nguyet-nga-vai" x={900} y={950} doi={[['mới thở ra', {bc: 'vui'}]]} /><N ai="ba-lao" bc="vui" x={1330} y={945} huong="trai" /></Canh>},
    {id: 'H7-15c', tu: 'Nguyệt Nga đành dạ', hinh: <Canh nen="nha-det_ngay" may={vao(960, 570, 1.14)}><N ai="tho-det" bc="vui" x={430} y={930} co={0.9} /><N ai="nguyet-nga-vai" bc="vui" x={900} y={955} co={0.96} /><N ai="ba-lao" bc="vui" x={1370} y={945} co={0.94} huong="trai" /></Canh>},
    {id: 'H7-16a', tu: 'nơi ấy gọi là', hinh: <Canh nen="o-sao_ngay" may={lui(960, 550, 1.04)}><GhiChu chu="Ô Sào" x={960} y={150} co={60} luc="là Ô Sào" /></Canh>},
    {id: 'H7-16b', tu: 'nàng ở lại đó', am: ['de-dem'], hinh: (
      <Canh nen="nha-det_dem" may={vao(960, 590, 1.1)}><D ten="buc-tuong_moi" x={560} y={460} rong={180} giua /><N ai="nguyet-nga-vai" x={680} y={930} co={0.86} /><KhungCui x={1130} y={960} co={0.72} /></Canh>)},
    {id: 'H7-16c', tu: 'nàng không biết rằng', vao: 'den', am: ['de-dem'], hinh: <Canh nen="nha-det_dem" may={[[560, 440, 1.7], [560, 415, 2.3]]}><D ten="buc-tuong_moi" x={560} y={470} rong={260} giua quang="rgba(255,226,170,.5)" /></Canh>},
    {id: 'H7-17', lang: 12, nhac: 'nhac-lang-2', am: ['de-dem'], hinh: (
      <Canh nen="nha-det_dem" may={lui(960, 580, 1.08)}><D ten="buc-tuong_moi" x={560} y={460} rong={180} giua /><N ai="nguyet-nga-vai" x={680} y={930} co={0.86} /><KhungCui x={1130} y={960} co={0.72} /></Canh>)},
  ],
};
void [GonSong, LapLanh];

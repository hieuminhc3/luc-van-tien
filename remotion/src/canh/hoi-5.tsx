// Hồi 5: Hang Thương Tòng.
import {Canh, ChiaDoi, ChuTo, D, Giay, GhiChu, Hat, LopPhu, N, OGiay, PhongKe, QuangDen, Suong, TayCan, VienToi, type Hoi} from './chung';
import {cam, GAY_MU, lia, lui, Nho, Thuyen, vao} from './ghep';

const T = vao(960, 600, 1.2);
const NUI = (
  <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d="M180 960 L560 420 L700 560 L980 220 L1290 600 L1420 480 L1760 960Z" fill="#7F8F84" stroke="#1C1210" strokeWidth={7} strokeLinejoin="round" /><path d="M980 220 L900 330 L960 370 L1010 320 L1070 350Z M560 420 L510 500 L560 520 L610 480Z" fill="#B9C4B6" /><path d="M840 960 Q840 690 980 680 Q1130 690 1130 960Z" fill="#191519" stroke="#1C1210" strokeWidth={7} /></svg>);
export const HOI_5: Hoi = {
  ma: 'H5', so: 'Hồi năm', ten: 'Hang Thương Tòng', giong: ['07_hoi-5_hang-thuong-tong'], dau: 3.2, the: true,
  canh: [
    {id: 'H5-01a', tu: 'lần trước chàng tới', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 560, 1.06)}><N ai="vo-cong" x={1430} y={935} huong="trai" /><Nho nen="nha-vo_ngay" x={700} y={560} r={350} z={0.8} luc={0.3}><N ai="vo-cong" bc="vui" x={1190} y={930} huong="trai" /><N ai="van-tien" bc="vui" x={740} y={940} tay={cam('chen-ruou_day', 1.7, -115)} /></Nho></Canh>)},
    {id: 'H5-01b', tu: 'lần này một ông', vao: 'cat', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="vo-cong" bc="ngac-nhien" x={1300} y={935} huong="trai" /><N ai="van-tien-mu" bc="vui" x={780} y={945} vao="trai" luc={0} tay={GAY_MU} /><N ai="ong-chai" x={440} y={940} co={0.94} vao="trai" luc={0} /></Canh>)},
    {id: 'H5-01c', tu: 'Võ công nhìn thấy', vao: 'cat', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 640, 1.75)}><N ai="vo-cong" bc="ngac-nhien" x={960} y={955} huong="trai" doi={[['mặt nóng bừng', {bc: 'gian'}]]} /></Canh>},
    {id: 'H5-01d', tu: 'sợ người ngoài chê', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(1000, 600, 1.26)}><N ai="vo-cong" x={1240} y={935} huong="trai" tay={{dang: 'mo', luc: 'gượng chào', dy: -60}} doi={[['chào người ngày', {bc: 'vui'}]]} /><N ai="van-tien-mu" bc="vui" x={760} y={945} tay={GAY_MU} /></Canh>)},
    {id: 'H5-01e', tu: 'rồi hứa với ông', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="vo-cong" bc="vui" x={1340} y={935} huong="trai" /><N ai="van-tien-mu" bc="vui" x={930} y={945} tay={GAY_MU} /><N ai="ong-chai" x={520} y={940} co={0.96} tay={{dang: 'mo', luc: 'ông chài lắc', ra: 'rồi xuống thuyền', dy: -60, dong: 'phay'}} doi={[['rồi xuống thuyền', {huong: 'trai', x: 150, giay: 1.4}]]} /></Canh>)},
    {id: 'H5-02a', tu: 'Võ công vào nhà', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 600, 1.26)}><N ai="vo-cong" x={720} y={945} /><N ai="quynh-trang" bc="gian-xao" x={1190} y={940} huong="trai" the="Quỳnh Trang" theLuc="hỏi vợ" /></Canh>)},
    {id: 'H5-02b', tu: 'các bạn còn nhớ', hinh: (
      <Giay><Nho nen="san-nha-vo_ngay" x={960} y={560} r={400} z={0.86} luc={0.1}><N ai="van-tien" bc="vui" x={730} y={945} /><N ai="the-loan" bc="vui" x={1180} y={935} huong="trai" /></Nho></Giay>)},
    {id: 'H5-02c', tu: 'bây giờ cô nói', vao: 'cat', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 620, 1.55)}><N ai="the-loan" x={960} y={950} huong="phai" doi={[[0.8, {huong: 'trai', bc: 'gian'}]]} /></Canh>},
    {id: 'H5-03a', tu: 'Loan rằng gót đỏ', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 570, 1.14)}><N ai="the-loan" bc="gian" x={820} y={955} /><D ten="guong" x={1290} y={940} co={1.35} /></Canh>)},
    {id: 'H5-03b', tu: 'gót chân đỏ như', hinh: (
      <Giay><N ai="the-loan" bc="gian" x={560} y={860} huong="trai" /><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d="M1010 850 Q1130 790 1320 800 T1720 850 Q1780 910 1640 940 Q1330 990 1080 940 Q940 900 1010 850Z" fill="#6B4A32" stroke="#1C1210" strokeWidth={6} /><path d="M1150 860 Q1240 840 1330 865 M1420 890 Q1510 870 1590 890" stroke="#4A3020" strokeWidth={6} fill="none" /></svg><N ai="van-tien-mu" bc="vui" x={1370} y={960} catY={870} co={0.95} khongBong vao="hien" luc="là Vân Tiên" /><GhiChu chu="bùn" x={1370} y={960} co={52} luc="Bùn ở đây" /></Giay>)},
    {id: 'H5-03c', tu: 'dốc lòng chờ đợi', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 570, 1.14)}><D ten="guong" x={1290} y={950} co={1.9} /><div style={{position: 'absolute', left: 1160, top: 480, width: 260, height: 300, overflow: 'hidden', borderRadius: '50%', opacity: 0.75}}><div style={{position: 'absolute', left: -1160, top: -480, width: 1920, height: 1080}}><N ai="van-tien-mu" bc="buon" x={1290} y={840} co={0.5} khongBong huong="trai" ra={['mo', 'đui mù thể']} /></div></div><N ai="the-loan" bc="gian" x={760} y={955} doi={[['rể đui mù', {huong: 'trai'}]]} /></Canh>)},
    {id: 'H5-03d', tu: 'rể đâu có thứ', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 610, 1.4)}><N ai="the-loan" bc="gian" x={760} y={950} /><N ai="quynh-trang" x={1190} y={945} huong="trai" /></Canh>},
    {id: 'H5-03e', tu: 'rồi cô nói luôn', vao: 'cat', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="the-loan" bc="vui" x={960} y={950} /><N ai="vo-cong" x={510} y={940} doi={[['vừa đỗ thủ', {bc: 'vui'}]]} /><N ai="quynh-trang" bc="vui" x={1410} y={940} huong="trai" /></Canh>)},
    {id: 'H5-03f', tu: 'họ Vương với họ', hinh: (
      <Giay><N ai="tu-truc-quan" x={600} y={940} /><N ai="the-loan" bc="vui" x={1320} y={940} huong="trai" /><OGiay chu="họ Vương" x={600} y={190} rong={300} co={52} xoay={-2} luc={0.1} /><OGiay chu="họ Võ" x={1320} y={190} rong={300} co={52} xoay={2} luc="với họ Võ" /><ChuTo chu="?" x={960} y={560} co={260} luc="về một nhà" /></Giay>)},
    {id: 'H5-04a', tu: 'lật mặt nhanh tới', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="nha-vo_dem" may={T}><N ai="vo-cong" x={680} y={945} /><N ai="quynh-trang" bc="gian-xao" x={1240} y={945} huong="trai" /><D ten="den-dau_sang" x={960} y={930} co={1.3} /><QuangDen x={985} y={740} r={330} manh={0.5} /></Canh>)},
    {id: 'H5-04b', tu: 'Võ công nghĩ ra', am: ['de-dem'], hinh: <Canh nen="nha-vo_dem" may={vao(960, 620, 1.55)}><N ai="vo-cong" bc="bt" x={960} y={950} doi={[['một cách khác', {bc: 'gian-xao'}]]} /><VienToi manh={0.6} /></Canh>},
    {id: 'H5-04c', tu: 'ở núi Thương Tòng', hinh: <Giay may={vao(960, 560, 1.0)}>{NUI}<GhiChu chu="núi Thương Tòng" x={960} y={130} co={50} luc="Thương Tòng" /></Giay>},
    {id: 'H5-04d', tu: 'đem bỏ chàng vào', hinh: (
      <Canh nen="nha-vo_dem" may={vao(960, 600, 1.36)}><N ai="vo-cong" bc="gian-xao" x={760} y={950} /><N ai="quynh-trang" bc="gian-xao" x={1180} y={945} huong="trai" /><VienToi manh={0.6} /></Canh>)},
    {id: 'H5-05a', tu: 'nửa đêm Võ công', am: ['de-dem'], hinh: (
      <Canh nen="san-nha-vo_dem-trang" may={T}><N ai="vo-cong" bc="vui" x={1180} y={940} huong="trai" tay={{dang: 'mo', luc: 0.6, dy: -60}} doi={[['cảm động lắm', {bc: 'gian-xao', huong: 'phai'}]]} /><N ai="van-tien-mu" bc="vui" x={700} y={945} tay={GAY_MU} /></Canh>)},
    {id: 'H5-05b', tu: 'tới nơi họ dắt', am: ['de-dem'], hinh: (
      <Canh nen="cua-hang_dem" may={vao(860, 590, 1.14)}><N ai="van-tien-mu" bc="vui" x={1090} y={900} co={0.86} huong="trai" tay={GAY_MU} doi={[[0.2, {x: 800, y: 760, co: 0.6, giay: 3}]]} ra={['mo', 'rồi rón rén']} /><N ai="gia-nhan" x={1390} y={940} co={0.96} huong="trai" doi={[[0.2, {x: 1050, y: 860, co: 0.8, giay: 2.8}], ['rồi rón rén', {huong: 'phai', x: 1620, y: 950, co: 0.96, giay: 3}]]} /></Canh>)},
    {id: 'H5-06a', tu: 'chàng đứng trong bóng', vao: 'den', hinh: (
      <Canh nen="hang-da_dem" may={vao(900, 600, 1.24)}><N ai="van-tien-mu" bc="vui" x={860} y={945} tay={GAY_MU} doi={[['các chú đưa', {nghieng: 14}], ['suốt đời tôi', {nghieng: 0}]]} /><VienToi manh={0.75} /></Canh>)},
    {id: 'H5-06b', tu: 'không ai trả lời', them: 0.8, hinh: (
      <Canh nen="hang-da_dem" may={lui(960, 550, 1.03)}><N ai="van-tien-mu" bc="vui" x={860} y={900} co={0.56} tay={GAY_MU} doi={[['chỉ có tiếng', {bc: 'ngac-nhien'}]]} /><VienToi manh={0.85} /></Canh>)},
    {id: 'H5-07a', tu: 'ngẫm mình tai nạn', hinh: <Canh nen="hang-da_dem" may={vao(920, 570, 1.16)}><N ai="van-tien-mu" bc="so" x={700} y={950} co={0.92} tay={{dang: 'mo', dy: -90, dong: 'phay'}} doi={[[0.4, {x: 1080, giay: 6}]]} /><VienToi manh={0.75} /></Canh>},
    {id: 'H5-07b', tu: 'mới thoát khỏi nước', hinh: (
      <Giay dem><N ai="van-tien-mu" bc="buon" x={960} y={990} catY={960} co={0.9} khongBong /><OGiay chu="Lần trước là bạn" x={480} y={400} rong={480} co={54} luc="lần trước là" xoay={-3} /><OGiay chu="Lần này là cha vợ" x={1440} y={400} rong={500} co={54} luc="lần này là" xoay={3} /></Giay>)},
    {id: 'H5-07c', tu: 'đêm khuya ngọn gió', hinh: (
      <Canh nen="hang-da_dem" may={lui(960, 560, 1.06)}><N ai="van-tien-mu" bc="buon" x={860} y={945} catY={905} co={0.66} khongBong nghieng={6} /><Suong mau="180,195,225" manh={0.4} /><Hat loai="bui" so={20} /><VienToi manh={0.85} /></Canh>)},
    {id: 'H5-08a', tu: 'năm ngày năm đêm', hinh: <Canh nen="hang-da_dem" may={vao(870, 640, 1.4)}><N ai="van-tien-mu" bc="buon" x={860} y={985} catY={950} khongBong /><GhiChu chu="năm ngày năm đêm" x={860} y={300} co={42} luc={0.2} /><VienToi manh={0.75} /></Canh>},
    {id: 'H5-08b', tu: 'chàng sống được là', vao: 'cat', hinh: (
      <Canh nen="hang-da_dem" may={vao(960, 430, 1.3)}><TayCan dang="ngua" da="nam" x={960} y={600} co={0.9} /><D ten="vien-thuoc_ba" x={970} y={470} rong={220} giua quang="rgba(255,226,150,.95)" ra="ba viên thuốc Các" noi={3} /><D ten="vien-thuoc_mot" x={970} y={480} rong={200} giua quang="rgba(255,226,150,.95)" luc="ba viên thuốc Các" noi={3} /></Canh>)},
    {id: 'H5-08c', tu: 'các bạn nhớ không', hinh: (
      <Giay may={vao(960, 560, 1.05)}><Nho nen="duong-lang_chieu" x={960} y={560} r={390} z={0.86} luc={0}><N ai="ong-quan" x={720} y={945} tay={cam('vien-thuoc_ba', 1.6, -60)} /><N ai="van-tien-tang" bc="ngac-nhien" x={1160} y={945} huong="trai" /></Nho></Giay>)},
    {id: 'H5-08d', tu: 'rồi có vị thần', hinh: (
      <Canh nen="hang-da_dem" may={T}><N ai="du-than" x={1250} y={935} huong="trai" vao="phai" luc={0} /><N ai="van-tien-mu" bc="buon" x={760} y={985} catY={950} khongBong /><D ten="bua" x={800} y={845} rong={64} giua luc="có đạo bùa" quang="rgba(255,226,130,1)" /><QuangDen x={800} y={840} r={200} manh={0.4} /><QuangDen x={1250} y={650} r={420} mau="200,220,255" manh={0.35} /></Canh>)},
    {id: 'H5-08e', tu: 'bùa của thầy', vao: 'cat', hinh: (
      <Giay dem><D ten="bua" x={960} y={540} rong={330} giua quang="rgba(255,226,130,1)" noi={4} /><QuangDen x={960} y={540} r={460} manh={0.35} /></Giay>)},
    {id: 'H5-08f', tu: 'thần nhận ra đây', hinh: (
      <Canh nen="cua-hang_dem" may={vao(960, 590, 1.12)}><N ai="van-tien-mu" x={800} y={800} co={0.66} doi={[['bèn dìu chàng', {x: 1230, y: 940, co: 0.92, giay: 3.4}]]} /><N ai="du-than" x={620} y={810} co={0.7} doi={[['bèn dìu chàng', {x: 900, y: 940, co: 0.98, giay: 3.4}]]} /><QuangDen x={960} y={700} r={480} mau="200,220,255" manh={0.3} /></Canh>)},
    {id: 'H5-09', tu: 'vậy đó người thân', hinh: (
      <ChiaDoi trai={<Giay dem may={[[960, 540, 1]]} vien={false}><N ai="trinh-ham" bc="gian-xao" x={270} y={930} co={0.92} /><N ai="vo-cong" bc="gian-xao" x={680} y={930} co={0.92} /></Giay>}
        phai={<Giay may={[[960, 540, 1]]} vien={false}><N ai="thay-hoc" x={270} y={930} co={0.92} huong="trai" /><N ai="ong-quan" bc="vui" x={680} y={930} co={0.92} huong="trai" /><D ten="bua" x={270} y={270} rong={150} giua luc="món quà của" kieu="nay" quang="rgba(255,226,150,.9)" noi={3} /><D ten="vien-thuoc_ba" x={680} y={270} rong={190} giua luc="ông bán cơm" kieu="nay" quang="rgba(255,226,150,.9)" noi={3} /></Giay>} />)},
    {id: 'H5-10a', tu: 'trời hừng sáng có', vao: 'den', hinh: (
      <Canh nen="rung_binh-minh" may={T}><N ai="van-tien-mu" bc="buon" x={620} y={985} catY={950} khongBong /><N ai="ong-tieu" x={1640} y={940} huong="trai" doi={[[0.2, {x: 1280, giay: 1.8}], ['nghe tiếng rên', {bc: 'so'}], ['tưởng yêu quái', {x: 1420}]]} tay={cam('riu', 0.8, -110)} the="Ông tiều" theLuc="có ông tiều" /></Canh>)},
    {id: 'H5-10b', tu: 'nhưng ông vẫn bước', hinh: (
      <Canh nen="rung_binh-minh" may={vao(960, 610, 1.3)}><N ai="van-tien-mu" bc="buon" x={720} y={985} catY={950} khongBong /><N ai="ong-tieu" bc="so" x={1400} y={940} huong="trai" doi={[[0.2, {x: 1140, giay: 1.4}], ['nghe chàng kể', {bc: 'buon'}]]} /></Canh>)},
    {id: 'H5-10c', tu: 'ít người trong tuyết', hinh: (
      <Giay><D ten="than-tuyet" x={480} y={800} rong={430} /><N ai="dan-lang" bc="buon" x={1430} y={930} catY={900} khongBong co={0.8} vao="hien" luc="khó ngồi giữa" />{[1090, 1720].map((x, i) => <N key={x} ai={i ? 'nha-giau' : 'dan-viet'} bongDen mo={0.4} x={x} y={900} co={0.8} huong={i ? 'phai' : 'trai'} vao="hien" luc="khó ngồi giữa" />)}</Giay>)},
    {id: 'H5-10d', tu: 'ít ai chịu đem', hinh: <Giay may={vao(960, 600, 1.1)}><D ten="than-tuyet" x={960} y={800} rong={700} /><QuangDen x={960} y={620} r={300} manh={0.4} /></Giay>},
    {id: 'H5-10e', tu: 'người nghèo ngồi giữa', hinh: (
      <Canh nen="cho_ngay" may={vao(960, 600, 1.2)}><N ai="dan-lang" bc="buon" x={960} y={990} catY={955} khongBong co={0.9} /><N ai="nha-giau" x={200} y={920} doi={[[0, {x: 760, giay: 6}]]} /><N ai="dan-viet-2" x={1750} y={910} huong="trai" doi={[[0, {x: 1220, giay: 6}]]} /></Canh>)},
    {id: 'H5-10f', tu: 'câu này hơn một', vao: 'cat', hinh: <PhongKe may={vao(985, 530, 1.25)} tenSach="Lục Vân Tiên" />},
    {id: 'H5-11a', tu: 'Vân Tiên xin cứu', hinh: (
      <Canh nen="rung_binh-minh" may={vao(960, 600, 1.24)}><N ai="van-tien-mu" bc="buon" x={700} y={945} /><N ai="ong-tieu" x={1190} y={940} huong="trai" doi={[['ông tiều gạt', {bc: 'vui'}]]} tay={{dang: 'mo', luc: 'ông tiều gạt', dy: -70, dong: 'phay'}} /></Canh>)},
    {id: 'H5-11b', tu: 'lão tiều mới nói', hinh: <Canh nen="rung_binh-minh" may={vao(960, 570, 1.18)}><N ai="ong-tieu" bc="vui" x={1120} y={955} huong="trai" tay={{dang: 'mo', dy: -70, dong: 'phay'}} /><N ai="van-tien-mu" bc="ngac-nhien" x={680} y={955} /></Canh>},
    {id: 'H5-11c', tu: 'các bạn thấy quen', hinh: (
      <Giay><Nho that nen="rung_binh-minh" x={520} y={560} r={360} z={0.8} luc={0}><N ai="ong-tieu" bc="vui" x={760} y={940} tay={{dang: 'mo', dy: -60}} /><N ai="van-tien-mu" bc="ngac-nhien" x={1180} y={945} huong="trai" /></Nho><Nho nen="duong-nui_ngay" x={1400} y={560} r={360} z={0.8} luc="câu Vân Tiên đã"><N ai="van-tien" bc="vui" x={760} y={940} tay={{dang: 'mo', dy: -60}} /><N ai="nguyet-nga" bc="ngac-nhien" x={1180} y={940} huong="trai" /></Nho></Giay>)},
    {id: 'H5-11d', tu: 'hôm nay có người', hinh: <Canh nen="rung_binh-minh" may={vao(960, 620, 1.55)}><N ai="van-tien-mu" bc="ngac-nhien" x={960} y={950} doi={[['nói lại với', {bc: 'vui'}]]} /></Canh>},
    {id: 'H5-12a', tu: 'sang ngày thứ sáu', hinh: (
      <Canh nen="duong-lang_ngay" may={vao(960, 600, 1.24)}><N ai="van-tien-mu" bc="buon" x={740} y={985} catY={950} khongBong doi={[['mời chàng ăn', {bc: 'vui'}]]} /><N ai="ong-tieu" bc="vui" x={1180} y={940} huong="trai" tay={cam('goi-com', 1.3, -50, {luc: 'mở gói cơm'})} /></Canh>)},
    {id: 'H5-12b', tu: 'rồi ghé lưng cõng', hinh: (
      <Canh nen="duong-lang_ngay" may={lia(880, 1040, 590, 1.16)}><N ai="van-tien-mu" bc="vui" x={600} y={730} co={0.9} khongBong nghieng={10} doi={[[0, {x: 960, giay: 5}]]} /><N ai="ong-tieu" bc="vui" x={730} y={945} doi={[[0, {x: 1090, giay: 5}]]} /></Canh>)},
    {id: 'H5-12c', tu: 'tới ngã ba đường', vao: 'cat', hinh: (
      <Canh nen="duong-lang_ngay" may={T}><N ai="van-tien-mu" x={1280} y={730} co={0.9} khongBong nghieng={-10} huong="trai" doi={[['nhận ra ngay', {bc: 'vui'}]]} /><N ai="ong-tieu" bc="ngac-nhien" x={1150} y={945} huong="trai" /><N ai="hon-minh" bc="ngac-nhien" x={-100} y={945} co={1.18} doi={[['chạy theo hỏi', {x: 560, giay: 1.1}], ['là Hớn Minh', {bc: 'vui'}]]} /></Canh>)},
    {id: 'H5-13a', tu: 'Hớn Minh quỳ xuống', hinh: (
      <Canh nen="duong-lang_ngay" may={T}><N ai="hon-minh" bc="vui" x={650} y={1010} co={1.18} catY={960} khongBong doi={[[0.4, {nghieng: 18}]]} tay={cam('bac-nen_hai', 1.3, -90, {luc: 'dâng hai lạng'})} /><N ai="ong-tieu" bc="vui" x={1230} y={940} huong="trai" tay={{dang: 'mo', luc: 'ông không lấy', ra: 'quay vào rừng', dy: -60}} doi={[['quay vào rừng', {huong: 'phai', x: 1650, giay: 1.6}]]} /></Canh>)},
    {id: 'H5-13b', tu: 'hai bạn đưa nhau', hinh: <Canh nen="chua_ngay" may={vao(960, 580, 1.14)}><N ai="hon-minh" bc="vui" x={640} y={945} co={1.18} doi={[[0, {x: 760, giay: 3}]]} /><N ai="van-tien-mu" bc="vui" x={1060} y={950} co={0.94} tay={GAY_MU} doi={[[0, {x: 1180, giay: 3}]]} /></Canh>},
    {id: 'H5-13c', tu: 'trên đường đi thi', hinh: (
      <Canh nen="cho_ngay" loc="xam" may={vao(960, 600, 1.16)}><N ai="co-gai" bc="khoc" x={1420} y={940} co={0.94} huong="phai" /><N ai="con-quan-huyen" bc="gian-xao" x={1060} y={940} /><N ai="hon-minh" bc="gian" x={450} y={945} co={1.18} vao="trai" luc="gặp con quan" /></Canh>)},
    {id: 'H5-13d', tu: 'anh nổi nóng vật', vao: 'cat', hinh: (
      <Canh nen="cho_ngay" loc="xam" may={vao(960, 640, 1.3)}><N ai="hon-minh" bc="gian" x={700} y={945} co={1.18} tay={{dang: 'nam', dy: -60, dong: 'phay'}} /><N ai="con-quan-huyen" bc="so" x={1130} y={940} khongBong huong="trai" doi={[['vật hắn xuống', {nghieng: 82, y: 880, giay: 0.4}]]} /></Canh>)},
    {id: 'H5-13e', tu: 'rồi anh đứng yên', hinh: (
      <Canh nen="cho_ngay" loc="xam" may={vao(960, 600, 1.2)}><N ai="hon-minh" bc="bt" x={960} y={945} co={1.1} phu={<LopPhu ten="day-troi-quan-nguoi" luc="cho người ta" />} /><N ai="linh" x={510} y={935} /><N ai="linh" x={1410} y={935} huong="trai" /></Canh>)},
    {id: 'H5-14a', tu: 'một người mù một', hinh: <Canh nen="chua_ngay" may={vao(960, 610, 1.3)}><N ai="hon-minh" x={1180} y={950} co={1.14} huong="trai" doi={[['Hớn Minh an', {bc: 'vui'}]]} /><N ai="van-tien-mu" bc="buon" x={720} y={950} co={0.94} /></Canh>},
    {id: 'H5-14b', tu: 'thấp cao vàng biết', am: ['lua-chay'], hinh: <Giay><D ten="vang" x={960} y={920} rong={620} /><QuangDen x={960} y={640} r={420} manh={0.5} /><Hat loai="tan-lua" so={14} /></Giay>},
    {id: 'H5-14c', tu: 'vàng thật thì chẳng', hinh: <Canh nen="chua_ngay" may={vao(900, 620, 1.4)}><N ai="van-tien-mu" bc="buon" x={760} y={950} co={0.94} doi={[['vàng càng tươi', {bc: 'vui'}]]} /><N ai="hon-minh" bc="vui" x={1230} y={955} co={1.14} huong="trai" /></Canh>},
    {id: 'H5-15a', tu: 'ở Hàn Giang Thể', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 600, 1.26)}><N ai="the-loan" bc="vui" x={820} y={945} tay={{dang: 'mo', dy: -150, dong: 'phay'}} /><D ten="guong" x={1210} y={935} co={1.35} /></Canh>)},
    {id: 'H5-15b', tu: 'và Tử Trực tới', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="tu-truc-quan" x={700} y={945} vao="trai" luc={0} the="Tử Trực" theLuc="Trực tới thật" /><N ai="vo-cong" bc="vui" x={1250} y={935} huong="trai" doi={[['Võ công đáp', {bc: 'bt'}]]} /></Canh>)},
    {id: 'H5-15c', tu: 'Tử Trực òa khóc', vao: 'cat', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 600, 1.35)}><N ai="tu-truc-quan" bc="khoc" x={740} y={950} /><N ai="vo-cong" x={1210} y={940} huong="trai" doi={[['liền ngỏ lời', {bc: 'gian-xao'}]]} tay={{dang: 'mo', luc: 'liền ngỏ lời', dy: -60}} /></Canh>)},
    {id: 'H5-16a', tu: 'phòng khi hôm sớm', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 570, 1.16)}><N ai="vo-cong" bc="gian-xao" x={1150} y={950} huong="trai" tay={{dang: 'mo', dy: -60, dong: 'phay'}} /><N ai="tu-truc-quan" bc="khoc" x={690} y={955} doi={[['cũng là thấy', {bc: 'ngac-nhien'}]]} /></Canh>},
    {id: 'H5-16b', tu: 'thấy Tử Trực cũng', hinh: (
      <Giay><N ai="tu-truc-quan" bc="buon" x={560} y={930} /><N ai="van-tien" x={1360} y={930} huong="trai" mo={0.45} /><ChuTo chu="=" x={960} y={600} co={260} luc={0.5} /><ChuTo chu="?" x={960} y={300} co={200} luc="tôi đọc tới" /></Giay>)},
    {id: 'H5-16c', tu: 'Tử Trực đáp từng', vao: 'cat', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 610, 1.6)}><N ai="tu-truc-quan" bc="buon" x={960} y={960} doi={[['đáp từng tiếng', {bc: 'gian'}]]} /></Canh>},
    {id: 'H5-17a', tu: 'nói sao chẳng biết', vao: 'cat', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 570, 1.18)}><N ai="tu-truc-quan" bc="gian" x={680} y={960} tay={{dang: 'chi', dy: -70, dong: 'phay'}} /><N ai="vo-cong" bc="so" x={1200} y={950} huong="trai" /></Canh>},
    {id: 'H5-17b', tu: 'nói thế mà không', hinh: <Canh nen="nha-vo_ngay" may={vao(1040, 620, 1.55)}><N ai="vo-cong" bc="so" x={1060} y={950} huong="trai" doi={[[0.4, {nghieng: -12}]]} /></Canh>},
    {id: 'H5-18a', tu: 'đúng lúc ấy Thể', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="tu-truc-quan" bc="gian" x={630} y={950} /><N ai="vo-cong" bc="so" x={1480} y={930} huong="trai" /><N ai="the-loan" bc="vui" x={1130} y={945} huong="trai" vao="phai" luc={0.2} tay={{dang: 'mo', luc: 'trách yêu', dy: -60}} /></Canh>)},
    {id: 'H5-18b', tu: 'mồ chồng ngọn cỏ', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 560, 1.08)}><N ai="tu-truc-quan" bc="gian" x={480} y={960} /><N ai="the-loan" bc="so" x={850} y={955} huong="trai" /><Nho nen="mo-hoang_ngay" x={1420} y={650} r={300} z={0.95} tam={[560, 700]} luc={0.4} /></Canh>)},
    {id: 'H5-18c', tu: 'mồ chồng cỏ còn', vao: 'cat', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 620, 1.6)}><N ai="the-loan" bc="vui" x={960} y={950} huong="trai" doi={[[0.8, {bc: 'bt'}], ['lòng nào mà', {bc: 'so'}]]} /></Canh>},
    {id: 'H5-18d', tu: 'rồi anh gạt nước', hinh: <Canh nen="nha-vo_ngay" may={T}><N ai="the-loan" bc="so" x={1200} y={945} huong="trai" /><N ai="tu-truc-quan" bc="khoc" x={720} y={950} huong="trai" doi={[['bỏ đi', {x: 200, giay: 1.4}]]} /></Canh>},
    {id: 'H5-19', tu: 'Võ công vừa nhục', vao: 'den', hinh: (
      <Canh nen="nha-vo_dem" may={vao(960, 590, 1.12)}><D ten="giuong" x={860} y={960} co={0.8} /><N ai="vo-cong" bc="so" x={1060} y={735} nghieng={-88} co={0.58} khongBong /><N ai="quynh-trang" bc="khoc" x={1430} y={950} huong="trai" /><OGiay chu="năm ngày bệnh" x={640} y={200} rong={420} luc="năm ngày bằng" xoay={-2} /><OGiay chu="năm ngày trong hang" x={1240} y={200} rong={480} luc="đúng số ngày" xoay={2} /></Canh>)},
    {id: 'H5-20', tu: 'còn Tử Trực vừa', vao: 'den', hinh: <Canh nen="duong-lang_chieu" may={vao(960, 570, 1.18)}><N ai="tu-truc-quan" bc="khoc" x={760} y={950} doi={[[0, {x: 1000, giay: 6}]]} /><Hat loai="la-phong" so={10} /></Canh>},
    {id: 'H5-21', lang: 12, nhac: 'nhac-lang-1', hinh: <Canh nen="duong-lang_chieu" may={lui(960, 540, 1.05)}><N ai="tu-truc-quan" bc="buon" x={1010} y={890} co={0.74} doi={[[0, {x: 975, y: 560, co: 0.13, giay: 14}]]} /><Hat loai="la-phong" so={18} /></Canh>},
  ],
};

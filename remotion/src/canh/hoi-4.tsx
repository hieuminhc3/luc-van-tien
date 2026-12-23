// Hồi 4: Chiếc thuyền đêm.
import {Canh, D, Giay, GhiChu, GonSong, Hat, LapLanh, LopPhu, MatBan, N, Ngua, OGiay, PhongKe, QuangDen, Suong, Tieng, VienToi, type Hoi} from './chung';
import {cam, GAY_MU, lia, lui, Mua, Nho, Thuyen, vao} from './ghep';

const T = vao(960, 600, 1.2);
const NUOC = <LapLanh x={1530} y={760} w={420} h={420} so={30} />;
export const HOI_4: Hoi = {
  ma: 'H4', so: 'Hồi bốn', ten: 'Chiếc thuyền đêm', giong: ['06_hoi-4_chiec-thuyen-dem'], dau: 3.2, the: true,
  canh: [
    {id: 'H4-01a', tu: 'mưa thì dầm mưa', hinh: (
      <Canh nen="duong-nui_u-am" may={lia(880, 1040, 590, 1.16)} phu={<Mua />}><N ai="van-tien-mu" bc="buon" x={520} y={945} tay={GAY_MU} doi={[[0, {x: 840, giay: 7}]]} /><N ai="tieu-dong" bc="buon" x={860} y={960} co={0.78} doi={[[0, {x: 1180, giay: 7}]]} /></Canh>)},
    {id: 'H4-01b', tu: 'xiết bao ăn tuyết', hinh: (
      <Canh nen="duong-nui_u-am" may={vao(960, 600, 1.14)} phu={<Mua manh={0.35} />}><N ai="van-tien-mu" bc="buon" x={870} y={950} nghieng={9} /><N ai="tieu-dong" bc="buon" x={1110} y={960} co={0.78} huong="trai" nghieng={-10} /><Suong manh={0.45} /></Canh>)},
    {id: 'H4-02a', tu: 'tới đất Đại Đề', vao: 'den', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 580, 1.12)}><N ai="van-tien-mu" x={420} y={950} tay={GAY_MU} /><N ai="tieu-dong" x={690} y={960} co={0.78} />{([['si-tu', 2000, 1250, 0.8], ['hoc-tro', 2200, 1480, 0.84], ['si-tu-2', 2350, 1680, 0.8]] as const).map(([a, x, t, c]) => <N key={a} ai={a} bc="vui" x={x} y={910} co={c} huong="trai" doi={[[0, {x: t, giay: 4.5}]]} />)}</Canh>)},
    {id: 'H4-02b', tu: 'trong đám ấy có', vao: 'cat', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(1000, 610, 1.4)}><N ai="hoc-tro" x={1330} y={880} co={0.8} huong="trai" nhoe={2} /><N ai="si-tu" x={690} y={880} co={0.8} nhoe={2} /><N ai="trinh-ham" bongDen x={1010} y={955} huong="trai" /></Canh>)},
    {id: 'H4-02c', tu: 'Trịnh Hâm Hắn', vao: 'cat', hinh: <Canh nen="duong-lang_chieu" may={vao(1000, 640, 1.8)}><N ai="trinh-ham" bc="ngac-nhien" x={1000} y={955} huong="trai" /></Canh>},
    {id: 'H4-02d', tu: 'hắn đã đỗ cử', hinh: (
      <Giay><N ai="trinh-ham" bc="vui" x={420} y={930} co={0.9} /><N ai="bui-kiem" bc="vui" x={960} y={930} co={0.9} vao="hien" luc="Bùi Kiệm cũng" /><N ai="tu-truc-quan" bc="bt" x={1500} y={930} co={0.98} huong="trai" vao="hien" luc="Tử Trực còn" /><OGiay chu="cử nhân" x={420} y={250} rong={260} luc="đỗ cử nhân" xoay={-2} /><OGiay chu="cũng đỗ" x={960} y={250} rong={260} luc="Kiệm cũng đỗ" xoay={2} /><OGiay chu="đỗ cao hơn" x={1500} y={190} rong={300} luc="đỗ cao hơn" xoay={-1} /></Giay>)},
    {id: 'H4-02e', tu: 'còn người đáng ra', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 620, 1.4)}><N ai="van-tien-mu" bc="buon" x={860} y={1000} catY={965} khongBong /><N ai="tieu-dong" bc="buon" x={1180} y={960} co={0.78} huong="trai" /><Hat loai="la-phong" so={8} /></Canh>)},

    {id: 'H4-03a', tu: 'nếu ganh tài thì', hinh: <Canh nen="duong-lang_chieu" may={vao(960, 600, 1.3)}><N ai="trinh-ham" x={1210} y={945} huong="trai" /><N ai="van-tien-mu" bc="buon" x={700} y={950} /></Canh>},
    {id: 'H4-03b', tu: 'chàng mừng như gặp', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(920, 610, 1.35)}><N ai="van-tien-mu" bc="vui" x={760} y={950} tay={{dang: 'mo', luc: 'nhờ bạn giúp', dy: -60}} /><N ai="trinh-ham" bc="vui" x={1200} y={945} huong="trai" /><N ai="tieu-dong" bc="vui" x={460} y={960} co={0.78} /></Canh>)},
    {id: 'H4-03c', tu: 'đương cơn hoạn nạn', hinh: (
      <Canh nen="duong-lang_chieu" may={vao(960, 570, 1.16)}><N ai="van-tien-mu" bc="vui" x={690} y={955} /><N ai="trinh-ham" bc="vui" x={1110} y={950} huong="trai" nghieng={-8} doi={[['sao đành', {huong: 'phai', bc: 'gian-xao', nghieng: 0}]]} /></Canh>)},
    {id: 'H4-03d', tu: 'người lành sao nỡ', hinh: <Canh nen="duong-lang_chieu" may={vao(960, 630, 1.6)}><N ai="van-tien-mu" bc="vui" x={960} y={950} /></Canh>},
    {id: 'H4-03e', tu: 'hắn bảo Vân Tiên', hinh: (
      <Canh nen="duong-lang_chieu" may={T}><N ai="van-tien-mu" x={520} y={990} catY={955} khongBong /><N ai="tieu-dong" bc="vui" x={1260} y={960} co={0.78} ra={['phai', 'vào rừng tìm']} /><N ai="trinh-ham" bc="vui" x={960} y={945} huong="trai" doi={[['cùng tiểu đồng', {huong: 'phai', bc: 'gian-xao'}], ['vào rừng tìm', {x: 1300, giay: 2.6}]]} /></Canh>)},
    {id: 'H4-04a', tu: 'chú bé mừng quá', vao: 'cat', hinh: (
      <Canh nen="rung_dem" may={lia(900, 1040, 600, 1.18)}><N ai="tieu-dong" bc="vui" x={760} y={945} co={0.78} doi={[[0, {x: 1330, giay: 2.4}]]} /><N ai="trinh-ham" bc="gian-xao" x={360} y={945} doi={[[0, {x: 830, giay: 2.6}]]} tay={cam('day-troi', 1, 0)} /></Canh>)},
    {id: 'H4-04b', tu: 'Trịnh Hâm trong dạ', hinh: (
      <Canh nen="rung_dem" may={vao(960, 580, 1.2)}><N ai="tieu-dong" bc="vui" x={1360} y={890} co={0.66} nhoe={1} /><N ai="trinh-ham" bc="gian-xao" x={860} y={965} tay={cam('day-troi', 1.1, -10)} /><VienToi manh={0.7} /></Canh>)},
    {id: 'H4-04c', tu: 'bắt người đồng tử', vao: 'cat', hinh: (
      <Canh nen="rung_dem" may={vao(960, 580, 1.16)}><svg viewBox="0 0 400 1100" style={{position: 'absolute', left: 1000, top: -60, width: 380, height: 1040}}><path d="M120 0 Q140 500 90 1000 Q60 1060 10 1090 L390 1090 Q330 1060 300 1000 Q260 500 290 0Z" fill="#3A3140" stroke="#1C1210" strokeWidth={8} /><path d="M170 100 Q190 400 160 800 M240 200 Q225 500 250 900" stroke="#1C1210" strokeWidth={5} fill="none" opacity={0.5} /></svg>
        <N ai="tieu-dong" bc="so" x={1190} y={955} co={0.82} huong="trai" phu={<LopPhu ten="day-troi-quan-nguoi" luc={0.3} />} /><N ai="trinh-ham" bc="gian-xao" x={700} y={950} doi={[['trói vào gốc', {huong: 'trai'}]]} /></Canh>)},
    {id: 'H4-04d', tu: 'trước cho hùm cọp', hinh: (
      <Canh nen="rung_dem" loc="toi" may={vao(960, 570, 1.12)}><N ai="tieu-dong" bc="khoc" x={1420} y={890} co={0.64} huong="trai" phu={<LopPhu ten="day-troi-quan-nguoi" />} /><N ai="trinh-ham" bc="gian-xao" x={760} y={970} huong="trai" co={1.05} doi={[['hại Tiên phải', {x: 560, giay: 3}]]} /></Canh>)},
    {id: 'H4-05a', tu: 'hắn trói chú bé', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={vao(1000, 620, 1.4)}><N ai="tieu-dong" bc="khoc" x={1000} y={945} co={0.82} phu={<LopPhu ten="day-troi-quan-nguoi" />} /><VienToi manh={0.7} /></Canh>)},
    {id: 'H4-05b', tu: 'rồi hắn trở ra', am: ['de-dem'], hinh: (
      <Canh nen="duong-lang_dem" may={T}><N ai="van-tien-mu" bc="ngac-nhien" x={650} y={990} catY={955} khongBong doi={[['cọp vồ mất', {bc: 'so'}]]} /><N ai="trinh-ham" bc="buon" x={1200} y={945} huong="trai" vao="phai" luc={0} /></Canh>)},
    {id: 'H4-05c', tu: 'Vân Tiên lăn ra', vao: 'cat', am: ['de-dem'], hinh: (
      <Canh nen="duong-lang_dem" may={vao(960, 700, 1.4)}><N ai="van-tien-mu" bc="khoc" x={860} y={900} nghieng={-76} khongBong tay={{dang: 'mo', dong: 'phay', dy: -80}} /><D ten="gay" x={1330} y={900} co={0.8} xoay={78} giua /></Canh>)},
    {id: 'H4-05d', tu: 'bấy lâu đất khách', am: ['de-dem'], hinh: (
      <Canh nen="duong-lang_dem" may={vao(960, 560, 1.06)}><N ai="van-tien-mu" bc="khoc" x={540} y={985} catY={950} khongBong /><Nho nen="duong-lang_ngay" x={1290} y={640} r={310} z={0.78} luc="một thầy một"><N ai="van-tien-mu" x={830} y={945} tay={GAY_MU} /><N ai="tieu-dong" x={1150} y={955} co={0.78} /></Nho></Canh>)},
    {id: 'H4-05e', tu: 'nay đà hai ngả', am: ['de-dem'], hinh: <Canh nen="duong-lang_dem" may={lui(960, 570, 1.1)}><N ai="van-tien-mu" bc="khoc" x={960} y={985} catY={950} khongBong /><Suong mau="190,205,240" manh={0.3} /></Canh>},
    {id: 'H4-05f', tu: 'một thầy một tớ nuôi', am: ['de-dem'], hinh: <Canh nen="duong-lang_dem" may={vao(960, 640, 1.6)}><N ai="van-tien-mu" bc="khoc" x={960} y={960} /></Canh>},
    {id: 'H4-05g', tu: 'Trịnh Hâm đứng đó', am: ['de-dem'], hinh: (
      <Canh nen="duong-lang_dem" may={vao(960, 600, 1.28)}><N ai="van-tien-mu" bc="buon" x={720} y={950} tay={{...GAY_MU, luc: 'tôi đưa anh'}} /><N ai="trinh-ham" bc="vui" x={1170} y={945} huong="trai" tay={{dang: 'mo', luc: 0.4, dy: -60}} doi={[['về tận Đông', {bc: 'gian-xao'}]]} /></Canh>)},
    {id: 'H4-06', tu: 'và người mù bước', vao: 'cat', hinh: (
      <Canh nen="ben-song_dem" may={vao(960, 600, 1.14)}><Thuyen x={1290} y={745} co={0.56} nguoi={[{ai: 'van-tien-mu', bc: 'bt', o: -0.33, co: 0.8}]} /><N ai="trinh-ham" bc="gian-xao" x={800} y={860} co={0.72} tay={{dang: 'mo', dy: -40}} /></Canh>)},

    {id: 'H4-07a', tu: 'đêm khuya lặng lẽ', am: ['nuoc-chay'], tho: {x: 760}, hinh: (
      <Canh nen="giua-song_dem" may={vao(960, 545, 1.03)}>{NUOC}<Thuyen x={900} y={860} co={0.4} nguoi={[{ai: 'trinh-ham', bc: 'bt', o: 0.17, co: 0.72}, {ai: 'van-tien-mu', bc: 'bt', o: 0.35, co: 0.72}]} /></Canh>)},
    {id: 'H4-07b', tu: 'nghinh ngang sao mọc', am: ['nuoc-chay'], tho: {x: 760}, hinh: (
      <Canh nen="giua-song_dem" may={vao(960, 600, 1.12)}>{NUOC}<Thuyen x={880} y={890} co={0.56} nguoi={[{ai: 'trinh-ham', bc: 'gian-xao', o: 0.17, co: 0.72}, {ai: 'van-tien-mu', bc: 'bt', o: 0.35, co: 0.72}]} /><Suong mau="190,205,240" manh={0.6} /></Canh>)},
    {id: 'H4-07c', tu: 'Trịnh Hâm khi ấy', vao: 'cat', tho: {x: 760}, hinh: (
      <Canh nen="giua-song_dem" may={lui(960, 560, 1.05)}>{NUOC}<Thuyen x={880} y={880} co={0.5} nguoi={[{ai: 'trinh-ham', bc: 'gian-xao', o: 0.17, co: 0.72, doi: [['xô ngay', {nghieng: 12, giay: 0.3}]]}, {ai: 'van-tien-mu', bc: 'bt', o: 0.35, co: 0.72, ra: ['mo', 'xô ngay']}]} />
        <N ai="van-tien-mu" bc="so" x={1100} y={845} co={0.36} khongBong vao="hien" luc="xô ngay" doi={[['bị gã xô ngay', {nghieng: 75, x: 1230, y: 930, giay: 0.8}]]} catY={900} ra={['mo', 'xuống vời']} /><GonSong x={1250} y={905} luc="xuống vời" r={260} /></Canh>)},
    {id: 'H4-07d', tu: 'đêm lặng như tờ', hinh: (
      <Canh nen="giua-song_dem" may={lui(960, 545, 1.02)}>{NUOC}<Thuyen x={760} y={840} co={0.34} nguoi={[{ai: 'trinh-ham', bc: 'bt', o: 0.18, co: 0.72}]} /><GonSong x={1180} y={900} luc={0} r={320} /><Suong mau="190,205,240" manh={0.65} /></Canh>)},
    {id: 'H4-08a', tu: 'tôi đọc đi đọc', hinh: <Canh nen="giua-song_dem" may={vao(1100, 700, 1.3)}>{NUOC}<GonSong x={1100} y={860} luc={0} r={280} /><Suong mau="190,205,240" manh={0.5} /></Canh>},
    {id: 'H4-08b', tu: 'xô bạn xuống rồi', vao: 'cat', hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(1000, 600, 1.2)}><N ai="trinh-ham" bc="khoc" x={1100} y={945} huong="trai" tay={{dang: 'mo', dong: 'phay', dy: -150}} /><N ai="nguoi-thuyen" bc="so" x={600} y={935} vao="trai" luc="cả thuyền thức" /><D ten="duoc" x={350} y={900} co={1} luc="cả thuyền thức" /><QuangDen x={350} y={620} r={360} manh={0.5} /></Canh>)},
    {id: 'H4-08c', tu: 'ai nấy đều thương', hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(960, 600, 1.24)}><N ai="nguoi-thuyen" bc="buon" x={620} y={940} /><N ai="gia-nhan" bc="buon" x={360} y={930} co={0.92} /><N ai="trinh-ham" bc="khoc" x={1160} y={945} huong="trai" doi={[['làm bộ thương', {huong: 'phai', bc: 'gian-xao'}]]} /></Canh>)},
    {id: 'H4-08d', tu: 'giọt nước mắt hôm', vao: 'cat', hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(960, 560, 1.1)}><N ai="trinh-ham" bc="khoc" x={560} y={1000} co={1.25} /><Nho nen="duong-lang_chieu" x={1340} y={520} r={330} z={1.3} tam={[960, 690]} luc={0.3}><N ai="trinh-ham" bc="khoc" x={960} y={950} huong="trai" /></Nho></Canh>)},
    {id: 'H4-09a', tu: 'vì sao hắn làm', hinh: <PhongKe may={vao(985, 535, 1.2)} tenSach="Lục Vân Tiên" />},
    {id: 'H4-09b', tu: 'chẳng còn tranh gì', hinh: (
      <Giay dem><N ai="van-tien-mu" bc="buon" x={520} y={940} mo={0.75} /><N ai="trinh-ham" bc="gian-xao" x={1400} y={940} huong="trai" /><OGiay chu="ganh tài?" x={960} y={360} rong={330} co={56} luc="lòng ganh ở" ra="đâu còn cớ" /></Giay>)},
    {id: 'H4-09c', tu: 'vậy mà hắn vẫn', hinh: <PhongKe may={vao(985, 520, 1.42)} tenSach="Lục Vân Tiên" />},
    {id: 'H4-09d', tu: 'nhưng Vân Tiên không', vao: 'den', them: 0.8, hinh: <Canh nen="giua-song_dem" may={vao(960, 690, 1.28)}>{NUOC}<GonSong x={960} y={840} luc="không chết" r={380} /></Canh>},
    {id: 'H4-10a', tu: 'dưới dòng nước có', am: ['nuoc-chay'], hinh: (
      <Canh nen="day-nuoc_dem" may={vao(960, 560, 1.06)}><D ten="giao-long_boi" x={960} y={960} co={0.95} noi={10} di={{luc: 0, y: 760, giay: 4}} /><N ai="van-tien-mu" bc="bt" x={760} y={640} nghieng={-82} co={0.66} khongBong doi={[[0, {y: 440, giay: 4}]]} /></Canh>)},
    {id: 'H4-10b', tu: 'sáng ra một ông', hinh: (
      <Canh nen="bai-vang_binh-minh" may={vao(960, 600, 1.14)}><D ten="thuyen-chai" x={1500} y={760} co={0.6} /><N ai="van-tien-mu" bc="bt" x={660} y={900} nghieng={-84} co={0.86} khongBong /><N ai="ong-chai" bc="ngac-nhien" x={1560} y={900} huong="trai" doi={[[0.2, {x: 1130, giay: 1.4}]]} the="Ông chài" theLuc="một ông chài" /></Canh>)},

    {id: 'H4-11a', tu: 'hối con vầy lửa', am: ['lua-chay'], hinh: (
      <Canh nen="nha-chai_ngay" may={vao(960, 580, 1.16)}><N ai="ong-chai" x={560} y={945} tay={{dang: 'chi', dy: -40}} /><N ai="con-chai" x={1290} y={950} co={0.86} huong="trai" /><Hat loai="tan-lua" so={8} /><QuangDen x={960} y={650} r={340} manh={0.5} /></Canh>)},
    {id: 'H4-11b', tu: 'ông hơ bụng dạ', vao: 'cat', am: ['lua-chay'], hinh: (
      <Canh nen="nha-chai_ngay" may={vao(960, 620, 1.18)}><N ai="ong-chai" x={1190} y={870} huong="trai" co={0.94} tay={{dang: 'mo', dy: 60, dong: 'phay'}} /><N ai="ba-chai" x={470} y={890} co={0.94} vao="hien" luc="mụ hơ mặt" tay={{dang: 'mo', dy: 30, dong: 'phay'}} /><N ai="van-tien-mu" x={960} y={950} nghieng={-86} co={0.86} khongBong /><QuangDen x={960} y={650} r={340} manh={0.5} /></Canh>)},
    {id: 'H4-11c', tu: 'hai câu này tôi', am: ['lua-chay'], hinh: (
      <Canh nen="nha-chai_ngay" may={lui(960, 600, 1.12)}><N ai="ba-chai" bc="buon" x={470} y={890} co={0.94} /><N ai="ong-chai" x={1190} y={880} co={0.94} huong="trai" /><N ai="con-chai" x={1450} y={930} co={0.84} huong="trai" /><N ai="van-tien-mu" x={940} y={955} nghieng={-86} co={0.86} khongBong /><QuangDen x={960} y={650} r={340} manh={0.5} /></Canh>)},
    {id: 'H4-11d', tu: 'ông hối con nhóm', vao: 'cat', am: ['lua-chay'], hinh: <Canh nen="nha-chai_ngay" may={vao(1010, 580, 1.6)}><N ai="con-chai" x={1210} y={790} co={0.74} huong="trai" tay={{dang: 'mo', dy: 0}} /><Hat loai="tan-lua" so={10} /><QuangDen x={960} y={650} r={340} manh={0.55} /></Canh>},
    {id: 'H4-11e', tu: 'cả nhà nghèo xúm', am: ['lua-chay'], hinh: (
      <Canh nen="nha-chai_ngay" may={vao(960, 610, 1.24)}><N ai="ba-chai" x={520} y={900} co={0.94} /><N ai="ong-chai" x={1230} y={890} co={0.94} huong="trai" /><N ai="con-chai" x={1480} y={930} co={0.84} huong="trai" /><N ai="van-tien-mu" x={880} y={960} nghieng={-86} co={0.86} khongBong doi={[['cứu cho sống', {nghieng: 0, y: 950, giay: 1.2}]]} /></Canh>)},
    {id: 'H4-12a', tu: 'tỉnh lại Vân Tiên', hinh: (
      <Canh nen="nha-chai_ngay" may={T}><N ai="van-tien-mu" bc="buon" x={660} y={945} /><N ai="ong-chai" x={1240} y={940} huong="trai" doi={[['thôi ở lại', {bc: 'vui'}]]} /><D ten="mam-chao" x={950} y={965} co={0.95} luc="sớm hôm rau" /></Canh>)},
    {id: 'H4-12b', tu: 'chàng ngại ông lấy', hinh: <Canh nen="nha-chai_ngay" may={vao(940, 610, 1.42)}><N ai="van-tien-mu" bc="buon" x={800} y={945} tay={{dang: 'mo', dy: -40, dong: 'phay'}} /><N ai="ong-chai" x={1240} y={940} huong="trai" doi={[['ông cười', {bc: 'vui'}]]} /></Canh>},
    {id: 'H4-12c', tu: 'ngư rằng lòng lão', hinh: <Canh nen="nha-chai_ngay" may={vao(960, 570, 1.18)}><N ai="ong-chai" bc="vui" x={1120} y={950} huong="trai" tay={{dang: 'mo', dy: -70, dong: 'phay'}} /><N ai="van-tien-mu" x={680} y={955} doi={[['há chờ trả', {bc: 'vui'}]]} /></Canh>},
    {id: 'H4-12d', tu: 'nước trong rửa ruột', hinh: (
      <Canh nen="giua-song_ngay" may={vao(960, 560, 1.06)}><LapLanh x={960} y={820} w={1500} h={280} so={46} /><Thuyen ten="thuyen-chai" x={960} y={870} co={0.72} nguoi={[{ai: 'ong-chai', bc: 'vui', o: -0.24, co: 0.9}]} /></Canh>)},
    {id: 'H4-12e', tu: 'lòng đã rửa bằng', hinh: (
      <Giay><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d="M160 840 Q400 760 640 840 T1120 840 T1760 840 V950 H160Z" fill="#9CC3C6" opacity={0.75} /></svg><N ai="ong-chai" bc="vui" x={960} y={900} co={0.96} /><OGiay chu="danh" x={430} y={420} rong={230} co={60} luc={0.6} ra="không dính vào" xoay={-5} /><OGiay chu="lợi" x={1490} y={420} rong={230} co={60} luc={0.9} ra="không dính vào" xoay={5} /></Giay>)},
    {id: 'H4-12f', tu: 'rồi ông kể đời', hinh: (
      <Canh nen="nha-chai_ngay" may={vao(960, 600, 1.2)}><D ten="luoi-danh-ca_phoi" x={1590} y={900} co={0.8} /><N ai="ong-chai" bc="vui" x={1180} y={940} huong="trai" tay={{dang: 'chi', luc: 'khỏe thì quăng', dy: -140, dong: 'phay'}} /><N ai="van-tien-mu" bc="vui" x={640} y={945} tay={cam('chen-tra', 1.6, -115)} /></Canh>)},
    {id: 'H4-13', tu: 'thuyền nan một chiếc', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_ngay" may={lui(960, 545, 1.02)}><LapLanh x={960} y={800} w={1700} h={320} so={40} /><Thuyen ten="thuyen-chai" x={760} y={820} co={0.36} nguoi={[{ai: 'ong-chai', bc: 'vui', o: -0.24, co: 0.9}]} di={{dx: 260, giay: 8}} /></Canh>)},
    {id: 'H4-14a', tu: 'còn tiểu đồng thì', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={vao(960, 600, 1.24)}><N ai="tieu-dong" bc="khoc" x={960} y={945} co={0.86} phu={<LopPhu ten="day-troi-quan-nguoi" />} doi={[['ngủ thiếp đi', {bc: 'bt', nghieng: 9}]]} ngu="ngủ thiếp đi" /><VienToi manh={0.6} /></Canh>)},
    {id: 'H4-14b', tu: 'cọp tới thật', vao: 'cat', am: ['de-dem'], hinh: (
      <Canh nen="rung_dem" may={vao(960, 590, 1.1)}><N ai="tieu-dong" bc="so" x={1370} y={950} co={0.8} huong="trai" phu={<LopPhu ten="day-troi-quan-nguoi" />} doi={[['không ăn chú', {bc: 'ngac-nhien'}]]} /><D ten="cop_gam" x={560} y={960} co={0.95} kieu="trai" luc={0.05} ra="không ăn chú" /><D ten="cop_dung" x={620} y={960} co={0.95} luc="không ăn chú" /></Canh>)},
    {id: 'H4-14c', tu: 'nó cắn đứt dây', hinh: (
      <Canh nen="rung_dem" may={lia(900, 1050, 590, 1.12)}><Ngua ngua="cop" ai="tieu-dong" bc="ngac-nhien" x={560} y={955} co={0.86} di={{luc: 0.2, toi: 1360, giay: 4.5}} /></Canh>)},
    {id: 'H4-14d', tu: 'cọp thì cứu người', hinh: (
      <Giay><D ten="cop_dung" x={520} y={900} co={0.85} /><N ai="tieu-dong" bc="vui" x={850} y={905} co={0.7} huong="trai" /><N ai="trinh-ham" bc="gian-xao" x={1420} y={920} huong="trai" vao="hien" luc="còn người thì" /><GhiChu chu="cứu người" x={620} y={270} co={50} luc="cứu người" /><GhiChu chu="đem người cho cọp" x={1420} y={270} co={50} luc="đem người cho" /></Giay>)},
    {id: 'H4-15a', tu: 'chú chạy đi tìm', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(1000, 600, 1.2)}><N ai="tieu-dong" bc="so" x={1000} y={955} co={0.8} vao="trai" luc={0} doi={[['làng vừa chôn', {bc: 'khoc', huong: 'trai'}]]} /><N ai="ba-hang" bc="buon" x={1420} y={940} huong="trai" tay={{dang: 'chi', luc: 'làng vừa chôn', dy: -60}} /></Canh>)},
    {id: 'H4-15b', tu: 'chú chạy ra thấy', hinh: (
      <Canh nen="mo-hoang_ngay" may={vao(760, 620, 1.3)}><N ai="tieu-dong" bc="khoc" x={1300} y={955} co={0.8} huong="trai" doi={[[0, {x: 860, giay: 1.8}]]} /></Canh>)},
    {id: 'H4-15c', tu: 'người nằm dưới đó', hinh: (
      <Giay><N ai="dan-lang" bongDen mo={0.6} x={700} y={940} /><N ai="van-tien-mu" bc="vui" x={1290} y={940} vao="hien" luc="người xa lạ" /><OGiay chu="không phải Vân Tiên" x={700} y={260} rong={520} co={50} luc="người xa lạ" xoay={-2} /><OGiay chu="còn sống" x={1290} y={260} rong={300} co={50} luc="nhưng chú không" xoay={2} /></Giay>)},
    {id: 'H4-15d', tu: 'chú nằm lăn bên', vao: 'cat', hinh: <Canh nen="mo-hoang_ngay" may={vao(700, 700, 1.45)}><N ai="tieu-dong" bc="khoc" x={830} y={900} co={0.8} nghieng={-72} khongBong /></Canh>},
    {id: 'H4-16a', tu: 'rồi chú che một', vao: 'den', hinh: (
      <Canh nen="mo-hoang_hoang-hon" may={vao(960, 580, 1.1)}><D ten="leu" x={1240} y={930} co={0.62} /><N ai="tieu-dong-rach" bc="buon" x={850} y={960} co={0.78} huong="trai" tay={cam('chen-com', 1.3, -70, {luc: 'tối về cúng'})} /><D ten="nen-huong" x={620} y={950} co={0.8} /></Canh>)},
    {id: 'H4-16b', tu: 'dốc lòng trả nợ', hinh: (
      <Canh nen="mo-hoang_hoang-hon" may={vao(860, 600, 1.2)}><D ten="nen-huong" x={650} y={950} co={0.9} /><D ten="chen-com" x={760} y={960} co={0.9} /><N ai="tieu-dong-rach" bc="buon" x={990} y={960} co={0.8} huong="trai" doi={[[1, {nghieng: -20, giay: 1}], ['sống mà trọn', {nghieng: 0, giay: 0.8}]]} /></Canh>)},
    {id: 'H4-16c', tu: 'chủ đã chết chẳng', hinh: <Canh nen="mo-hoang_hoang-hon" may={lui(960, 560, 1.05)}><D ten="leu" x={1240} y={930} co={0.62} /><N ai="tieu-dong-rach" x={840} y={965} co={0.7} huong="trai" /><D ten="nen-huong" x={650} y={950} co={0.8} /><Hat loai="la-phong" so={10} /></Canh>},
    {id: 'H4-17a', tu: 'về phần Vân Tiên', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_ngay" may={vao(960, 590, 1.1)}><Thuyen ten="thuyen-chai" x={760} y={930} co={1.05} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.92, huong: 'trai'}, {ai: 'ong-chai', bc: 'bt', o: -0.24, co: 0.92}]} />
        <Nho nen="san-nha-vo_ngay" x={1500} y={440} r={270} z={0.85} luc="nhà họ Võ"><N ai="the-loan" bc="vui" x={960} y={930} huong="trai" /></Nho></Canh>)},
    {id: 'H4-17b', tu: 'lúc hoạn nạn vợ', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_ngay" may={vao(1010, 630, 1.4)}><Thuyen ten="thuyen-chai" x={940} y={950} co={1.05} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.92, huong: 'trai'}, {ai: 'ong-chai', bc: 'bt', o: -0.24, co: 0.92}]} /></Canh>)},
    {id: 'H4-17c', tu: 'ông chài im lặng', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_ngay" may={vao(740, 640, 1.65)}><Thuyen ten="thuyen-chai" x={940} y={950} co={1.05} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.92, huong: 'trai'}, {ai: 'ong-chai', bc: 'bt', o: -0.24, co: 0.92, doi: [['ông can', {bc: 'buon'}]]}]} /></Canh>)},
    {id: 'H4-18a', tu: 'mấy ai hay nghĩ', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_chieu" may={vao(960, 570, 1.12)}><Thuyen ten="thuyen-chai" x={960} y={950} co={1.05} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.92, huong: 'trai'}, {ai: 'ong-chai', bc: 'buon', o: -0.24, co: 0.92}]} /></Canh>)},
    {id: 'H4-18b', tu: 'lúc giàu sang mấy', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_chieu" may={lui(960, 590, 1.12)}><Thuyen ten="thuyen-chai" x={760} y={930} co={0.85} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.9}, {ai: 'ong-chai', bc: 'buon', o: -0.24, co: 0.9}]} di={{luc: 'ông chài đành', dx: 260, giay: 5}} /></Canh>)},
    {id: 'H4-19', lang: 12, nhac: 'nhac-lang-1', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_chieu" may={vao(1000, 560, 1.05)}><Thuyen ten="thuyen-chai" x={620} y={900} co={0.6} nguoi={[{ai: 'van-tien-mu', bc: 'vui', o: 0.22, co: 0.9}, {ai: 'ong-chai', bc: 'buon', o: -0.24, co: 0.9}]} di={{dx: 640, dy: -170, giay: 13, co: 0.45}} /><Suong manh={0.3} y={520} /></Canh>)},
  ],
};
void [MatBan, Tieng];

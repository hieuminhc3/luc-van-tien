// Hồi 6: Người ôm bức tượng.
import {Canh, ChuTo, D, Giay, GhiChu, GonSong, Hat, LapLanh, MatBan, N, Ngua, OGiay, PhongKe, QuangDen, Suong, Tieng, VienToi, type Hoi} from './chung';
import {cam, lui, Nho, Rung, VK, vao} from './ghep';

const T = vao(960, 600, 1.2);
const TRANH = cam('buc-tuong_moi', 1, -30, {dy: -40});
export const HOI_6: Hoi = {
  ma: 'H6', so: 'Hồi sáu', ten: 'Người ôm bức tượng', giong: ['08_hoi-6_nguoi-om-buc-tuong'], dau: 3.2, the: true,
  canh: [
    {id: 'H6-01a', tu: 'bây giờ ta quay', hinh: (
      <Giay><Nho that nen="khue-phong_dem" x={960} y={550} r={400} z={0.9} luc={0.1}><N ai="nguyet-nga" x={960} y={940} tay={cam('tram', 1.2, -120)} /></Nho></Giay>)},
    {id: 'H6-01b', tu: 'Kiều công cha của', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="kieu-cong" bc="vui" x={960} y={935} the="Kiều công" theLuc={0.3} /><N ai="linh" x={430} y={920} co={0.9} /><N ai="linh" x={1490} y={920} co={0.9} huong="trai" /><GhiChu chu="Đông Thành" x={960} y={1000} luc="Đông Thành" /></Canh>)},
    {id: 'H6-01c', tu: 'việc đầu tiên ông', hinh: (
      <Canh nen="cong-nha-luc_ngay" may={T}><N ai="linh" x={560} y={945} doi={[[0, {x: 820, giay: 3}]]} tay={cam('la-thu', 1.4, -30)} /></Canh>)},
    {id: 'H6-01d', tu: 'cha của Vân Tiên', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="kieu-cong" bc="vui" x={1240} y={935} huong="trai" tay={{dang: 'mo', luc: 0.3, dy: -50}} /><N ai="luc-ong" bc="buon" x={680} y={945} vao="trai" luc={0} doi={[['ông bật khóc', {bc: 'khoc'}]]} /></Canh>)},
    {id: 'H6-01e', tu: 'ông nói nghe người', vao: 'cat', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 610, 1.42)}><N ai="luc-ong" bc="khoc" x={760} y={950} /><N ai="kieu-cong" bc="vui" x={1210} y={940} huong="trai" doi={[[0.3, {bc: 'ngac-nhien'}], ['chết rồi', {bc: 'buon'}]]} /></Canh>)},
    {id: 'H6-02', tu: 'Nguyệt Nga đứng dựa', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 570, 1.16)}><N ai="nguyet-nga" bc="khoc" x={960} y={960} tay={TRANH} /><VienToi manh={0.4} /></Canh>)},
    {id: 'H6-03a', tu: 'Kiều công bảo con', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="nguyet-nga" bc="khoc" x={1100} y={945} huong="trai" vao="phai" luc={0} tay={TRANH} /><N ai="luc-ong" bc="buon" x={600} y={945} /><N ai="kieu-cong" bc="buon" x={1480} y={930} co={0.96} huong="trai" /></Canh>)},
    {id: 'H6-03b', tu: 'ông Lục nhìn từ', vao: 'cat', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 600, 1.35)}><D ten="buc-tuong_moi" x={1190} y={650} rong={330} giua noi={3} /><N ai="luc-ong" bc="ngac-nhien" x={730} y={950} doi={[['giống in con', {bc: 'khoc'}]]} /></Canh>)},
    {id: 'H6-03c', tu: 'ông vừa thương con', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 600, 1.28)}><N ai="luc-ong" bc="buon" x={720} y={950} tay={{dang: 'mo', luc: 'thôi cháu ơi', dy: -50}} /><N ai="nguyet-nga" bc="khoc" x={1200} y={945} huong="trai" tay={TRANH} /></Canh>)},
    {id: 'H6-03d', tu: 'ông nói đúng', hinh: (
      <Giay may={vao(960, 560, 1.05)}><Nho nen="duong-nui_ngay" x={620} y={570} r={350} z={0.82} luc={0}><N ai="van-tien" x={740} y={945} /><N ai="nguyet-nga" bc="vui" x={1180} y={940} huong="trai" /></Nho><OGiay chu="chưa trọn một buổi" x={1400} y={400} rong={500} co={52} luc="chưa trọn một" xoay={-2} /><OGiay chu="chưa từng hứa gì" x={1400} y={590} rong={480} co={52} luc="chưa từng hứa" xoay={2} /></Giay>)},
    {id: 'H6-03e', tu: 'nhưng nàng đáp', vao: 'cat', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 620, 1.55)}><N ai="nguyet-nga" bc="buon" x={960} y={950} huong="trai" tay={TRANH} doi={[[0.4, {bc: 'bt'}]]} /></Canh>},
    {id: 'H6-04a', tu: 'nàng rằng trước đã', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 570, 1.16)}><N ai="nguyet-nga" x={960} y={960} tay={TRANH} /></Canh>},
    {id: 'H6-04b', tu: 'đã nguyện rồi thì', hinh: (
      <Canh nen="khue-phong_dem" may={vao(880, 600, 1.35)}><N ai="nguyet-nga" x={760} y={945} /><div style={{position: 'absolute', inset: 0, filter: 'grayscale(.75) brightness(1.35)'}}><N ai="nguyet-nga" x={760} y={945} vao="hien" luc="tóc có bạc" ra={['mo', 'một mối tơ']} khongBong /></div><D ten="buc-tuong_moi" x={1140} y={740} rong={270} giua /></Canh>)},
    {id: 'H6-04c', tu: 'và nàng xin cha', hinh: <Canh nen="dinh-quan_ngay" may={T}><N ai="kieu-cong" bc="buon" x={1250} y={935} huong="trai" /><N ai="nguyet-nga" bc="buon" x={720} y={1000} catY={960} khongBong doi={[[0.3, {nghieng: 14}]]} /></Canh>},
    {id: 'H6-04d', tu: 'thân con còn đứng', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={vao(960, 570, 1.12)}><D ten="huong-an" x={1240} y={930} co={0.95} /><D ten="buc-tuong_moi" x={1240} y={520} rong={210} giua /><D ten="nen-huong" x={1240} y={655} co={0.6} /><QuangDen x={1240} y={560} r={330} manh={0.4} /><N ai="nguyet-nga" x={760} y={955} doi={[['xin thờ bức', {nghieng: 14}], ['trọn đời', {nghieng: 0}]]} /></Canh>)},
    {id: 'H6-04e', tu: 'thờ một bức tranh', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={lui(960, 590, 1.14)}><D ten="huong-an" x={1240} y={930} co={0.95} /><D ten="buc-tuong_moi" x={1240} y={520} rong={210} giua /><D ten="nen-huong" x={1240} y={655} co={0.6} /><N ai="nguyet-nga" x={880} y={950} /><N ai="kieu-cong" bc="buon" x={480} y={940} co={0.96} vao="trai" luc="Kiều công buồn" /></Canh>)},
    {id: 'H6-05', tu: 'tôi biết nhiều bạn', vao: 'cat', hinh: <PhongKe may={vao(985, 535, 1.18)} tenSach="Lục Vân Tiên" tay={{dang: 'moi', luc: 'để cuối phim', ra: 'còn bây giờ'}} />},
    {id: 'H6-06a', tu: 'trong triều có quan', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 600, 1.24)}><N ai="thai-su" x={960} y={945} the="Thái sư" theLuc="quan thái sư" doi={[['quyền cao chức', {bc: 'gian-xao'}]]} /></Canh>)},
    {id: 'H6-06b', tu: 'ông ta nghe đồn', hinh: (
      <Canh nen="dinh-quan_ngay" may={T}><N ai="thai-su" bc="vui" x={580} y={945} vao="trai" luc={0} /><D ten="le-vat" x={950} y={985} co={1} /><N ai="kieu-cong" x={1370} y={935} huong="trai" tay={{dang: 'mo', luc: 'Kiều công trả', dy: -60, dong: 'phay'}} /></Canh>)},
    {id: 'H6-06c', tu: 'Thái sư không nói', vao: 'cat', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 620, 1.65)}><N ai="thai-su" bc="bt" x={960} y={955} huong="trai" doi={[['chỉ ghi vào', {bc: 'gian-xao'}]]} /><VienToi manh={0.6} /></Canh>},
    {id: 'H6-06d', tu: 'rồi giặc Ô Qua', vao: 'cat', hinh: (
      <Canh nen="chien-truong_chieu" may={vao(960, 580, 1.08)}><Rung luc={0.2} manh={6}><Ngua ngua="ngua-vang" ai="giac-o-qua" bc="gian" x={1700} y={930} co={0.74} huong="trai" phi di={{luc: 0, toi: 1010, giay: 3}} />{[0, 1, 2].map((i) => <N key={i} ai="giac-o-qua" bc="gian" x={1950 + i * 230} y={890 + i % 2 * 50} co={0.8} huong="trai" doi={[[0, {x: 1330 + i * 230, giay: 3}]]} tay={VK(i % 2 ? 'giao' : 'dai-dao')} />)}</Rung><GhiChu chu="ải Đồng Quan" x={960} y={150} luc="Ô Qua" co={46} /><Tieng ten="nhac-ngua" to={0.4} /></Canh>)},
    {id: 'H6-06e', tu: 'vua Sở hỏi các', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 540, 1.06)}><N ai="vua-so" x={960} y={800} co={0.8} the="Vua Sở" theLuc={0.2} tay={{dang: 'mo', luc: 'ai có kế', dy: -40}} /><N ai="quan-trieu" x={430} y={950} co={0.92} /><N ai="quan-trieu" x={1490} y={950} co={0.92} huong="trai" /></Canh>)},
    {id: 'H6-07a', tu: 'Thái sư quỳ xuống', hinh: (
      <Canh nen="trieu-dinh_ngay" may={T}><N ai="vua-so" x={960} y={790} co={0.74} /><N ai="thai-su" bc="gian-xao" x={600} y={1000} catY={960} khongBong doi={[[0.3, {nghieng: 10}]]} /><N ai="quan-trieu" x={1390} y={945} co={0.94} huong="trai" /></Canh>)},
    {id: 'H6-07b', tu: 'rồi ông ta nói', vao: 'cat', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 600, 1.35)}><N ai="thai-su" bc="gian-xao" x={680} y={955} /><Nho that nen="khue-phong_dem" x={1220} y={560} r={240} z={0.75} luc="Kiều Nguyệt Nga"><N ai="nguyet-nga" x={960} y={940} /></Nho></Canh>)},
    {id: 'H6-07c', tu: 'mối thù riêng được', hinh: (
      <Giay><OGiay chu="thù riêng" x={960} y={500} rong={420} co={76} luc={0.1} /><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><rect x={560} y={330} width={800} height={450} rx={30} fill="none" stroke="#B8472E" strokeWidth={14} /></svg><ChuTo chu="việc nước" x={960} y={250} co={130} luc="hai chữ việc" /></Giay>)},
    {id: 'H6-07d', tu: 'vua nghe gật đầu', hinh: (
      <Canh nen="trieu-dinh_ngay" may={vao(960, 560, 1.2)}><N ai="vua-so" x={960} y={900} doi={[[0.3, {nghieng: 7, giay: 0.3}], [0.8, {nghieng: 0, giay: 0.3}]]} /><GhiChu chu="ngày hai mươi tháng chín" x={960} y={970} co={44} luc="ngày hai mươi" /></Canh>)},

    {id: 'H6-08a', tu: 'Nguyệt Nga thức trắng', vao: 'den', am: ['de-dem'], hinh: <Canh nen="khue-phong_dem" may={vao(960, 600, 1.26)}><N ai="nguyet-nga" bc="khoc" x={860} y={945} /><D ten="den-dau_sang" x={1250} y={940} co={1.3} /><QuangDen x={1275} y={750} r={320} manh={0.5} /></Canh>},
    {id: 'H6-08b', tu: 'không đi thì cha', hinh: (
      <Giay dem><D ten="can-hai-dia_khong-chu" x={960} y={980} rong={1080} /><OGiay chu="vua" x={620} y={440} rong={220} co={60} luc={0} /><OGiay chu="chồng" x={1302} y={440} rong={220} co={60} luc={0} /><OGiay chu="không đi: cha mang tội" x={500} y={110} rong={560} co={46} luc={0.2} xoay={-2} /><OGiay chu="đi: phụ người đã khuất" x={1420} y={110} rong={560} co={46} luc="đi thì nàng" xoay={2} /></Giay>)},
    {id: 'H6-08c', tu: 'nghĩa tình nặng cả', am: ['de-dem'], hinh: <Canh nen="khue-phong_dem" may={vao(920, 570, 1.16)}><N ai="nguyet-nga" bc="khoc" x={820} y={955} /><D ten="buc-tuong_moi" x={1180} y={790} rong={240} giua /></Canh>},
    {id: 'H6-08d', tu: 'sao sao một thác', am: ['de-dem'], hinh: <Canh nen="khue-phong_dem" may={vao(960, 570, 1.18)}><N ai="nguyet-nga" bc="buon" x={960} y={960} tay={TRANH} doi={[['lấy mình báo', {bc: 'bt'}]]} /><VienToi manh={0.6} /></Canh>},
    {id: 'H6-08e', tu: 'chỉ còn một cách', am: ['de-dem'], hinh: <Canh nen="khue-phong_dem" may={vao(960, 620, 1.55)}><N ai="nguyet-nga" bc="buon" x={960} y={950} doi={[['nàng cứ lên', {bc: 'bt'}]]} /><VienToi manh={0.6} /></Canh>},
    {id: 'H6-09a', tu: 'cha nàng nằm trằn', am: ['de-dem'], hinh: <Canh nen="dinh-quan_dem" may={vao(900, 610, 1.16)}><D ten="giuong" x={900} y={960} co={0.8} /><N ai="kieu-cong" bc="buon" x={1100} y={735} nghieng={-88} co={0.58} khongBong /></Canh>},
    {id: 'H6-09b', tu: 'trước mặt cha nàng', hinh: <Canh nen="dinh-quan_ngay" may={T}><N ai="kieu-cong" bc="buon" x={1240} y={935} huong="trai" /><N ai="nguyet-nga" x={720} y={945} tay={cam('chen-tra', 1.7, -115)} /></Canh>},
    {id: 'H6-09c', tu: 'tuổi già bóng xế', hinh: <Canh nen="dinh-quan_ngay" may={vao(960, 570, 1.18)}><N ai="nguyet-nga" bc="buon" x={720} y={955} tay={cam('chen-tra', 1.7, -115)} /><N ai="kieu-cong" bc="khoc" x={1200} y={950} huong="trai" /></Canh>},
    {id: 'H6-09d', tu: 'cha già rồi sớm', hinh: (
      <Canh nen="dinh-quan_ngay" may={vao(960, 420, 1.3)} phu={<MatBan y={620}><D ten="chen-tra" x={960} y={850} rong={230} /></MatBan>}><N ai="nguyet-nga" bc="buon" x={800} y={690} ra={['trai', 'mà đi lo']} /></Canh>)},
    {id: 'H6-10a', tu: 'trước ngày đi nàng', hinh: (
      <Canh nen="nha-luc_hoang-tan" may={vao(960, 590, 1.12)}><D ten="huong-an" x={960} y={870} co={0.86} /><D ten="buc-tuong_moi" x={960} y={500} rong={200} giua /><D ten="nen-huong" x={870} y={620} co={0.55} /><D ten="bai-vi" x={1050} y={620} co={0.5} /><N ai="nguyet-nga" bc="buon" x={620} y={960} co={0.96} doi={[['làm chay bảy', {nghieng: 13}]]} /><N ai="luc-ong" bc="khoc" x={1400} y={950} co={0.96} huong="trai" /></Canh>)},
    {id: 'H6-10b', tu: 'bức tranh treo lên', hinh: <Canh nen="nha-luc_hoang-tan" may={vao(960, 600, 1.2)}><N ai="dan-lang-nu" bc="buon" x={470} y={940} /><N ai="dan-lang" bc="buon" x={760} y={950} /><N ai="ba-hang" bc="buon" x={1050} y={940} /><D ten="buc-tuong_moi" x={1420} y={600} rong={270} giua /></Canh>},
    {id: 'H6-10c', tu: 'xong lễ nàng đem', hinh: <Canh nen="nha-luc_hoang-tan" may={vao(960, 600, 1.28)}><N ai="nguyet-nga" x={720} y={945} tay={cam('bac-nen_hai', 1.4, -110)} /><N ai="luc-ong" bc="khoc" x={1190} y={940} huong="trai" /></Canh>},
    {id: 'H6-10d', tu: 'nàng nói chẳng gì', hinh: <Canh nen="nha-luc_hoang-tan" may={vao(960, 610, 1.35)}><N ai="nguyet-nga" x={740} y={1000} catY={960} khongBong doi={[['gọi là dâu', {nghieng: 16}]]} /><N ai="luc-ong" bc="khoc" x={1200} y={940} huong="trai" /></Canh>},
    {id: 'H6-10e', tu: 'nàng chưa từng được', hinh: <Canh nen="nha-luc_hoang-tan" may={lui(960, 560, 1.06)}><N ai="nguyet-nga" x={960} y={950} co={0.8} /><Hat loai="bui" so={20} /></Canh>},
    {id: 'H6-11a', tu: 'hai mươi tháng chín', vao: 'den', hinh: (
      <Canh nen="ben-song_chieu" may={vao(960, 560, 1.06)}><D ten="thuyen-lon" x={1180} y={800} co={0.62} />{[430, 610, 790].map((x, i) => <N key={x} ai="the-nu" bc="buon" x={x} y={900 + i % 2 * 40} co={0.74} />)}<N ai="nguyet-nga-cong" bc="buon" x={1090} y={960} co={0.9} /></Canh>)},
    {id: 'H6-11b', tu: 'Kiều công xuống thuyền', hinh: <Canh nen="ben-song_chieu" may={vao(960, 600, 1.26)}><N ai="kieu-cong" bc="khoc" x={740} y={940} /><N ai="nguyet-nga-cong" bc="buon" x={1170} y={945} huong="trai" /></Canh>},
    {id: 'H6-11c', tu: 'hiu hiu gió thổi', hinh: (
      <Canh nen="ben-song_chieu" may={[[1200, 640, 1.2], [1420, 470, 1.3]]}><N ai="nguyet-nga-cong" bc="buon" x={1000} y={960} co={0.92} /><Hat loai="la-tre" so={16} gio={2} /><Tieng ten="gio" to={0.4} giay={8} /></Canh>)},
    {id: 'H6-11d', tu: 'sau này hễ thấy', hinh: <Canh nen="ben-song_chieu" may={vao(1420, 420, 1.55)}><Hat loai="la-tre" so={18} gio={2} /><Tieng ten="gio" to={0.4} giay={6} /></Canh>},
    {id: 'H6-11e', tu: 'Kiều công khóc', hinh: <Canh nen="ben-song_chieu" may={T}><N ai="kieu-cong" bc="khoc" x={960} y={945} /><N ai="quan-trieu" bc="khoc" x={520} y={925} co={0.94} /><N ai="quan-trieu" bc="khoc" x={1400} y={925} co={0.94} huong="trai" /></Canh>},
    {id: 'H6-12a', tu: 'thuyền đi nhiều ngày', vao: 'den', am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_dem" may={vao(960, 550, 1.04)}><LapLanh x={1530} y={760} w={420} h={420} so={34} /><D ten="thuyen-lon" x={800} y={890} co={0.42} noi={5} /></Canh>)},
    {id: 'H6-12b', tu: 'than rằng nọ nước', am: ['nuoc-chay'], tho: {x: 700}, hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(960, 560, 1.06)}><N ai="nguyet-nga-cong" bc="buon" x={1060} y={955} tay={TRANH} /></Canh>)},
    {id: 'H6-12c', tu: 'cảnh còn đó mà', am: ['nuoc-chay'], hinh: <Canh nen="boong-thuyen_dem-trang" may={lui(1200, 420, 1.35)}><LapLanh x={1300} y={480} w={260} h={120} so={16} /><N ai="nguyet-nga-cong" bc="buon" x={960} y={940} huong="phai" /></Canh>},
    {id: 'H6-12d', tu: 'quân hầu đã ngủ', am: ['nuoc-chay'], hinh: (
      <Canh nen="boong-thuyen_dem-trang" may={vao(900, 600, 1.16)}><N ai="the-nu" bc="bt" x={330} y={950} co={0.86} nghieng={-14} ngu={0} /><N ai="the-nu" bc="bt" x={560} y={960} co={0.86} huong="trai" nghieng={12} ngu={0} /><N ai="nguyet-nga-cong" bc="buon" x={860} y={940} doi={[['vén rèm bước', {x: 1230, giay: 2.6}]]} tay={TRANH} /></Canh>)},
    {id: 'H6-13a', tu: 'Vân Tiên anh hỡi', am: ['nuoc-chay'], tho: {x: 700}, hinh: <Canh nen="boong-thuyen_dem-trang" may={vao(1000, 570, 1.16)}><N ai="nguyet-nga-cong" bc="khoc" x={1100} y={960} tay={TRANH} doi={[['tấm lòng ngay', {bc: 'buon'}]]} /></Canh>},
    {id: 'H6-13b', tu: 'rồi nàng khoác bức', am: ['nuoc-chay'], hinh: <Canh nen="boong-thuyen_dem-trang" may={vao(1000, 610, 1.4)}><D ten="buc-tuong_cuon" x={905} y={760} co={0.95} xoay={-24} giua luc={0.4} /><N ai="nguyet-nga-cong" bc="buon" x={1000} y={950} doi={[[0.8, {bc: 'bt'}]]} /></Canh>},
    {id: 'H6-13c', tu: 'than rồi lấy tượng', am: ['nuoc-chay'], tho: {x: 760}, hinh: (
      <Canh nen="giua-song_dem" may={vao(1200, 640, 1.16)}><LapLanh x={1530} y={760} w={460} h={440} so={44} /><Suong mau="190,205,240" manh={0.45} /></Canh>)},
    {id: 'H6-14', lang: 14, am: ['nuoc-chay'], hinh: (
      <Canh nen="giua-song_dem" may={lui(1120, 620, 1.1)}><D ten="thuyen-lon" x={520} y={860} co={0.36} noi={4} /><GonSong x={1180} y={840} luc={0} r={340} /><LapLanh x={1530} y={760} w={460} h={440} so={44} /><Suong mau="190,205,240" manh={0.55} /></Canh>)},
  ],
};

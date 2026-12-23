// Hồi 2: Bốn người trong quán rượu.
import {Canh, ChuTo, D, Giay, GhiChu, Hat, MatBan, N, OGiay, PhongKe, QuangDen, RotRuou, TayViet, Tieng, VienToi, type Hoi} from './chung';
import {cam, ChimHong, lui, Nho, OTranh, vao} from './ghep';

const T = vao(960, 600, 1.2);
export const HOI_2: Hoi = {
  ma: 'H2', so: 'Hồi hai', ten: 'Bốn người trong quán rượu', giong: ['04_hoi-2_bon-nguoi-trong-quan-ruou'], dau: 3.2, the: true,
  canh: [
    {id: 'H2-01a', tu: 'chia tay Nguyệt Nga', hinh: (
      <Canh nen="duong-lang_ngay" may={T}><N ai="van-tien" x={300} y={945} co={0.9} doi={[[0.2, {x: 640, giay: 2.6}]]} tay={cam('goi-khan_day', 0.9, 30, {dy: 20})} /><N ai="hon-minh" x={1700} y={940} co={1.22} huong="trai" doi={[[0.4, {x: 1300, giay: 3}]]} /></Canh>)},
    {id: 'H2-01b', tu: 'mặt đen sì mình', vao: 'cat', hinh: <Canh nen="duong-lang_ngay" may={vao(960, 560, 1.4)}><N ai="hon-minh" x={960} y={960} co={1.24} huong="trai" /></Canh>},
    {id: 'H2-01c', tu: 'người khác chắc đã', hinh: (
      <Canh nen="duong-lang_ngay" may={T}><N ai="dan-lang" bc="so" x={800} y={890} co={0.8} doi={[['né sang bên', {x: 330, y: 850, giay: 0.8}]]} /><N ai="hon-minh" x={1290} y={940} co={1.22} huong="trai" doi={[['bước tới chào', {bc: 'vui'}]]} />
        <N ai="van-tien" bc="vui" x={860} y={955} co={0.92} vao="trai" luc="Vân Tiên lại" /></Canh>)},
    {id: 'H2-01d', tu: 'Người ấy là Hớn', hinh: (
      <Canh nen="mieu_ngay" may={vao(960, 580, 1.14)}><N ai="hon-minh" bc="vui" x={1230} y={940} co={1.2} huong="trai" the="Hớn Minh" theLuc="là Hớn Minh" /><N ai="van-tien" bc="vui" x={690} y={950} co={0.92} /></Canh>)},
    {id: 'H2-01e', tu: 'Hớn Minh đi trước', hinh: (
      <Canh nen="duong-lang_ngay" may={vao(960, 560, 1.08)}><N ai="hon-minh" bc="vui" x={1120} y={920} co={1.1} ra={['phai', 0.5]} /><N ai="van-tien" bc="vui" x={760} y={950} co={0.92} doi={[['rẽ về thăm', {huong: 'trai', x: 420}]]} /></Canh>)},

    {id: 'H2-02a', tu: 'cha mẹ thấy con', hinh: (
      <Canh nen="nha-luc_ngay" may={T}><N ai="luc-ong" bc="vui" x={1010} y={920} co={0.96} huong="trai" /><N ai="luc-ba" bc="vui" x={1330} y={930} co={0.96} huong="trai" /><N ai="van-tien" bc="vui" x={600} y={945} vao="trai" luc={0} /></Canh>)},
    {id: 'H2-02b', tu: 'mừng không kể xiết', vao: 'cat', hinh: <Canh nen="nha-luc_ngay" may={vao(960, 630, 1.75)}><N ai="luc-ba" bc="vui" x={960} y={950} huong="trai" /></Canh>},
    {id: 'H2-02c', tu: 'trước lúc con đi', hinh: (
      <Canh nen="nha-luc_ngay" may={T}><N ai="luc-ong" bc="vui" x={1240} y={920} co={0.96} huong="trai" /><N ai="luc-ba" bc="vui" x={1490} y={930} co={0.96} huong="trai" /><N ai="van-tien" bc="vui" x={560} y={945} />
        <N ai="tieu-dong" bc="vui" x={880} y={960} co={0.8} huong="trai" vao="phai" luc="chú tiểu đồng" the="Tiểu đồng" theLuc="để đỡ đần" tay={cam('goi-khan_day', 1, 30, {dy: 20})} /></Canh>)},
    {id: 'H2-02d', tu: 'rồi ông đưa cho', hinh: (
      <Canh nen="nha-luc_ngay" may={vao(960, 610, 1.35)}><N ai="luc-ong" bc="vui" x={1180} y={935} huong="trai" tay={cam('la-thu', 1.4, -30)} /><N ai="van-tien" bc="vui" x={720} y={950} doi={[['tin bất ngờ', {bc: 'ngac-nhien'}]]} /></Canh>)},

    {id: 'H2-03a', tu: 'từ xưa ông đã', hinh: (
      <Canh nen="nha-luc_ngay" may={T}><N ai="luc-ong" bc="vui" x={700} y={940} /><N ai="van-tien" bc="ngac-nhien" x={400} y={955} co={0.96} />
        <Nho that nen="nha-vo_ngay" x={1370} y={480} r={320} z={0.85} luc="cha cô gái"><N ai="vo-cong" bc="vui" x={960} y={930} /></Nho><GhiChu chu="Hàn Giang" x={1370} y={870} luc="ở Hàn Giang" /></Canh>)},
    {id: 'H2-03b', tu: 'cô tên là Võ', hinh: (
      <Canh nen="nha-luc_ngay" may={T}><N ai="luc-ong" bc="vui" x={700} y={940} tay={cam('la-thu', 1.4, -30, {luc: 'trình lá thư'})} /><N ai="van-tien" bc="ngac-nhien" x={400} y={955} co={0.96} doi={[['tiện đường ghé', {bc: 'bt'}]]} />
        <Nho that nen="nha-vo_ngay" x={1370} y={480} r={320} z={0.85} luc={0}><N ai="the-loan" bc="vui" x={960} y={930} /></Nho></Canh>)},
    {id: 'H2-03c', tu: 'vậy là Vân Tiên', hinh: (
      <Giay><N ai="van-tien" x={560} y={940} /><N ai="the-loan" bc="vui" x={1360} y={940} huong="trai" /><ChuTo chu="hứa hôn" x={960} y={430} co={120} luc="vợ hứa hôn" /></Giay>)},
    {id: 'H2-03d', tu: 'còn Nguyệt Nga thì', hinh: (
      <Canh nen="khue-phong_dem" may={vao(960, 600, 1.35)}><N ai="nguyet-nga" bc="buon" x={800} y={940} /><D ten="buc-tuong_moi" x={1130} y={760} rong={270} giua /></Canh>)},

    {id: 'H2-04a', tu: 'tới Hàn Giang Võ', hinh: (
      <Canh nen="nha-vo_ngay" may={T}><N ai="vo-cong" x={1200} y={935} huong="trai" tay={cam('la-thu', 1.4, -30)} doi={[['ngắm chàng rể', {bc: 'vui'}]]} the="Võ công" theLuc="Võ công đọc" /><N ai="van-tien" x={700} y={945} /></Canh>)},
    {id: 'H2-04b', tu: 'mày tằm mắt phượng', vao: 'cat', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 630, 1.65)}><N ai="van-tien" x={800} y={950} /><N ai="vo-cong" bc="vui" x={1300} y={950} huong="trai" /></Canh>)},

    {id: 'H2-05a', tu: 'ông còn mời tới', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 590, 1.14)}><N ai="vo-cong" bc="vui" x={960} y={860} co={0.9} /><N ai="van-tien" bc="vui" x={560} y={950} /><N ai="tu-truc" x={1370} y={950} huong="trai" vao="phai" luc={0.2} the="Vương Tử Trực" theLuc="Vương Tử Trực" /></Canh>)},
    {id: 'H2-05b', tu: 'bày rượu cho hai', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 420, 1.3)} phu={<MatBan y={600}><D ten="binh-ruou" x={420} y={850} rong={170} /><D ten="chen-ruou_day" x={620} y={860} rong={130} /><D ten="giay-viet_viet-do" x={900} y={820} rong={420} giua xoay={-5} luc="thi thơ" /><D ten="giay-viet_viet-do" x={1420} y={830} rong={420} giua xoay={4} luc="hai bên ngang" /><D ten="chen-ruou_day" x={1700} y={870} rong={130} /></MatBan>}>
        <N ai="van-tien" bc="vui" x={640} y={660} /><N ai="tu-truc" bc="vui" x={1280} y={660} huong="trai" /></Canh>)},
    {id: 'H2-05c', tu: 'nhưng Tử Trực chắp', hinh: (
      <Canh nen="nha-vo_ngay" may={vao(960, 610, 1.3)}><N ai="tu-truc" bc="vui" x={1190} y={945} huong="trai" doi={[[0.3, {nghieng: -14, giay: 0.6}], ['gọi Vân Tiên', {nghieng: 0}]]} /><N ai="van-tien" bc="ngac-nhien" x={720} y={950} doi={[['là anh', {bc: 'vui'}]]} /></Canh>)},
    {id: 'H2-05d', tu: 'các bạn nhớ người', hinh: <Canh nen="nha-vo_ngay" may={vao(960, 620, 1.6)}><N ai="tu-truc" bc="vui" x={960} y={950} huong="trai" /></Canh>},

    {id: 'H2-06a', tu: 'sáng hôm sau Vân', hinh: (
      <Canh nen="san-nha-vo_ngay" may={T}><N ai="van-tien" bc="vui" x={690} y={950} tay={cam('goi-khan_day', 0.9, 30, {dy: 20})} /><N ai="the-loan" bc="vui" x={1230} y={935} co={0.96} huong="trai" vao="phai" luc="Thể Loan trang" the="Võ Thể Loan" theLuc="Loan trang điểm" /></Canh>)},
    {id: 'H2-06b', tu: 'nàng dặn chàng một', vao: 'cat', hinh: <Canh nen="san-nha-vo_ngay" may={vao(960, 620, 1.5)}><N ai="the-loan" bc="vui" x={1010} y={950} huong="trai" /></Canh>},
    {id: 'H2-06c', tu: 'xin đừng tham đó', hinh: (
      <Giay><D ten="do-dang" x={560} y={940} co={1.15} /><D ten="le-luu" x={1330} y={930} rong={480} luc="chơi lê quên" kieu="nay" /></Giay>)},
    {id: 'H2-06d', tu: 'đó với đăng đều', hinh: (
      <Giay may={vao(960, 560, 1.05)}><D ten="do-dang" x={960} y={890} co={1.5} /><GhiChu chu="cái đó" x={760} y={250} luc={0.2} co={52} /><GhiChu chu="cái đăng" x={1190} y={250} luc="đăng đều là" co={52} /></Giay>)},
    {id: 'H2-06e', tu: 'xin chàng đừng tham', hinh: (
      <Giay><D ten="le-luu" x={560} y={830} rong={560} luc="ăn lê đừng" kieu="nay" /><D ten="den-dau_sang" x={1500} y={850} rong={240} luc="trăng đừng quên" kieu="nay" /><OGiay chu="cái mới" x={620} y={170} rong={330} luc="cái mới mà" xoay={-2} /><OGiay chu="cái cũ" x={1300} y={170} rong={330} luc="quên cái cũ" xoay={2} />
        <svg viewBox="0 0 200 200" style={{position: 'absolute', left: 1080, top: 520, width: 280, height: 280}}><circle cx={100} cy={100} r={84} fill="#F6EDCF" stroke="#1C1210" strokeWidth={4} /><circle cx={72} cy={78} r={14} fill="#E6D9B0" /><circle cx={124} cy={124} r={20} fill="#E6D9B0" /></svg></Giay>)},
    {id: 'H2-06f', tu: 'lời dặn hay lắm', hinh: (
      <Canh nen="san-nha-vo_ngay" may={vao(1000, 620, 1.55)}><N ai="the-loan" bc="vui" x={1010} y={950} huong="trai" doi={[['người quên không', {bc: 'bt', huong: 'phai'}]]} /><VienToi manh={0.45} /></Canh>)},

    {id: 'H2-07a', tu: 'Vân Tiên và Tử', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 560, 1.06)}><N ai="van-tien" bc="vui" x={700} y={950} vao="trai" luc={0} /><N ai="tu-truc" bc="vui" x={1080} y={940} vao="trai" luc={0} /></Canh>)},
    {id: 'H2-07b', tu: 'hai người uống rượu', hinh: (
      <Canh nen="ben-song_ngay" may={T}><N ai="van-tien" bc="vui" x={640} y={945} tay={cam('chen-ruou_day', 1.7, -115)} /><N ai="tu-truc" bc="vui" x={1260} y={945} huong="trai" tay={cam('chen-ruou_day', 1.7, -115)} doi={[['nói chuyện rồng', {bc: 'vui'}]]} /><D ten="binh-ruou" x={950} y={960} co={1.2} /></Canh>)},
    {id: 'H2-07c', tu: 'còn Vân Tiên chẳng', hinh: <Canh nen="ben-song_ngay" may={vao(900, 610, 1.45)}><N ai="van-tien" x={900} y={945} doi={[['buột miệng', {bc: 'buon'}]]} /></Canh>},
    {id: 'H2-08a', tu: 'Tiên rằng Hồng hộc', tho: {y: 880}, hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 400, 1.12)}><ChimHong tu={[-100, 330]} den={[2100, 230]} giay={8} co={1.1} /><ChimHong tu={[-330, 260]} den={[1870, 160]} giay={8} co={0.95} /><ChimHong tu={[-360, 430]} den={[1840, 330]} giay={8} /><ChimHong tu={[-520, 520]} den={[900, 480]} giay={9} co={0.85} /></Canh>)},
    {id: 'H2-08b', tu: 'chim cùng bay một', hinh: (
      <Canh nen="ben-song_ngay" may={vao(960, 540, 1.08)}><ChimHong tu={[250, 330]} den={[1500, 250]} giay={9} co={0.8} /><N ai="van-tien" bc="buon" x={720} y={950} /><N ai="tu-truc" bc="ngac-nhien" x={1130} y={945} huong="trai" /></Canh>)},

    {id: 'H2-09a', tu: 'Tới kinh đô hai', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 520, 1.04)}><N ai="si-tu" bc="vui" x={420} y={840} co={0.62} /><N ai="si-tu-2" x={1500} y={850} co={0.62} huong="trai" /><N ai="van-tien" bc="vui" x={800} y={960} co={0.88} vao="trai" luc={0} /><N ai="tu-truc" bc="vui" x={1130} y={950} co={0.88} vao="trai" luc={0} /></Canh>)},
    {id: 'H2-09b', tu: 'Ở đó họ gặp', hinh: (
      <Canh nen="quan-tro_ngay" may={T}><N ai="trinh-ham" x={720} y={945} the="Trịnh Hâm" theLuc="là Trịnh Hâm" doi={[['là Trịnh Hâm', {bc: 'gian-xao'}]]} huong="trai" /><N ai="bui-kiem" bc="vui" x={1220} y={945} huong="trai" the="Bùi Kiệm" theLuc="là Bùi Kiệm" /></Canh>)},

    {id: 'H2-10a', tu: 'bốn người ngồi chung', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 600, 1.06)}><N ai="van-tien" x={390} y={950} co={0.96} /><N ai="tu-truc" x={660} y={960} co={0.96} /><N ai="bui-kiem" bc="vui" x={1550} y={950} co={0.96} huong="trai" /><N ai="trinh-ham" x={1270} y={960} co={0.96} huong="trai" tay={{dang: 'mo', luc: 'đề nghị làm', dy: -60}} /></Canh>)},
    {id: 'H2-10b', tu: 'rượu rót ra giấy', vao: 'cat', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 420, 1.35)} phu={<MatBan y={640}><RotRuou x={560} y={800} rot="nam" /><D ten="giay-viet_viet-do" x={1240} y={810} rong={560} giua xoay={3} luc="giấy bày ra" /><TayViet x={1380} y={770} co={0.9} da="nam" luc="Vân Tiên và" /></MatBan>} />)},
    {id: 'H2-10c', tu: 'còn Hâm với Kiệm', vao: 'cat', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 620, 1.4)}><N ai="trinh-ham" bc="ngac-nhien" x={740} y={945} tay={cam('but-long', 1, 20)} /><N ai="bui-kiem" bc="ngac-nhien" x={1190} y={945} huong="trai" tay={cam('but-long', 1, 20)} /></Canh>)},
    {id: 'H2-10d', tu: 'thua thì nhận thua', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 600, 1.16)}><N ai="trinh-ham" bc="buon" x={640} y={950} doi={[['nhưng không', {bc: 'gian'}]]} tay={{dang: 'chi', luc: 'nhìn bài của', dy: -50}} /><N ai="bui-kiem" bc="buon" x={370} y={950} co={0.96} doi={[['nhưng không', {bc: 'gian-xao'}]]} /><D ten="giay-viet_viet-do" x={960} y={690} rong={280} giua noi={3} luc="nhìn bài của" /><N ai="van-tien" x={1290} y={950} huong="trai" doi={[['bạn chép thơ', {bc: 'ngac-nhien'}]]} /><N ai="tu-truc" x={1570} y={950} co={0.96} huong="trai" /></Canh>)},

    {id: 'H2-11a', tu: 'đúng lúc ấy có', vao: 'cat', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 610, 1.3)}><N ai="trinh-ham" bc="ngac-nhien" x={720} y={950} huong="trai" /><N ai="van-tien" bc="ngac-nhien" x={1210} y={950} huong="trai" /></Canh>)},
    {id: 'H2-11b', tu: 'người cười là ông', vao: 'cat', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(700, 600, 1.4)}><N ai="ong-quan" bc="vui" x={700} y={940} tay={cam('khan-lau', 1, 40)} the="Ông quán" theLuc="ông chủ quán" /></Canh>)},
    {id: 'H2-11c', tu: 'Vân Tiên hỏi ông', hinh: (
      <Canh nen="quan-tro_ngay" may={T}><N ai="ong-quan" bc="vui" x={630} y={940} /><N ai="van-tien" x={1080} y={950} huong="trai" doi={[['kẻ bất tài', {bc: 'vui'}]]} /><N ai="trinh-ham" x={1470} y={950} huong="trai" doi={[['kẻ bất tài', {bc: 'gian'}]]} /></Canh>)},
    {id: 'H2-11d', tu: 'hỏi chuyện mới hay', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 610, 1.3)}><N ai="ong-quan" x={760} y={940} tay={cam('sach-co', 0.9, -100, {luc: 'thuộc làu kinh'})} /><OGiay chu="ghét" x={1180} y={420} luc="ghét và thương" rong={260} co={72} xoay={-3} /><OGiay chu="thương" x={1260} y={590} luc="thương mà hai" rong={320} co={72} xoay={3} /></Canh>)},
    {id: 'H2-12a', tu: 'hỏi thời ta phải', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 580, 1.16)}><N ai="ong-quan" x={680} y={950} tay={{dang: 'mo', dy: -60, luc: 'vì chưng hay'}} /><N ai="van-tien" x={1250} y={950} huong="trai" /></Canh>)},
    {id: 'H2-12b', tu: 'vì biết ghét nên', hinh: (
      <Giay><ChuTo chu="biết ghét" x={590} y={420} co={130} mau="#2B1B14" /><ChuTo chu="biết thương" x={1310} y={420} co={130} luc="mới biết thương" /><N ai="ong-quan" x={960} y={985} co={0.86} /></Giay>)},
    {id: 'H2-12c', tu: 'Vân Tiên xin ông', hinh: <Canh nen="quan-tro_ngay" may={vao(960, 600, 1.35)}><N ai="van-tien" x={1180} y={950} huong="trai" /><N ai="ong-quan" x={730} y={950} doi={[['ông nói một', {bc: 'gian'}]]} /></Canh>},

    {id: 'H2-13a', tu: 'quán rằng ghét việc', vao: 'cat', hinh: <Canh nen="quan-tro_ngay" may={vao(960, 560, 1.18)}><N ai="ong-quan" bc="gian" x={960} y={960} tay={{dang: 'chi', dy: -80, dong: 'phay', luc: 'ghét cay ghét'}} /></Canh>},
    {id: 'H2-13b', tu: 'ghét đời Kiệt Trụ', hinh: (
      <Giay><N ai="vua-ac" bc="gian-xao" x={960} y={790} co={0.95} khongBong dung />{[330, 540, 1380, 1590].map((x, i) => <N key={x} ai={i % 2 ? 'dan-lang-nu' : 'dan-lang'} bc="khoc" x={x} y={985} co={0.62} huong={i < 2 ? 'phai' : 'trai'} nghieng={i < 2 ? 14 : -14} />)}</Giay>)},
    {id: 'H2-13c', tu: 'Kiệt Trụ là hai', hinh: (
      <Giay may={vao(960, 560, 1.04)}><N ai="vua-ac" bc="gian-xao" x={620} y={900} co={0.9} dung /><N ai="vua-ac" bc="gian-xao" x={1300} y={900} co={0.9} huong="trai" dung /><GhiChu chu="Kiệt" x={620} y={960} co={56} luc={0.1} /><GhiChu chu="Trụ" x={1300} y={960} co={56} luc="Trụ là hai" /></Giay>)},
    {id: 'H2-13d', tu: 'ông quán kể thêm', hinh: <Canh nen="quan-tro_ngay" may={vao(960, 610, 1.4)}><N ai="ong-quan" bc="gian" x={960} y={950} doi={[['các bạn để', {bc: 'bt'}]]} /></Canh>},
    {id: 'H2-13e', tu: 'lần nào ông cũng', hinh: (
      <Giay><ChuTo chu="họ làm khổ dân" x={960} y={300} co={130} luc="họ làm khổ" />{[560, 830, 1100, 1370].map((x, i) => <N key={x} ai={i % 2 ? 'dan-lang-nu' : 'dan-lang'} bc="khoc" x={x} y={960} co={0.8} huong={i < 2 ? 'phai' : 'trai'} />)}</Giay>)},

    {id: 'H2-14a', tu: 'còn ông thương ai', hinh: <Canh nen="quan-tro_ngay" may={vao(960, 610, 1.5)}><N ai="ong-quan" bc="buon" x={960} y={950} huong="trai" /></Canh>},
    {id: 'H2-14b', tu: 'thương Khổng Tử đi', hinh: (
      <Giay><OTranh nen="duong-lang_chieu" x={400} y={500} rong={430} cao={560} z={0.72} chu="Khổng Tử" xoay={-2}><N ai="nguoi-hien" bc="buon" x={960} y={930} /></OTranh>
        <OTranh nen="lop-hoc-viet_dem" x={960} y={500} rong={430} cao={560} z={0.72} chu="Nhan Uyên" luc="thương Nhan Uyên"><N ai="nguoi-hien-2" bc="buon" x={960} y={930} /></OTranh>
        <OTranh nen="chien-truong_chieu" x={1520} y={500} rong={430} cao={560} z={0.72} chu="Gia Cát Lượng" xoay={2} luc="thương Gia Cát"><N ai="nguoi-hien-3" bc="buon" x={960} y={930} huong="trai" /></OTranh></Giay>)},
    {id: 'H2-14c', tu: 'xem qua kinh sử', hinh: (
      <Giay may={vao(960, 560, 1.05)}><D ten="sach-co" x={960} y={640} rong={330} giua noi={3} /><ChuTo chu="ghét" x={500} y={650} co={150} mau="#2B1B14" luc="nửa phần lại ghét" /><ChuTo chu="thương" x={1430} y={650} co={150} luc="ghét nửa phần" /></Giay>)},

    {id: 'H2-15a', tu: 'Tử Trực nghe mà', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 570, 1.16)}><N ai="ong-quan" bc="vui" x={650} y={950} /><N ai="tu-truc" bc="ngac-nhien" x={1240} y={950} huong="trai" doi={[['buột miệng khen', {bc: 'vui'}], ['chùa rách phật', {nghieng: -10}]]} /></Canh>)},
    {id: 'H2-15b', tu: 'ai ngờ trong quán', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(960, 610, 1.4)}><N ai="tu-truc" bc="vui" x={1180} y={950} huong="trai" tay={{dang: 'mo', dy: -60, luc: 'sao ông không'}} /><N ai="ong-quan" bc="bt" x={720} y={950} doi={[['ông chỉ cười', {bc: 'vui'}]]} tay={cam('khan-lau', 1, 40, {dong: 'phay'})} /></Canh>)},
    {id: 'H2-15c', tu: 'xưa nay thiếu gì', hinh: (
      <Giay><OTranh nen="duong-lang_ngay" x={560} y={500} rong={620} cao={520} z={0.7} chu="đi cày" luc="đi cày"><D ten="trau_dung" x={880} y={950} co={0.8} /><N ai="dan-lang" bc="vui" x={1230} y={930} co={0.8} huong="trai" /></OTranh>
        <OTranh nen="ben-song_ngay" x={1360} y={500} rong={620} cao={520} z={0.7} chu="đi câu" luc="đi câu"><N ai="ong-chai" bc="vui" x={960} y={930} tay={{dang: 'cam', vat: 'gay', vy: -200, vxoay: 30}} /></OTranh></Giay>)},
    {id: 'H2-15d', tu: 'muốn ra không ai', hinh: <Canh nen="quan-tro_ngay" may={vao(760, 600, 1.35)}><N ai="ong-quan" bc="vui" x={760} y={945} tay={cam('khan-lau', 1, 40)} /></Canh>},

    {id: 'H2-16a', tu: 'Trịnh Hâm ngồi nghe', vao: 'cat', hinh: (
      <Canh nen="quan-tro_ngay" may={vao(1000, 610, 1.4)}><N ai="ong-quan" x={650} y={950} /><N ai="trinh-ham" bc="gian" x={1150} y={950} huong="trai" tay={{dang: 'chi', luc: 'hắn mắng', dy: -60, dong: 'phay'}} /></Canh>)},
    {id: 'H2-16b', tu: 'Ông quán không giận', hinh: <Canh nen="quan-tro_ngay" may={vao(800, 600, 1.4)}><N ai="ong-quan" x={800} y={945} doi={[['thủng thẳng đáp', {bc: 'vui'}]]} tay={cam('khan-lau', 1, 40)} /></Canh>},
    {id: 'H2-16c', tu: 'quán rằng sấm chớp', hinh: <Giay><D ten="ech_gieng" x={960} y={1000} co={3.7} /></Giay>},
    {id: 'H2-17a', tu: 'rồi ông bồi thêm', hinh: <Canh nen="quan-tro_ngay" may={T}><N ai="ong-quan" bc="vui" x={660} y={950} tay={{dang: 'chi', dy: -70}} /><N ai="trinh-ham" bc="gian" x={1240} y={950} huong="trai" /></Canh>},
    {id: 'H2-17b', tu: 'uổng thay đờn gảy', hinh: (
      <Giay><D ten="trau_mat" x={620} y={960} co={0.9} /><D ten="dan-ty-ba" x={1010} y={900} co={1.15} noi={4} xoay={12} /><D ten="vit" x={1480} y={940} co={2.3} luc="nước xao đầu" kieu="nay" /></Giay>)},
    {id: 'H2-17c', tu: 'đàn gảy tai trâu', hinh: (
      <Giay may={lui(960, 560, 1.05)}><D ten="ech_ngoi" x={330} y={930} co={1.8} luc={2.4} kieu="nay" /><D ten="trau_dung" x={760} y={940} co={0.75} luc={0.1} kieu="nay" /><D ten="vit" x={1180} y={930} co={2} luc={1.1} kieu="nay" /><N ai="trinh-ham" bc="gian" x={1560} y={945} co={0.95} huong="trai" /></Giay>)},

    {id: 'H2-18', tu: 'tôi rất thích ông', vao: 'cat', hinh: (
      <PhongKe may={vao(960, 540, 1.04)} tay={{dang: 'moi', luc: 0.4, ra: 'cả truyện ông'}} tenSach="Lục Vân Tiên"><Nho that nen="quan-tro_ngay" x={350} y={400} r={230} z={0.72} luc={0.6}><N ai="ong-quan" bc="vui" x={960} y={930} /></Nho></PhongKe>)},

    {id: 'H2-19a', tu: 'cả quán cười vui', vao: 'den', hinh: (
      <Canh nen="quan-tro_dem" may={vao(960, 590, 1.12)}><N ai="tu-truc" bc="vui" x={420} y={940} /><N ai="van-tien" bc="vui" x={730} y={950} tay={cam('chen-ruou_day', 1.7, -115)} /><N ai="bui-kiem" bc="vui" x={1060} y={945} huong="trai" /><N ai="trinh-ham" x={1500} y={960} huong="trai" /></Canh>)},
    {id: 'H2-19b', tu: 'hắn nhìn Vân Tiên', hinh: (
      <Canh nen="quan-tro_dem" may={vao(1050, 600, 1.3)}><N ai="van-tien" bc="vui" x={650} y={820} co={0.66} nhoe={2} /><N ai="trinh-ham" bc="bt" x={1200} y={985} co={1.15} huong="trai" doi={[['một phép tính', {bc: 'gian-xao'}]]} /><VienToi manh={0.7} /></Canh>)},
    {id: 'H2-19c', tu: 'khoa này Tiên ắt', hinh: (
      <Canh nen="quan-tro_dem" loc="toi" may={vao(960, 560, 1.15)}><N ai="van-tien" bc="vui" x={560} y={820} co={0.62} nhoe={3} /><N ai="trinh-ham" bc="gian-xao" x={1130} y={985} co={1.1} huong="trai" /></Canh>)},
    {id: 'H2-19d', tu: 'khoa này Vân Tiên', hinh: (
      <Giay dem><OGiay chu="Vân Tiên đứng đầu" x={960} y={280} rong={620} co={58} luc={0.2} /><OGiay chu="mình đỗ cũng bằng không" x={960} y={480} rong={760} co={58} luc="mình đỗ cũng" /><N ai="trinh-ham" bc="gian-xao" x={960} y={1010} co={0.72} huong="trai" /></Giay>)},
    {id: 'H2-20', tu: 'ngoài kia trống trường', vao: 'cat', them: 0.8, hinh: (
      <Canh nen="kinh-do_ngay" may={vao(960, 560, 1.12)}><D ten="trong" x={960} y={940} co={1.05} /><Tieng ten="chieng-trong" to={0.35} /></Canh>)},
    {id: 'H2-21', lang: 11, nhac: 'nhac-lang-2', hinh: (
      <Canh nen="kinh-do_ngay" may={vao(1000, 540, 1.08)}>
        {(['si-tu', 'hoc-tro', 'si-tu-2', 'si-tu', 'hoc-tro'] as const).map((a, i) => <N key={i} ai={a} x={300 - i * 150} y={860 + i % 2 * 40} co={0.68} doi={[[0.2 + i * 0.7, {x: 860 + i * 45, y: 640, co: 0.26, giay: 6.5}]]} />)}
        <N ai="trinh-ham" bc="bt" x={1380} y={960} huong="trai" doi={[[6, {bc: 'gian-xao'}]]} /></Canh>)},
  ],
};
void [Hat, QuangDen];

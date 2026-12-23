// Hồi 1: Tiếng khóc bên đường.
import {Canh, ChuTo, D, Giay, GhiChu, Hat, LapLanh, MatBan, May, N, Ngua, OGiay, PhongKe, QuangDen, Suong, TayCan, TayViet, Tieng, VienToi, type Hoi} from './chung';
import {Bong, cam, GAY, lia, lui, Nho, Rung, vao, VetDon, VK, Xe} from './ghep';

const T: [number, number, number][] = vao(960, 600, 1.2);
const SACH = <><D ten="den-dau_sang" x={420} y={900} rong={300} /><QuangDen x={440} y={560} r={420} manh={0.55} /><D ten="sach_mo" x={1090} y={690} rong={820} giua /></>;
export const HOI_1: Hoi = {
  ma: 'H1', so: 'Hồi một', ten: 'Tiếng khóc bên đường', giong: ['03_hoi-1_tieng-khoc-ben-duong'], dau: 3.2, the: true,
  nhac: [{ten: 'chieng-trong', tu: ['H1-08b', 0], giay: 5, to: 0.3}],
  canh: [
    {id: 'H1-01a', tu: 'Tác giả mở truyện', hinh: <Giay>{SACH}</Giay>},
    {id: 'H1-01b', tu: 'dữ răn việc trước', hinh: <Giay may={vao(1000, 600, 1.12)}>{SACH}<Hat loai="bui" so={18} /></Giay>},
    {id: 'H1-01c', tu: 'Trai lấy trung hiếu', hinh: (
      <Giay><D ten="can-hai-dia_khong-chu" x={960} y={960} rong={1080} />
        <OGiay chu="trung hiếu" x={620} y={452} luc={0.2} rong={280} xoay={-2} /><OGiay chu="tiết hạnh" x={1302} y={452} luc="gái lấy tiết" rong={280} xoay={2} /></Giay>)},
    {id: 'H1-01d', tu: 'nhưng từ đây trở', hinh: (
      <Giay may={vao(960, 560, 1.06)}><D ten="can-hai-dia_khong-chu" x={960} y={800} rong={640} mo={0.9} />
        {([['trinh-ham', 260, 1], ['nguyet-nga', 480, 1], ['vo-cong', 1450, 0], ['tu-truc', 1660, 0]] as const).map(([a, x, p], i) => <N key={a} ai={a} x={x} y={940} co={0.72} huong={p ? 'phai' : 'trai'} vao="hien" luc={0.8 + i * 0.7} />)}
        <N ai="van-tien" x={960} y={985} co={0.78} vao="hien" luc="đem ra đo" /></Giay>)},

    {id: 'H1-02a', tu: 'Ở quận Đông Thành', hinh: (
      <Canh nen="nha-luc_ngay" may={T}><N ai="luc-ong" bc="vui" x={620} y={920} co={0.95} /><N ai="luc-ba" bc="vui" x={1300} y={920} co={0.95} huong="trai" />
        <N ai="van-tien" bc="vui" x={960} y={950} co={0.95} vao="hien" luc="cậu con trai" the="Lục Vân Tiên" theLuc="Lục Vân Tiên" /></Canh>)},
    {id: 'H1-02b', tu: 'mười sáu tuổi chàng', hinh: (
      <Canh nen="san-truong_ngay" may={T}><N ai="hoc-tro" x={420} y={860} co={0.78} /><N ai="hoc-tro" x={1500} y={860} co={0.78} huong="trai" /><N ai="thay-hoc" x={1240} y={900} co={0.9} huong="trai" />
        <N ai="van-tien" bc="vui" x={840} y={940} tay={[cam('sach-co', 0.9, -110, {ra: 'võ giỏi trong'}), {...GAY, luc: 'võ giỏi trong', dong: 'phay'}]} /></Canh>)},
    {id: 'H1-02c', tu: 'nghe tin triều đình', hinh: (
      <Canh nen="san-truong_ngay" may={vao(960, 600, 1.25)}><N ai="thay-hoc" x={1230} y={925} huong="trai" />
        <N ai="van-tien" bc="vui" x={690} y={935} vao="trai" luc={0.1} doi={[['vào lạy thầy', {nghieng: 26, giay: 0.6}], ['xin về đi', {nghieng: 0}]]} /></Canh>)},
    {id: 'H1-02d', tu: 'chàng nghĩ đơn giản', vao: 'cat', hinh: (
      <Canh nen="san-truong_ngay" may={vao(1000, 610, 1.5)}><N ai="van-tien" bc="vui" x={780} y={940} />
        <OGiay chu="giỏi thì thi" x={1150} y={420} luc="giỏi thì thi" rong={300} xoay={-3} /><OGiay chu="thi thì đỗ" x={1240} y={560} luc="thi thì đỗ" rong={300} xoay={2} /></Canh>)},

    {id: 'H1-03a', tu: 'nhưng thầy nhìn học', hinh: (
      <Canh nen="san-truong_ngay" may={vao(1010, 620, 1.55)}><N ai="thay-hoc" x={1080} y={940} huong="trai" doi={[['thở dài thầy', {bc: 'buon'}]]} /><N ai="van-tien" bc="vui" x={650} y={950} doi={[['con còn xa', {bc: 'ngac-nhien'}]]} /></Canh>)},
    {id: 'H1-03b', tu: 'Thầy trao cho chàng', vao: 'cat', hinh: (
      <Canh nen="san-truong_ngay" may={vao(960, 420, 1.5)}><TayCan dang="ngua" da="gia" x={960} y={590} co={0.85} lat tu={[260, 0]} /><D ten="bua" x={960} y={450} rong={210} giua luc={0.2} kieu="nay" quang="rgba(255,226,150,.9)" noi={4} /></Canh>)},
    {id: 'H1-03c', tu: 'xuống sông lên đèo', hinh: (
      <Canh nen="san-truong_ngay" may={T}><N ai="thay-hoc" bc="buon" x={1200} y={930} huong="trai" doi={[['còn vì sao', {huong: 'phai'}]]} /><N ai="van-tien" bc="ngac-nhien" x={720} y={940} tay={cam('bua', 1.3, -70)} /></Canh>)},

    {id: 'H1-04a', tu: 'Vân Tiên ra tới', hinh: (
      <Canh nen="san-truong_dem-trang" may={T}><N ai="van-tien" bc="buon" x={1000} y={940} doi={[['quay lại hỏi', {huong: 'trai', bc: 'ngac-nhien'}]]} /><N ai="thay-hoc" x={560} y={900} co={0.92} vao="hien" luc="hỏi cho ra" /></Canh>)},
    {id: 'H1-04b', tu: 'thầy dắt tay chàng', tho: {x: 700}, hinh: (
      <Canh nen="san-truong_dem-trang" may={vao(1010, 520, 1.03)}><N ai="thay-hoc" x={1080} y={940} doi={[]} tay={{dang: 'chi', luc: 'chỉ lên trời', dy: -420, dx: -20}} /><N ai="van-tien" bc="ngac-nhien" x={690} y={950} />
        <QuangDen x={1560} y={150} r={250} mau="240,238,205" manh={0.35} /></Canh>)},
    {id: 'H1-04c', tu: 'khi mờ khi tỏ', tho: {x: 700}, hinh: (
      <Canh nen="san-truong_dem-trang" may={vao(1200, 440, 1.2)}><QuangDen x={1560} y={150} r={300} mau="240,238,205" manh={0.4} /><May x={1400} y={205} co={0.55} troi={1.1} /><May x={1640} y={300} co={0.42} troi={-0.5} /></Canh>)},
    {id: 'H1-04d', tu: 'Vầng trăng kia sáng', hinh: (
      <Canh nen="san-truong_dem-trang" may={vao(960, 600, 1.3)}><N ai="thay-hoc" x={1170} y={940} huong="trai" doi={[['đời người cũng', {bc: 'buon'}]]} /><N ai="van-tien" bc="bt" x={730} y={950} /></Canh>)},
    {id: 'H1-04e', tu: 'rồi thầy nói thêm', vao: 'cat', hinh: (
      <Canh nen="san-truong_dem-trang" may={vao(1040, 620, 1.7)}><N ai="thay-hoc" x={1040} y={950} huong="trai" tay={{dang: 'chi', luc: 'gặp chuột con', dy: -90}} /><Suong mau="190,205,240" manh={0.25} /></Canh>)},

    {id: 'H1-05a', tu: 'gặp chuột thì đỗ', hinh: (
      <Giay><D ten="chuot" x={840} y={760} rong={420} kieu="nay" luc={0.05} /><ChuTo chu="?" x={1230} y={560} co={340} luc={0.5} /></Giay>)},
    {id: 'H1-05b', tu: 'tôi cũng xin để', vao: 'cat', hinh: <PhongKe may={vao(985, 540, 1.2)} tay={{dang: 'chi', luc: 'các bạn giữ', ra: -0.4}} tenSach="Lục Vân Tiên" />},

    {id: 'H1-06a', tu: 'Chàng lên đường', vao: 'den', hinh: (
      <Canh nen="duong-nui_ngay" may={T}><N ai="van-tien" bc="vui" x={520} y={940} doi={[[0.2, {x: 960, giay: 4}], ['bỗng nghe tiếng', {bc: 'ngac-nhien'}]]} tay={cam('goi-khan_day', 0.9, 30, {dy: 20})} /></Canh>)},
    {id: 'H1-06b', tu: 'dân làng dắt díu', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 580, 1.12)}><N ai="van-tien" bc="ngac-nhien" x={560} y={950} />
        <N ai="dan-lang-nu" bc="khoc" x={1500} y={880} co={0.85} huong="trai" doi={[[0, {x: 980, giay: 3.4}]]} /><N ai="dan-lang" bc="so" x={1950} y={920} co={0.92} huong="trai" doi={[[0, {x: 1330, giay: 3.6}]]} /><D ten="quang-ganh" x={1960} y={945} co={0.95} di={{luc: 0, x: 1340, giay: 3.6}} />
        <N ai="dan-lang" bc="so" x={1700} y={800} co={0.66} huong="trai" doi={[[0, {x: 1150, giay: 3.4}]]} /></Canh>)},
    {id: 'H1-06c', tu: 'hỏi ra mới biết', hinh: (
      <Canh nen="duong-nui_ngay" may={T}><N ai="van-tien" x={480} y={950} /><N ai="dan-lang" bc="so" x={840} y={940} co={0.95} huong="trai" />
        <Nho nen="duong-nui_ngay" that x={1390} y={500} r={310} z={0.95} tam={[1000, 660]} luc="đảng cướp tên"><N ai="lau-la" bc="gian" x={740} y={860} co={0.8} /><N ai="phong-lai" bc="gian" x={1010} y={920} huong="trai" tay={VK('dai-dao')} the="Phong Lai" theLuc="là Phong Lai" /></Nho></Canh>)},
    {id: 'H1-06d', tu: 'chúng vừa xuống làng', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 600, 1.14)}><Xe x={960} y={900} co={0.66} mo ai="nguyet-nga" bc="so" /><N ai="lau-la" bc="gian" x={420} y={940} tay={VK('giao')} /><N ai="lau-la" bc="gian" x={1500} y={940} huong="trai" tay={VK('dai-dao')} /></Canh>)},
    {id: 'H1-06e', tu: 'dân thương lắm mà', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 620, 1.35)}><N ai="dan-lang" bc="so" x={760} y={940} huong="trai" /><N ai="dan-lang-nu" bc="khoc" x={1130} y={940} huong="trai" /></Canh>)},

    {id: 'H1-07a', tu: 'Vân Tiên nổi giận', vao: 'cat', hinh: <Canh nen="duong-nui_ngay" may={vao(960, 630, 1.7)}><N ai="van-tien" bc="bt" x={960} y={950} doi={[['nổi giận', {bc: 'gian'}]]} /></Canh>},
    {id: 'H1-07b', tu: 'người dân nhìn chàng', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 610, 1.28)}><N ai="van-tien" bc="gian" x={690} y={945} /><N ai="dan-lang" bc="so" x={1220} y={940} huong="trai" tay={{dang: 'mo', luc: 'thôi cậu ơi', dy: -70, dong: 'phay'}} /></Canh>)},
    {id: 'H1-07c', tu: 'chàng không nói thêm', hinh: (
      <Canh nen="duong-nui_ngay" may={lia(1000, 1100, 600, 1.2)}><N ai="van-tien" bc="gian" x={840} y={945} doi={[['ghé bên đường', {x: 1290, y: 890, co: 0.92, giay: 1}]]} /><N ai="dan-lang" bc="so" x={480} y={930} /></Canh>)},
    {id: 'H1-07d', tu: 'bẻ một cành cây', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1100, 620, 1.35)}><N ai="van-tien" bc="gian" x={1000} y={940} tay={{...GAY, luc: 0.3}} ra={['phai', 'xông thẳng vào']} /><Tieng ten="vut" luc={0.2} /></Canh>)},

    {id: 'H1-08a', tu: 'kêu rằng Bớ đảng', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 560, 1.08)}><N ai="van-tien" bc="gian" x={560} y={955} tay={GAY} /><N ai="lau-la" bc="gian" x={1050} y={820} co={0.7} huong="trai" /><N ai="lau-la" bc="gian" x={1600} y={830} co={0.72} huong="trai" /><N ai="phong-lai" bc="gian" x={1350} y={930} huong="trai" tay={VK('dai-dao')} /></Canh>)},
    {id: 'H1-08b', tu: 'Phong Lai mặt đỏ', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 620, 1.6)}><N ai="phong-lai" bc="gian" x={960} y={950} huong="trai" tay={VK('dai-dao', {dong: 'phay', luc: 'hô quân vây'})} /></Canh>)},
    {id: 'H1-08c', tu: 'vây kín bốn phía', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 580, 1.1)}>
        <N ai="lau-la" bc="gian" x={600} y={800} co={0.66} vao="trai" luc={0} tay={VK('giao')} /><N ai="lau-la" bc="gian" x={1330} y={800} co={0.66} huong="trai" vao="phai" luc={0.1} tay={VK('giao')} />
        <N ai="van-tien" bc="gian" x={960} y={910} co={0.9} tay={GAY} /><N ai="lau-la" bc="gian" x={360} y={960} co={0.98} vao="trai" luc={0.1} tay={VK('kiem')} /><N ai="lau-la" bc="gian" x={1560} y={960} co={0.98} huong="trai" vao="phai" luc={0} tay={VK('dai-dao')} /></Canh>)},

    {id: 'H1-09a', tu: 'Vân Tiên tả đột', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 560, 1.06)}><Rung luc="tả đột" manh={8}>
        <N ai="lau-la" bc="gian" x={420} y={930} doi={[['tả đột', {bc: 'so', x: 230, nghieng: -28, giay: 0.45}]]} /><N ai="lau-la" bc="gian" x={1500} y={930} huong="trai" doi={[['hữu xông', {bc: 'so', x: 1700, nghieng: 28, giay: 0.45}]]} />
        <N ai="van-tien" bc="gian" x={960} y={950} huong="trai" doi={[['tả đột', {x: 720, giay: 0.3}], ['hữu xông', {huong: 'phai', x: 1190, giay: 0.4}]]} tay={{...GAY, dong: 'phay'}} /><VetDon x={470} y={690} luc="tả đột" xoay={180} /><VetDon x={1440} y={690} luc="hữu xông" /></Rung>
        <Tieng ten="vut" luc="tả đột" /><Tieng ten="vut" luc="hữu xông" /></Canh>)},
    {id: 'H1-09b', tu: 'khác nào Triệu tử', vao: 'cat', hinh: (
      <Giay><Bong><Ngua ngua="ngua-trang" ai="van-tien-giap" x={560} y={960} co={0.76} phi di={{luc: 0, toi: 1240, giay: 3.6}} /></Bong>
        {[250, 420, 1560, 1720].map((x, i) => <N key={x} ai="lau-la" bongDen x={x} y={900 + i % 2 * 50} co={0.62} huong={i < 2 ? 'phai' : 'trai'} mo={0.55} nghieng={i < 2 ? -8 : 10} />)}<Tieng ten="nhac-ngua" to={0.4} giay={3} /></Giay>)},
    {id: 'H1-09c', tu: 'lâu la bốn phía', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={lui(960, 580, 1.1)}><N ai="van-tien" bc="gian" x={960} y={950} tay={GAY} />
        <N ai="lau-la" bc="so" x={640} y={900} co={0.9} ra={['trai', 'vỡ tan']} /><N ai="lau-la" bc="so" x={1290} y={900} co={0.9} ra={['phai', 'vỡ tan']} /><N ai="lau-la" bc="so" x={760} y={790} co={0.64} ra={['trai', 'bốn phía']} /><N ai="lau-la" bc="so" x={1180} y={790} co={0.64} ra={['phai', 'bốn phía']} />
        <D ten="binh-khi_bo-lai" x={560} y={1010} co={0.7} luc="quăng gươm giáo" kieu="roi" /><D ten="binh-khi_bo-lai" x={1420} y={1020} co={0.8} luc="gươm giáo tìm" kieu="roi" lat /></Canh>)},
    {id: 'H1-09d', tu: 'Triệu tử là Triệu', hinh: (
      <Giay may={vao(960, 540, 1.04)}><Bong><Ngua ngua="ngua-trang" ai="van-tien-giap" x={620} y={960} /></Bong><ChuTo chu="Triệu Tử Long" x={1330} y={430} co={110} luc={0.5} /><GhiChu chu="phá vòng vây ở trận Đương Dương" x={1330} y={570} luc="viên tướng từng" /></Giay>)},
    {id: 'H1-09e', tu: 'bọn lâu la quăng', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 600, 1.16)}><D ten="binh-khi_bo-lai" x={960} y={1030} co={0.9} /><N ai="lau-la" bc="so" x={800} y={860} co={0.8} ra={['trai', 'giáo mà chạy']} /><N ai="lau-la" bc="so" x={1180} y={860} co={0.8} ra={['phai', 'mà chạy']} /></Canh>)},
    {id: 'H1-09f', tu: 'Phong Lai trở tay', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1000, 610, 1.3)}><Rung luc="trúng một gậy"><N ai="phong-lai" bc="gian" x={1210} y={930} huong="trai" khongBong doi={[['trúng một gậy', {bc: 'so'}], ['chết ngay tại', {nghieng: 84, x: 1330, y: 850, giay: 0.6}]]} />
        <N ai="van-tien" bc="gian" x={690} y={950} doi={[['trúng một gậy', {x: 830, nghieng: 12, giay: 0.2}], ['chết ngay tại', {nghieng: 0, bc: 'bt'}]]} tay={GAY} /><VetDon x={1090} y={640} luc="trúng một gậy" /></Rung><Tieng ten="vut" luc="trúng một gậy" /></Canh>)},

    {id: 'H1-10a', tu: 'Dẹp xong chàng nghe', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1000, 600, 1.18)}><Xe x={1240} y={930} co={0.68} /><N ai="van-tien" x={560} y={945} doi={[['còn tiếng khóc', {bc: 'ngac-nhien'}]]} tay={GAY} /></Canh>)},
    {id: 'H1-10b', tu: 'rồi có tiếng thưa', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1180, 580, 1.55)}><N ai="kim-lien" bc="khoc" x={1700} y={915} co={0.8} huong="trai" doi={[[0.1, {x: 1500, giay: 0.8}]]} tay={{dang: 'mo', dy: -90, dx: 60, luc: 'xin cứu cô'}} /><Xe x={1160} y={930} co={0.72} /></Canh>)},
    {id: 'H1-10c', tu: 'và đây là hai', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1000, 580, 1.1)}><Xe x={1290} y={930} co={0.62} /><N ai="van-tien" x={600} y={950} doi={[['khoan khoan ngồi', {x: 520, bc: 'ngac-nhien'}]]} tay={{dang: 'mo', luc: 'khoan khoan ngồi', dy: -90}} /></Canh>)},

    {id: 'H1-11a', tu: 'cứ ngồi yên trong', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(940, 600, 1.2)}><Xe x={1270} y={920} co={0.62} /><N ai="van-tien" x={590} y={950} huong="trai" /></Canh>)},
    {id: 'H1-11b', tu: 'người bây giờ nghe', vao: 'cat', hinh: <PhongKe may={vao(985, 540, 1.15)} tay={{dang: 'moi', luc: 'mà lại sợ', ra: -0.4}} tenSach="Lục Vân Tiên" />},
    {id: 'H1-11c', tu: 'nhưng các bạn thử', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1180, 600, 1.4)}><Xe x={1200} y={930} co={0.74} mo ai="nguyet-nga" bc="so" /><N ai="kim-lien" bc="so" x={1560} y={950} co={0.8} huong="trai" /></Canh>)},
    {id: 'H1-11d', tu: 'có người đàn ông', hinh: (
      <Canh nen="duong-nui_ngay" may={lui(960, 580, 1.05)}><Xe x={1390} y={910} co={0.6} /><N ai="van-tien" x={440} y={945} huong="trai" /><GhiChu chu="tự giữ khoảng cách" x={860} y={1000} luc="tự giữ khoảng" co={46} /></Canh>)},
    {id: 'H1-11e', tu: 'tôi thấy đó là', vao: 'cat', hinh: <PhongKe may={vao(985, 520, 1.35)} tenSach="Lục Vân Tiên" />},

    {id: 'H1-12a', tu: 'Cô gái trong xe', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1000, 600, 1.2)}><Xe x={960} y={920} co={0.8} moLuc={0.3} ai="nguyet-nga" bc="bt" doi={[['đi cùng người', {bc: 'vui'}]]} the="Kiều Nguyệt Nga" theLuc="Kiều Nguyệt Nga" /><N ai="kim-lien" bc="vui" x={1480} y={950} co={0.84} huong="trai" vao="hien" luc="đi cùng người" the="Kim Liên" theLuc="người hầu là" /></Canh>)},
    {id: 'H1-12b', tu: 'cha nàng làm tri', hinh: (
      <Canh nen="duong-nui_ngay" may={T}><N ai="nguyet-nga" x={700} y={940} co={0.95} />
        <Nho nen="dinh-quan_ngay" that x={1300} y={500} r={290} z={0.85} luc={0.3}><N ai="kieu-cong" bc="vui" x={960} y={930} /></Nho><GhiChu chu="Hà Khê" x={1300} y={870} luc="phủ ở Hà" /></Canh>)},
    {id: 'H1-12c', tu: 'nàng xin mời chàng', hinh: (
      <Canh nen="duong-nui_ngay" may={T}><Xe x={1470} y={880} co={0.5} mo /><N ai="nguyet-nga" bc="vui" x={1130} y={940} co={0.96} huong="trai" tay={{dang: 'mo', dy: -60, luc: 'theo về Hà'}} /><N ai="van-tien" x={640} y={950} /></Canh>)},

    {id: 'H1-13a', tu: 'Vân Tiên nghe nói', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 580, 1.16)}><N ai="van-tien" x={700} y={955} doi={[['liền cười', {bc: 'vui'}]]} /><N ai="nguyet-nga" bc="ngac-nhien" x={1230} y={950} co={0.96} huong="trai" /></Canh>)},
    {id: 'H1-13b', tu: 'giúp người mà ngồi', vao: 'cat', hinh: <Canh nen="duong-nui_ngay" may={vao(960, 630, 1.65)}><N ai="van-tien" bc="vui" x={960} y={950} tay={{dang: 'mo', dy: -60, dong: 'phay'}} /></Canh>},
    {id: 'H1-13c', tu: 'nhớ câu kiến ngãi', tho: {y: 440}, hinh: (
      <Giay><N ai="van-tien" x={420} y={1010} co={0.72} /><N ai="nguyet-nga" bc="ngac-nhien" x={1500} y={1010} co={0.7} huong="trai" doi={[['cũng phi anh', {bc: 'vui'}]]} /><Hat loai="la-tre" so={8} /></Giay>)},
    {id: 'H1-13d', tu: 'thấy việc nghĩa mà', hinh: (
      <Giay may={vao(960, 540, 1.05)}><OGiay chu="thấy việc nghĩa mà không làm" x={960} y={330} rong={760} co={52} /><ChuTo chu="không phải anh hùng" x={960} y={590} co={120} luc="không phải anh" /></Giay>)},

    {id: 'H1-14a', tu: 'Nguyệt Nga rút cây', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 610, 1.3)}><N ai="nguyet-nga" bc="vui" x={1170} y={940} co={0.96} huong="trai" tay={cam('tram', 1.1, -120, {luc: 'cây trâm trên'})} doi={[['nàng thẹn quá', {bc: 'buon', huong: 'phai'}]]} /><N ai="van-tien" x={700} y={950} doi={[['ngoảnh mặt không', {huong: 'trai'}]]} /></Canh>)},
    {id: 'H1-14b', tu: 'riêng than Trâm hỡi', vao: 'cat', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(960, 420, 1.35)}><D ten="tram" x={985} y={545} rong={220} giua noi={0} /><TayCan dang="cam" da="nu" x={960} y={640} co={0.85} /></Canh>)},
    {id: 'H1-14c', tu: 'trâm ơi là trâm', hinh: (
      <Canh nen="duong-nui_ngay" may={vao(1050, 620, 1.55)}><N ai="nguyet-nga" bc="buon" x={1120} y={945} tay={cam('tram', 1.1, -120)} doi={[['trách trâm mà', {huong: 'trai', bc: 'vui'}]]} /><N ai="van-tien" x={640} y={950} huong="trai" /></Canh>)},

    {id: 'H1-15a', tu: 'Trâm không nhận', hinh: (
      <Canh nen="duong-nui_chieu" may={T}><N ai="nguyet-nga" bc="vui" x={1200} y={940} co={0.96} huong="trai" tay={cam('giay-viet_trang', 1, -60)} /><N ai="van-tien" x={710} y={950} doi={[['chàng gật', {bc: 'vui', nghieng: 8, giay: 0.3}]]} /></Canh>)},
    {id: 'H1-15b', tu: 'nàng viết một mạch', vao: 'cat', hinh: (
      <Canh nen="duong-nui_chieu" may={vao(960, 400, 1.3)} phu={<MatBan y={640}><D ten="giay-viet_viet-do" x={940} y={800} rong={700} giua xoay={-3} /><TayViet x={1130} y={760} co={1.1} /></MatBan>} />)},
    {id: 'H1-15c', tu: 'chàng đọc mà giật', hinh: (
      <Canh nen="duong-nui_chieu" may={vao(900, 620, 1.5)}><N ai="van-tien" bc="ngac-nhien" x={830} y={950} tay={cam('giay-viet_viet-do', 1, -60, {giuChieu: true})} doi={[['rồi họa lại', {bc: 'vui'}]]} /><N ai="nguyet-nga" bc="vui" x={1260} y={945} co={0.95} huong="trai" /></Canh>)},
    {id: 'H1-15d', tu: 'hai người chia tay', hinh: (
      <Canh nen="duong-nui_chieu" may={lui(960, 560, 1.04)}>
        <Ngua ngua="ngua-nau" x={430} y={910} co={0.62} huong="trai" di={{luc: 'người về phủ', toi: 60, giay: 6}} /><Xe x={760} y={905} co={0.56} mo ai="nguyet-nga" bc="buon" huong="phai" di={{luc: 'người về phủ', dx: -370, giay: 6}} />
        <N ai="van-tien" bc="bt" x={1200} y={950} huong="trai" doi={[['người đi tiếp', {huong: 'phai', x: 1690, giay: 4.5}]]} /></Canh>)},

    {id: 'H1-16a', tu: 'nhưng về tới Hà', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="vuon-hoa_dem-trang" may={vao(1050, 560, 1.08)}><N ai="nguyet-nga" bc="buon" x={960} y={940} /><LapLanh x={1420} y={700} h={90} /><Hat loai="hoa-dao" so={14} /><Tieng ten="go-mo" luc="trống đã sang" to={0.25} giay={3} /></Canh>)},
    {id: 'H1-16b', tu: 'rồi nàng trở vào', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={vao(1050, 600, 1.2)}><N ai="nguyet-nga" x={960} y={940} tay={cam('but-long', 1, 20, {luc: 'lấy bút vẽ', dong: 'viet'})} /><QuangDen x={1330} y={450} r={240} manh={0.35} /></Canh>)},

    {id: 'H1-17a', tu: 'làu làu một tấm', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={vao(960, 400, 1.2)} phu={<MatBan toi y={690}><D ten="den-dau_sang" x={1560} y={860} rong={250} /><QuangDen x={1580} y={600} r={400} manh={0.5} /><D ten="buc-tuong_moi" x={880} y={680} rong={470} giua luc={0.2} /><TayViet x={1090} y={760} co={1} /></MatBan>} />)},
    {id: 'H1-17b', tu: 'trong thơ gọi là', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={vao(960, 600, 1.28)}><N ai="nguyet-nga" x={760} y={940} doi={[['bức chân dung', {bc: 'vui'}]]} /><D ten="buc-tuong_moi" x={1130} y={700} rong={300} giua noi={3} quang="rgba(255,226,170,.55)" /></Canh>)},
    {id: 'H1-17c', tu: 'các bạn hãy để', am: ['de-dem'], vao: 'cat', hinh: <Canh nen="khue-phong_dem" loc={undefined} may={vao(960, 520, 1.5)}><D ten="buc-tuong_moi" x={960} y={530} rong={430} giua noi={3} quang="rgba(255,226,170,.7)" /><VienToi manh={0.7} /></Canh>},
    {id: 'H1-17d', tu: 'nó sẽ theo nàng', am: ['de-dem'], hinh: (
      <Giay dem may={vao(960, 540, 1.04)}><D ten="buc-tuong_moi" x={960} y={540} rong={400} giua noi={4} quang="rgba(255,226,170,.6)" /><LapLanh x={960} y={820} w={900} h={160} so={40} /></Giay>)},
    {id: 'H1-18', tu: 'vơi vơi đất rộng', am: ['de-dem'], tho: {x: 760}, hinh: (
      <Canh nen="khue-phong_dem" may={vao(1000, 580, 1.14)}><N ai="nguyet-nga" bc="buon" x={1010} y={950} /><D ten="buc-tuong_moi" x={660} y={960} co={1.3} /><Hat loai="hoa-dao" so={8} /></Canh>)},
    {id: 'H1-19', lang: 12, nhac: 'nhac-lang-1', am: ['de-dem'], hinh: (
      <Canh nen="khue-phong_dem" may={lui(1000, 580, 1.1)}><N ai="nguyet-nga" bc="buon" x={800} y={950} /><D ten="buc-tuong_moi" x={1090} y={760} rong={230} giua /><QuangDen x={1310} y={490} r={260} manh={0.4} /><Hat loai="hoa-dao" so={14} /></Canh>)},
  ],
};

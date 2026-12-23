// Lời bình cuối phim: quay lại với người viết.
import {Canh, ChiaDoi, ChuTo, D, Giay, GhiChu, Hat, N, PhongKe, QuangDen, Suong, VienToi, type Hoi} from './chung';
import {cam, KhungCui, lia, lui, Nho, OTranh, vao} from './ghep';

const T = vao(960, 600, 1.2);
export const LOI_BINH: Hoi = {
  ma: 'LB', ten: 'Lời bình', giong: ['12_loi-binh'], dau: 1.2,
  canh: [
    {id: 'LB-01a', tu: 'truyện đã hết', vao: 'den', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(970, 540, 1.06)} />},
    {id: 'LB-01b', tu: 'các bạn còn nhớ', hinh: (
      <ChiaDoi trai={<Giay may={[[960, 540, 1]]} vien={false}><N ai="van-tien-mu" bc="buon" x={480} y={940} /><GhiChu chu="Lục Vân Tiên" x={480} y={230} co={46} luc="đó là Vân" /></Giay>}
        phai={<Giay dem may={[[960, 540, 1]]} vien={false}><N ai="do-chieu" bc="buon" x={480} y={940} /><GhiChu chu="Nguyễn Đình Chiểu" x={480} y={230} co={46} luc="cũng là Nguyễn" /></Giay>} />)},
    {id: 'LB-01c', tu: 'nhưng còn một chuyện', vao: 'cat', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 530, 1.28)} tay={{dang: 'chi', luc: 'một chuyện nữa'}} />},
    {id: 'LB-02a', tu: 'năm ông đỗ', hinh: (
      <Giay><Nho nen="lop-hoc-viet_ngay" x={960} y={550} r={400} z={0.86} luc={0}><D ten="le-vat" x={960} y={960} co={0.62} luc="hứa gả con" kieu="nay" /><N ai="do-chieu-tre" bc="vui" x={690} y={940} /><N ai="nha-giau" bc="vui" x={1230} y={940} huong="trai" /></Nho></Giay>)},
    {id: 'LB-02b', tu: 'rồi ông trở về', hinh: (
      <Giay dem><Nho nen="lop-hoc-viet_ngay" x={960} y={550} r={400} z={0.86} luc={0}><N ai="do-chieu" bc="buon" x={720} y={940} /><N ai="nha-giau" bc="gian" x={1200} y={940} huong="trai" doi={[['nhà ấy bội', {huong: 'phai', x: 1360, giay: 1.4}]]} /></Nho></Giay>)},
    {id: 'LB-02c', tu: 'nhà ấy họ Võ', vao: 'den', them: 0.8, hinh: <Giay dem><ChuTo chu="họ Võ" x={960} y={540} co={260} luc={0} /></Giay>},
    {id: 'LB-02d', tu: 'trong truyện cha vợ', hinh: (
      <Canh nen="cua-hang_dem" may={vao(960, 590, 1.14)}><N ai="vo-cong" bc="gian-xao" x={960} y={945} co={0.94} /><GhiChu chu="Võ công" x={960} y={250} co={46} luc="cũng họ Võ" /></Canh>)},
    {id: 'LB-02e', tu: 'ông cố ý hay', vao: 'cat', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 530, 1.26)} tay={{dang: 'moi', luc: 'tôi không dám', ra: 'nhưng cái họ'}} />},
    {id: 'LB-03a', tu: 'ngoài đời không có', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 600, 1.26)}><N ai="ong-tien" bongDen mo={0.25} x={1300} y={930} huong="trai" khongBong ra={['mo', 'nào cho thuốc']} /><N ai="do-chieu" bc="buon" x={760} y={945} /></Canh>)},
    {id: 'LB-03b', tu: 'nhưng năm một nghìn', hinh: (
      <Canh nen="lop-hoc-viet_ngay" may={T}><GhiChu chu="1854" x={960} y={250} co={52} luc={0.6} ra="bà tên là" /><GhiChu chu="Lê Thị Điền" x={960} y={250} co={52} luc="là Lê Thị" /><N ai="do-chieu" bc="bt" x={1200} y={945} huong="trai" doi={[['chịu lấy người', {bc: 'vui'}]]} /><N ai="ba-dien" bc="vui" x={700} y={945} vao="trai" luc="một người con" tay={cam('chen-tra', 1.7, -115)} /></Canh>)},
    {id: 'LB-03c', tu: 'con gái của ông', hinh: (
      <Canh nen="lop-hoc-viet_ngay" may={T}><N ai="do-chieu" bc="vui" x={600} y={945} /><N ai="ba-dien" bc="vui" x={1330} y={945} huong="trai" /><N ai="nguyet-anh" bc="vui" x={960} y={960} co={0.9} vao="hien" luc={0.3} the="Sương Nguyệt Anh" theLuc="Sương Nguyệt Anh" tay={cam('but-long', 1, 20)} /></Canh>)},
    {id: 'LB-03d', tu: 'vậy là cuối cùng', hinh: <Canh nen="lop-hoc-viet_ngay" may={vao(960, 620, 1.5)}><N ai="ba-dien" bc="vui" x={760} y={950} /><N ai="do-chieu" bc="vui" x={1170} y={950} huong="trai" /></Canh>},
    {id: 'LB-04a', tu: 'rồi Pháp đánh', vao: 'den', hinh: (
      <Canh nen="duong-hue_u-am" may={lia(900, 1020, 580, 1.12)}><GhiChu chu="Cần Giuộc" x={760} y={250} co={48} luc="về Cần Giuộc" /><GhiChu chu="Ba Tri" x={1180} y={250} co={48} luc="về Ba Tri" /><N ai="hoc-tro-viet" bc="buon" x={360} y={940} co={0.86} doi={[[0, {x: 640, giay: 7}]]} /><N ai="do-chieu" bc="bt" x={660} y={950} co={0.92} doi={[[0, {x: 940, giay: 7}]]} /><N ai="ba-dien" bc="bt" x={960} y={950} co={0.92} doi={[[0, {x: 1240, giay: 7}]]} /></Canh>)},
    {id: 'LB-04b', tu: 'vẫn dạy học vẫn', hinh: (
      <Giay><OTranh nen="lop-hoc-viet_ngay" x={370} y={510} rong={420} cao={540} z={0.7} chu="dạy học" xoay={-2} luc={0}><N ai="do-chieu" bc="bt" x={960} y={940} tay={cam('sach-co', 1, -110)} /></OTranh><OTranh nen="nha-thuoc_ngay" x={960} y={510} rong={420} cao={540} z={0.7} chu="bốc thuốc" luc="vẫn bốc thuốc"><N ai="do-chieu" bc="bt" x={960} y={940} tay={cam('chen-thuoc_day', 1.3, -90)} /></OTranh><OTranh nen="lop-hoc-viet_dem" x={1550} y={510} rong={420} cao={540} z={0.7} chu="làm thơ" luc="vẫn làm thơ" xoay={2}><N ai="do-chieu" bc="buon" x={960} y={940} tay={cam('giay-viet_viet-do', 1, -60)} /></OTranh></Giay>)},
    {id: 'LB-04c', tu: 'và không hợp tác', hinh: <Canh nen="lop-hoc-viet_dem" may={vao(960, 600, 1.28)}><N ai="do-chieu" bc="bt" x={690} y={950} /><N ai="hoc-tro-viet" bc="buon" x={1220} y={955} co={0.94} huong="trai" tay={cam('but-long', 1, 20, {dong: 'viet'})} /></Canh>},
    {id: 'LB-04d', tu: 'ông mất ở Ba', vao: 'den', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={lui(960, 580, 1.1)}><D ten="giay-viet_viet-do" x={960} y={900} co={1} /><D ten="den-dau_sang" x={1200} y={930} co={1.2} /><QuangDen x={1225} y={750} r={330} manh={0.5} /><GhiChu chu="Ba Tri, 1888" x={960} y={250} co={52} luc="Ba Tri" /><VienToi manh={0.6} /></Canh>)},
    {id: 'LB-04e', tu: 'người viết câu thấy', hinh: (
      <Giay><Nho nen="duong-nui_ngay" x={540} y={560} r={330} z={0.82} luc={0.2}><N ai="van-tien" bc="gian" x={960} y={945} tay={{dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210, dy: -60}} /></Nho><N ai="do-chieu" bc="bt" x={1360} y={945} vao="hien" luc="đã sống đúng" /></Giay>)},
    {id: 'LB-05a', tu: 'còn riêng tôi', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 535, 1.2)} />},
    {id: 'LB-05b', tu: 'Ông quán Ông chài', hinh: <Canh nen="quan-tro_ngay" may={T}><N ai="ong-quan" bc="vui" x={960} y={945} tay={cam('khan-lau', 1.1, -10)} /></Canh>},
    {id: 'LB-05c', tu: 'ông chài ông tiều', vao: 'cat', hinh: <Canh nen="nha-chai_ngay" may={T}><D ten="luoi-danh-ca_phoi" x={1430} y={920} co={0.9} /><N ai="ong-chai" bc="vui" x={860} y={945} /></Canh>},
    {id: 'LB-05d', tu: 'ông tiều bà lão', vao: 'cat', hinh: <Canh nen="rung_binh-minh" may={T}><D ten="bo-cui" x={1370} y={945} co={0.85} /><N ai="ong-tieu" bc="vui" x={860} y={945} /></Canh>},
    {id: 'LB-05e', tu: 'bà lão dệt vải', vao: 'cat', hinh: <Canh nen="nha-det_ngay" may={T}><KhungCui x={1330} y={955} co={0.66} /><N ai="ba-lao" bc="vui" x={720} y={945} /></Canh>},
    {id: 'LB-05f', tu: 'hai kẻ hại', hinh: (
      <Giay><N ai="trinh-ham" bongDen x={640} y={940} vao="hien" luc="Trịnh Hâm" /><N ai="vo-cong" bongDen x={1280} y={940} huong="trai" vao="hien" luc="và Võ công" /><GhiChu chu="Trịnh Hâm" x={640} y={260} co={48} luc="Trịnh Hâm" /><GhiChu chu="Võ công" x={1280} y={260} co={48} luc="và Võ công" /></Giay>)},
    {id: 'LB-05g', tu: 'còn những người kéo', hinh: (
      <Giay><QuangDen x={960} y={640} r={820} mau="255,226,150" manh={0.35} />{(['ong-quan', 'ong-chai', 'ong-tieu', 'ba-lao'] as const).map((a, i) => <N key={a} ai={a} bc="vui" x={390 + i * 380} y={945} co={0.96} huong={i < 2 ? 'phai' : 'trai'} ra={[i < 2 ? 'trai' : 'phai', 'làm xong thì']} />)}</Giay>)},
    {id: 'LB-06a', tu: 'còn chuyện Nguyệt Nga', vao: 'den', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 580, 1.14)}><N ai="nguyet-nga-vai" x={740} y={950} co={0.86} doi={[[0, {x: 960, giay: 9}]]} tay={cam('buc-tuong_cuon', 1, -40)} /><Hat loai="dom-dom" so={44} co={1.5} /></Canh>)},
    {id: 'LB-06b', tu: 'người xưa nghe thế', hinh: <Giay><ChuTo chu="ơn" x={620} y={520} co={280} luc={0} /><ChuTo chu="tiết" x={1300} y={520} co={280} luc={0.3} /></Giay>},
    {id: 'LB-06c', tu: 'người nay thì khó', vao: 'cat', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 530, 1.24)} />},
    {id: 'LB-06d', tu: 'nếu có ai bắt', hinh: (
      <Giay><D ten="buc-tuong_cu" x={1250} y={560} rong={360} giua /><N ai="nguyet-nga" bc="buon" x={660} y={940} /></Giay>)},
    {id: 'LB-06e', tu: 'tôi cũng không đồng', vao: 'cat', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 530, 1.34)} />},
    {id: 'LB-06f', tu: 'nhưng các bạn để', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 600, 1.26)}><Suong mau="190,205,240" manh={0.3} /><N ai="nguyet-nga-vai" x={860} y={950} co={0.92} doi={[[0, {x: 980, giay: 5}]]} tay={cam('buc-tuong_cuon', 1, -40)} /><Hat loai="dom-dom" so={44} co={1.5} /></Canh>)},
    {id: 'LB-06g', tu: 'cha nàng khuyên', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 580, 1.1)}><N ai="kieu-cong" bc="buon" mo={0.85} x={420} y={940} co={0.9} vao="hien" luc={0} ra={['mo', -0.5]} tay={{dang: 'mo', dy: -50}} /><N ai="luc-ong" bc="buon" mo={0.85} x={1500} y={940} co={0.9} huong="trai" vao="hien" luc="cha chàng cũng" ra={['mo', -0.5]} tay={{dang: 'mo', dy: -50}} /><N ai="nguyet-nga-vai" x={940} y={950} co={0.88} doi={[[0, {x: 980, giay: 5}]]} tay={cam('buc-tuong_cuon', 1, -40)} /><Hat loai="dom-dom" so={36} co={1.5} /></Canh>)},
    {id: 'LB-06h', tu: 'những kẻ thật sự', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 575, 1.06)}><N ai="thai-su" bongDen mo={0.8} x={240} y={930} co={0.94} vao="hien" luc="là thái sư" /><N ai="vua-so" bongDen mo={0.8} x={540} y={955} co={0.94} vao="hien" luc="là nhà vua" /><N ai="bui-ong" bongDen mo={0.8} x={1370} y={955} co={0.94} huong="trai" vao="hien" luc="là cha con" /><N ai="bui-kiem" bongDen mo={0.8} x={1670} y={930} co={0.94} huong="trai" vao="hien" luc="con họ Bùi" /><N ai="nguyet-nga-vai" x={960} y={950} co={0.84} /><Hat loai="dom-dom" so={30} co={1.5} /></Canh>)},
    {id: 'LB-06i', tu: 'giữa bao nhiêu người', am: ['de-dem'], hinh: (
      <Canh nen="duong-nui_dem" may={vao(960, 610, 1.4)}><N ai="nguyet-nga-vai" x={900} y={950} co={0.94} doi={[[0, {x: 990, giay: 6}], ['nàng tự chọn', {bc: 'vui'}]]} tay={cam('buc-tuong_cuon', 1, -40)} /><Hat loai="dom-dom" so={60} co={1.6} /></Canh>)},
    {id: 'LB-06j', tu: 'tôi không chắc mình', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 530, 1.3)} />},
    {id: 'LB-07a', tu: 'người ta hay nói', hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(970, 540, 1.12)} tay={{dang: 'moi', luc: 'tôi thì thấy', ra: -0.3}} />},
    {id: 'LB-07b', tu: 'nó chỉ hỏi', vao: 'cat', them: 1.6, hinh: <PhongKe tenSach="Lục Vân Tiên" may={vao(985, 500, 1.55)} />},
    {id: 'LB-08', lang: 10, am: ['lua-chay'], hinh: (
      <Canh nen="nha-chai_dem" may={vao(960, 700, 1.4)}><QuangDen x={960} y={690} r={520} manh={0.45} /><Hat loai="tan-lua" so={16} /><VienToi manh={0.7} /></Canh>)},
  ],
};

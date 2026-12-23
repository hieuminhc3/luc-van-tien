// Lời chào và vài nét về Nguyễn Đình Chiểu.
import {Canh, D, DenDan, Giay, GhiChu, Hat, MatBan, N, PhongKe, QuangDen, TayCan, Tieng, VienToi, type Hoi} from './chung';
import {lui, MatMo, Mua, Nho, OTranh, vao} from './ghep';

export const LOI_CHAO: Hoi = {
  ma: 'P1', ten: 'Lời chào', giong: ['02_loi-chao'], dau: 0.8,
  nhac: [{ten: 'md-1-em-dem', tu: ['P1-01a', 0], den: ['P1-01b', 1.5], to: 0.06, vao: 0.6, ra: 2}],
  canh: [
    {id: 'P1-01a', tu: 'Chào các bạn', hinh: <PhongKe bien="Coder Kể Chuyện" tay={{dang: 'vay', luc: 0.4, ra: 'hôm nay tôi'}} tenSach="Lục Vân Tiên" />},
    {id: 'P1-01b', tu: 'hơn hai nghìn câu', vao: 'cat', hinh: <PhongKe may={vao(985, 520, 1.28)} tay={{dang: 'moi', luc: 'bằng lời nói', ra: 'chỗ nào thơ'}} tenSach="Lục Vân Tiên" />},

    {id: 'P1-02a', tu: 'chắc nhiều bạn từng', hinh: (
      <Giay>
        <D ten="sach_mo" x={960} y={560} rong={620} giua ra="đoạn đánh cướp" noi={5} />
        <OTranh nen="duong-nui_ngay" x={560} y={520} rong={640} cao={500} tam={[960, 640]} z={0.72} luc="đoạn đánh cướp" xoay={-2} chu="đánh cướp">
          <N ai="van-tien" bc="gian" x={960} y={930} tay={{dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210, dong: 'phay'}} /></OTranh>
        <OTranh nen="quan-tro_ngay" x={1360} y={540} rong={640} cao={500} tam={[960, 640]} z={0.72} luc="đoạn ông quán" xoay={2} chu="ghét thương">
          <N ai="ong-quan" bc="vui" x={960} y={930} tay={{dang: 'mo', dy: -60}} /></OTranh>
      </Giay>)},
    {id: 'P1-02b', tu: 'nhưng trước đó có', hinh: (
      <Giay may={vao(960, 540, 1.02)}>
        <OTranh nen="san-truong_ngay" x={420} y={520} rong={400} cao={500} z={0.7} chu="trước đó?" luc={0.1} xoay={-2}><N ai="van-tien" bongDen x={960} y={930} /></OTranh>
        <OTranh nen="duong-nui_ngay" x={960} y={500} rong={460} cao={520} z={0.72} chu="đánh cướp"><N ai="van-tien" bc="gian" x={960} y={930} tay={{dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210}} /></OTranh>
        <OTranh nen="ben-song_chieu" x={1500} y={520} rong={400} cao={500} z={0.7} chu="sau đó?" luc="sau đó họ" xoay={2}><N ai="nguyet-nga" bongDen x={960} y={930} huong="trai" /></OTranh>
      </Giay>)},
    {id: 'P1-02c', tu: 'Ở Nam Bộ ngày', hinh: (
      <Canh nen="duong-hue_ngay" phu={<><GhiChu chu="Nam Bộ ngày trước" x={960} y={120} luc={0.4} ra="nhờ nghe nói" /></>} may={vao(960, 590, 1.14)}>
        <N ai="nguoi-noi-tho" bc="vui" x={960} y={850} co={0.86} tay={{dang: 'mo', dy: -70, luc: 'nói thơ Vân Tiên', dong: 'phay'}} />
        <N ai="dan-viet" bc="vui" x={520} y={890} co={0.84} /><N ai="dan-viet-2" bc="vui" x={1390} y={890} co={0.84} huong="trai" />
        <N ai="hoc-tro-viet" bc="vui" x={300} y={960} co={0.92} /><N ai="dan-viet" bc="vui" x={1640} y={960} co={0.92} huong="trai" />
        
      </Canh>)},
    {id: 'P1-02d', tu: 'hôm nay ta thử', hinh: (
      <Canh nen="duong-hue_ngay" may={vao(960, 640, 1.5)}>
        <N ai="nguoi-noi-tho" bc="vui" x={960} y={880} co={0.94} tay={{dang: 'mo', dy: -70, dong: 'phay'}} />
        <N ai="dan-viet-2" bc="vui" x={560} y={960} co={0.95} /><N ai="dan-viet" bc="vui" x={1360} y={960} co={0.95} huong="trai" />
      </Canh>)},

    {id: 'P1-03', tu: 'nhưng trước hết', hinh: <PhongKe may={vao(985, 560, 1.32)} tay={{dang: 'chi', luc: 'cần biết ai', ra: -0.4}} tenSach="Lục Vân Tiên" />},

    {id: 'P1-04a', tu: 'Ông là Nguyễn', hinh: (
      <Canh nen="lop-hoc-viet_ngay" phu={<><GhiChu chu="Gia Định" x={960} y={76} luc="người Gia Định" ra={-0.3} /></>} may={vao(960, 600, 1.25)}>
        <N ai="do-chieu-tre" bc="vui" x={960} y={930} the="Nguyễn Đình Chiểu" theLuc="Nguyễn Đình Chiểu" />
        
      </Canh>)},
    {id: 'P1-04b', tu: 'ông ra Huế học', hinh: (
      <Canh nen="duong-hue_ngay" phu={<><GhiChu chu="Huế" x={960} y={120} luc="Huế học chờ" ra={-0.3} /></>} may={vao(960, 560, 1.1)}>
        <N ai="do-chieu-tre" bc="vui" x={880} y={940} co={0.95} vao="trai" luc={0} />
        
      </Canh>)},
    {id: 'P1-04c', tu: 'cuối năm một nghìn', vao: 'den', hinh: (
      <Canh nen="duong-hue_ngay" phu={<><GhiChu chu="Cuối năm 1848" x={960} y={120} luc={0.5} ra={-0.3} /></>} may={vao(960, 600, 1.2)}>
        <N ai="do-chieu-tre" bc="bt" x={780} y={940} doi={[['tin nhà tới', {bc: 'ngac-nhien'}]]} />
        <N ai="nguoi-dua-thu" bongDen x={1330} y={930} huong="trai" vao="phai" luc={0.4} />
        <D ten="la-thu" x={1130} y={690} rong={200} giua luc="tin nhà tới" kieu="nay" di={{luc: 'nhà tới mẹ', x: 960, y: 730, giay: 0.8}} />
        
      </Canh>)},
    {id: 'P1-04d', tu: 'Mẹ ông mất', vao: 'cat', hinh: (
      <Canh nen="duong-hue_ngay" loc="xam" may={vao(960, 640, 1.8)}><N ai="do-chieu-tre" bc="ngac-nhien" x={960} y={950} doi={[['ông mất', {bc: 'khoc'}]]} /></Canh>)},

    {id: 'P1-05a', tu: 'ông bỏ thi lên', hinh: (
      <Canh nen="duong-hue_u-am" may={vao(960, 560, 1.12)}>
        <N ai="do-chieu-tre" bc="khoc" x={1500} y={940} huong="trai" doi={[[0.3, {x: 860, giay: 5}]]} />
        <Mua /><Tieng ten="gio" to={0.16} giay={8} />
      </Canh>)},
    {id: 'P1-05b', tu: 'tới Quảng Nam', hinh: (
      <Canh nen="duong-hue_u-am" phu={<><GhiChu chu="Quảng Nam" x={960} y={120} luc="Quảng Nam" /></>} may={vao(960, 640, 1.35)}>
        <N ai="do-chieu-tre" bc="khoc" x={960} y={930} huong="trai" doi={[['ông ngã xuống', {nghieng: -80, y: 860, giay: 0.8}]]} khongBong />
        <Mua />
      </Canh>)},
    {id: 'P1-05c', tu: 'khi cơn bệnh lui', hinh: (
      <MatMo luc="hai mắt ông" giay={2.2} toi={0.03} nhoe={26}><Canh nen="lop-hoc-viet_ngay" may={vao(960, 420, 1.25)}><QuangDen x={960} y={380} r={420} mau="255,244,210" manh={0.4} /></Canh></MatMo>)},

    {id: 'P1-06a', tu: 'người khác có lẽ', vao: 'den', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 640, 1.5)}><N ai="do-chieu" bc="buon" x={960} y={940} doi={[['ông thì không', {bc: 'bt'}]]} /><QuangDen x={1175} y={530} r={200} manh={0.4} /></Canh>)},
    {id: 'P1-06b', tu: 'mãn tang mẹ ông', hinh: (
      <Canh nen="lop-hoc-viet_ngay" may={vao(960, 590, 1.14)}>
        <N ai="do-chieu" bc="bt" x={960} y={840} co={0.9} doi={[['người ta gọi', {bc: 'vui'}]]} the="Cụ Đồ Chiểu" theLuc="cụ Đồ Chiểu" />
        <N ai="hoc-tro-viet" bc="vui" x={520} y={935} co={0.86} /><N ai="hoc-tro-viet" bc="vui" x={1420} y={935} co={0.86} huong="trai" />
        <D ten="chen-thuoc_day" x={1180} y={860} co={1.2} luc="làm thuốc chữa" kieu="nay" />
      </Canh>)},
    {id: 'P1-06c', tu: 'và trong bóng tối', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 600, 1.2)}>
        <N ai="do-chieu" bc="bt" x={720} y={930} doi={[['rồi đọc cho', {bc: 'vui'}]]} />
        <N ai="hoc-tro-viet" bc="bt" x={1270} y={930} co={0.92} huong="trai" tay={{dang: 'cam', vat: 'but-long', vy: 60, vx: -10, dong: 'viet', luc: 'đọc cho học'}} />
        <D ten="giay-viet_viet-do" x={1090} y={960} co={0.9} luc="đọc cho học" /><QuangDen x={1175} y={530} r={260} manh={0.45} />
      </Canh>)},
    {id: 'P1-06d', tu: 'chép lại Truyện ấy', vao: 'cat', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 560, 1.5)} phu={<MatBan toi y={560}>
        <D ten="den-dau_sang" x={1500} y={700} rong={250} /><D ten="sach-co_luc-van-tien" x={920} y={790} rong={400} giua luc="là Lục Vân" kieu="nay" /><QuangDen x={1500} y={430} r={380} manh={0.5} /></MatBan>} />)},

    {id: 'P1-07', tu: 'một người mù', hinh: (
      <Canh nen="lop-hoc-viet_dem" may={vao(960, 580, 1.12)}>
        <N ai="do-chieu" bc="bt" x={560} y={940} /><QuangDen x={1175} y={530} r={260} manh={0.35} />
        <Nho nen="duong-lang_chieu" x={1370} y={540} r={300} z={0.86} tam={[960, 690]} luc="kể chuyện một">
          <N ai="van-tien-mu" bc="bt" x={960} y={930} huong="trai" tay={{dang: 'cam', vat: 'gay', vy: 40}} /></Nho>
      </Canh>)},
    {id: 'P1-08', tu: 'các bạn nhớ giúp', them: 1.2, hinh: <PhongKe may={vao(985, 560, 1.2)} tay={{dang: 'chi', luc: 'cuối phim tôi', ra: 'còn bây giờ'}} tenSach="Lục Vân Tiên" />},
  ],
};
void [lui, DenDan, Hat, TayCan, VienToi];

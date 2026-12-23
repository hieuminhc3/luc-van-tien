// Người kể chuyện của kênh và căn phòng kể chuyện.
import type {ReactNode} from 'react';
import {HINH_AO, TEN_KENH} from '../cau-hinh';
import {Easing, interpolate, random, useCurrentFrame} from 'remotion';
import {doiMoc, tiengDang, useCanh, type Moc} from '../lib/gio';
import {CHU, THO} from '../lib/phong';
import {Canh, type Diem} from './Canh';

const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const NET = '#0F1C3C', DA = '#FCD7A8', DA_TOI = '#F7B68C', AO = '#F55D35', AO_TOI = '#C83E2E', MU = '#D0422D', KEM = '#FFF0D8';

/** vay: vẫy chào; chi: giơ ngón trỏ, dặn dò; moi: xoè tay giới thiệu thứ bên cạnh. */
export type TayKe = {dang: 'vay' | 'chi' | 'moi'; ben?: 'trai' | 'phai'; luc?: Moc; ra?: Moc};
type Nguoi = {tay?: TayKe | TayKe[]; /** hướng mắt nhìn, -1 tới 1 */ nhin?: [number, number]; /** đổi hướng mắt theo lời đọc */ doiNhin?: [Moc, number, number][]; /** không lời thì chỉ mỉm cười */ im?: boolean};

const CanhTay = ({h, t}: {h: TayKe; t: number}) => {
  const k = useCurrentFrame(), c = useCanh(), a = h.luc === undefined ? -99 : doiMoc(c, h.luc), b = h.ra === undefined ? undefined : doiMoc(c, h.ra);
  const q = interpolate(k, [a, a + 15], [0, 1], {...kep, easing: Easing.out(Easing.back(1.3))}) * (b === undefined ? 1 : interpolate(k, [b, b + 12], [1, 0], {...kep, easing: Easing.in(Easing.quad)}));
  if (q <= 0) return null;
  const goc = h.dang === 'vay' ? 13 + Math.sin(t * 7.5) * 10 : h.dang === 'chi' ? 7 + Math.sin(t * 2.6) * 2.5 : 30 + Math.sin(t * 1.7) * 2.5;
  const ngon = h.dang === 'chi' ? ['M-30 -438L-34 -566'] : ['M-38 -440L-56 -532', 'M-12 -450L-16 -560', 'M18 -448L26 -550', 'M44 -430L68 -508'];
  const cai = h.dang === 'chi' ? 'M-46 -398L6 -386' : 'M-40 -396L-96 -446';
  const net = (m: string, d: number) => <g stroke={m} strokeLinecap="round" fill={m}><path d="M0 -330V-400" strokeWidth={52 + d} />{ngon.map((p) => <path key={p} d={p} strokeWidth={34 + d} />)}{h.dang !== 'chi' && <path d={cai} strokeWidth={36 + d} />}<ellipse cy={-408} rx={58 + d / 2} ry={56 + d / 2} stroke="none" /></g>;
  return (
    <g transform={`translate(${h.ben === 'trai' ? 90 : 1140} ${1470 + (1 - q) * 640}) scale(${h.ben === 'trai' ? -1 : 1} 1) rotate(${goc})`}>
      {net(NET, 24)}{net(DA, 0)}
      {h.dang === 'chi' ? <><path d={cai} stroke={NET} strokeWidth={50} strokeLinecap="round" /><path d={cai} stroke={DA} strokeWidth={30} strokeLinecap="round" /><path d="M2 -452V-428M30 -444V-420" stroke={NET} strokeWidth={9} strokeLinecap="round" /></>
        : <path d="M-24 -392Q8 -372 32 -404" stroke={DA_TOI} strokeWidth={9} strokeLinecap="round" fill="none" />}
      <path d="M-84 260C-92 60 -78 -180 -64 -316H64C80 -180 94 60 88 260Z" fill={AO} stroke={NET} strokeWidth={13} strokeLinejoin="round" />
      <path d="M-77 250C-85 60 -71 -170 -58 -300H-22C-40 -150 -46 60 -40 250Z" fill={AO_TOI} />
      <rect x={-72} y={-346} width={144} height={52} rx={20} fill={MU} stroke={NET} strokeWidth={13} />
    </g>
  );
};

/** Nửa người trên. Đơn vị vẽ: đầu rộng khoảng 760, cằm ở y = 972, mặt bàn ở y = 1320. */
const HinhNguoi = ({tay, nhin = [0, 0], doiNhin = [], im}: Nguoi) => {
  const k = useCurrentFrame(), c = useCanh(), t = (c.tuKhung + k) / 30; // tính theo giờ của cả hồi để hai cảnh liền nhau không bị giật
  const tg = im ? null : tiengDang(c, k), mo = tg ? Math.sin(Math.min(1, tg.q * 1.08) * Math.PI) ** 0.7 * (0.65 + 0.35 * random(tg.chu)) : 0, tron = !!tg && /[oôơuư]/.test(tg.chu.normalize('NFC')) && !/[aăâ]/.test(tg.chu);
  const o = Math.floor(t / 3.7), m = t % 3.7 - 1.2 - random('chop' + o) * 1.6, mat = m > 0 && m < 0.16 ? Math.abs(m - 0.08) / 0.08 : 1;
  const nghieng = Math.sin(t * 0.8) * 1.5 + Math.sin(t * 1.9) * 0.5, len = Math.sin(t * 1.6) * 4, may = interpolate(mo, [0, 1], [0, -5]) + (Math.sin(t * 0.63) > 0.72 ? -8 : 0);
  const ds = tay ? (Array.isArray(tay) ? tay : [tay]) : [], r = tron ? 46 : 78, id = 'nk' + c.id;
  let [nx, ny] = nhin;
  for (const [m, x, y] of doiNhin) { const q = interpolate(k, [doiMoc(c, m), doiMoc(c, m) + 7], [0, 1], kep); nx += (x - nx) * q; ny += (y - ny) * q; }
  nx *= 20; ny *= 14;
  return (
    <g strokeLinecap="round" strokeLinejoin="round" fill="none">
      <defs>
        <clipPath id={id + 'm'}><path d="M270 600C270 700 300 800 370 880C430 945 520 972 610 972C720 970 810 930 870 860C920 795 930 700 930 570L850 380L640 300L325 400Z" /></clipPath>
        <clipPath id={id + 'a'}><path d="M103 1330C120 1200 210 1092 345 1060H905C1030 1100 1102 1200 1132 1330L1160 2100H75Z" /></clipPath>
      </defs>
      <g transform={`translate(0 ${len})`}>
        <path d="M103 1330C120 1200 210 1092 345 1060H905C1030 1100 1102 1200 1132 1330L1160 2100H75Z" fill={AO} />
        <g clipPath={`url(#${id}a)`}><path d="M165 1320C220 1200 300 1125 395 1112L360 1320L330 2100H130Z" fill={AO_TOI} /><path d="M300 2100L345 1700Q615 1640 885 1700L930 2100Z" fill={AO_TOI} stroke={NET} strokeWidth={12} /></g>
        <path d="M103 1330C120 1200 210 1092 345 1060H905C1030 1100 1102 1200 1132 1330L1160 2100H75Z" stroke={NET} strokeWidth={16} />
        <ellipse cx={432} cy={1162} rx={29} ry={27} fill={NET} /><ellipse cx={792} cy={1162} rx={29} ry={27} fill={NET} />
        <path d={`M432 1162Q428 1250 ${424 + nghieng * 3} 1420M792 1162Q797 1250 ${800 + nghieng * 3} 1420`} stroke={KEM} strokeWidth={20} />
        {HINH_AO && <path d={HINH_AO} stroke={KEM} strokeWidth={12} />}
        <path d="M495 930V1030Q605 1130 730 1028V930Z" fill={DA} /><path d="M495 930H730V1003Q620 1048 495 988Z" fill="#E6A472" />
        <path d="M365 905C310 915 295 960 310 1010C330 1070 400 1120 470 1150C580 1190 700 1190 790 1150C860 1110 905 1060 915 990C920 935 880 905 820 900L732 955V1028Q610 1130 495 1030V965Z" fill={MU} stroke={NET} strokeWidth={16} />
      </g>
      <g transform={`translate(0 ${len * 1.5}) rotate(${nghieng} 610 1000)`}>
        <path d="M285 590C215 590 195 640 200 680C205 730 240 762 300 748Z" fill={DA_TOI} stroke={NET} strokeWidth={16} /><path d="M925 555C985 550 1006 600 1000 640C995 690 965 722 915 715Z" fill={DA_TOI} stroke={NET} strokeWidth={16} />
        <path d="M270 600C270 700 300 800 370 880C430 945 520 972 610 972C720 970 810 930 870 860C920 795 930 700 930 570L850 380L640 300L325 400Z" fill={DA} />
        <g clipPath={`url(#${id}m)`}><path d="M250 600C270 720 310 810 375 885C440 960 560 990 680 948C520 935 400 880 345 780C310 715 300 660 300 600Z" fill={DA_TOI} /></g>
        <path d="M270 600C270 700 300 800 370 880C430 945 520 972 610 972C720 970 810 930 870 860C920 795 930 700 930 570" stroke={NET} strokeWidth={16} />
        <ellipse cx={450} cy={738} rx={70} ry={26} fill="#F79C80" opacity={0.75} /><ellipse cx={762} cy={722} rx={70} ry={26} fill="#F79C80" opacity={0.75} />
        <path d="M262 645C225 590 205 500 208 420C212 290 270 195 380 145C470 110 560 122 660 125C740 122 800 105 857 75C850 105 842 135 833 165C910 205 955 290 960 400C962 480 958 545 945 602L915 575L870 575C868 510 855 450 842 392C770 395 690 375 647 315C610 370 550 410 475 403C485 375 500 350 515 335C460 375 390 405 325 410L325 590L300 620Z" fill="#1C2E51" stroke={NET} strokeWidth={14} />
        <path d="M272 352C300 250 420 190 540 192C620 195 690 185 755 178C700 230 620 245 530 252C420 262 330 290 272 352Z" fill="#33496E" />
        <path d={`M370 ${500 + may}Q425 ${470 + may} 478 ${502 + may}M705 ${490 + may}Q755 ${448 + may} 812 ${477 + may}`} stroke={NET} strokeWidth={16} />
        {[[443, 630, 443, 636], [753, 614, 754, 621]].map(([gx, gy, ex, ey], i) => (
          <g key={i}>
            <rect x={gx - 126} y={gy - 98} width={252} height={196} rx={62} transform={`rotate(-3 ${gx} ${gy})`} fill="#FFEEDA" stroke={NET} strokeWidth={22} />
            {mat > 0.2 ? <g transform={`translate(${ex + nx} ${ey + ny}) scale(1 ${mat})`}><ellipse rx={28} ry={45} fill={NET} /><circle cx={8} cy={-14} r={11} fill="#fff" /></g> : <path d={`M${ex + nx - 30} ${ey + 8}Q${ex + nx} ${ey + 20} ${ex + nx + 30} ${ey + 8}`} stroke={NET} strokeWidth={12} />}
            <path d={`M${gx - 90} ${gy - 36}L${gx - 58} ${gy - 62}M${gx - 72} ${gy - 20}L${gx - 26} ${gy - 58}`} stroke="#fff" strokeWidth={9} opacity={0.85} />
          </g>))}
        <path d="M566 616Q598 594 632 612M258 600L318 612M886 580L938 562" stroke={NET} strokeWidth={20} />
        <path d="M595 702L585 737L612 738" stroke="#D98A63" strokeWidth={10} />
        {mo < 0.14 ? <path d="M520 803Q605 862 697 795" stroke={NET} strokeWidth={16} />
          : <g><path d={`M${608 - r} 806Q608 ${tron ? 792 : 818} ${608 + r} 801Q${608 + r * 0.86} ${816 + mo * 74} 608 ${818 + mo * 76}Q${608 - r * 0.86} ${818 + mo * 74} ${608 - r} 806Z`} fill="#7A1F22" stroke={NET} strokeWidth={13} /><ellipse cx={608} cy={814 + mo * 46} rx={r * 0.5} ry={mo * 15} fill="#E8705F" /></g>}
      </g>
      {ds.map((h, i) => <CanhTay key={i} h={h} t={t} />)}
    </g>
  );
};

/** Người kể đứng trước trang giấy dó. (x, y) là giữa cổ áo; phần dưới để mép khung hình cắt. */
export const NguoiKe = ({x, y, co = 1, ...n}: Nguoi & {x: number; y: number; co?: number}) => (
  <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, overflow: 'visible'}}><g transform={`translate(${x} ${y}) scale(${0.5 * co}) translate(-612 -1000)`}><HinhNguoi {...n} /></g></svg>
);

const G = '#2B1A26';
const Khung = ({children}: {children: ReactNode}) => <svg viewBox="0 0 2000 1125" style={{position: 'absolute', inset: 0, width: 1920, height: 1080}} strokeLinejoin="round" strokeLinecap="round" fill="none">{children}</svg>;

const TuongSau = ({t}: {t: number}) => (
  <Khung>
    <defs>
      <linearGradient id="nkTuong"><stop offset="0" stopColor="#5A4A58" /><stop offset=".42" stopColor="#8A6C62" /><stop offset=".72" stopColor="#C68348" /><stop offset="1" stopColor="#7D5236" /></linearGradient>
      <linearGradient id="nkTroi" x2="0" y2="1"><stop offset="0" stopColor="#1C2850" /><stop offset="1" stopColor="#4B5C8C" /></linearGradient>
      <clipPath id="nkCua"><circle cx={870} cy={130} r={398} /></clipPath>
    </defs>
    <rect width={2000} height={1125} fill="url(#nkTuong)" /><rect y={888} width={2000} height={240} fill="#2A2032" />
    <rect x={-10} y={-10} width={80} height={914} fill="#4A2E30" stroke={G} strokeWidth={6} /><path d="M39 0V890" stroke="#A8683A" strokeWidth={4} />
    {/* tranh cuộn */}
    <path d="M128 58L208 -8H298L380 58" stroke={G} strokeWidth={5} /><rect x={118} y={80} width={268} height={522} fill="#8E5341" stroke={G} strokeWidth={5} /><rect x={137} y={111} width={231} height={442} fill="#D9C79C" />
    <circle cx={275} cy={258} r={55} fill="#DE7B43" /><path d="M139 282L185 238L237 300L300 262L368 252V449H139Z" fill="#A08573" /><path d="M139 316Q180 316 213 360Q240 282 292 282Q340 290 366 330V449H139Z" fill="#6E5270" /><path d="M139 382Q190 366 243 390Q310 350 366 360V449H139Z" fill="#3C3145" />
    <path d="M280 364V338H268L280 330V318H270L280 308V296H272L292 270V240V270L314 296H306V308L318 318H306V330L320 338H306V364Z" fill="#322637" stroke="#322637" strokeWidth={3} />
    <path d="M165 216Q176 212 182 224Q188 210 199 214M232 183Q241 180 245 191Q249 180 257 183" stroke="#3C3145" strokeWidth={4} /><rect x={314} y={483} width={32} height={44} fill="#B14436" />
    {[57, 598].map((y) => <rect key={y} x={86} y={y} width={334} height={26} rx={8} fill="#6E452F" stroke={G} strokeWidth={6} />)}
    {/* cửa sổ tròn */}
    <circle cx={870} cy={130} r={446} fill="rgba(43,26,38,.28)" /><circle cx={870} cy={130} r={420} fill="url(#nkTroi)" />
    <g clipPath="url(#nkCua)">
      {Array.from({length: 26}, (_, i) => <circle key={i} cx={490 + random('sx' + i) * 760} cy={random('sy' + i) * 330} r={1.6 + random('sr' + i) * 2.6} fill="#F4EBD0" opacity={0.35 + 0.5 * Math.abs(Math.sin(t * 0.9 + i * 2))} />)}
      <path d="M738 -12A114 114 0 1 0 814 160A106 106 0 0 1 738 -12Z" fill="#E9E0C2" style={{filter: 'drop-shadow(0 0 26px rgba(233,224,194,.55))'}} />
      <path d="M440 330L540 236L672 322L805 240L940 330L1080 262L1300 380V560H440Z" fill="#37406E" /><path d="M440 372L542 288L668 370L900 408L1100 350L1300 420V560H440Z" fill="#262B52" />
      <path d="M494 0C560 90 556 160 520 240C540 320 600 380 640 440M553 150C530 200 505 230 486 262M1040 180C1060 100 1110 50 1160 20C1180 60 1220 62 1262 54M1090 0C1130 20 1150 40 1160 60" stroke="#40303D" strokeWidth={17} /><path d="M655 211H591V262H538M1262 140H1216V200H1145V276H1240" stroke="#40303D" strokeWidth={11} />
    </g>
    <circle cx={870} cy={130} r={420} stroke={G} strokeWidth={48} /><circle cx={870} cy={130} r={420} stroke="#6B432F" strokeWidth={38} /><circle cx={870} cy={130} r={424} stroke="#C98A4B" strokeWidth={4} />
    {/* cột và giá sách */}
    <rect x={1518} y={-10} width={66} height={914} fill="#8E5530" stroke={G} strokeWidth={5} /><rect x={1642} y={-10} width={380} height={1150} fill="#3E2A2B" stroke={G} strokeWidth={6} />
    {[78, 318, 560, 804, 1048].map((y, h) => <g key={y}>{Array.from({length: 7}, (_, i) => { const cao = 150 + random(`g${h}${i}`) * 52, x = 1684 + i * 49; return <g key={i}><rect x={x} y={y - cao} width={43} height={cao} fill={['#7A4630', '#93603A', '#6A5560', '#8A5A3A', '#8C4A36', '#3F5C63', '#5E5A72'][(i + h * 3) % 7]} stroke={G} strokeWidth={3} /><rect x={x + 10} y={y - cao + 34} width={23} height={66} fill="#C9A878" opacity={0.75} /><path d={`M${x + 17} ${y - cao + 48}h9M${x + 17} ${y - cao + 62}h9M${x + 17} ${y - cao + 76}h9`} stroke="#5B4038" strokeWidth={3} /></g>; })}<rect x={1642} y={y} width={380} height={15} fill="#7D4F30" stroke={G} strokeWidth={4} /></g>)}
    {/* ghế */}
    <g stroke={G} strokeWidth={7}><path d="M664 470H730L742 830H676ZM1236 470H1302L1296 830H1230Z" fill="#5D3525" />{[[752, 786], [1188, 1222]].map(([a, b]) => <path key={a} d={`M${a} 470H${b}L${b + 4} 830H${a + 4}Z`} fill="#4A2B2A" />)}<path d="M668 428Q990 372 1312 422Q1336 440 1322 474Q990 430 672 482Q646 456 668 428Z" fill="#6B3F2A" /></g><path d="M688 449Q990 402 1284 446" stroke="#C98A4B" strokeWidth={5} />
  </Khung>
);

const Ban = ({t, kieu, tu}: {t: number; kieu?: string; tu?: Moc}) => {
  const k = useCurrentFrame(), c = useCanh(), luc = tu === undefined ? 0 : doiMoc(c, tu), m = kieu ? ['#7E1C18', '#A92A22'] : ['#1D3050', '#2A4871'];
  const lua = Math.sin(t * 6.1) * 3 + Math.sin(t * 9.7) * 2;
  return (
    <Khung>
      <defs>
        <linearGradient id="nkBan"><stop offset="0" stopColor="#6B4448" /><stop offset=".5" stopColor="#8A5743" /><stop offset=".8" stopColor="#C98445" /><stop offset="1" stopColor="#8E5A3C" /></linearGradient>
        <linearGradient id="nkDe"><stop offset="0" stopColor="#B87C35" /><stop offset=".5" stopColor="#F3BE6A" /><stop offset="1" stopColor="#A96C2E" /></linearGradient>
        <linearGradient id="nkNen" x2="0" y2="1"><stop offset="0" stopColor="#FFB04F" /><stop offset=".3" stopColor="#F08A3C" /><stop offset="1" stopColor="#D9532B" /></linearGradient>
      </defs>
      <rect x={262} y={1000} width={1452} height={140} fill="#241B2C" /><path d="M190 1000H264V1140H190ZM1712 1000H1786V1140H1712Z" fill="#5B3632" stroke={G} strokeWidth={6} /><path d="M264 1000H1712V1100Q1630 1090 1616 1034H352Q340 1090 264 1100Z" fill="#6E443B" stroke={G} strokeWidth={6} />
      <path d="M215 795H1740L1865 945H115Z" fill="url(#nkBan)" stroke={G} strokeWidth={7} /><path d="M190 888H700M1260 888H1730M330 815H760M1250 815H1500M520 920H740M1280 920H1776" stroke="#4A2B2E" strokeWidth={3} opacity={0.5} />
      <path d="M115 945H1865V1000H115Z" fill="#76473A" stroke={G} strokeWidth={7} /><path d="M118 958H1860M134 982H1846" stroke="#C98A4B" strokeWidth={4} />
      {/* chồng sách, ống bút */}
      {[[220, 702, '#3B6460'], [238, 754, '#9A4F31'], [220, 806, '#3D5A86']].map(([x, y, m]) => <g key={y}><rect x={x as number} y={y as number} width={262} height={49} rx={6} fill={m as string} stroke={G} strokeWidth={6} /><rect x={(x as number) + 14} y={(y as number) + 11} width={217} height={29} fill="#E0BC86" stroke={G} strokeWidth={4} /><path d={`M${(x as number) + 26} ${(y as number) + 26}h190`} stroke="#B98A56" strokeWidth={3} /></g>)}
      <ellipse cx={590} cy={852} rx={102} ry={14} fill="rgba(43,26,38,.4)" />
      {[[526, 724, 484, 632], [562, 722, 543, 600], [608, 722, 628, 586], [640, 724, 690, 592]].map(([a, b, x, y]) => <g key={a}><path d={`M${a} ${b}L${x} ${y}`} stroke={G} strokeWidth={18} strokeLinecap="butt" /><path d={`M${a} ${b}L${x} ${y}`} stroke="#C98A4B" strokeWidth={9} strokeLinecap="butt" /></g>)}
      <path d="M532 722H640L630 760Q650 778 646 800Q632 832 586 832Q540 832 526 800Q522 778 542 760Z" fill="#3E8183" stroke={G} strokeWidth={6} /><path d="M534 742H638M529 796Q586 814 644 796" stroke="#E3D3A0" strokeWidth={6} />
      {/* nến */}
      <ellipse cx={1560} cy={860} rx={136} ry={16} fill="rgba(43,26,38,.4)" /><rect x={1494} y={522} width={70} height={144} rx={4} fill="url(#nkNen)" stroke={G} strokeWidth={5} /><path d="M1497 540Q1510 548 1516 566Q1522 588 1530 560Q1540 540 1562 546V524H1497Z" fill="#FFC77A" />
      <g transform={`translate(1529 514) skewX(${lua})`}><path d={`M0 ${-104 - lua * 2}C-4 -70 -26 -52 -26 -26C-26 -8 -14 0 0 0S26 -8 26 -26C26 -52 6 -70 0 ${-104 - lua * 2}Z`} fill="#F79A2E" /><path d="M0 -72C-4 -52 -15 -40 -15 -22C-15 -8 -8 -3 0 -3S15 -8 15 -22C15 -40 5 -52 0 -72Z" fill="#FFF6DC" /></g>
      <g stroke={G} strokeWidth={6} fill="url(#nkDe)"><path d="M1508 722H1550V740H1508Z" /><path d="M1440 680H1618Q1590 722 1529 722Q1468 722 1440 680Z" /><rect x={1434} y={664} width={190} height={18} rx={8} /><path d="M1500 792H1558L1572 822Q1616 832 1622 857H1436Q1444 832 1486 822Z" /><circle cx={1529} cy={765} r={37} /></g>
      {k >= luc && <g>
        <path d="M808 812H1172L1222 918V941H758V918Z" fill={m[0]} stroke={G} strokeWidth={7} /><path d="M772 922H1206V934H772Z" fill="#E8D3A2" /><path d="M808 812H1172L1222 918H758Z" fill={m[1]} stroke={G} strokeWidth={7} /><path d="M832 828H1148L1184 903H798Z" stroke="#E2B25C" strokeWidth={4} />
        {kieu ? <text x={990} y={0} transform="translate(0 886) scale(1 .72)" textAnchor="middle" fontFamily={THO} fontSize={70} fill="#F6DFA6">{kieu}</text>
          : <g transform="translate(990 866) scale(1 .5)" stroke="#E2B25C" strokeWidth={5}><circle r={56} /><circle r={42} strokeWidth={3} /><path d="M0 28C-16 8 -14 -14 0 -30C14 -14 16 8 0 28ZM0 28C-26 26 -36 8 -34 -8C-18 -6 -6 8 0 28ZM0 28C26 26 36 8 34 -8C18 -6 6 8 0 28Z" fill="#E2B25C" stroke="#2A4871" strokeWidth={3} /></g>}
        <path d="M1052 938H1088L1100 974L1076 962L1062 974Z" fill="#D0422D" stroke={G} strokeWidth={5} /></g>}
    </Khung>
  );
};

/** Biển tên kênh. `luc` = true: có sẵn từ đầu cảnh. */
export const BienKenh = ({luc = true, x = 948, y = 990, co = 1}: {luc?: Moc | true; x?: number; y?: number; co?: number}) => {
  const k = useCurrentFrame(), a = luc === true ? -99 : doiMoc(useCanh(), luc), q = interpolate(k, [a, a + 16], [0, 1], {...kep, easing: Easing.out(Easing.back(1.4))});
  if (k < a) return null;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) translateY(${(1 - q) * 90}px) scale(${co * (0.85 + 0.15 * q)})`, opacity: Math.min(1, q * 1.5), background: '#302333', borderRadius: 18, padding: 14, boxShadow: '0 10px 22px rgba(15,10,20,.45)'}}>
      <div style={{border: '3px solid #C98A4B', borderRadius: 12, padding: '6px 38px 14px', fontFamily: CHU, fontWeight: 600, fontSize: 64, lineHeight: 1.1, color: '#EBCB92', WebkitTextStroke: '2.2px #EBCB92', whiteSpace: 'nowrap'}}>{TEN_KENH}</div>
    </div>
  );
};

/** Căn phòng kể chuyện: người kể ngồi sau bàn, nến lay. `children` nằm trên mặt bàn, trước người kể. */
export const PhongKe = ({may = [[960, 540, 1]], bien, tenSach, sachTu, children, ...n}: Nguoi & {may?: Diem[]; /** tên in trên cuốn sách đỏ; không khai thì là sách bìa xanh không chữ */ tenSach?: string; /** mốc cuốn sách đóng hiện ra trên bàn */ sachTu?: Moc; /** mốc hiện biển tên kênh; true = có sẵn từ đầu */ bien?: Moc | true; children?: ReactNode}) => {
  const k = useCurrentFrame(), c = useCanh(), t = (c.tuKhung + k) / 30, sang = 0.94 + Math.sin(t * 5.3) * 0.03 + Math.sin(t * 8.9) * 0.03;
  return (
    <Canh may={may} mau="#2A2032">
      <TuongSau t={t} />
      <Khung><g transform="translate(680 130) scale(.5)"><HinhNguoi {...n} /></g></Khung>
      <Ban t={t} kieu={tenSach} tu={sachTu} />
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(circle at 1468px 450px, rgba(255,176,72,.62), rgba(255,150,60,.24) 18%, transparent 44%)', mixBlendMode: 'screen', opacity: sang}} />
      {children}
      <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 54% 46%, transparent 48%, rgba(20,14,34,.55) 100%)'}} />
      {bien !== undefined && <BienKenh luc={bien} />}
    </Canh>
  );
};

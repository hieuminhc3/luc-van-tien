import {Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {TL, VAT, type BieuCam, type TenNV, type TenVat} from '../lib/tai-nguyen';
import {useAnhSang} from './Canh';
import {NhanVat} from './NhanVat';

type P = {
  ten: TenVat; x: number; y: number; /** cỡ so với nhân vật cỡ chuẩn */ co?: number; /** hoặc bề rộng px */ rong?: number;
  /** đặt theo tâm thay vì theo chân */ giua?: boolean; xoay?: number; lat?: boolean; mo?: number;
  luc?: Moc; ra?: Moc; kieu?: 'hien' | 'nay' | 'roi' | 'trai' | 'phai'; noi?: number; quang?: string; di?: {luc: Moc; x?: number; y?: number; xoay?: number; giay?: number; co?: number}; nhoe?: number; bong?: boolean;
};
export const DoVat = ({ten, x, y, co = 1, rong, giua, xoay = 0, lat, mo = 1, luc = 0, ra, kieu = 'hien', noi = 0, quang, di, nhoe, bong}: P) => {
  const k = useCurrentFrame(), c = useCanh(), sang = useAnhSang(), v = VAT[ten];
  if (!v) throw new Error(`Không có đồ vật ${ten}`);
  const a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra);
  const q = luc === 0 && kieu === 'hien' ? 1 : Math.min(1, Math.max(0, (k - a) / 16));
  if (k < a) return null;
  let s = rong ? rong / v.w : TL * v.tl * co, X = x, Y = y, R = xoay;
  if (di) { const m = doiMoc(c, di.luc), e = Easing.inOut(Easing.sin)(Math.min(1, Math.max(0, (k - m) / ((di.giay ?? 1) * 30)))); X += ((di.x ?? x) - x) * e; Y += ((di.y ?? y) - y) * e; R += ((di.xoay ?? xoay) - xoay) * e; s *= 1 + ((di.co ?? 1) - 1) * e; }
  const w = v.w * s, h = v.h * s, e = Easing.out(Easing.cubic)(q);
  const ty = kieu === 'roi' ? -(1 - Easing.bounce(q)) * 220 : 0, tx = kieu === 'trai' ? -(1 - e) * (X + w) : kieu === 'phai' ? (1 - e) * (1920 - X + w) : 0;
  const sc = kieu === 'nay' ? interpolate(q, [0, 0.6, 1], [0.6, 1.08, 1]) : 1;
  const o = (kieu === 'trai' || kieu === 'phai' ? 1 : Math.min(1, q * 1.6)) * (b === undefined ? 1 : interpolate(k, [b, b + 14], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})) * mo;
  if (o <= 0) return null;
  const loc = [sang && !quang ? sang : '', quang ? `drop-shadow(0 0 26px ${quang})` : '', bong ? 'drop-shadow(0 16px 18px rgba(43,27,20,.38))' : '', nhoe ? `blur(${nhoe}px)` : ''].filter(Boolean).join(' ') || undefined;
  return <Img src={staticFile(`vat/${ten}.png`)} style={{position: 'absolute', width: w, height: h, left: X - w / 2 + tx, top: Y - (giua ? h / 2 : h) + ty + Math.sin(k / 26 + x) * noi, opacity: o, filter: loc,
    transform: `rotate(${R + (noi ? Math.sin(k / 33 + x) * noi * 0.12 : 0)}deg) scale(${sc * (lat ? -1 : 1)}, ${sc})`}} />;
};

type N = {
  /** mã con ngựa, ví dụ `ngua-trang` */ ngua: string;
  ai?: TenNV; bc?: BieuCam; x: number; y?: number; co?: number; huong?: 'trai' | 'phai'; di?: {luc?: Moc; toi: number; giay: number; toiY?: number; toiCo?: number}; phi?: boolean; the?: string; mo?: number;
};
/** Ngựa, có hoặc không có người cưỡi. Đi thì đổi hai dáng bước, đứng thì dùng dáng đứng. */
export const Ngua = ({ngua, ai, bc = 'bt', x, y = 940, co = 1, huong = 'phai', di, phi, the, mo = 1}: N) => {
  const k = useCurrentFrame(), c = useCanh(), sang = useAnhSang(), a = di ? doiMoc(c, di.luc ?? 0) : 0;
  const q = di ? Math.min(1, Math.max(0, (k - a) / (di.giay * 30))) : 0, chay = !!di && q > 0 && q < 1, e = q < 1 ? q * (1.25 - 0.25 * q) : 1;
  const X = x + ((di?.toi ?? x) - x) * e, Y = y + ((di?.toiY ?? y) - y) * e, C = co + ((di?.toiCo ?? co) - co) * e;
  const s = TL * C * 1.286, w = 1400 * s, h = 1288 * s, lat = huong === 'trai' ? -1 : 1, nhip = Math.floor(k / 7) % 2;
  const dang = !chay ? 'dung' : phi ? (Math.floor(k / 6) % 2 ? 'phi' : 'buoc-1') : nhip ? 'buoc-1' : 'buoc-2';
  const nhay = chay ? Math.abs(Math.sin(k * Math.PI / 14)) * (phi ? 16 : 7) * C : 0;
  return (
    <>
      {ai && <NhanVat ai={ai} bc={bc} x={X - 95 * TL * C * lat} y={Y - (390 + 330) * TL * C - nhay} co={C} huong={huong} khongBong the={the} mo={mo} />}
      {(['dung', 'buoc-1', 'buoc-2', ...(phi ? ['phi'] : [])]).map((d) => (
        <Img key={d} src={staticFile(`vat/${ngua}_${d}.png`)} style={{position: 'absolute', width: w, height: h, left: X - w / 2, top: Y - h + (d === dang ? -nhay : 0), opacity: d === dang ? mo : 0, transform: `scaleX(${lat})`, filter: sang}} />
      ))}
    </>
  );
};

/** Chim én bay qua khung, đổi dáng cánh theo nhịp. */
export const ChimEn = ({tu, den, luc = 0, giay = 5, co = 1}: {tu: [number, number]; den: [number, number]; luc?: Moc; giay?: number; co?: number}) => {
  const k = useCurrentFrame() - doiMoc(useCanh(), luc), q = k / (giay * 30);
  if (q < 0 || q > 1) return null;
  const x = tu[0] + (den[0] - tu[0]) * q, y = tu[1] + (den[1] - tu[1]) * q + Math.sin(q * Math.PI * 3) * 34, w = 1385 * TL * VAT['chim-en_luon'].tl * co, p = k % 46;
  const dang = p > 28 ? 'luon' : Math.floor(p / 4) % 2 ? 'canh-len' : 'canh-xuong', lat = den[0] < tu[0] ? -1 : 1;
  return <>{(['luon', 'canh-len', 'canh-xuong'] as const).map((d) => <Img key={d} src={staticFile(`vat/chim-en_${d}.png`)} style={{position: 'absolute', width: w, left: x - w / 2, top: y - w / 2, opacity: d === dang ? 1 : 0, transform: `scaleX(${lat}) rotate(${Math.cos(q * Math.PI * 3) * 9}deg)`}} />)}</>;
};

/** Lớp phủ quấn quanh thân (dây trói, mũi tên), truyền vào `phu` của NhanVat; căn theo tâm và chân khung nhân vật. */
export const LopPhu = ({ten, luc = 0}: {ten: 'day-troi-quan-nguoi' | 'mui-ten-tren-nguoi'; luc?: Moc}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), v = VAT[ten], w = v.w * v.tl, h = v.h * v.tl;
  if (k < a) return null;
  return <Img src={staticFile(`vat/${ten}.png`)} style={{position: 'absolute', width: w, height: h, left: 630 - w / 2, top: 1560 - h, opacity: Math.min(1, (k - a + 1) / 5)}} />;
};

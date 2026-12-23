import type {ReactNode} from 'react';
import {Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {daTay, NV, TL, VAT, type BieuCam, type DangTay, type TenNV, type TenVat} from '../lib/tai-nguyen';
import {useAnhSang} from './Canh';
import {TheTen} from './Chu';

type Huong = 'trai' | 'phai';
type Doi = {bc?: BieuCam; huong?: Huong; x?: number; y?: number; co?: number; mo?: number; nghieng?: number; /** giây để đi tới chỗ mới */ giay?: number};
export type Tay = {
  dang: DangTay; luc?: Moc; ra?: Moc;
  /** lệch so với chỗ chuẩn (cạnh thân, ngang đai áo), tính theo ảnh gốc 1260×1560 */
  dx?: number; dy?: number; xoay?: number;
  vat?: TenVat; vx?: number; vy?: number; vxoay?: number; vco?: number; /** vật có chữ thì không lật theo người */ giuChieu?: boolean;
  /** tay đưa qua lại: gảy đàn, viết */
  dong?: 'gay' | 'viet' | 'phay';
};
type P = {
  ai: TenNV; bc?: BieuCam; x: number; y?: number; co?: number; huong?: Huong; doi?: [Moc, Doi][];
  vao?: 'trai' | 'phai' | 'hien' | 'roi'; luc?: Moc; ra?: ['trai' | 'phai' | 'mo', Moc];
  mo?: number; bongDen?: boolean; khongBong?: boolean; nhoe?: number; tay?: Tay | Tay[]; phu?: ReactNode; the?: string; theLuc?: Moc; dung?: boolean; nghieng?: number;
  /** cắt bỏ phần dưới (ngồi sau bàn), tính bằng px trong khung */
  cat?: number; catY?: number;
  /** nhắm mắt ngủ từ mốc này */ ngu?: Moc;
};

// mép thân bên phải ngang đai áo, đơn vị của SVG
const MEP = {'chu-a': 92, tru: 102, thon: 94, to: 116, chuong: 119};
const sx = (u: number) => (u + 50) * 6, sy = (u: number) => (u + 55) * 6;

export const NhanVat = ({ai, bc = 'bt', x, y = 930, co = 1, huong = 'phai', doi = [], vao, luc = 0, ra, mo = 1, bongDen, khongBong, nhoe, tay, phu, the, theLuc, dung, nghieng = 0, catY, ngu}: P) => {
  const k = useCurrentFrame(), c = useCanh(), sang = useAnhSang(), tt = NV[ai];
  const buoc = doi.map(([m, d]) => ({m: doiMoc(c, m), d})).sort((a, b) => a.m - b.m);
  let s = {bc, huong, x, y, co, mo, nghieng}, lucBc = -99, di = 0;
  for (const {m, d} of buoc) {
    if (k < m) break;
    if (d.bc && d.bc !== s.bc) lucBc = m;
    const xa = Math.abs((d.x ?? s.x) - s.x), n = Math.max(1, Math.round((d.giay ?? (xa ? Math.max(0.7, xa / 330) : 0.5)) * 30));
    const q = Math.min(1, (k - m) / n), e = Easing.inOut(Easing.sin)(q);
    const T = (a: number, b?: number) => b === undefined ? a : a + (b - a) * e;
    if (xa > 20 && q < 1) di = Math.sin(q * Math.PI) ** 0.4;
    s = {bc: d.bc ?? s.bc, huong: d.huong ?? s.huong, x: T(s.x, d.x), y: T(s.y, d.y), co: T(s.co, d.co), mo: T(s.mo, d.mo), nghieng: T(s.nghieng, d.nghieng)};
  }
  const a = doiMoc(c, luc);
  let hien = 1;
  if (vao) {
    const q = Math.min(1, Math.max(0, (k - a) / (vao === 'hien' ? 14 : vao === 'roi' ? 12 : 30)));
    if (k < a) return null;
    if (vao === 'hien') hien = q;
    else if (vao === 'roi') { s.y -= (1 - Easing.bounce(q)) * 160; hien = Math.min(1, q * 4); }
    else { const e = Easing.out(Easing.sin)(q); s.x += (vao === 'trai' ? -1 : 1) * (1 - e) * (vao === 'trai' ? s.x + 260 : 2180 - s.x); if (q < 1) di = 1 - q * q; }
  } else if (luc !== 0 && k < a) return null;
  if (ra) {
    const m = doiMoc(c, ra[1]), q = Math.min(1, Math.max(0, (k - m) / (ra[0] === 'mo' ? 24 : 46)));
    if (ra[0] === 'mo') hien *= 1 - q;
    else if (q > 0) { s.huong = ra[0]; s.x += (ra[0] === 'trai' ? -(s.x + 260) : 2180 - s.x) * Easing.in(Easing.sin)(q); di = 1; }
    if (q >= 1) return null;
  }
  for (const b of [bc, ...doi.map(([, d]) => d.bc)]) if (b && !tt.bc.includes(b)) throw new Error(`${ai} không có biểu cảm ${b}`);

  const pha = random(ai) * 100, t = k / 30, tl = TL * s.co;
  const tho = dung ? 0 : Math.sin((t + pha) * 1.9) * 0.0065;
  const nhay = di * Math.abs(Math.sin(k * 0.36)) * 15 * s.co, lac = di * Math.sin(k * 0.36) * 2.2 + (dung ? 0 : Math.sin((t + pha) * 0.9) * 0.45) + s.nghieng;
  const nay = interpolate(k - lucBc, [0, 3, 8], [0, -0.028, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const nac = s.bc === 'khoc' && !dung ? Math.max(0, Math.sin(t * 1.4 + pha)) * Math.sin(t * 21) * 1.6 : 0;
  const run = s.bc === 'so' && !dung ? Math.sin(t * 58) * 1.1 : 0;
  // chớp mắt: mỗi 2,6–5 giây một lần
  const o = Math.floor((k + pha * 7) / 118), trongO = (k + pha * 7) % 118, chop = trongO > 40 + random(`${ai}${o}`) * 60 && trongO < 44 + random(`${ai}${o}`) * 60;
  const nham = !dung && !bongDen && (chop || (ngu !== undefined && k >= doiMoc(c, ngu))) && tt.chop.includes(s.bc);
  const dung_ = new Set<string>([bc, ...doi.flatMap(([, d]) => d.bc ? [d.bc] : [])]);
  const lat = s.huong === 'trai' ? -1 : 1, da = daTay(ai);
  const boc = [bongDen ? 'brightness(0) opacity(.86)' : sang, nhoe ? `blur(${nhoe}px)` : ''].filter(Boolean).join(' ') || undefined;
  const ds = tay ? (Array.isArray(tay) ? tay : [tay]) : [];

  return (
    <>
      {!khongBong && !ai.endsWith('hon-ma') && (
        <div style={{position: 'absolute', left: s.x - tt.bong * 6 * tl, top: s.y - 6.5 * 6 * tl, width: tt.bong * 12 * tl, height: 13 * 6 * tl, opacity: hien * s.mo * (1 - Math.min(0.5, nhay / 40)),
          background: 'radial-gradient(closest-side, rgba(28,18,16,.44), rgba(28,18,16,.28) 60%, transparent)'}} />
      )}
      {/* catY cắt theo đường ngang của khung hình, người có nghiêng thì mép cắt vẫn ngang */}
      <div style={catY === undefined ? undefined : {position: 'absolute', left: -2000, top: -2000, width: 6000, height: 2000 + catY, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: s.x + run + (catY === undefined ? 0 : 2000), top: s.y - nhay + nac + (catY === undefined ? 0 : 2000), width: 0, height: 0, opacity: hien * s.mo, filter: boc}}>
        <div style={{position: 'absolute', width: 1260, height: 1560, left: -630, top: -1482, transformOrigin: '630px 1482px',
          transform: `scale(${tl * lat * (1 - tho - nay)}, ${tl * (1 + tho + nay)}) rotate(${lac * lat}deg)`}}>
          {[...dung_].map((b) => <Img key={b} src={staticFile(`nv/${ai}_${b}${tt.duoi}`)} style={{position: 'absolute', width: 1260, height: 1560, opacity: b === s.bc && !nham ? 1 : 0}} />)}
          {!dung && !bongDen && [...dung_].filter((b) => tt.chop.includes(b)).map((b) => <Img key={b + 'n'} src={staticFile(`nv/${ai}_${b}_nham.svg`)} style={{position: 'absolute', width: 1260, height: 1560, opacity: b === s.bc && nham ? 1 : 0}} />)}
          {phu}
          {ds.map((h, i) => <BanTay key={i} h={h} da={da} mep={MEP[tt.than]} lat={lat} />)}
        </div>
      </div>
      </div>
      {the && <TheTen chu={the} x={s.x} y={s.y - 1400 * tl} luc={theLuc ?? (vao ? luc : 0.5)} />}
    </>
  );
};

const BanTay = ({h, da, mep, lat}: {h: Tay; da: string; mep: number; lat: number}) => {
  const k = useCurrentFrame(), c = useCanh(), a = h.luc === undefined ? -99 : doiMoc(c, h.luc), b = h.ra === undefined ? Infinity : doiMoc(c, h.ra);
  const o = interpolate(k, [a, a + 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) * (b === Infinity ? 1 : interpolate(k, [b, b + 8], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  if (o <= 0) return null;
  const n = k / 30;
  const [ex, ey, er] = h.dong === 'gay' ? [Math.sin(n * 7) * 14, Math.abs(Math.sin(n * 7)) * 26, Math.sin(n * 7) * 7] : h.dong === 'viet' ? [Math.sin(n * 9) * 12 + Math.sin(n * 1.1) * 26, Math.cos(n * 11) * 9, Math.sin(n * 9) * 3]
    : h.dong === 'phay' ? [Math.sin(n * 5) * 24, 0, Math.sin(n * 5) * 12] : [0, Math.sin(n * 1.9) * 4, 0];
  const x = sx(mep + 22) + (h.dx ?? 0) + ex, y = sy(128) + (h.dy ?? 0) + ey + (1 - o) * 40, v = h.vat && VAT[h.vat];
  return (
    <div style={{position: 'absolute', left: x, top: y, width: 0, height: 0, opacity: o, transform: `rotate(${(h.xoay ?? 0) + er}deg)`}}>
      {v && (() => { const w = v.w * v.tl * (h.vco ?? 1), hh = v.h * v.tl * (h.vco ?? 1);
        return <Img src={staticFile(`vat/${h.vat}.png`)} style={{position: 'absolute', width: w, height: hh, left: -w / 2 + (h.vx ?? 0), top: -hh / 2 + (h.vy ?? 0), transform: `scaleX(${h.giuChieu ? lat : 1}) rotate(${h.vxoay ?? 0}deg)`}} />; })()}
      <Img src={staticFile(`tay/ban-tay_${h.dang}_${da}.svg`)} style={{position: 'absolute', width: 384, height: 384, left: -192, top: -192}} />
    </div>
  );
};

/** Bàn tay nổi quay cận, không gắn với người nào. */
export const TayCan = ({dang, da = 'nu', x, y, co = 1, xoay = 0, lat, luc = 0, ra, tu, dong}: {dang: DangTay; da?: string; x: number; y: number; co?: number; xoay?: number; lat?: boolean; luc?: Moc; ra?: Moc; tu?: [number, number]; dong?: 'gay' | 'viet'}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra);
  const e = Easing.out(Easing.cubic)(Math.min(1, Math.max(0, (k - a) / 24))), o = Math.min(1, e * 3) * (b === undefined ? 1 : interpolate(k, [b, b + 12], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const n = k / 30, ex = dong === 'gay' ? Math.sin(n * 7) * 9 : dong === 'viet' ? Math.sin(n * 9) * 6 + Math.sin(n) * 24 : 0, ey = dong === 'gay' ? Math.abs(Math.sin(n * 7)) * 16 : dong === 'viet' ? Math.cos(n * 11) * 5 : Math.sin(n * 1.9) * 3;
  if (o <= 0) return null;
  return <Img src={staticFile(`tay/ban-tay_${dang}_${da}.svg`)} style={{position: 'absolute', width: 384 * co, height: 384 * co, left: x - 192 * co + (1 - e) * (tu?.[0] ?? 0) + ex, top: y - 192 * co + (1 - e) * (tu?.[1] ?? 60) + ey, opacity: o, transform: `scaleX(${lat ? -1 : 1}) rotate(${xoay}deg)`}} />;
};

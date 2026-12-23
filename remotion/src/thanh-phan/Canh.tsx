import {createContext, useContext, type CSSProperties, type ReactNode} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {anhSang, NEN} from '../lib/tai-nguyen';

export const AnhSang = createContext<string | undefined>(undefined);
export const useAnhSang = () => useContext(AnhSang);

/** Một điểm máy quay: [tâm x, tâm y, độ phóng, mốc]. Các điểm cho biết khung hình phải thấy gì; máy đi một mạch thật êm theo `emMay`, nên mốc chỉ còn là ghi chú. */
export type Diem = [number, number, number] | [number, number, number, Moc];
type P = {
  nen?: string; may?: Diem[]; children?: ReactNode; loc?: 'u-am' | 'xam' | 'mo' | 'toi' | 'den'; rong?: number; cao?: number;
  phu?: ReactNode; mau?: string;
};

/** Độ mạnh của máy quay cho cả phim: phần giữ lại so với đường máy ghi trong cảnh, và mức trần trong một cảnh. */
const MAY = {giu: 0.3, phongMoiGiay: 0.006, phongToiDa: 0.04, liaMoiGiay: 7, liaToiDa: 40};

/**
 * Làm êm máy quay. Khung nền là khung hẹp nhất chứa đủ mọi điểm máy ghi trong `may`, nên không mất thứ gì đáng thấy;
 * từ khung đó máy chỉ nhích nhẹ, một mạch từ điểm đầu tới điểm cuối. Muốn cả phim động hơn hay tĩnh hơn thì chỉnh `MAY`.
 */
export const emMay = (may: Diem[], rong: number, cao: number, dai: number): [number, number, number][] => {
  const kep = (v: number, nua: number, het: number) => Math.min(het - nua, Math.max(nua, v));
  const D = may.map(([x, y, p]) => { const z = Math.max(p, rong / 1920, cao / 1080); return {x: kep(x, rong / 2 / z, 1920), y: kep(y, cao / 2 / z, 1080), z}; });
  const x1 = Math.min(...D.map((d) => d.x - rong / 2 / d.z)), x2 = Math.max(...D.map((d) => d.x + rong / 2 / d.z));
  const y1 = Math.min(...D.map((d) => d.y - cao / 2 / d.z)), y2 = Math.max(...D.map((d) => d.y + cao / 2 / d.z));
  const z = Math.max(rong / 1920, cao / 1080, Math.min(rong / (x2 - x1), cao / (y2 - y1)));
  const g = {x: kep((x1 + x2) / 2, rong / 2 / z, 1920), y: kep((y1 + y2) / 2, cao / 2 / z, 1080), z};
  const a = D[0], b = D[D.length - 1], giay = dai / 30;
  const phong = Math.abs(Math.log(b.z / a.z)), lia = Math.hypot(b.x - a.x, b.y - a.y) * z;
  const f = Math.min(MAY.giu, Math.min(MAY.phongToiDa, MAY.phongMoiGiay * giay) / (phong || 1e-6), Math.min(MAY.liaToiDa, MAY.liaMoiGiay * giay) / (lia || 1e-6));
  // điểm rộng hơn trong hai đầu nằm đúng khung nền, điểm kia nhích vào
  const zn = Math.min(a.z, b.z), gx = (a.x + b.x) / 2, gy = (a.y + b.y) / 2;
  return [a, b].map((d) => [g.x + (d.x - gx) * f, g.y + (d.y - gy) * f, g.z * (d.z / zn) ** f]);
};

export const Canh = ({nen, may = [[960, 545, 1.03], [960, 555, 1.09]], children, loc, rong = 1920, cao = 1080, phu, mau}: P) => {
  const k = useCurrentFrame(), c = useCanh();
  if (nen && !NEN.has(nen)) throw new Error(`Không có nền ${nen}`);
  const diem = emMay(may, rong, cao, c.daiHoa);
  const noi = (j: 0 | 1 | 2) => interpolate(k, [0, c.daiHoa], diem.map((d) => d[j]), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
  const z = Math.max(noi(2), rong / 1920, cao / 1080);
  const nx = rong / 2 / z, ny = cao / 2 / z;
  const x = Math.min(1920 - nx, Math.max(nx, noi(0))), y = Math.min(1080 - ny, Math.max(ny, noi(1)));
  const L: Record<string, string> = {'u-am': 'saturate(.62) brightness(.84) hue-rotate(6deg)', xam: 'grayscale(.82) sepia(.28) brightness(1.02)', mo: 'saturate(.75) brightness(1.04)', toi: 'brightness(.62) saturate(.8)', den: 'brightness(.35) saturate(.6)'};
  return (
    <div style={{position: 'absolute', width: rong, height: cao, overflow: 'hidden', backgroundColor: mau ?? '#17120f', filter: loc ? L[loc] : undefined}}>
      <div style={{position: 'absolute', width: 1920, height: 1080, transformOrigin: '0 0', transform: `translate(${rong / 2 - x * z}px, ${cao / 2 - y * z}px) scale(${z})`}}>
        {nen && <Img src={staticFile(`nen/${nen}.png`)} style={{position: 'absolute', width: 1920, height: 1080}} />}
        <AnhSang.Provider value={nen ? anhSang(nen) : undefined}>{children}</AnhSang.Provider>
      </div>
      {phu}
      {loc === 'mo' && <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 45%, rgba(214,230,240,.75) 100%)'}} />}
    </div>
  );
};

/** Chia đôi khung hình. */
export const ChiaDoi = ({trai, phai, luc = 0}: {trai: ReactNode; phai: ReactNode; luc?: Moc}) => {
  const k = useCurrentFrame(), m = doiMoc(useCanh(), luc);
  const mo = interpolate(k, [m, m + 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: -40 * (1 - mo), top: 0, width: 960, height: 1080, overflow: 'hidden'}}>{trai}</div>
      <div style={{position: 'absolute', left: 960 + 40 * (1 - mo), top: 0, width: 960, height: 1080, overflow: 'hidden'}}>{phai}</div>
      <div style={{position: 'absolute', left: 954, top: 0, width: 12, height: 1080 * mo, background: '#F1E4C6', boxShadow: '0 0 18px rgba(0,0,0,.45)'}} />
    </AbsoluteFill>
  );
};

/** Khung tròn hồi tưởng, tông xám, hiện dần rồi tan. */
export const HoiTuong = ({x, y, r, luc = 0.4, ra, that, children}: {/** giữ màu thật: chuyện đang xảy ra ở nơi khác, không phải hồi tưởng */ that?: boolean; x: number; y: number; r: number; luc?: Moc; ra?: Moc; children: ReactNode}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? Infinity : doiMoc(c, ra);
  const o = interpolate(k, [a, a + 22], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)})
    * (b === Infinity ? 1 : interpolate(k, [b, b + 20], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const s: CSSProperties = {position: 'absolute', left: x - r, top: y - r + 5 * Math.sin(k / 38), width: 2 * r, height: 2 * r, borderRadius: '50%', overflow: 'hidden', opacity: o, transform: `scale(${0.9 + 0.1 * o})`};
  return (
    <>
      <div style={{...s, overflow: 'visible', boxShadow: '0 0 0 10px rgba(241,228,198,.92), 0 0 0 14px rgba(43,27,20,.8), 0 0 70px 20px rgba(241,228,198,.35)'}} />
      <div style={{...s, filter: that ? undefined : 'grayscale(.8) sepia(.3)'}}>
        {children}
        <div style={{position: 'absolute', inset: 0, borderRadius: '50%', boxShadow: 'inset 0 0 70px 10px rgba(241,228,198,.65)'}} />
      </div>
    </>
  );
};

/** Hiện / tắt mờ cho bất kỳ phần nào. */
export const Hien = ({luc = 0, ra, nhanh = 12, truot = 0, mo = 1, children}: {luc?: Moc; ra?: Moc; nhanh?: number; truot?: number; mo?: number; children: ReactNode}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra);
  const v = interpolate(k, [a, a + nhanh], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const t = b === undefined ? 1 : interpolate(k, [b, b + nhanh], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (v * t <= 0) return null;
  return <div style={{position: 'absolute', inset: 0, opacity: v * t * mo, transform: truot ? `translateY(${(1 - v) * truot}px)` : undefined}}>{children}</div>;
};

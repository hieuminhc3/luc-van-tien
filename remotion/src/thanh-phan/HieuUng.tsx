import {AbsoluteFill, interpolate, random, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';

type Loai = 'hoa-dao' | 'hoa-le' | 'la-phong' | 'la-tre' | 'tan-lua' | 'bui' | 'dom-dom' | 'mua-ten';
const HINH: Record<string, [string, string[]]> = {
  'hoa-dao': ['M0 -9C7 -8 9 1 0 10C-9 1 -7 -8 0 -9Z', ['#F2A7A0', '#EF8F8C', '#F7C4BA']],
  'hoa-le': ['M0 -8C6 -7 8 1 0 8C-8 1 -6 -7 0 -8Z', ['#FFFDF6', '#F6EFE0', '#FFFFFF']],
  'la-phong': ['M0 -13L3 -5L11 -7L7 0L12 6L4 6L1 13L-2 6L-11 7L-6 0L-11 -6L-3 -5Z', ['#B8472E', '#D0663A', '#9E3527', '#D98B45']],
  'la-tre': ['M-15 0Q0 -6 15 0Q0 6 -15 0Z', ['#5E7F6C', '#46685B', '#7D9A78']],
};
/** Hạt rơi, bay: cánh hoa, lá, tàn lửa, bụi nắng, đom đóm. */
export const Hat = ({loai, so = 22, luc = 0, co = 1, gio = 1}: {loai: Loai; so?: number; luc?: Moc; co?: number; gio?: number}) => {
  const k = useCurrentFrame() + 400, c = useCanh(), a = doiMoc(c, luc), o = interpolate(k - 400, [a, a + 20], [luc === 0 ? 1 : 0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (o <= 0) return null;
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, opacity: o, overflow: 'visible', pointerEvents: 'none'}}>
      {Array.from({length: so}, (_, i) => {
        const r = (s: string) => random(loai + s + i), dai = loai === 'tan-lua' ? 130 + r('d') * 120 : loai === 'bui' || loai === 'dom-dom' ? 300 + r('d') * 200 : 260 + r('d') * 220;
        const q = ((k + r('p') * dai) % dai) / dai, x0 = r('x') * 2100 - 90;
        if (loai === 'tan-lua') return <circle key={i} cx={x0 + Math.sin(k / 16 + i) * 22 + q * 80} cy={1080 - q * 1000} r={(2 + r('r') * 3.5) * co} fill={['#FFC25A', '#FF8B3D', '#FFE29A'][i % 3]} opacity={Math.sin(q * Math.PI) * 0.9} />;
        if (loai === 'bui') return <circle key={i} cx={x0 + Math.sin(k / 60 + i) * 40} cy={r('y') * 1000 + Math.cos(k / 70 + i) * 30} r={(1.6 + r('r') * 2.6) * co} fill="#FFF3CF" opacity={Math.sin(q * Math.PI) * 0.55} />;
        if (loai === 'dom-dom') return <circle key={i} cx={x0 + Math.sin(k / 45 + i) * 60} cy={420 + r('y') * 560 + Math.cos(k / 38 + i * 2) * 34} r={3.6 * co} fill="#F4EE9C" opacity={Math.max(0, Math.sin(k / 13 + i * 1.7)) * 0.85} style={{filter: 'drop-shadow(0 0 7px #EDE97A)'}} />;
        if (loai === 'mua-ten') { // tên bay chéo từ hai phía vào giữa, mỗi mũi chừng nửa giây
          const t = ((k + r('p') * 40) % 40) / 26, ben = i % 2 ? 1 : -1, x = 960 + ben * (1150 - t * 1080), y = -60 + r('y') * 420 + t * 520;
          return t > 1 ? null : <g key={i} transform={`translate(${x} ${y}) rotate(${ben > 0 ? 154 : 26}) scale(${co})`} opacity={Math.min(1, (1 - t) * 5)}><path d="M-70 0H60" stroke="#1C1210" strokeWidth={9} /><path d="M-70 0H60" stroke="#C9A06A" strokeWidth={4} /><path d="M56 -11L88 0L56 11L63 0Z" fill="#B9C2C6" stroke="#1C1210" strokeWidth={3} /><path d="M-82 -13L-54 -13L-42 0L-54 13L-82 13L-70 0Z" fill="#C43A2B" stroke="#1C1210" strokeWidth={3} /></g>;
        }
        const [d, m] = HINH[loai], x = x0 + Math.sin(k / 34 + i * 1.3) * 40 + q * 190 * gio, y = -40 + q * 1170, s = (0.75 + r('s') * 0.75) * co;
        return <path key={i} d={d} fill={m[i % m.length]} stroke="#1C1210" strokeWidth={0.8} strokeOpacity={0.4} transform={`translate(${x} ${y}) rotate(${k * (1 + r('v') * 1.6) + r('g') * 360}) scale(${s} ${s * (0.5 + 0.5 * Math.abs(Math.cos(k / 19 + i)))})`} />;
      })}
    </svg>
  );
};

/** Quầng lửa đèn, nến lay nhẹ. */
export const QuangDen = ({x, y, r = 260, mau = '255,176,84', manh = 0.5, tat}: {x: number; y: number; r?: number; mau?: string; manh?: number; tat?: Moc}) => {
  const k = useCurrentFrame(), c = useCanh(), t = tat === undefined ? 1 : interpolate(k, [doiMoc(c, tat), doiMoc(c, tat) + 7], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const n = 0.86 + 0.09 * Math.sin(k / 3.1 + x) + 0.05 * Math.sin(k / 1.7 + y);
  return <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, mixBlendMode: 'screen', opacity: n * manh * t, background: `radial-gradient(closest-side, rgba(${mau},.95), rgba(${mau},.35) 45%, transparent)`}} />;
};

/** Sương hoặc khói trôi ngang. */
export const Suong = ({mau = '226,236,240', manh = 0.5, y = 620, cao = 520, nhanh = 1}: {mau?: string; manh?: number; y?: number; cao?: number; nhanh?: number}) => {
  const k = useCurrentFrame();
  return (
    <div style={{position: 'absolute', inset: 0, overflow: 'hidden', opacity: manh}}>
      {[0, 1, 2, 3, 4, 5].map((i) => { const w = 900 + random('w' + i) * 700, x = ((random('x' + i) * 2900 + k * (0.5 + random('v' + i) * 0.8) * nhanh) % (1920 + w)) - w; return (
        <div key={i} style={{position: 'absolute', left: x, top: y - cao / 2 + random('y' + i) * cao * 0.7, width: w, height: cao * (0.45 + random('h' + i) * 0.3), background: `radial-gradient(closest-side, rgba(${mau},.8), rgba(${mau},.3) 55%, transparent)`}} />); })}
    </div>
  );
};

/** Vòng sóng loang trên mặt nước. */
export const GonSong = ({x, y, luc = 0, r = 300, so = 4, lap = true}: {x: number; y: number; luc?: Moc; r?: number; so?: number; lap?: boolean}) => {
  const k = useCurrentFrame() - doiMoc(useCanh(), luc);
  if (k < 0) return null;
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080}}>
      {Array.from({length: so}, (_, i) => { const t = k - i * 22; if (t < 0) return null; const q = lap ? (t % 130) / 130 : Math.min(1, t / 130); return <ellipse key={i} cx={x} cy={y} rx={20 + q * r} ry={(20 + q * r) * 0.2} fill="none" stroke="#DCE8F0" strokeWidth={4 * (1 - q) + 0.8} opacity={(1 - q) * 0.75} />; })}
    </svg>
  );
};

/** Lấp lánh vệt trăng trên nước. */
export const LapLanh = ({x, y, w = 260, h = 300, so = 26}: {x: number; y: number; w?: number; h?: number; so?: number}) => {
  const k = useCurrentFrame();
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080}}>
      {Array.from({length: so}, (_, i) => { const p = random('ly' + i), l = 24 + random('lw' + i) * 60; return <rect key={i} x={x + (random('lx' + i) - 0.5) * w * (0.4 + p) - l / 2} y={y + p * h} width={l} height={3.4} rx={1.7} fill="#F2F0DC" opacity={Math.max(0, Math.sin(k / 11 + i * 2.1)) * 0.6} />; })}
    </svg>
  );
};

/** Viền tối ấm quanh khung. */
export const VienToi = ({manh = 0.5}: {manh?: number}) => <AbsoluteFill style={{background: `radial-gradient(ellipse at center, transparent 52%, rgba(20,10,8,${manh}) 100%)`, pointerEvents: 'none'}} />;

/** Màn đen mở hoặc đóng ở đầu cảnh (giữ `tre` giây rồi đổi trong `giay` giây). */
export const ManDen = ({tu, den, tre = 0, giay = 0.6, mau = '#0F0A08'}: {tu: number; den: number; tre?: number; giay?: number; mau?: string}) => {
  const k = useCurrentFrame();
  return <AbsoluteFill style={{background: mau, opacity: interpolate(k, [tre * 30, (tre + giay) * 30], [tu, den], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />;
};
export const DenDan = ({luc, giay = 0.5, toi = 1}: {luc: Moc; giay?: number; toi?: number}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc);
  return <AbsoluteFill style={{background: '#0F0A08', opacity: interpolate(k, [a, a + giay * 30], [0, toi], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />;
};

/** Vệt nắng (bóng cửa) trườn qua sàn để chỉ thời gian trôi. */
export const NangTroi = ({vong = 3, y = 760}: {vong?: number; y?: number}) => {
  const k = useCurrentFrame(), c = useCanh(), q = (k / c.daiHoa * vong) % 1;
  return <div style={{position: 'absolute', left: -500 + q * 2300, top: y, width: 520, height: 330, transform: 'skewX(-38deg)', opacity: Math.sin(q * Math.PI) * 0.5, background: 'linear-gradient(90deg, rgba(255,238,190,.95) 46%, transparent 46%, transparent 54%, rgba(255,238,190,.95) 54%)', filter: 'blur(5px)', mixBlendMode: 'soft-light'}} />;
};

/** Vệt tua ngược: vạch ngang chạy nhanh. */
export const TuaNguoc = ({giay = 1.4}: {giay?: number}) => {
  const k = useCurrentFrame(), o = interpolate(k, [0, 4, giay * 30 - 8, giay * 30], [0, 0.85, 0.7, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (o <= 0) return null;
  return (
    <AbsoluteFill style={{opacity: o, background: 'rgba(241,228,198,.22)'}}>
      {Array.from({length: 26}, (_, i) => <div key={i} style={{position: 'absolute', left: 1920 - ((k * (70 + random('t' + i) * 90) + random('q' + i) * 2400) % 2700), top: random('r' + i) * 1080, width: 260 + random('u' + i) * 560, height: 3 + random('h' + i) * 7, background: i % 3 ? '#F1E4C6' : '#8A6A48', opacity: 0.6, borderRadius: 4}} />)}
    </AbsoluteFill>
  );
};

/** Cụm mây vẽ nét, trôi ngang sau lưng nhân vật; `lui` thì mây dạt ra và mờ đi. */
export const May = ({x, y, co = 1, troi = 0.5, lui, huong = 1}: {x: number; y: number; co?: number; troi?: number; lui?: Moc; huong?: 1 | -1}) => {
  const k = useCurrentFrame(), c = useCanh(), a = lui === undefined ? Infinity : doiMoc(c, lui), q = a === Infinity ? 0 : interpolate(k, [a, a + 70], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <svg width={520 * co} height={190 * co} viewBox="0 0 520 190" style={{position: 'absolute', left: x - 260 * co + k * troi + huong * q * 420, top: y - 95 * co - q * 60, opacity: 1 - q, overflow: 'visible'}}>
      <path d="M40 160C6 160 0 112 44 108C40 66 96 44 126 74C146 18 238 8 262 62C300 30 366 46 368 92C410 70 456 92 450 126C506 122 514 160 474 160Z" fill="#FDF8EA" stroke="#1C1210" strokeWidth={4.5} strokeLinejoin="round" />
      <path d="M96 132C110 112 138 116 142 134M250 116C266 92 304 98 308 124M372 138C384 124 404 128 408 140" fill="none" stroke="#C9BFA2" strokeWidth={4} strokeLinecap="round" />
    </svg>
  );
};

/** Sóng dâng ở mép dưới khung, có viền bọt sáng. */
export const SongVo = ({y = 900, manh = 1, mau = '#5E8CA0'}: {y?: number; manh?: number; mau?: string}) => {
  const k = useCurrentFrame();
  const d = (o: number, h: number, v: number) => Array.from({length: 61}, (_, i) => { const x = -100 + i * 36; return `${i ? 'L' : 'M'}${x} ${(y + o + Math.sin(x / 150 + k / 17 * v) * h + Math.sin(x / 67 - k / 23 * v + o) * h * 0.35).toFixed(1)}`; }).join('');
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, opacity: manh, overflow: 'visible'}} strokeLinejoin="round" strokeLinecap="round">
      {[[0, 15, 1, 1], [52, 13, -1.2, 0.86], [112, 11, 1.5, 0.74]].map(([o, h, v, b], i) => (
        <g key={i} style={{filter: `brightness(${b})`}}><path d={d(o, h, v) + 'V1300H-100Z'} fill={mau} stroke="#22404E" strokeWidth={4} /><path d={d(o + 9, h, v)} fill="none" stroke="#B9DDE6" strokeWidth={6} opacity={0.75} /></g>
      ))}
    </svg>
  );
};

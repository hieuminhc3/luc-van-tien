// Các trang đồ hoạ trên giấy dó và vài lớp ghép dùng lại nhiều lần.
import type {ReactNode} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {TEN_KENH, TIEU_DE} from '../cau-hinh';
import {CHU, MAU, THO} from '../lib/phong';
import {Canh, type Diem} from './Canh';
import {GhiChu, VetCo} from './Chu';
import {DoVat} from './DoVat';
import {TayCan} from './NhanVat';

const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const useTien = (luc: Moc, giay = 0.6, em = Easing.inOut(Easing.sin)) => { const k = useCurrentFrame(), a = doiMoc(useCanh(), luc); return interpolate(k, [a, a + giay * 30], [0, 1], {...kep, easing: em}); };

/** Trang giấy dó có viền triện mảnh. */
export const Giay = ({children, may = [[960, 540, 1.0], [960, 540, 1.045]], vien = true, dem}: {children?: ReactNode; may?: Diem[]; vien?: boolean; dem?: boolean}) => (
  <Canh nen="giay-do" may={may}>
    <AbsoluteFill style={{background: dem ? 'radial-gradient(ellipse at 50% 35%, rgba(38,52,92,.86), rgba(20,26,50,.95))' : 'radial-gradient(ellipse at center, rgba(250,226,184,.42), rgba(196,142,82,.5) 100%)'}} />
    {vien && (
      <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}} fill="none" stroke={dem ? '#C9B283' : '#A5532F'} strokeWidth={3} opacity={0.55}>
        <rect x={54} y={54} width={1812} height={972} /><rect x={66} y={66} width={1788} height={948} strokeWidth={1.4} />
        {[[54, 54, 1, 1], [1866, 54, -1, 1], [54, 1026, 1, -1], [1866, 1026, -1, -1]].map(([x, y, a, b], i) => <path key={i} transform={`translate(${x} ${y}) scale(${a} ${b})`} d="M0 78H50V24H24V50H78V0" />)}
      </svg>
    )}
    {children}
  </Canh>
);

/** Dấu tên kênh nhỏ. */
export const TenKenh = ({x = 1700, y = 990, co = 34, mau = MAU.sonDam}: {x?: number; y?: number; co?: number; mau?: string}) => (
  <div style={{position: 'absolute', left: x, top: y, transform: 'translate(-50%,-50%)', display: 'flex', alignItems: 'center', gap: co * 0.4, fontFamily: CHU, fontWeight: 600, fontSize: co, color: mau, whiteSpace: 'nowrap'}}>
    <svg width={co * 1.15} height={co * 1.15} viewBox="0 0 40 40"><rect width={40} height={40} rx={5} fill={MAU.son} /><path d="M9 28C16 22 20 16 21 8C24 15 27 22 32 27" stroke="#F8EBCB" strokeWidth={3.2} fill="none" strokeLinecap="round" /><path d="M13 32H28" stroke="#F8EBCB" strokeWidth={2.6} strokeLinecap="round" /></svg>
    {TEN_KENH}
  </div>
);

export const TieuDe = () => {
  const a = useTien(0.1, 0.6), b = useTien(0.3, 0.9), c = useTien(1.2, 0.7);
  return (
    <Giay>
      <div style={{position: 'absolute', left: 0, right: 0, top: 214, textAlign: 'center', fontFamily: CHU, fontWeight: 600, fontSize: 58, letterSpacing: 26, color: MAU.sonDam, opacity: a}}>{TIEU_DE.tren}</div>
      <div style={{position: 'absolute', left: 260, right: 260, top: 300, height: 330}}><VetCo hat="tieude" tien={b} mau="#B3261E" mo={0.97} />
        <div style={{position: 'relative', textAlign: 'center', fontFamily: THO, fontSize: 224, lineHeight: '316px', color: '#F8EBCB', opacity: b}}>{TIEU_DE.chinh}</div></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 690, textAlign: 'center', fontFamily: THO, fontSize: 96, color: MAU.muc, opacity: c, transform: `translateY(${(1 - c) * 20}px)`}}>{TIEU_DE.duoi}</div>
      <TenKenh x={960} y={905} co={42} />
    </Giay>
  );
};

/** Vầng trăng xẻ làm đôi. */
export const TrangDoi = ({x, y, r, tach, lucTach = 0.6}: {x: number; y: number; r: number; tach: number; lucTach?: Moc}) => {
  const k = useCurrentFrame(), q = useTien(lucTach, 2.2), d = tach * q;
  const nua = (b: 1 | -1) => (
    <g transform={`translate(${x + b * d} ${y + Math.sin(k / 40 + b) * 5}) rotate(${b * 7 * q})`}>
      <path d={`M0 ${-r}A${r} ${r} 0 0 ${b > 0 ? 1 : 0} 0 ${r}L${7} ${r * 0.62}L${-9} ${r * 0.3}L${8} ${-r * 0.05}L${-7} ${-r * 0.42}Z`} fill="#F6EDCF" stroke="#C9B283" strokeWidth={3} />
      <circle cx={b * r * 0.46} cy={-r * 0.28} r={r * 0.13} fill="#E6D9B0" /><circle cx={b * r * 0.32} cy={r * 0.36} r={r * 0.09} fill="#E6D9B0" />
    </g>
  );
  return <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, overflow: 'visible', filter: 'drop-shadow(0 0 46px rgba(246,237,207,.6))'}}>{nua(-1)}{nua(1)}</svg>;
};

/** Biển dâng rồi rút, để lại ruộng dâu. */
export const BeDau = ({dang, rut}: {dang: Moc; rut: Moc}) => {
  const k = useCurrentFrame(), a = useTien(dang, 2.6), b = useTien(rut, 3.4), muc = 860 - a * 400 + b * 720;
  const song = (o: number, h: number) => `M-100 1200V${muc + o}` + Array.from({length: 12}, (_, i) => `Q${-100 + i * 180 + 45 + Math.sin(k / 30 + o) * 20} ${muc + o - h - Math.sin(k / 22 + i) * 10} ${-100 + i * 180 + 90} ${muc + o}T${-100 + (i + 1) * 180} ${muc + o}`).join('') + 'V1200Z';
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}>
      <circle cx={1440} cy={300} r={86} fill="#D8683F" opacity={0.85} />
      <path d="M0 700Q240 560 470 660T980 640T1500 650T1920 610V1080H0Z" fill="#C9B98C" stroke="#1C1210" strokeWidth={4} />
      <path d="M0 780Q480 700 960 760T1920 740V1080H0Z" fill="#B79F68" stroke="#1C1210" strokeWidth={4} />
      {Array.from({length: 27}, (_, i) => { const h = Math.floor(i / 9), x = 120 + (i % 9) * 212 + h * 40, y = 800 + h * 95, m = Math.min(1, Math.max(0, b * 2.2 - 0.6 - random('d' + i) * 0.5)), s = (0.85 + h * 0.22) * m; return (
        <g key={i} transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(k / 26 + i) * 2})`} stroke="#1C1210" strokeWidth={3} strokeLinejoin="round">
          <path d="M0 0C-3 -26 3 -40 0 -70" fill="none" strokeWidth={6} />
          {[[-26, -52, -28], [26, -58, 24], [-18, -82, -16], [20, -88, 18], [0, -106, 0]].map(([p, q, g], j) => <path key={j} transform={`translate(${p} ${q}) rotate(${g})`} d="M0 20C-22 8 -20 -14 0 -26C20 -14 22 8 0 20Z" fill={j % 2 ? '#7F9A55' : '#6C8A4A'} />)}
        </g>); })}
      <g stroke="#1C1210" strokeWidth={4} strokeLinejoin="round"><path d={song(0, 60)} fill="#6E9AA6" /><path d={song(70, 50)} fill="#4F7F90" /><path d={song(150, 44)} fill="#3C6779" /></g>
    </svg>
  );
};

/** Trang từ điển: `tu` hiện trên trang, vệt vàng chạy qua ở mốc `lucTo`, dòng `ghiChu` hiện dưới trang cùng lúc. */
export const TuDien = ({tu, loai = 'danh từ', nghia, ghiChu, luc = 0.2, lucTo = 1.5}: {tu: string; loai?: string; nghia: ReactNode; ghiChu?: string; luc?: Moc; lucTo?: Moc}) => {
  const q = useTien(luc, 0.7), g = useTien(lucTo, 0.8);
  return (
    <Giay>
      <div style={{position: 'absolute', left: 430, top: 190, width: 1060, height: 690, background: '#FBF4E0', border: '3px solid #1C1210', boxShadow: '18px 20px 0 rgba(110,28,23,.25), 0 24px 40px rgba(43,27,20,.3)', transform: `translateY(${(1 - q) * 60}px) rotate(-1.2deg)`, opacity: q, padding: '58px 84px', boxSizing: 'border-box', fontFamily: CHU, color: MAU.muc}}>
        <div style={{fontSize: 30, letterSpacing: 4, borderBottom: '2px solid #1C1210', paddingBottom: 12, display: 'flex', justifyContent: 'space-between'}}><span>{tu[0].toUpperCase()}</span><span>TỪ ĐIỂN TIẾNG VIỆT</span></div>
        <div style={{marginTop: 48, fontSize: 96, fontWeight: 600, position: 'relative', display: 'inline-block'}}>
          <span style={{position: 'absolute', left: -14, right: -14, bottom: 14, height: 34, background: 'rgba(217,174,82,.6)', transform: `scaleX(${g})`, transformOrigin: '0 50%'}} /><span style={{position: 'relative'}}>{tu}</span></div>
        <div style={{fontSize: 42, fontStyle: 'italic', fontWeight: 500, color: MAU.son, marginTop: 6}}>{loai}</div>
        <div style={{fontSize: 48, lineHeight: 1.45, marginTop: 26, fontWeight: 600}}>{nghia}</div>
      </div>
      {ghiChu && <GhiChu chu={ghiChu} x={960} y={948} co={38} luc={lucTo} />}
    </Giay>
  );
};

/** Mặt bàn gỗ ở tiền cảnh, đặt trong `phu` của Canh để quay cận đồ vật. */
export const MatBan = ({y = 660, toi, children}: {y?: number; toi?: boolean; children?: ReactNode}) => (
  <AbsoluteFill>
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, filter: toi ? 'brightness(.72) saturate(.85) hue-rotate(-8deg)' : undefined}}>
      <path d={`M-20 ${y + 26}Q480 ${y + 4} 960 ${y}T1940 ${y + 22}V1100H-20Z`} fill="#8E5A3C" stroke="#1C1210" strokeWidth={7} />
      <path d={`M-20 ${y + 44}Q480 ${y + 22} 960 ${y + 18}T1940 ${y + 40}`} fill="none" stroke="#B27A52" strokeWidth={6} opacity={0.7} />
      {[90, 170, 262, 352].map((o, i) => <path key={i} d={`M-20 ${y + o + 20}Q${300 + i * 160} ${y + o - 14} 960 ${y + o}T1940 ${y + o + 12}`} fill="none" stroke="#6E4028" strokeWidth={3} opacity={0.55} />)}
    </svg>
    {children}
  </AbsoluteFill>
);

/** Bàn tay cầm bút viết, quay cận. */
export const TayViet = ({x, y, co = 1, da = 'nu', luc = 0}: {x: number; y: number; co?: number; da?: string; luc?: Moc}) => {
  const k = useCurrentFrame(), n = k / 30, e = useTien(luc, 0.6), dx = Math.sin(n * 9) * 6 + Math.sin(n * 0.9) * 90 * co, dy = Math.cos(n * 11) * 5 + (1 - e) * 120;
  return (
    <div style={{position: 'absolute', left: dx, top: dy, opacity: e}}>
      <DoVat ten="but-long" x={x - 8 * co} y={y - 26 * co} rong={260 * co} giua xoay={8} />
      <TayCan dang="cam" da={da} x={x} y={y} co={co} luc={luc} />
    </div>
  );
};

/** Ô giấy nhỏ mang vài chữ: lời hứa, tên gọi, điều kiện. */
export const OGiay = ({chu, x, y, luc = 0, ra, xoay = 0, rong = 430, co = 40}: {co?: number; chu: string; x: number; y: number; luc?: Moc; /** mờ đi ở mốc này */ ra?: Moc; xoay?: number; rong?: number}) => {
  const mat = useTien(ra ?? 9999, 0.6);
  const q = useTien(luc, 0.4, Easing.out(Easing.back(1.5)));
  if (q <= 0) return null;
  return <div style={{position: 'absolute', left: x - rong / 2, top: y, width: rong, boxSizing: 'border-box', background: '#FBF4E0', border: '3px solid #1C1210', padding: '16px 22px 20px', textAlign: 'center', fontFamily: THO, fontSize: co, lineHeight: 1.2, color: MAU.muc, transform: `rotate(${xoay}deg) scale(${q})`, opacity: 1 - mat, boxShadow: '0 10px 16px rgba(43,27,20,.3)'}}>{chu}</div>;
};

/** Khung gợi ý bình luận và nút đăng ký. */
export const KhungBinhLuan = ({cau}: {cau: [Moc, string][]}) => {
  const k = useCurrentFrame(), c = useCanh();
  return <>{cau.map(([m, t], i) => { const a = doiMoc(c, m), q = Easing.out(Easing.cubic)(interpolate(k, [a, a + 14], [0, 1], kep)); return (
    <div key={i} style={{position: 'absolute', left: 860 + (1 - q) * 80, top: 286 + i * 176, width: 850, height: 142, boxSizing: 'border-box', opacity: q, background: '#FBF4E0', border: '3px solid #1C1210', borderRadius: 20, display: 'flex', alignItems: 'center', gap: 28, padding: '0 34px', boxShadow: '0 10px 18px rgba(43,27,20,.25)'}}>
      <svg width={62} height={62} viewBox="0 0 40 40" style={{flex: 'none'}}><path d="M4 7H36V28H19L11 35V28H4Z" fill={MAU.son} stroke="#1C1210" strokeWidth={2} strokeLinejoin="round" /><path d="M11 14H29M11 20H23" stroke="#F8EBCB" strokeWidth={2.6} strokeLinecap="round" /></svg>
      <span style={{fontFamily: CHU, fontWeight: 600, fontSize: 42, lineHeight: 1.2, color: MAU.muc}}>{t}</span>
    </div>); })}</>;
};
export const NutDangKy = ({luc, x = 1285, y = 850}: {luc: Moc; x?: number; y?: number}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), q = Easing.out(Easing.back(1.6))(interpolate(k, [a, a + 14], [0, 1], kep)), bam = interpolate(k, [a + 40, a + 45, a + 52], [0, 1, 0], kep), da = k > a + 48;
  if (k < a) return null;
  return <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${q * (1 - bam * 0.08)})`, background: da ? '#7A6A55' : MAU.son, border: '3px solid #1C1210', borderRadius: 999, padding: '20px 62px 24px', fontFamily: CHU, fontWeight: 600, fontSize: 50, color: '#FFF6DF', whiteSpace: 'nowrap', boxShadow: '0 12px 20px rgba(43,27,20,.35)'}}>{da ? 'Đã đăng ký' : 'Đăng ký kênh'}</div>;
};

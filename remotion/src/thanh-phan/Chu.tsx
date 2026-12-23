import type {CSSProperties, ReactNode} from 'react';
import {AbsoluteFill, Easing, interpolate, interpolateColors, random, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type CapTho, type Moc} from '../lib/gio';
import {CHU, MAU, THO} from '../lib/phong';

const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const vien = (day = 8, mau = MAU.giay): CSSProperties => ({WebkitTextStroke: `${day}px ${mau}`, paintOrder: 'stroke fill'});

/** Vệt cọ màu giấy dó, kéo dần từ trái sang: hai đầu xơ như lông bút, vài sợi hụt mực. Co giãn theo khối cha. */
export const VetCo = ({hat, tien = 1, mau = MAU.giay, mo = 0.96}: {hat: string; tien?: number; mau?: string; mo?: number}) => {
  const R = (s: string | number) => random(hat + s), N = 34;
  const cong = (x: number) => Math.sin(x / 1000 * Math.PI * 1.15 + R('c') * 2) * 4.2;
  const soi = Array.from({length: N}, (_, i) => {
    const v = i / (N - 1), y = 9 + v * 102, giua = 1 - Math.abs(v - 0.46) * 2;
    return {y, a: 34 - giua * 30 + R('a' + i) * 24, b: 938 + giua * 34 + R('b' + i) * 44 - (v > 0.7 ? R('t' + i) * 40 : 0), d: 4.4 + R('d' + i) * 2.2};
  });
  const duong = (y: number, a: number, b: number) => `M${a} ${y + cong(a)}Q${(a + b) / 2} ${y + cong((a + b) / 2) * 1.25} ${b} ${y + cong(b)}`;
  return (
    <svg viewBox="0 0 1000 120" preserveAspectRatio="none" style={{position: 'absolute', inset: 0, width: '100%', height: '100%', overflow: 'visible', opacity: mo, clipPath: `inset(-20% ${(1 - tien) * 106 - 4}% -20% -4%)`, filter: 'drop-shadow(0 4px 6px rgba(35,20,12,.26))'}}>
      {soi.map((s, i) => <path key={i} d={duong(s.y, s.a, s.b)} stroke={mau} strokeWidth={s.d} strokeLinecap="round" fill="none" />)}
      <g fill="none" stroke="#B99A62" strokeLinecap="round">
        {Array.from({length: 13}, (_, i) => { const y = 16 + i * 7.4, a = 50 + R('v' + i) * 620; return <path key={i} d={duong(y, a, a + 90 + R('l' + i) * 330)} strokeWidth={0.9} opacity={0.3} />; })}
        {Array.from({length: 7}, (_, i) => <path key={'k' + i} d={duong(24 + i * 12 + R('ky' + i) * 6, 800 + R('kx' + i) * 90, 950)} strokeWidth={1.5} opacity={0.34} />)}
      </g>
    </svg>
  );
};

const CO = 74;
const Dong = ({chu, moc, lech, hat, tu}: {chu: string; moc: number[]; lech: number; hat: string; tu: number}) => {
  const k = useCurrentFrame(), t = chu.split(/\s+/), het = moc.at(-1)! + 8;
  const tien = interpolate(k, [tu, Math.max(tu + 10, moc[0] + (het - moc[0]) * 0.5)], [0, 1], {...kep, easing: Easing.out(Easing.quad)});
  return (
    <div style={{position: 'relative', left: lech, padding: '3px 62px 9px', whiteSpace: 'nowrap', marginTop: -7, lineHeight: 1.26}}>
      <VetCo hat={hat} tien={tien} />
      <span style={{position: 'relative'}}>
        {t.map((w, i) => {
          const h = interpolate(k, [moc[i] - 3, moc[i] + 6], [0, 1], kep);
          return <span key={i} style={{display: 'inline-block', marginRight: i < t.length - 1 ? '.27em' : 0, opacity: h, transform: `translateY(${(1 - h) * 12}px)`,
            color: interpolateColors(k, [moc[i], Math.max((moc[i + 1] ?? moc[i] + 14) + 4, moc[i] + 12), Math.max((moc[i + 1] ?? moc[i] + 14) + 4, moc[i] + 12) + 14], [MAU.son, MAU.son, MAU.muc])}}>{w}</span>;
        })}
      </span>
    </div>
  );
};

/** Câu thơ chạy theo giọng đọc: tối đa hai dòng, so le, chữ đang đọc màu son rồi ngả mực. */
export const CauTho = ({cap}: {cap: CapTho}) => {
  const k = useCurrentFrame(), o = interpolate(k, [cap.dai - 10, cap.dai - 1], [1, 0], kep);
  return (
    <div style={{position: 'absolute', left: cap.x, top: cap.y, transform: 'translate(-50%,-50%)', opacity: o, fontFamily: THO, fontSize: CO, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      {cap.dong.map((d, i) => <Dong key={i} chu={d.chu} moc={d.moc} lech={cap.dong.length < 2 ? 0 : i ? 34 : -34} hat={d.chu} tu={i ? Math.max(4, d.moc[0] - 9) : 2} />)}
    </div>
  );
};

/** Câu thơ ở điểm lặng: hiện chậm từng dòng, giữ tới gần hết cảnh. */
export const ThoLang = ({dong, dai, x = 960, y = 160}: {dong: string[]; dai: number; x?: number; y?: number}) => {
  const k = useCurrentFrame(), o = interpolate(k, [dai - 42, dai - 14], [1, 0], kep);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: 'translate(-50%,-50%)', opacity: o, fontFamily: THO, fontSize: CO, color: MAU.muc, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      {dong.map((d, i) => { const a = 26 + i * 46; return (
        <div key={i} style={{position: 'relative', left: dong.length < 2 ? 0 : i ? 34 : -34, padding: '3px 62px 9px', whiteSpace: 'nowrap', marginTop: -7, lineHeight: 1.26}}>
          <VetCo hat={d} tien={interpolate(k, [a - 14, a + 36], [0, 1], {...kep, easing: Easing.inOut(Easing.quad)})} />
          <span style={{position: 'relative', opacity: interpolate(k, [a, a + 44], [0, 1], kep)}}>{d}</span>
        </div>); })}
    </div>
  );
};

/** Thẻ tên treo trên đầu nhân vật, hiện một lần khi ra mắt. */
export const TheTen = ({chu, x, y, luc, giay = 3.4}: {chu: string; x: number; y: number; luc: Moc; giay?: number}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc) + 6, b = a + giay * 30;
  const o = interpolate(k, [a, a + 9, b, b + 10], [0, 1, 1, 0], kep), s = Easing.out(Easing.back(1.4))(interpolate(k, [a, a + 11], [0, 1], kep));
  if (o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: x, top: y - 12, transform: `translate(-50%,-100%) scale(${0.8 + 0.2 * s})`, transformOrigin: '50% 100%', opacity: o, whiteSpace: 'nowrap', background: MAU.sonDam, color: '#F8EBCB', fontFamily: CHU, fontWeight: 600, fontSize: 34, lineHeight: 1, padding: '11px 24px 14px', borderRadius: 5, border: `2px solid ${MAU.vang}`, boxShadow: `0 0 0 4px ${MAU.sonDam}, 0 8px 16px rgba(20,10,8,.4)`}}>
      {chu}
    </div>
  );
};

/** Chữ khái niệm lớn đặt trong cảnh. */
export const ChuTo = ({chu, x, y, co = 110, mau = MAU.son, luc = 0, ra, xoay = 0, vienDay = 12, gach}: {chu: ReactNode; x: number; y: number; co?: number; mau?: string; luc?: Moc; ra?: Moc; xoay?: number; vienDay?: number; gach?: Moc}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra), g = gach === undefined ? undefined : doiMoc(c, gach);
  const q = interpolate(k, [a, a + 12], [0, 1], kep), o = q * (b === undefined ? 1 : interpolate(k, [b, b + 12], [1, 0], kep));
  if (o <= 0) return null;
  const gq = g === undefined ? 0 : interpolate(k, [g, g + 12], [0, 1], kep);
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${xoay}deg) scale(${1.25 - 0.25 * Easing.out(Easing.cubic)(q)})`, opacity: o * (1 - gq * 0.35), fontFamily: THO, fontSize: co, lineHeight: 1.15, color: mau, whiteSpace: 'nowrap', textAlign: 'center', ...(vienDay ? vien(vienDay) : {})}}>
      {chu}
      {gq > 0 && <div style={{position: 'absolute', left: '-6%', top: '56%', height: 9, width: `${112 * gq}%`, background: MAU.muc, borderRadius: 6, transform: 'rotate(-3deg)'}} />}
    </div>
  );
};

/** Dòng thông tin nhỏ (năm tháng, địa danh, chú thích). */
export const GhiChu = ({chu, x, y, co = 40, luc = 0, ra, mau = MAU.muc, nen = true}: {chu: ReactNode; x: number; y: number; co?: number; luc?: Moc; ra?: Moc; mau?: string; nen?: boolean}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra);
  const q = interpolate(k, [a, a + 12], [0, 1], kep), o = q * (b === undefined ? 1 : interpolate(k, [b, b + 10], [1, 0], kep));
  if (o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) translateY(${(1 - q) * 14}px)`, opacity: o, fontFamily: CHU, fontWeight: 600, fontSize: co, lineHeight: 1.25, color: mau, whiteSpace: 'nowrap', textAlign: 'center', padding: nen ? '8px 34px 12px' : 0}}>
      {nen && <VetCo hat={String(x) + String(chu)} tien={interpolate(k, [a, a + 14], [0, 1], kep)} />}
      <span style={{position: 'relative'}}>{chu}</span>
    </div>
  );
};

/** Thẻ mở hồi, đè lên nền trong vài giây đầu. */
export const TheHoi = ({so, ten, dai}: {so: string; ten: string; dai: number}) => {
  const k = useCurrentFrame(), o = interpolate(k, [0, 1, dai - 14, dai - 1], [1, 1, 1, 0], kep), v = interpolate(k, [10, 40], [0, 1], {...kep, easing: Easing.inOut(Easing.quad)}), c = interpolate(k, [24, 48], [0, 1], kep);
  return (
    <AbsoluteFill style={{opacity: o, background: 'radial-gradient(ellipse at center, rgba(24,14,10,.5), rgba(24,14,10,.78))', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{fontFamily: CHU, fontWeight: 600, fontSize: 44, letterSpacing: 10, color: '#F0D9A4', opacity: interpolate(k, [6, 22], [0, 1], kep), marginBottom: 26, textTransform: 'uppercase'}}>{so}</div>
      <div style={{position: 'relative', padding: '24px 100px 34px', maxWidth: 1500, textAlign: 'center'}}>
        <VetCo hat={ten} tien={v} />
        <div style={{position: 'relative', fontFamily: THO, fontSize: 98, lineHeight: 1.22, color: MAU.son, opacity: c, textWrap: 'balance'}}>{ten}</div>
      </div>
    </AbsoluteFill>
  );
};

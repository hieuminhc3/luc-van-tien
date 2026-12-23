import {Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {TL, VAT, type DaTay} from '../lib/tai-nguyen';
import {useAnhSang} from './Canh';

const NET = '#1C1210', kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
/** 0 → 1 tính từ mốc, đi quá đà rồi lắc nhẹ về chỗ. */
const useNga = (luc: Moc) => { const t = (useCurrentFrame() - doiMoc(useCanh(), luc)) / 30; return t <= 0 ? 0 : 1 - Math.exp(-4.2 * t) * Math.cos(6.5 * t); };

const MAU_HOA = [['#f68c7e', '#de6257', '#a03e39'], ['#f8b2a2', '#e7786a', '#a64943'], ['#ffccad', '#ed9482', '#b65c4c']];
/** Bông đào năm cánh. */
const Bong = ({x, y, k, g, m, khep}: {x: number; y: number; k: number; g: number; m: number; khep: number}) => (
  <g transform={`translate(${x} ${y}) rotate(${g}) scale(${k * (1 - khep * 0.16)} ${k * (1 - khep * 0.34)})`}>
    {[0, 1, 2, 3, 4].map((i) => <g key={i} transform={`rotate(${72 * i})`}><path d="M0 2Q-15 -6 -10 -16Q-7 -23 -1 -19Q6 -25 10 -17Q14 -8 0 2" fill={MAU_HOA[m][0]} stroke={MAU_HOA[m][2]} strokeWidth={1.6} /><path d="M0 1Q-8 -3 -8 -12Q-5 -7 -4 -9L-3 -14L0 -8L5 -14L4 -8L8 -11Q5 -2 0 1" fill={MAU_HOA[m][1]} /></g>)}
    <circle r={6} fill="#b7493c" />
    {[0, 1, 2, 3, 4, 5].map((i) => <g key={i} transform={`rotate(${60 * i})`}><path d="M0 0L2 -9" stroke="#963e35" strokeWidth={1.4} /><circle cx={2} cy={-9} r={2} fill="#ffda82" /></g>)}
  </g>
);
const La = ({x, y, k, g}: {x: number; y: number; k: number; g: number}) => <path transform={`translate(${x} ${y}) rotate(${g}) scale(${k})`} d="M0 0Q14 -13 40 0Q16 10 0 0Z" fill="#5d7a45" stroke="#33462a" strokeWidth={1.8} />;

const HOA: [number, number, number, number, number][] = [[150, -8, 2.5, 10, 1], [232, 44, 2.1, 40, 0], [262, -62, 2.3, -20, 2], [352, -14, 2.7, 15, 0], [430, 58, 2.2, 60, 1], [452, -74, 2.1, 5, 1], [540, -22, 2.7, -30, 2], [612, 34, 2.2, 22, 0], [640, -66, 2.4, 50, 1], [716, -34, 2.1, -10, 0]];
/** Cành đào tiền cảnh chìa ra từ mép trái; tới mốc `ghen` thì rũ xuống. Gốc cành ở (x, y). */
export const CanhDao = ({x, y, co = 1, ghen}: {x: number; y: number; co?: number; ghen: Moc}) => {
  const k = useCurrentFrame(), n = useNga(ghen), g = -9 + Math.sin(k / 28) * 1.4 + n * 27;
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, overflow: 'visible', filter: `saturate(${1 - Math.min(1, n) * 0.3})`}} strokeLinecap="round" strokeLinejoin="round">
      <g transform={`translate(${x} ${y}) rotate(${g}) scale(${co})`}>
        {([[NET, 9], ['#7a4c37', 0]] as [string, number][]).map(([m, d]) => <g key={m} fill="none" stroke={m}>
          <path d="M-120 24Q120 40 330 4T700 -34" strokeWidth={20 + d} /><path d="M190 26Q240 -20 262 -62M400 -6Q430 -40 452 -74M390 0Q420 30 430 56M560 -26Q600 -50 640 -66M540 -22Q590 8 612 34" strokeWidth={8 + d} /></g>)}
        <path d="M-120 18Q120 33 330 -2T640 -34" fill="none" stroke="#a06b46" strokeWidth={5} />
        {HOA.map(([a, b], i) => <g key={i}><La x={a} y={b} k={1.7} g={(i * 67) % 360} /><La x={a} y={b} k={1.5} g={(i * 67 + 150) % 360} /></g>)}
        {HOA.map(([a, b, c, r, m], i) => <Bong key={i} x={a} y={b} k={c} g={r} m={m} khep={Math.min(1, n)} />)}
      </g>
    </svg>
  );
};

/** Mành liễu tiền cảnh buông từ trên xuống, nghiêng về phía người; tới mốc `hon` thì quay ngoắt đi. */
export const CanhLieu = ({x, y = -40, rong = 500, dai = 640, hon}: {x: number; y?: number; rong?: number; dai?: number; hon: Moc}) => {
  const k = useCurrentFrame(), n = useNga(hon), SO = 18;
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, overflow: 'visible', filter: `saturate(${1 - Math.min(1, n) * 0.35}) brightness(${1 - Math.min(1, n) * 0.07})`}} strokeLinecap="round" strokeLinejoin="round">
      {Array.from({length: SO}, (_, i) => {
        const r = (s: string) => random('lieu' + s + i), L = dai * (0.62 + r('l') * 0.38), g = 17 - n * 42 + Math.sin(k / 24 + i * 0.5) * 2.4 + (r('g') - 0.5) * 7, la = Math.floor(L / 27);
        const cx = (t: number) => t * t * g * 5.2, dam = i % 3;
        return (
          <g key={i} transform={`translate(${x + (i / (SO - 1) - 0.5) * rong} ${y})`}>
            <path d={`M0 0Q0 ${L * 0.5} ${-cx(1)} ${L}`} fill="none" stroke="#4c5f33" strokeWidth={4} />
            {Array.from({length: la}, (_, j) => { const t = (j + 1) / la, ben = j % 2 ? 1 : -1; return <path key={j} transform={`translate(${-cx(t)} ${L * t}) rotate(${g * t * 0.9 + ben * 24}) scale(${ben * 2.1} 2)`} d="M0 -3Q14 8 9 36Q-3 20 0 -3Z" fill={['#8fa353', '#76904a', '#a3b465'][(j + dam) % 3]} stroke="#3c4f2a" strokeWidth={1.6} />; })}
          </g>);
      })}
    </svg>
  );
};

/**
 * Rót rượu: tay trái khung hình nghiêng bình, rượu rơi xuống chén nằm ngay dưới miệng bình, chén vơi thành đầy.
 * (x, y) là giữa mặt rượu trong chén; vị trí bình và dòng rượu tự tính theo đó nên không bao giờ lệch nhau.
 */
export const RotRuou = ({x, y, luc = 0, co = 1, rot = 'nu', do: hung = 'nam', cao = 92}: {x: number; y: number; luc?: Moc; co?: number; rot?: DaTay; do?: DaTay; /** miệng bình cách mặt rượu */ cao?: number}) => {
  const c = useCanh(), k = useCurrentFrame() - doiMoc(c, luc), n = k / 30, sang = useAnhSang();
  const em = {...kep, easing: Easing.inOut(Easing.sin)}, GOC = 112;
  const goc = interpolate(k, [0, 16], [38, GOC], em) + Math.sin(n * 2.4) * 0.8;
  // đơn vị của SVG bình rượu: 128×190, gốc ở (64, 96); miệng bình (sau khi mở nắp) cao 69
  const u = 1.36 * co, quay = (px: number, py: number, g: number) => { const r = g * Math.PI / 180; return [(px * Math.cos(r) - py * Math.sin(r)) * u, (px * Math.sin(r) + py * Math.cos(r)) * u]; };
  const MOI = [9, -69] as const, [ax, ay] = quay(MOI[0], MOI[1], GOC), bx = x - 16 * co - ax, by = y - cao * co - ay;
  const [mx, my] = quay(MOI[0], MOI[1], goc), tu = [bx + mx, by + my];
  // dòng rượu là đường rơi tự do, càng xuống càng thon
  const chay = interpolate(k, [13, 20], [0, 1], kep), diem = Array.from({length: 17}, (_, i) => { const t = i / 16 * chay; return {x: tu[0] + (x - tu[0]) * (1 - (1 - t) ** 1.8), y: tu[1] + (y - tu[1]) * (0.25 * t + 0.75 * t * t), r: (6.2 - 2.6 * t) * co}; });
  const dai = `M${diem.map((d) => `${d.x + d.r} ${d.y}`).join('L')}L${[...diem].reverse().map((d) => `${d.x - d.r} ${d.y}`).join('L')}Z`;
  const day = interpolate(k, [20, 44], [0, 1], kep), V = VAT['chen-ruou_day'], cw = 132 * co, ch = cw * V.h / V.w, tay = 384 * TL * 1.08 * co, b = VAT['binh-ruou'], bw = 128 * u, bh = bw * b.h / b.w;
  const chen = {position: 'absolute', width: cw, height: ch, left: x - cw / 2, top: y - ch * 0.27} as const;
  return (
    <div style={{position: 'absolute', inset: 0, filter: sang}}>
      <Img src={staticFile('vat/chen-ruou_can.png')} style={chen} /><Img src={staticFile('vat/chen-ruou_day.png')} style={{...chen, opacity: day}} />
      <Img src={staticFile(`tay/ban-tay_ngua_${hung}.svg`)} style={{position: 'absolute', width: tay, height: tay, left: x - tay / 2 + 8 * co, top: y + ch * 0.6 - tay / 2, transform: 'scaleX(-1)'}} />
      <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, overflow: 'visible'}} strokeLinejoin="round" strokeLinecap="round" fill="none">
        {chay > 0 && <><path d={dai} fill="#E9BE62" />{[-1, 1].map((b) => <path key={b} d={`M${diem.map((d) => `${d.x + b * (d.r + 1)} ${d.y}`).join('L')}`} stroke={NET} strokeWidth={2.6 * co} strokeLinecap="butt" />)}
          <path d={`M${diem.map((d) => `${d.x - d.r * 0.3} ${d.y}`).join('L')}`} stroke="#FFF0C2" strokeWidth={2.4 * co} strokeDasharray="14 20" strokeDashoffset={-k * 8} /></>}
        {chay >= 1 && [0, 0.5].map((l) => { const q = (n * 1.7 + l) % 1; return <ellipse key={l} cx={x} cy={y + 1} rx={(7 + 28 * q) * co} ry={(2 + 7 * q) * co} stroke="#FFF0C2" strokeWidth={2.6 * co} opacity={1 - q} />; })}
      </svg>
      <div style={{position: 'absolute', left: bx, top: by, width: 0, height: 0, transform: `rotate(${goc}deg)`}}>
        <Img src={staticFile('vat/binh-ruou.png')} style={{position: 'absolute', width: bw, height: bh, left: -64 * u, top: -96 * u, clipPath: 'polygon(0 13.5%, 100% 13.5%, 100% 88%, 71.5% 88%, 71.5% 93.2%, 28.5% 93.2%, 28.5% 88%, 0 88%)'}} />
      </div>
      <Img src={staticFile(`tay/ban-tay_cam_${rot}.svg`)} style={{position: 'absolute', width: tay, height: tay, left: bx - tay / 2 - 8 * co, top: by - tay / 2 + 6 * co, transform: `rotate(${goc - GOC + 8}deg)`}} />
    </div>
  );
};

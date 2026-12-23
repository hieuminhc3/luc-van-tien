// Những khối ghép riêng của phim Lục Vân Tiên: xe, thuyền chở người, khung nhỏ, người nằm, mưa.
import type {ReactNode} from 'react';
import {AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, useCanh, type Moc} from '../lib/gio';
import {TL, VAT, type BieuCam} from '../lib/tai-nguyen';
import type {Diem} from '../thanh-phan/Canh';
import {Canh, D, GhiChu, HoiTuong, N} from './chung';
import type {ComponentProps} from 'react';

const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
type PN = ComponentProps<typeof N>;

/** Máy tiến nhẹ vào (x, y) từ độ phóng z; `lui` thì ngược lại. */
export const vao = (x = 960, y = 545, z = 1.04): [number, number, number][] => [[x, y, z], [x, y, z * 1.06]];
export const lui = (x = 960, y = 545, z = 1.04): [number, number, number][] => [[x, y, z * 1.06], [x, y, z]];
/** Máy lia ngang từ x1 sang x2. */
export const lia = (x1: number, x2: number, y = 560, z = 1.15): [number, number, number][] => [[x1, y, z], [x2, y, z]];

/** Khung tròn hồi tưởng, bên trong là một cảnh nhỏ. `tam` là chỗ máy nhìn trong nền gốc. */
export const Nho = ({nen, x, y, r, tam = [960, 660], z = 0.75, luc, ra, that, chu, children}: {that?: boolean; /** ghi chú nằm ngay dưới khung */ chu?: string; nen: string; x: number; y: number; r: number; tam?: [number, number]; z?: number; luc?: Moc; ra?: Moc; children?: ReactNode}) => (
  <><HoiTuong x={x} y={y} r={r} luc={luc} ra={ra} that={that}><Canh nen={nen} may={vao(tam[0], tam[1], z)} rong={2 * r} cao={2 * r}>{children}</Canh></HoiTuong>{chu && <GhiChu chu={chu} x={x} y={y + r + 46} luc={luc} ra={ra} co={46} />}</>
);

/** Ô tranh chữ nhật viền giấy, đặt trên trang giấy dó hoặc trên cảnh; giữ màu thật. */
export const OTranh = ({nen, x, y, rong, cao, tam = [960, 660], z = 0.6, luc = 0, ra, xoay = 0, chu, children}: {nen: string; x: number; y: number; rong: number; cao: number; tam?: [number, number]; z?: number; luc?: Moc; ra?: Moc; xoay?: number; chu?: string; children?: ReactNode}) => {
  const k = useCurrentFrame(), c = useCanh(), a = doiMoc(c, luc), b = ra === undefined ? undefined : doiMoc(c, ra);
  const q = luc === 0 ? 1 : interpolate(k, [a, a + 12], [0, 1], {...kep, easing: Easing.out(Easing.back(1.3))}), o = (luc === 0 ? 1 : interpolate(k, [a, a + 7], [0, 1], kep)) * (b === undefined ? 1 : interpolate(k, [b, b + 12], [1, 0], kep));
  if (o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: x - rong / 2 - 14, top: y - cao / 2 - 14, width: rong + 28, height: cao + 28 + (chu ? 74 : 0), background: '#FBF4E0', border: '3px solid #1C1210', boxShadow: '0 14px 22px rgba(43,27,20,.32)', opacity: o, transform: `rotate(${xoay}deg) scale(${0.86 + 0.14 * q})`}}>
      <div style={{position: 'absolute', left: 14, top: 14, width: rong, height: cao, overflow: 'hidden', outline: '2.5px solid #1C1210'}}><Canh nen={nen} may={vao(tam[0], tam[1], z)} rong={rong} cao={cao}>{children}</Canh></div>
      {chu && <div style={{position: 'absolute', left: 0, right: 0, bottom: 14, textAlign: 'center', fontFamily: 'Playball', fontSize: 46, lineHeight: '58px', color: '#2B1B14'}}>{chu}</div>}
    </div>
  );
};

/** Cả nhóm cùng dập dềnh (thuyền) và cùng đi. (x, y) là tâm lắc. */
export const Lac = ({x, y, bien = 5, goc = 0.8, di, children}: {x: number; y: number; bien?: number; goc?: number; di?: {luc?: Moc; dx: number; dy?: number; giay: number; co?: number}; children: ReactNode}) => {
  const k = useCurrentFrame(), a = di ? doiMoc(useCanh(), di.luc ?? 0) : 0, q = di ? Easing.inOut(Easing.sin)(Math.min(1, Math.max(0, (k - a) / (di.giay * 30)))) : 0;
  return <div style={{position: 'absolute', inset: 0, transformOrigin: `${x}px ${y}px`, transform: `translate(${(di?.dx ?? 0) * q}px, ${(di?.dy ?? 0) * q + Math.sin(k / 26) * bien}px) rotate(${Math.sin(k / 37) * goc}deg) scale(${1 + ((di?.co ?? 1) - 1) * q})`}}>{children}</div>;
};

type Khach = Omit<PN, 'x' | 'y'> & {/** chỗ đứng theo bề ngang thuyền, -0,5 tới 0,5 */ o: number; sau?: number};
/** Thuyền có người đứng trong lòng. y là mép nước. */
export const Thuyen = ({ten = 'thuyen', x, y, co = 1, nguoi = [], lat, di, truoc}: {ten?: 'thuyen' | 'thuyen-chai'; x: number; y: number; co?: number; nguoi?: Khach[]; lat?: boolean; di?: ComponentProps<typeof Lac>['di']; truoc?: ReactNode}) => {
  const v = VAT[ten], w = v.w * TL * v.tl * co, h = v.h * TL * v.tl * co, day = ten === 'thuyen' ? 0.8 : 0.84;
  return (
    <Lac x={x} y={y - h * 0.2} di={di}>
      {nguoi.map(({o, sau = 0, co: cn = 0.62, ...n}, i) => <N key={i} {...n} x={x + o * w} y={y - h + day * h - sau} co={cn * co} khongBong />)}
      <D ten={ten} x={x} y={y + h * 0.06} co={co} lat={lat} />
      {truoc}
    </Lac>
  );
};

/** Cỗ xe có rèm. Người trong xe ngồi sau thành xe; rèm vén ở mốc `moLuc`. */
export const Xe = ({x, y, co = 0.62, mo, moLuc, ai, bc = 'bt', doi, di, the, theLuc, huong = 'trai'}: {x: number; y: number; co?: number; mo?: boolean; moLuc?: Moc; ai?: string; bc?: BieuCam; doi?: PN['doi']; di?: ComponentProps<typeof Lac>['di']; the?: string; theLuc?: Moc; huong?: 'trai' | 'phai'}) => {
  const h = 1001 * co, bay = y - h + 0.6 * h;
  const nguoi = ai && <N ai={ai} bc={bc} doi={doi} x={x + 14 * co} y={bay + 88 * co} co={0.62 * co} huong={huong} catY={bay} khongBong the={the} theLuc={theLuc} luc={moLuc ?? 0} vao={moLuc === undefined ? undefined : 'hien'} />;
  const than = <>{!mo && <D ten="xe_dong" x={x} y={y} co={co} />}{(mo || moLuc !== undefined) && <D ten="xe_mo" x={x} y={y} co={co} luc={moLuc ?? 0} />}{nguoi}</>;
  return di ? <Lac x={x} y={y} bien={1.5} goc={0.25} di={di}>{than}</Lac> : <>{than}</>;
};

/** Người nằm ngửa. `dau`: phía đặt đầu. (x, y) là giữa lưng, chỗ chạm nền. */
export const Nam = ({ai, bc = 'bt', x, y, co = 0.9, dau = 'trai', doi, nghieng = 86, ...n}: Omit<PN, 'x' | 'y'> & {x: number; y: number; dau?: 'trai' | 'phai'}) => (
  <N ai={ai} bc={bc} x={x + (dau === 'trai' ? 1 : -1) * 265 * co} y={y - 112 * co} co={co} huong={dau === 'trai' ? 'phai' : 'trai'} nghieng={dau === 'trai' ? -nghieng : nghieng} khongBong doi={doi} {...n} />
);

/** Chim hồng bay qua khung. */
export const ChimHong = ({tu, den, luc = 0, giay = 6, co = 1}: {tu: [number, number]; den: [number, number]; luc?: Moc; giay?: number; co?: number}) => {
  const k = useCurrentFrame() - doiMoc(useCanh(), luc), q = k / (giay * 30);
  if (q < 0 || q > 1) return null;
  const x = tu[0] + (den[0] - tu[0]) * q, y = tu[1] + (den[1] - tu[1]) * q + Math.sin(q * 9) * 12, w = 228 * co, p = Math.floor(k / 6) % 4, dang = ['canh-len', 'luon', 'canh-xuong', 'luon'][p];
  return <>{['canh-len', 'luon', 'canh-xuong'].map((d) => <Img key={d} src={staticFile(`vat/chim-hong_${d}.png`)} style={{position: 'absolute', width: w, left: x - w / 2, top: y - w / 2, opacity: d === dang ? 1 : 0, transform: `scaleX(${den[0] < tu[0] ? -1 : 1})`}} />)}</>;
};

/** Khung cửi đang dệt. */
export const KhungCui = ({x, y, co = 0.7, lat, dung}: {x: number; y: number; co?: number; lat?: boolean; dung?: boolean}) => {
  const k = useCurrentFrame(), n = dung ? 0 : Math.floor(k / 16) % 2;
  return <><D ten="khung-cui_dap-1" x={x} y={y} co={co} lat={lat} mo={n ? 0.001 : 1} /><D ten="khung-cui_dap-2" x={x} y={y} co={co} lat={lat} mo={n ? 1 : 0.001} /></>;
};

/** Mưa bay chéo. */
export const Mua = ({so = 90, manh = 0.5}: {so?: number; manh?: number}) => {
  const k = useCurrentFrame();
  return (
    <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080, opacity: manh}} stroke="#DCE6EA" strokeLinecap="round">
      {Array.from({length: so}, (_, i) => { const v = 26 + random('mv' + i) * 14, y = ((random('my' + i) * 1300 + k * v) % 1300) - 110, x = random('mx' + i) * 2200 - 60 - y * 0.16, l = 26 + random('ml' + i) * 34; return <path key={i} d={`M${x} ${y}l${-l * 0.16} ${l}`} strokeWidth={1.6 + random('mw' + i) * 1.6} />; })}
    </svg>
  );
};

/** Mắt mờ dần: cả khung nhoè và tối từ mốc `luc`. */
export const MatMo = ({luc = 0, giay = 2, toi = 0.12, nhoe = 16, children}: {luc?: Moc; giay?: number; toi?: number; nhoe?: number; children: ReactNode}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), q = interpolate(k, [a, a + giay * 30], [0, 1], {...kep, easing: Easing.inOut(Easing.quad)});
  return <AbsoluteFill style={{filter: q > 0 ? `blur(${q * nhoe}px) brightness(${1 - q * (1 - toi)})` : undefined}}>{children}</AbsoluteFill>;
};

/** Khung hình rung lên một nhịp ở mốc (đòn đánh, tiếng cửa sập). */
export const Rung = ({luc = 0, manh = 12, children}: {luc?: Moc; manh?: number; children: ReactNode}) => {
  const k = useCurrentFrame() - doiMoc(useCanh(), luc), q = k < 0 || k > 16 ? 0 : (1 - k / 16) * manh;
  return <AbsoluteFill style={{transform: q ? `translate(${Math.sin(k * 2.3) * q}px, ${Math.cos(k * 2.9) * q * 0.7}px) scale(1.012)` : undefined}}>{children}</AbsoluteFill>;
};

/** Vệt đòn đánh loé lên. */
export const VetDon = ({x, y, luc = 0, r = 190, xoay = 0}: {x: number; y: number; luc?: Moc; r?: number; xoay?: number}) => {
  const k = useCurrentFrame() - doiMoc(useCanh(), luc);
  if (k < 0 || k > 12) return null;
  const q = k / 12;
  return <svg viewBox="-200 -200 400 400" style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, transform: `rotate(${xoay}deg)`, opacity: 1 - q}}><path d="M-170 60Q-20 -170 175 -40Q0 -95 -170 60Z" fill="#FFF6DF" stroke="#D9AE52" strokeWidth={5} transform={`scale(${0.6 + q * 0.6})`} />{[0, 1, 2, 3, 4].map((i) => <path key={i} d="M0 -70V-128" stroke="#FFF1C4" strokeWidth={10} strokeLinecap="round" transform={`rotate(${i * 72 + 20}) translate(0 ${-q * 46})`} />)}</svg>;
};

/** Mũi tên hoặc lằn nối trên trang giấy dó: vẽ dần bằng nét bút. */
export const Net = ({d, luc = 0, giay = 0.8, mau = '#6E1C17', day = 7}: {d: string; luc?: Moc; giay?: number; mau?: string; day?: number}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), q = interpolate(k, [a, a + giay * 30], [0, 1], {...kep, easing: Easing.inOut(Easing.sin)});
  return q <= 0 ? null : <svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0, width: 1920, height: 1080}}><path d={d} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - q} fill="none" stroke={mau} strokeWidth={day} strokeLinecap="round" strokeLinejoin="round" /></svg>;
};

/** Tô đen cả khối bên trong (bóng người xưa). */
export const Bong = ({mo = 0.88, children}: {mo?: number; children: ReactNode}) => <div style={{position: 'absolute', inset: 0, filter: 'brightness(0)', opacity: mo}}>{children}</div>;

/** Các kiểu cầm đồ hay dùng, truyền vào `tay` của N. */
export const GAY = {dang: 'nam', vat: 'canh-cay', vx: 90, vy: -210, dy: -60} as const;
export const GAY_MU = {dang: 'cam', vat: 'gay', vy: 40} as const;
export const cam = (vat: string, vco = 1, vy = -90, them: Record<string, unknown> = {}) => ({dang: 'cam' as const, vat, vco, vy, dy: -80, ...them});
export const VK = (loai: 'giao' | 'dai-dao' | 'kiem', them: Record<string, unknown> = {}) => ({dang: 'nam' as const, vat: `binh-khi_${loai}`, vco: loai === 'kiem' ? 0.75 : 0.9, vy: loai === 'kiem' ? -250 : -60, ...them});

/** Chìm: khối bên trong nghiêng rồi tụt xuống dưới mặt nước y; phần dưới mặt nước bị che. */
export const Chim = ({x, y, luc = 0, giay = 2, sau = 420, children}: {x: number; y: number; luc?: Moc; giay?: number; sau?: number; children: ReactNode}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), q = interpolate(k, [a, a + giay * 30], [0, 1], {...kep, easing: Easing.in(Easing.quad)});
  return <div style={{position: 'absolute', left: -200, top: -200, width: 2320, height: y + 200, overflow: 'hidden'}}><div style={{position: 'absolute', left: 200, top: 200, width: 1920, height: 1080, transformOrigin: `${x}px ${y}px`, transform: `translateY(${q * sau}px) rotate(${-Math.min(1, q * 2.4) * 13}deg)`}}>{children}</div></div>;
};

/** Mở mắt: hai mí đen tách ra, hình từ nhoè thành rõ. Đặt cuối cùng trong Canh. */
export const MoMat = ({luc = 0.5, giay = 2.4}: {luc?: Moc; giay?: number}) => {
  const k = useCurrentFrame(), a = doiMoc(useCanh(), luc), q = interpolate(k, [a, a + giay * 30], [0, 1], {...kep, easing: Easing.inOut(Easing.quad)});
  if (q >= 1) return null;
  const h = 560 * (1 - q);
  return <AbsoluteFill style={{backdropFilter: `blur(${(1 - q) * 18}px)`}}><svg viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}><path d={`M-400 -400 H2320 V${h - 60} Q960 ${h + 90 * (1 - q)} -400 ${h - 60}Z M-400 1480 H2320 V${1140 - h} Q960 ${1080 - h - 90 * (1 - q)} -400 ${1140 - h}Z`} fill="#0B0807" /></svg></AbsoluteFill>;
};

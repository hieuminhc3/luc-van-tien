// Dòng thời gian: cảnh nào bắt đầu ở tiếng nào thì tra trong gio-doc.json, không gõ số giây bằng tay.
import {createContext, useContext, type ReactNode} from 'react';
import duLieu from '../du-lieu/gio-doc.json';

export const FPS = 30;
type DongTho = {doan: number; chu: string; moc: number[]; den: number};
type Giong = {dai: number; tho: DongTho[]; tieng: [string, number][]};
const GIONG = duLieu as unknown as Record<string, Giong>;

/** Mốc trong cảnh: chuỗi = mấy tiếng đầu của lời đọc; số = giây tính từ đầu cảnh (số âm: tính từ cuối cảnh). */
export type Moc = string | number;
export type TenAm = 'de-dem' | 'lua-chay' | 'nuoc-chay';
export type Canh = {
  id: string;
  /** Mấy tiếng đầu của lời đọc lúc cảnh bắt đầu. */
  tu?: string;
  /** Cảnh không lời: số giây. */
  lang?: number;
  hinh: ReactNode;
  /** Cách vào cảnh: hoà (mặc định), cắt thẳng, hoặc qua màn đen. */
  vao?: 'hoa' | 'cat' | 'den';
  am?: TenAm[];
  /** Tâm của vệt chữ thơ, dời đi khi trăng hay vật chính nằm ngay dưới chữ. */
  tho?: {x?: number; y?: number};
  /** Câu thơ giữ trên hình ở điểm lặng. */
  langTho?: string[];
  nhac?: string;
  /** Cảnh cuối của một file giọng: giữ thêm bao nhiêu giây sau khi đọc xong (mặc định 0,5). */
  them?: number;
};
/** Nhạc hoặc tiếng nhấn chạy xuyên qua nhiều cảnh. `tu`, `den`: [mã cảnh, mốc trong cảnh]. Không có `den` thì phát hết file. */
export type NhacNen = {ten: string; tu: [string, Moc?]; den?: [string, Moc?]; /** không có `den` thì ghi độ dài file, để âm thanh gỡ ra khi hết */ giay?: number; to: number; /** giây vào dần, tắt dần */ vao?: number; ra?: number};
export type Hoi = {ma: string; so?: string; ten: string; giong: string[]; dau: number; canh: Canh[]; the?: boolean; nhac?: NhacNen[]; /** nhân âm lượng tiếng nền (dế, lửa) */ amTo?: number};

export const chuan = (s: string) => s.toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const f = (giay: number) => Math.round(giay * FPS);

const tim = (g: Giong, kim: string, tuVi: number) => {
  const k = chuan(kim).split(' ');
  for (let i = Math.max(0, tuVi); i <= g.tieng.length - k.length; i++) if (k.every((t, j) => g.tieng[i + j][0] === t)) return i;
  return -1;
};

export type CanhXep = Canh & {tuKhung: number; dai: number; daiHoa: number; giongTai: number; vi: number; tenGiong?: string};
export type CapTho = {dong: {chu: string; moc: number[]}[]; tuKhung: number; dai: number; x: number; y: number};
export type HoiXep = Hoi & {
  dai: number; canhXep: CanhXep[];
  loi: {ten: string; tuKhung: number; dai: number}[];
  capTho: CapTho[];
  nen: {ten: TenAm; tuKhung: number; dai: number}[];
};
export const HOA = 18;

export function xep(h: Hoi): HoiXep {
  const ra: CanhXep[] = [], loi: HoiXep['loi'] = [];
  let t = 0, i = 0, iG = 0;
  while (i < h.canh.length) {
    const c = h.canh[i];
    if (c.lang !== undefined) { ra.push({...c, tuKhung: f(t), dai: f(c.lang), daiHoa: 0, giongTai: 0, vi: 0}); t += c.lang; i++; continue; }
    const ten = h.giong[iG++], g = GIONG[ten];
    if (!g) throw new Error(`${h.ma}: thiếu file giọng cho cảnh ${c.id}`);
    const tai = t + (loi.length === 0 ? h.dau : 0.3);
    let cuoiG = i; while (h.canh[cuoiG + 1] && h.canh[cuoiG + 1].lang === undefined) cuoiG++;
    const het = tai + g.dai + (h.canh[cuoiG].them ?? 0.5);
    loi.push({ten, tuKhung: f(tai), dai: f(g.dai)});
    let vi = 0; const khuc: CanhXep[] = [];
    for (; i < h.canh.length && h.canh[i].lang === undefined; i++) {
      const d = h.canh[i], v = tim(g, d.tu ?? '', vi);
      if (!d.tu || v < 0) throw new Error(`Cảnh ${d.id}: không thấy "${d.tu}" trong ${ten}`);
      khuc.push({...d, tuKhung: khuc.length ? f(tai + g.tieng[v][1] - 0.2) : f(t), dai: 0, daiHoa: 0, giongTai: f(tai), vi: v, tenGiong: ten});
      vi = v + 1;
    }
    khuc.forEach((k, j) => { k.dai = (khuc[j + 1]?.tuKhung ?? f(het)) - k.tuKhung; if (k.dai < 15) throw new Error(`Cảnh ${k.id} quá ngắn (${k.dai} khung)`); });
    ra.push(...khuc); t = het;
  }
  if (iG !== h.giong.length) throw new Error(`${h.ma}: còn file giọng chưa dùng`);
  ra.forEach((c, j) => { const s = ra[j + 1]; c.daiHoa = c.dai + (s && (s.vao ?? 'hoa') === 'hoa' ? HOA : 0); });

  const capTho: CapTho[] = [];
  for (const l of loi) {
    const tho = GIONG[l.ten].tho, cap: DongTho[][] = [];
    for (const d of tho) { const c = cap.at(-1); if (c && c.length < 2 && c[0].doan === d.doan) c.push(d); else cap.push([d]); }
    cap.forEach((c, j) => {
      const a = c[0].moc[0] - 0.35, s = cap[j + 1]?.[0].moc[0], den = c.at(-1)!.den;
      // chữ tan trước khi sang cảnh kế, để không đè lên khuôn hình mới
      const sau = ra.find((x) => x.tuKhung > l.tuKhung + f(den)), het = sau ? (sau.tuKhung - l.tuKhung) / FPS + 0.15 : Infinity;
      const b = Math.max(den + 0.2, Math.min(den + 1.4, het, s === undefined ? Infinity : s - 0.4, GIONG[l.ten].dai + 0.4));
      const tuKhung = l.tuKhung + f(a), o = ra.filter((x) => x.tuKhung <= tuKhung + 12).at(-1)!;
      capTho.push({dong: c.map((d) => ({chu: d.chu, moc: d.moc.map((m) => f(m - a))})), tuKhung, dai: f(b - a), x: o.tho?.x ?? 960, y: o.tho?.y ?? 160});
    });
  }
  const nen: HoiXep['nen'] = [];
  for (const ten of ['de-dem', 'lua-chay', 'nuoc-chay'] as TenAm[]) for (const c of ra) if (c.am?.includes(ten)) {
    const m = nen.at(-1);
    if (m && m.ten === ten && m.tuKhung + m.dai === c.tuKhung) m.dai += c.dai; else nen.push({ten, tuKhung: c.tuKhung, dai: c.dai});
  }
  return {...h, dai: f(t), canhXep: ra, loi, capTho, nen};
}

export const NguCanh = createContext<CanhXep | null>(null);
export const useCanh = () => { const c = useContext(NguCanh); if (!c) throw new Error('Thành phần phải nằm trong một cảnh'); return c; };

/** Đổi mốc sang khung hình tính từ đầu cảnh. */
export function doiMoc(c: CanhXep, m: Moc): number {
  if (typeof m === 'number') return m >= 0 ? f(m) : c.dai + f(m);
  const g = c.tenGiong ? GIONG[c.tenGiong] : undefined, v = g ? tim(g, m, c.vi) : -1;
  if (v < 0) throw new Error(`Cảnh ${c.id}: không thấy mốc "${m}"`);
  const k = c.giongTai + f(g!.tieng[v][1]) - c.tuKhung;
  if (k > c.dai) throw new Error(`Cảnh ${c.id}: mốc "${m}" rơi ra ngoài cảnh (${k}/${c.dai} khung)`);
  return Math.max(0, k);
}
export const useMoc = (m: Moc) => doiMoc(useCanh(), m);

/** Tiếng đang được đọc ở khung `k` của cảnh, để nhép miệng. `q` chạy 0 → 1 trong tiếng đó; đang nghỉ hơi thì trả về null. */
export function tiengDang(c: CanhXep, k: number): {chu: string; q: number} | null {
  const g = c.tenGiong ? GIONG[c.tenGiong] : undefined;
  if (!g) return null;
  const s = (c.tuKhung + k - c.giongTai) / FPS;
  let i = g.tieng.length - 1;
  while (i >= 0 && g.tieng[i][1] > s) i--;
  if (i < 0) return null;
  const a = g.tieng[i][1], b = Math.min(a + 0.3, g.tieng[i + 1]?.[1] ?? g.dai);
  return s < b ? {chu: g.tieng[i][0], q: (s - a) / (b - a)} : null;
}

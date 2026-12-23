import {DA_TAY} from '../cau-hinh';
import tn from '../du-lieu/tai-nguyen.json';

export type TenNen = string;
export type TenVat = string;
export type TenNV = string;
export type BieuCam = 'bt' | 'vui' | 'buon' | 'gian' | 'gian-xao' | 'ngac-nhien' | 'so' | 'khoc';
export type DangTay = 'nam' | 'mo' | 'chi' | 'cam' | 'ngua' | 'gay-dan';
export type DaTay = 'nu' | 'nam' | 'gia' | 'sam' | 'phan' | 'den';
export const VAT = tn.vat as Record<TenVat, {w: number; h: number; tl: number}>;
export const NV = tn.nv as unknown as Record<TenNV, {duoi: string; bc: string[]; ten: string; than: 'chu-a' | 'tru' | 'thon' | 'to' | 'chuong'; bong: number; chop: string[]}>;
export const NEN = new Set(tn.nen);

export const daTay = (ai: string): DaTay => DA_TAY[ai] ?? 'nam';

/** Tỉ lệ chuẩn của ảnh nhân vật (1260×1560) khi đặt vào khung 1080p. */
export const TL = 0.39;

/** Ánh sáng của từng nền, áp lên nhân vật và đồ vật để không bị "dán" vào tranh. */
export const anhSang = (nen: string): string | undefined => {
  if (/song-dem|duong-dem|_dem|dem-trang|suong-mu/.test(nen)) return 'brightness(.84) saturate(.86) hue-rotate(-4deg)';
  if (/u-am|chien-truong|hoang-tan/.test(nen)) return 'brightness(.93) saturate(.84)';
  if (/hoang-hon|_chieu|_chay|binh-minh/.test(nen)) return 'brightness(.95) sepia(.16) saturate(1.08)';
  return undefined;
};

// Soát nhanh mọi mốc lời đọc, mã nền, đồ vật, biểu cảm trong các cảnh đã viết, không cần vẽ. Chạy: node cong-cu/soat-moc.mjs [H1 H2]
import {build} from 'esbuild';
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const RM = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), ra = path.join(RM, 'node_modules/.soat-moc.cjs');
await build({stdin: {contents: `export {TAT_CA} from './src/canh'; export {xep, doiMoc} from './src/lib/gio'; export {NV, VAT, NEN} from './src/lib/tai-nguyen';`, resolveDir: RM, loader: 'ts'}, bundle: true, platform: 'node', format: 'cjs', outfile: ra, jsx: 'automatic', logLevel: 'error',
  plugins: [{name: 'phong', setup(b) { b.onLoad({filter: /lib[\\/]phong\.ts$/}, () => ({contents: `export const THO='Playball',CHU='EB Garamond';export const MAU={son:'#B3261E',muc:'#2B1B14',giay:'#F1E4C6',giayDam:'#E2CFA3',sonDam:'#6E1C17',vang:'#D9AE52'};`, loader: 'ts'})); }}]});
const {TAT_CA, xep, doiMoc, NV, VAT, NEN} = createRequire(import.meta.url)(ra), chon = process.argv.slice(2), loi = [], dai = [];
const MOC = new Set(['luc', 'ra', 'theLuc', 'moLuc', 'lucTo', 'gach', 'lui', 'bien', 'sachTu', 'tat', 'lucTach', 'rut', 'hon', 'ghen']);
const thu = (c, m) => { try { doiMoc(c, m); } catch (e) { loi.push(e.message); } };
const di = (c, o, khoa) => {
  if (o == null || typeof o !== 'object') return;
  if (Array.isArray(o)) { if ((khoa === 'doi' || khoa === 'doiNhin' || khoa === 'cau')) o.forEach((d) => Array.isArray(d) && typeof d[0] === 'string' && thu(c, d[0])); if (khoa === 'ra' && typeof o[1] === 'string') thu(c, o[1]); o.forEach((x) => di(c, x)); return; }
  if (o.$$typeof) { const p = o.props, bcs = [p.bc, ...(Array.isArray(p.doi) ? p.doi.map((d) => d[1].bc) : [])].filter(Boolean); if (p.ai) kt(c, p.ai, bcs); if (p.ten && (o.type?.name === 'DoVat') && !VAT[p.ten]) loi.push(`${c.id}: không có đồ vật ${p.ten}`); if (p.ngua && !VAT[p.ngua + '_dung']) loi.push(`${c.id}: không có ${p.ngua}`); if (p.nen && !NEN.has(p.nen)) loi.push(`${c.id}: không có nền ${p.nen}`); di(c, p); return; }
  if (o.ai && o.o !== undefined) kt(c, o.ai, [o.bc, ...(o.doi ?? []).map((d) => d[1].bc)].filter(Boolean));
  if (o.vat && !VAT[o.vat]) loi.push(`${c.id}: không có đồ vật ${o.vat}`);
  for (const [k, v] of Object.entries(o)) { if (MOC.has(k) && typeof v === 'string') thu(c, v); else if (typeof v === 'object') di(c, v, k); }
};
const kt = (c, ai, bcs) => { if (!NV[ai]) loi.push(`${c.id}: không có nhân vật ${ai}`); else for (const b of bcs) if (!NV[ai].bc.includes(b)) loi.push(`${c.id}: ${ai} không có ${b}`); };
const sb = [...fs.readFileSync(path.join(RM, '../kich-ban/storyboard.md'), 'utf8').matchAll(/^### ([A-Z0-9]+-\d+)/gm)].map((m) => m[1]);
for (const h of TAT_CA) {
  if (chon.length && !chon.includes(h.ma)) continue;
  let x; try { x = xep(h); } catch (e) { loi.push(e.message); continue; }
  const ids = new Set(x.canhXep.map((c) => c.id.replace(/[a-z]+$/, ''))); for (const s of sb) if (s.startsWith(h.ma + '-') && !ids.has(s)) loi.push(`thiếu ${s}`);
  if (new Set(x.canhXep.map((c) => c.id)).size !== x.canhXep.length) loi.push(`${h.ma}: trùng mã cảnh`);
  for (const c of x.canhXep) di(c, c.hinh);
  const d = x.canhXep.map((c) => c.dai / 30); dai.push(`${h.ma}: ${d.length} khuôn hình, ${(x.dai / 30).toFixed(0)}s, trung bình ${(x.dai / 30 / d.length).toFixed(1)}s, dài nhất ${x.canhXep.filter((c) => c.dai > 330 && c.lang === undefined).map((c) => c.id + '=' + (c.dai / 30).toFixed(0)).join(' ') || '-'}`);
}
console.log(dai.join('\n')); console.log(loi.length, 'lỗi'); loi.forEach((l) => console.log('  ' + l)); process.exit(loi.length ? 1 : 0);

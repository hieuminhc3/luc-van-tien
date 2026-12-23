// Chụp ảnh tĩnh để soát hình (không xuất video).
//   node cong-cu/anh-thu.mjs MD P1            mỗi cảnh 2 ảnh (đầu và cuối), mỗi cặp thơ 1 ảnh, ghép thành bảng
//   node cong-cu/anh-thu.mjs MD-02c@40 ...    một cảnh, ở khung thứ 40 (hoặc @0.5 = giữa cảnh), cỡ lớn
// Ảnh nằm trong out/anh-thu.
import {bundle} from '@remotion/bundler';
import {getCompositions, openBrowser, renderStill} from '@remotion/renderer';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {CHROME} from './chrome.mjs';

const RM = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), RA = path.join(RM, 'out/anh-thu');
fs.mkdirSync(RA, {recursive: true});
// Mỗi lượt chạy có thư mục tạm riêng, nên chạy vài lượt cùng lúc không ghi đè ảnh của nhau.
const TAM = fs.mkdtempSync(path.join(os.tmpdir(), 'anh-thu-'));
const CH = CHROME, doi = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.join(RM, 'src/index.ts'), publicDir: path.join(RM, 'public'), symlinkPublicDir: true});
const mo = () => openBrowser('chrome', {browserExecutable: CH, logLevel: 'error'});
const br = await mo();
const comps = await getCompositions(serveUrl, {puppeteerInstance: br, browserExecutable: CH, logLevel: 'error'});
const tt = comps.find((c) => c.props?.thongTin).props.thongTin;
const viec = [];
for (const d of doi) {
  const [id, vt] = d.split('@'), h = tt.find((x) => id === x.ma || id.startsWith(x.ma + '-'));
  if (!h) throw new Error('Không có ' + id);
  if (vt !== undefined) { const c = h.canh.find((x) => x.id === id), v = Number(vt); viec.push({h: h.ma, k: c.tu + (v < 1 ? Math.round(v * c.dai) : v), ten: `${id}_${vt}`, to: 1}); continue; }
  const cs = h.canh.filter((c) => id === h.ma || c.id === id);
  for (const c of cs) { viec.push({h: h.ma, k: c.tu + Math.min(28, Math.round(c.dai * 0.3)), ten: c.id + ' a'}, {h: h.ma, k: c.tu + Math.round(c.dai * 0.9), ten: c.id + ' b'}); if (c.dai > 260) viec.push({h: h.ma, k: c.tu + Math.round(c.dai * 0.5), ten: c.id + ' am'}); }
  if (id === h.ma) for (const p of h.tho) viec.push({h: h.ma, k: p.tu + Math.round(p.dai * 0.82), ten: 'zz tho ' + String(p.tu).padStart(6, '0')});
}
viec.sort((a, b) => a.h === b.h ? a.k - b.k : 0);
const loi = []; let i = 0;
const tho = async (b) => { while (i < viec.length) { const n = i++, v = viec[n]; v.f = v.to ? path.join(RA, `${v.ten}.png`) : path.join(TAM, `${String(n).padStart(3, '0')}.png`);
  try { await renderStill({serveUrl, composition: comps.find((c) => c.id === v.h), frame: v.k, output: v.f, scale: v.to ? 1 : 1 / 3, puppeteerInstance: b, browserExecutable: CH, logLevel: 'error', timeoutInMilliseconds: 40000}); }
  catch (e) { loi.push(`${v.ten} (${v.h}@${v.k}): ${String(e.message).split('\n')[0]}`); v.f = null; } } };
const them = await Promise.all([mo(), mo(), mo()]);
await Promise.all([br, ...them].map(tho));
await Promise.all([br, ...them].map((b) => b.close({silent: true})));
const nho = viec.filter((v) => !v.to && v.f), O = 15;
for (let s = 0; s * O < nho.length; s++) {
  const n = nho.slice(s * O, s * O + O); if (n.length === 1) n.push(n[0]); // xstack cần ít nhất hai ảnh
  const ra = path.join(RA, `bang-${doi.join('+').slice(0, 60)}-${s + 1}.jpg`);
  const vao = n.flatMap((v) => ['-i', v.f]);
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...vao, '-filter_complex', n.map((_, j) => `[${j}:v]scale=640:360[a${j}]`).join(';') + ';' + n.map((_, j) => `[a${j}]`).join('') + `xstack=inputs=${n.length}:fill=black:layout=${n.map((_, j) => `${j % 3 * 640}_${Math.floor(j / 3) * 360}`).join('|')}[o]`, '-map', '[o]', '-q:v', '4', ra].filter(() => true));
  console.log(path.relative(RM, ra) + ': ' + n.map((v) => v.ten).join(' | '));
}
console.log(viec.length, 'ảnh,', loi.length, 'lỗi'); loi.forEach((l) => console.log('  LỖI', l));
fs.rmSync(TAM, {recursive: true, force: true});

// Chụp ảnh soát nhanh: một lần mở trang cho cả lượt, không âm thanh. Ghép 24 ảnh một bảng.
//   node cong-cu/anh-nhanh.mjs H1            mỗi khuôn hình 1 ảnh (ở 72% cảnh), thêm 1 ảnh cho mỗi cặp thơ
//   node cong-cu/anh-nhanh.mjs H1-05b@0.3 …  đúng một thời điểm; thêm --to để ra ảnh lớn riêng
import {bundle} from '@remotion/bundler';
import {getCompositions, renderFrames, selectComposition} from '@remotion/renderer';
import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {CHROME} from './chrome.mjs';
const RM = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), RA = path.join(RM, 'out/anh-thu'); fs.mkdirSync(RA, {recursive: true});
const doi = process.argv.slice(2).filter((x) => x !== '--to'), to = process.argv.includes('--to'), chung = {browserExecutable: CHROME, logLevel: 'error'}, t0 = Date.now();
const serveUrl = await bundle({entryPoint: path.join(RM, 'src/index.ts'), publicDir: path.join(RM, 'public'), symlinkPublicDir: true});
const tt = (await getCompositions(serveUrl, chung)).find((c) => c.props?.thongTin).props.thongTin, v = [];
for (const d of doi) {
  const [id, vt] = d.split('@'), h = tt.find((x) => id === x.ma || id.startsWith(x.ma + '-')); if (!h) throw new Error('Không có ' + id);
  for (const c of h.canh.filter((c) => id === h.ma || c.id === id || c.id.replace(/[a-z]+$/, '') === id)) v.push({h: h.ma, k: c.tu + Math.round(c.dai * (vt === undefined ? 0.72 : Number(vt))), ten: c.id + (vt ? '@' + vt : '')});
  if (id === h.ma) for (const p of h.tho) { const k = p.tu + Math.round(p.dai * 0.8), c = h.canh.filter((c) => c.tu <= k).at(-1); v.push({h: h.ma, k, ten: 'thơ ' + c.id}); }
}
v.sort((a, b) => a.h === b.h ? a.k - b.k : 0);
const TAM = fs.mkdtempSync(path.join(os.tmpdir(), 'anh-nhanh-')), inputProps = {viec: v.map((x) => [x.h, x.k])};
const composition = await selectComposition({serveUrl, id: 'Soat', inputProps, ...chung}), loi = [];
await renderFrames({serveUrl, composition, inputProps, frameRange: [0, v.length - 1], outputDir: TAM, imageFormat: 'jpeg', jpegQuality: 88, scale: to ? 1 : 1 / 4, concurrency: 4, muted: true, onStart: () => {}, onFrameUpdate: () => {}, timeoutInMilliseconds: 60000, onBrowserLog: (l) => { if (l.type === 'error' && !/woff2|Failed to load/.test(l.text)) loi.push(l.text.split('\n')[0]); }, ...chung});
const f = fs.readdirSync(TAM).sort().map((x) => path.join(TAM, x)), ten = (doi.length > 3 ? doi.slice(0, 2).join('+') + '-va-' + (doi.length - 2) : doi.join('+')).replace(/[^\w+.-]/g, '_').slice(0, 50), O = 20;
if (to) f.forEach((x, i) => { const r = path.join(RA, `to-${v[i].ten.replace('@', '_')}.jpg`); fs.copyFileSync(x, r); console.log(path.relative(RM, r)); });
else for (let s = 0; s * O < f.length; s++) {
  const n = f.slice(s * O, s * O + O), r = path.join(RA, `nhanh-${ten}-${s + 1}.jpg`), m = v.slice(s * O, s * O + O); if (n.length === 1) n.push(n[0]);
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...n.flatMap((x) => ['-i', x]), '-filter_complex', n.map((_, j) => `[${j}:v]scale=480:270[a${j}]`).join(';') + ';' + n.map((_, j) => `[a${j}]`).join('') + `xstack=inputs=${n.length}:fill=black:layout=${n.map((_, j) => `${j % 4 * 480}_${Math.floor(j / 4) * 270}`).join('|')}[o]`, '-map', '[o]', '-q:v', '3', r]);
  console.log(path.relative(RM, r) + ': ' + m.map((x) => x.ten).join(' | '));
}
console.log(v.length, 'ảnh,', ((Date.now() - t0) / 1000).toFixed(0) + 's', loi.length ? 'LỖI: ' + [...new Set(loi)].join(' ; ') : ''); fs.rmSync(TAM, {recursive: true, force: true});

// Soát cả video, không xuất phim: mỗi cảnh trong storyboard đã dựng chưa,
// và vẽ thử khung giữa của từng cảnh (cỡ rất nhỏ) để bắt mốc lời đọc sai hoặc thiếu ảnh.
import {bundle} from '@remotion/bundler';
import {getCompositions, openBrowser, renderFrames, renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {CHROME} from './chrome.mjs';

const RM = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), CH = CHROME;
const chung = {browserExecutable: CH, logLevel: 'error'};
const serveUrl = await bundle({entryPoint: path.join(RM, 'src/index.ts'), publicDir: path.join(RM, 'public'), symlinkPublicDir: true});
const comps = await getCompositions(serveUrl, chung);
const ca = comps.find((c) => c.props?.thongTin), tt = ca.props.thongTin, loi = [];

const sb = fs.readFileSync(path.join(RM, '../kich-ban/storyboard.md'), 'utf8');
const can = [...sb.matchAll(/^### ([A-Z0-9]+-\d+)/gm)].map((m) => m[1]), co = new Set(tt.flatMap((h) => h.canh.map((c) => c.id.replace(/[a-z]+$/, ''))));
// phần chưa dựng thì chỉ nhắc, không tính là lỗi
const daDung = new Set(tt.map((h) => h.ma)), chuaDung = new Set(can.map((c) => c.split('-')[0]).filter((p) => !daDung.has(p)));
if (chuaDung.size) console.log('Phần chưa dựng:', [...chuaDung].join(', '));
for (const c of can) if (!co.has(c) && daDung.has(c.split('-')[0])) loi.push(`Storyboard có ${c} nhưng chưa dựng`);
for (const c of co) if (!can.includes(c)) loi.push(`Cảnh ${c} không có trong storyboard`);

const viec = tt.flatMap((h) => h.canh.map((c) => ({id: c.id, h: h.ma, k: c.tu + Math.floor(c.dai / 2)})));
// Lượt nhanh: vẽ mọi khuôn hình trong một lần mở trang. Có lỗi ở bất kỳ khung nào thì vẽ lại từng khuôn để biết đúng chỗ.
const inputProps = {viec: viec.map((v) => [v.h, v.k])}, TAM = fs.mkdtempSync(path.join(os.tmpdir(), 'kiem-tra-')); let xong = 0, hong = '';
try {
  const composition = await selectComposition({serveUrl, id: 'Soat', inputProps, ...chung});
  await renderFrames({serveUrl, composition, inputProps, frameRange: [0, viec.length - 1], outputDir: TAM, imageFormat: 'jpeg', scale: 0.1, concurrency: 6, muted: true, onStart: () => {}, onFrameUpdate: (n) => { xong = n; }, timeoutInMilliseconds: 40000, ...chung});
  if (fs.readdirSync(TAM).length !== viec.length) hong = 'thiếu khung';
} catch (e) { hong = String(e.message).split('\n')[0]; }
fs.rmSync(TAM, {recursive: true, force: true});
if (hong) {
console.log('Lượt nhanh gặp lỗi, vẽ lại từng khuôn:', hong);
const br = await Promise.all([0, 1, 2, 3].map(() => openBrowser('chrome', chung)));
let i = 0;
await Promise.all(br.map(async (b) => { while (i < viec.length) { const v = viec[i++];
  try { await renderStill({serveUrl, composition: comps.find((c) => c.id === v.h), frame: v.k, scale: 0.1, puppeteerInstance: b, ...chung, timeoutInMilliseconds: 40000}); }
  catch (e) { loi.push(`${v.id}: ${String(e.message).split('\n')[0]}`); } } }));
await Promise.all(br.map((b) => b.close({silent: true})));
if (!loi.length) loi.push('Lượt nhanh hỏng: ' + hong);
}
const g = ca.durationInFrames / ca.fps;
console.log(`${can.length} cảnh storyboard, dựng thành ${viec.length} khuôn hình, dài ${Math.floor(g / 60)} phút ${Math.round(g % 60)} giây. ${loi.length} lỗi.`);
loi.forEach((l) => console.log('  LỖI', l)); process.exit(loi.length ? 1 : 0);

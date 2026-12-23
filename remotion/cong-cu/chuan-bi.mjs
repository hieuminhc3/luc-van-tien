// Gom tài nguyên của dự án vào remotion/public (thư mục sinh ra, không sửa tay, không đưa lên git).
// Chỉ chép file mới hơn. Vẽ lại hình hay đổi giọng xong thì chạy `npm run xem` là có bản mới.
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

const RM = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const GOC = path.resolve(RM, '..'), PUB = path.join(RM, 'public'), DL = path.join(RM, 'src/du-lieu');
let chep = 0;
const moi = (a, b) => !fs.existsSync(b) || fs.statSync(a).mtimeMs > fs.statSync(b).mtimeMs;
const cp = (a, b) => { if (moi(a, b)) { fs.copyFileSync(a, b); chep++; } };
const mk = (d) => { const p = path.join(PUB, d); fs.mkdirSync(p, {recursive: true}); return p; };
const con = (d) => fs.readdirSync(d, {withFileTypes: true}).filter((e) => e.isDirectory() && !e.name.startsWith('_') && e.name !== 'cong-cu' && e.name !== 'quy-tac-ve').map((e) => e.name);
const pngCo = (f) => { const b = Buffer.alloc(24), h = fs.openSync(f, 'r'); fs.readSync(h, b, 0, 24, 0); fs.closeSync(h); return [b.readUInt32BE(16), b.readUInt32BE(20)]; };
fs.mkdirSync(DL, {recursive: true});

// bối cảnh
const nen = [];
for (const d of con(path.join(GOC, 'boi-canh'))) for (const f of fs.readdirSync(path.join(GOC, 'boi-canh', d)))
  if (f.endsWith('.png') && !f.includes('_thu-')) { cp(path.join(GOC, 'boi-canh', d, f), path.join(mk('nen'), f)); nen.push(f.slice(0, -4)); }

// đồ vật, con vật
const vat = {};
for (const k of ['do-vat', 'con-vat']) {
  const tl = JSON.parse(fs.readFileSync(path.join(GOC, k, 'ti-le.json'), 'utf8'));
  for (const d of con(path.join(GOC, k))) for (const f of fs.readdirSync(path.join(GOC, k, d))) if (f.endsWith('.png')) {
    const a = path.join(GOC, k, d, f); cp(a, path.join(mk('vat'), f));
    const [w, h] = pngCo(a); vat[f.slice(0, -4)] = {w, h, tl: tl[f] ?? 1};
  }
}

// nhân vật: SVG bỏ bóng (bóng vẽ riêng để nhún nhảy); hồn ma dùng PNG vì có bộ lọc nặng
const nvDir = mk('nv'), nv = {};
for (const d of con(path.join(GOC, 'nhan-vat'))) {
  if (d === 'ban-tay') { for (const f of fs.readdirSync(path.join(GOC, 'nhan-vat', d))) if (/^ban-tay_.*\.svg$/.test(f)) cp(path.join(GOC, 'nhan-vat', d, f), path.join(mk('tay'), f)); continue; }
  const duoi = d.endsWith('hon-ma') ? '.png' : '.svg';
  nv[d] = {duoi, bc: []};
  for (const f of fs.readdirSync(path.join(GOC, 'nhan-vat', d))) if (f.endsWith(duoi) && !f.startsWith('_')) {
    const a = path.join(GOC, 'nhan-vat', d, f), b = path.join(nvDir, f);
    nv[d].bc.push(f.slice(d.length + 1, -4));
    if (duoi === '.png') cp(a, b);
    else if (moi(a, b)) { fs.writeFileSync(b, fs.readFileSync(a, 'utf8').replace(/<ellipse[^>]*id="bong"[^>]*\/>/, '')); chep++; }
  }
}
const tam = path.join(PUB, 'nhan-vat.json');
console.log(execFileSync(process.platform === 'win32' ? 'python' : 'python3', ['-B', path.join(RM, 'cong-cu/chop-mat.py'), nvDir, tam], {encoding: 'utf8', env: {...process.env, PYTHONUTF8: '1'}}).trim());
const them = JSON.parse(fs.readFileSync(tam, 'utf8'));
for (const k in nv) Object.assign(nv[k], them[k]);

// giọng đọc, phông chữ
for (const f of fs.readdirSync(path.join(GOC, 'giong-doc'))) if (f.endsWith('.mp3')) cp(path.join(GOC, 'giong-doc', f), path.join(mk('giong'), f));
for (const [goi, ten] of [['playball', 'playball-*-400-normal'], ['eb-garamond', 'eb-garamond-*-600-normal'], ['eb-garamond', 'eb-garamond-*-500-italic']])
  for (const b of ['latin', 'latin-ext', 'vietnamese']) { const f = ten.replace('*', b) + '.woff2'; cp(path.join(RM, 'node_modules/@fontsource', goi, 'files', f), path.join(mk('phong'), f)); }

// âm thanh nền
mk('am');
for (const f of fs.existsSync(path.join(RM, 'am-thanh')) ? fs.readdirSync(path.join(RM, 'am-thanh')) : []) if (/\.(mp3|m4a|wav)$/.test(f)) cp(path.join(RM, 'am-thanh', f), path.join(PUB, 'am', f));

// giấy dó
const giay = path.join(mk('nen'), 'giay-do.png');
if (!fs.existsSync(giay)) execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=0xEBDDBB:s=960x540:d=1,format=rgb24,noise=alls=38:allf=u:all_seed=7,gblur=sigma=2.2:sigmaV=0.9,eq=contrast=1.5:brightness=0.02,scale=1920:1080:flags=bicubic', '-frames:v', '1', giay]);
nen.push('giay-do');


fs.writeFileSync(path.join(DL, 'tai-nguyen.json'), JSON.stringify({nen, vat, nv}, null, 0));
console.log(`chép ${chep} file; ${nen.length} nền, ${Object.keys(vat).length} đồ vật/con vật, ${Object.keys(nv).length} nhân vật`);

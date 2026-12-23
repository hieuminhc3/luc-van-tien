// Khớp lời đọc (kich-ban/loi-doc-tach/*.txt) với file giọng (giong-doc/*.mp3).
// Cách làm: tìm khoảng lặng trong sóng âm, rồi quy hoạch động để gán từng dấu câu vào đúng khoảng lặng,
// sao cho số tiếng trong mỗi cụm khớp với độ dài cụm. Trong cụm thì chia tiếng theo chỗ trũng năng lượng.
// Kết quả: src/du-lieu/gio-doc.json. Đổi file giọng thì chạy lại: npm run can-gio
import {execFile} from 'node:child_process';
import {promisify} from 'node:util';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const chay = promisify(execFile);
const GOC = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const TXT = path.join(GOC, 'kich-ban/loi-doc-tach');
const MP3 = path.join(GOC, 'giong-doc');
const RA = path.join(GOC, 'remotion/src/du-lieu/gio-doc.json');
const SR = 8000, KHUNG = 0.01;

const chuan = (s) => s.toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();

function docChu(file) {
  const doan = fs.readFileSync(file, 'utf8').split(/\n\s*\n/).map((d) => d.trim()).filter(Boolean);
  const cum = [];
  doan.forEach((d, iDoan) => {
    const tho = /reciting poetry/.test(d);
    const nghi = /\[pause\]/.test(d);
    const chu = d.replace(/\[[^\]]*\]/g, ' ').trim();
    chu.split('\n').forEach((dong, iDong) => {
      const phan = dong.trim().match(/[^,.;:?!…]+[,.;:?!…"”]*/g) ?? [];
      phan.forEach((p, k) => {
        const tieng = p.split(/\s+/).filter((t) => chuan(t));
        if (!tieng.length) return;
        const dau = p.trim().replace(/["”]/g, '').slice(-1);
        let loai = /[.?!…]/.test(dau) ? 'cau' : /[:;]/.test(dau) ? 'hai-cham' : 'phay';
        if (k === phan.length - 1) loai = tho ? 'dong-tho' : loai;
        cum.push({doan: iDoan, dong: iDong, tho, chu: p.trim(), tieng, loai, nghiTruoc: nghi && iDong === 0 && k === 0});
      });
    });
    cum[cum.length - 1].loai = 'doan';
  });
  return cum;
}

async function docAm(file) {
  const {stdout} = await chay('ffmpeg', ['-v', 'error', '-i', file, '-ac', '1', '-ar', String(SR), '-f', 's16le', '-'],
    {encoding: 'buffer', maxBuffer: 1 << 28});
  const x = new Int16Array(stdout.buffer, stdout.byteOffset, stdout.length >> 1);
  const n = Math.round(SR * KHUNG), m = Math.floor(x.length / n), db = new Float32Array(m);
  for (let i = 0; i < m; i++) {
    let s = 0;
    for (let k = 0; k < n; k++) { const v = x[i * n + k] / 32768; s += v * v; }
    db[i] = 10 * Math.log10(s / n + 1e-9);
  }
  const mem = db.map((_, i) => { let s = 0, c = 0; for (let k = -1; k <= 1; k++) if (db[i + k] !== undefined) { s += db[i + k]; c++; } return s / c; });
  return {db: mem, dai: x.length / SR};
}

function timLang(db) {
  const xep = [...db].sort((a, b) => a - b);
  const noi = xep[Math.floor(xep.length * 0.8)];
  const nguong = Math.max(noi - 24, xep[Math.floor(xep.length * 0.02)] + 4);
  const ds = [];
  for (let i = 0; i < db.length;) {
    if (db[i] > nguong) { i++; continue; }
    let j = i; while (j < db.length && db[j] <= nguong) j++;
    if (j - i >= 7) ds.push({a: i * KHUNG, b: j * KHUNG});
    i = j;
  }
  return ds;
}

const PHAT = {phay: 0.6, 'hai-cham': 2.5, cau: 5, 'dong-tho': 5, doan: 12};
const NGHI = {phay: 0.28, 'hai-cham': 0.42, cau: 0.45, 'dong-tho': 0.45, doan: 0.55};
const nang = (t, cuoi) => 0.85 + 0.05 * Math.min(6, chuan(t).length) + (cuoi ? 0.45 : 0);

function gan(cum, lang, dai) {
  // mốc 0 = đầu file, mốc cuối = hết file
  const dau = lang[0] && lang[0].a < 0.06 ? lang[0].b : 0;
  const cuoi = lang.at(-1) && lang.at(-1).b > dai - 0.1 ? lang.at(-1).a : dai;
  const L = lang.filter((l) => l.a > dau && l.b < cuoi);
  const G = [{a: 0, b: dau}, ...L, {a: cuoi, b: dai}];
  const N = cum.length, M = G.length;
  const w = cum.map((c) => c.tieng.reduce((s, t, i) => s + nang(t, i === c.tieng.length - 1), 0));
  const tongLang = L.reduce((s, l) => s + (l.b - l.a), 0);
  let toc = {xuoi: 0, tho: 0};
  toc.xuoi = toc.tho = (cuoi - dau - tongLang) / w.reduce((a, b) => a + b, 0);
  let ket;
  for (let vong = 0; vong < 5; vong++) {
    const F = Array.from({length: N + 1}, () => new Float64Array(M).fill(Infinity));
    const V = Array.from({length: N + 1}, () => new Array(M));
    F[0][0] = 0;
    for (let i = 0; i < N; i++) for (let j = 0; j < M - 1; j++) {
      if (F[i][j] === Infinity) continue;
      let kv = 0, phat = 0;
      for (let p = i + 1; p <= Math.min(N, i + 5); p++) {
        kv += w[p - 1] * (cum[p - 1].tho ? toc.tho : toc.xuoi);
        if (p > i + 1) phat += PHAT[cum[p - 2].loai];
        let bo = 0, lang2 = 0;
        for (let q = j + 1; q < M && q <= j + 9; q++) {
          if (q > j + 1) { const d = G[q - 1].b - G[q - 1].a; lang2 += d; bo += d < 0.12 ? 0.05 : 0.3 + (d - 0.12) * 16; }
          if (p === N && q !== M - 1) continue;
          if (p < N && q === M - 1) continue;
          const d = G[q].a - G[j].b - lang2;
          if (d <= 0.05) continue;
          if (d > kv * 2.6 + 0.6) break;
          const lech = Math.log(d / kv);
          const n = Math.min(12, p - i + kv * 2.5);
          const dn = p < N ? G[q].b - G[q].a - NGHI[cum[p - 1].loai] : 0;
          const c = F[i][j] + phat + bo + lech * lech * 9 * n / 2 + (dn < 0 ? dn * dn * 14 : dn * dn * 0.8);
          if (c < F[p][q]) { F[p][q] = c; V[p][q] = [i, j]; }
        }
      }
    }
    if (F[N][M - 1] === Infinity) throw new Error('Không khớp được');
    const chang = [];
    for (let p = N, q = M - 1; p > 0;) { const [i, j] = V[p][q]; chang.unshift({i, p, a: G[j].b, b: G[q].a, trong: G.slice(j + 1, q)}); p = i; q = j; }
    ket = {chang, gia: F[N][M - 1]};
    const t = {xuoi: [0, 0], tho: [0, 0]};
    for (const c of chang) {
      const k = cum[c.i].tho ? 'tho' : 'xuoi';
      t[k][0] += c.b - c.a - c.trong.reduce((s, l) => s + l.b - l.a, 0);
      for (let i = c.i; i < c.p; i++) t[k][1] += w[i];
    }
    for (const k of ['xuoi', 'tho']) if (t[k][1]) toc[k] = t[k][0] / t[k][1];
  }
  return {...ket, toc};
}

// Chia các tiếng trong một chặng liền hơi: ưu tiên chỗ trũng năng lượng gần vị trí dự kiến.
function chiaTieng(tieng, coCuoi, a, b, trong, db) {
  const n = tieng.length;
  const T = []; for (let t = a; t < b + 1e-6; t += KHUNG) T.push(t);
  const lang = (t) => trong.some((l) => t >= l.a - 1e-6 && t <= l.b + 1e-6);
  // thời gian "có tiếng" tích luỹ
  const tl = [0]; for (let i = 1; i < T.length; i++) tl.push(tl[i - 1] + (lang(T[i]) ? 0 : KHUNG));
  const w = tieng.map((t, i) => nang(t, coCuoi.has(i))), W = w.reduce((x, y) => x + y, 0), tong = tl.at(-1) || 1e-3;
  const muc = (i) => { const k = Math.round(T[i] / KHUNG); return Math.max(-60, db[k] ?? -60); };
  let F = new Float64Array(T.length).fill(Infinity); F[0] = 0;
  const V = [];
  for (let k = 0; k < n; k++) {
    const kv = w[k] / W * tong, H = new Float64Array(T.length).fill(Infinity), v = new Int32Array(T.length);
    const lo = Math.max(3, Math.floor(kv * 0.4 / KHUNG));
    for (let i = 0; i < T.length; i++) {
      if (F[i] === Infinity) continue;
      for (let j = i + lo; j < T.length; j++) {
        const d = tl[j] - tl[i];
        if (d > kv * 2.2 + 0.05) break;
        if (k === n - 1 && j !== T.length - 1) continue;
        const l = Math.log(Math.max(d, 0.02) / kv);
        const c = F[i] + l * l * 5 + (k < n - 1 ? (muc(j) + 60) / 40 * 1.3 : 0);
        if (c < H[j]) { H[j] = c; v[j] = i; }
      }
    }
    V.push(v); F = H;
  }
  const moc = new Array(n + 1); let j = T.length - 1;
  if (F[j] === Infinity) { let s = 0; return w.map((x) => { const t0 = a + s / W * (b - a); s += x; return t0; }).concat(b); }
  for (let k = n; k >= 0; k--) { moc[k] = T[j]; if (k) j = V[k - 1][j]; }
  return moc.map((t, k) => { if (k === 0 || k === n) return t; const l = trong.find((x) => t >= x.a - 0.02 && t <= x.b + 0.02); return l ? l.b : t; });
}

const r3 = (x) => Math.round(x * 1000) / 1000;
async function motFile(ten) {
  const cum = docChu(path.join(TXT, ten + '.txt'));
  const {db, dai} = await docAm(path.join(MP3, ten + '.mp3'));
  const {chang, toc} = gan(cum, timLang(db), dai);
  const ra = [];
  for (const c of chang) {
    const tieng = [], cuoi = new Set(), chu = [];
    for (let i = c.i; i < c.p; i++) { cum[i].tieng.forEach((t) => { tieng.push(t); chu.push(i); }); cuoi.add(tieng.length - 1); }
    const moc = chiaTieng(tieng, cuoi, c.a, c.b, c.trong, db);
    for (let i = c.i; i < c.p; i++) {
      const k = chu.indexOf(i), n = cum[i].tieng.length;
      ra.push({chu: cum[i].chu, tieng: cum[i].tieng, doan: cum[i].doan, dong: cum[i].dong, tho: cum[i].tho, tu: r3(moc[k]), den: r3(moc[k + n]), moc: moc.slice(k, k + n).map(r3), gop: c.p - c.i > 1});
    }
  }
  const nghi = ra.map((r) => ({r, v: r.moc.length / (r.den - r.tu)})).filter(({v}) => v < 1.6 || v > 8.5);
  return {ten, dai: r3(dai), cum: ra, bao: `${ten}: ${cum.length} cụm, gộp ${ra.filter((r) => r.gop).length}, tốc độ lời ${(1 / toc.xuoi).toFixed(2)} thơ ${(1 / toc.tho).toFixed(2)}` + nghi.map(({r, v}) => `\n   ? ${v.toFixed(1)} tiếng/giây @${r.tu}s "${r.chu}"`).join('')};
}

const ds = fs.readdirSync(MP3).filter((f) => f.endsWith('.mp3') && !f.startsWith('00_')).map((f) => f.slice(0, -4)).sort();
const kq = await Promise.all(ds.map(motFile));
kq.forEach((k) => console.log(k.bao));

// Chữ thơ hiện trên hình lấy từ storyboard (không có dấu phẩy ngắt nhịp như file tạo giọng).
const thoSB = [...fs.readFileSync(path.join(GOC, 'kich-ban/storyboard.md'), 'utf8').matchAll(/^\s*>\s*\*([^*[]+)\*\s*$/gm)].map((m) => m[1].trim());
let iTho = 0;
for (const k of kq) {
  k.tho = [];
  let truoc = '';
  for (const c of k.cum.filter((c) => c.tho)) {
    const khoa = c.doan + '/' + c.dong;
    if (khoa !== truoc) { k.tho.push({doan: c.doan, chu: '', moc: [], den: 0}); truoc = khoa; }
    const d = k.tho.at(-1); d.moc.push(...c.moc); d.den = c.den; d.goc = (d.goc ?? '') + ' ' + c.chu;
  }
  for (const d of k.tho) {
    const h = thoSB[iTho++] ?? '';
    if (chuan(h) !== chuan(d.goc)) throw new Error(`Thơ lệch giữa storyboard và file giọng: "${h}" / "${d.goc}"`);
    d.chu = h.replace(/[.,]+$/, ''); delete d.goc;
    if (d.chu.split(/\s+/).length !== d.moc.length) throw new Error('Lệch số tiếng: ' + d.chu);
  }
}
// mới có giọng của vài phần đầu thì vẫn chạy
const chuaThu = fs.readdirSync(TXT).filter((f) => f.endsWith('.txt') && !f.startsWith('00_') && !ds.includes(f.slice(0, -4)));
if (chuaThu.length) console.log('Chưa có giọng:', chuaThu.join(', '));
if (iTho !== thoSB.length && !chuaThu.length) throw new Error(`Còn ${thoSB.length - iTho} dòng thơ trong storyboard chưa khớp`);
console.log('thơ:', iTho, `trên ${thoSB.length} dòng trong storyboard`);
fs.mkdirSync(path.dirname(RA), {recursive: true});
fs.writeFileSync(RA, JSON.stringify(Object.fromEntries(kq.map(({ten, dai, cum, tho}) => [ten, {dai, tho, tieng: cum.flatMap((c) => c.tieng.map((t, i) => [chuan(t), c.moc[i]]))}])), null, 0));
console.log('→', path.relative(GOC, RA), kq.reduce((s, k) => s + k.dai, 0).toFixed(1) + 's');

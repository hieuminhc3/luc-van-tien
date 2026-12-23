// Tổng hợp âm thanh nền tạm (không lấy từ nguồn ngoài nên không vướng bản quyền). Ghi vào remotion/am-thanh/*.mp3.
// Có nhạc thật thì thay file cùng tên trong am-thanh/ rồi `npm run chuan-bi`. Không ghi đè file đã có, trừ khi thêm --lai.
import fs from 'node:fs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const RA = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../am-thanh');
fs.mkdirSync(RA, {recursive: true});
const SR = 32000;
let hat = 1; const rnd = () => { hat = (hat * 1103515245 + 12345) & 0x7fffffff; return hat / 0x7fffffff; };
const im = (s) => new Float32Array(Math.round(s * SR));
const cong = (a, b, t, g = 1) => { const o = Math.round(t * SR); for (let i = 0; i < b.length && o + i < a.length; i++) if (o + i >= 0) a[o + i] += b[i] * g; };
const thap = (x, f) => { const a = 1 - Math.exp(-2 * Math.PI * f / SR); let y = 0; return x.map((v) => (y += a * (v - y))); };
const cao = (x, f) => { const l = thap(x, f); return x.map((v, i) => v - l[i]); };
const on = (s) => im(s).map(() => rnd() * 2 - 1);
function day(f, s, sang = 0.5) { // dây gảy (Karplus-Strong), có rung nhẹ
  const n = im(s), N = Math.round(SR / f), b = thap(new Float32Array(N).map(() => rnd() * 2 - 1), 1500 + 5000 * sang);
  let p = 0, tr = 0;
  for (let i = 0; i < n.length; i++) { const v = b[p], q = (p + 1) % N; b[p] = (0.5 * v + 0.5 * b[q]) * 0.9975; n[i] = v; p = q; tr = v; }
  const g = n.reduce((m, v) => Math.max(m, Math.abs(v)), 0) || 1;
  return n.map((v, i) => v / g * Math.min(1, (n.length - i) / (0.3 * SR)));
}
function sao(f, s) { // sáo mềm
  let ph = 0; const h = thap(on(s), 2500);
  return im(s).map((_, i) => { const t = i / SR, e = Math.min(1, t / 0.35) * Math.min(1, (s - t) / 0.8), r = 1 + 0.006 * Math.sin(2 * Math.PI * 4.6 * t) * Math.min(1, t / 0.9);
    ph += 2 * Math.PI * f * r / SR; return e * (Math.sin(ph) * 0.8 + Math.sin(2 * ph) * 0.12 + h[i] * 0.10); });
}
function chieng(f, s) { const h = [1, 1.48, 1.93, 2.51, 3.17, 4.2], n = im(s); h.forEach((k, j) => { for (let i = 0; i < n.length; i++) { const t = i / SR; n[i] += Math.sin(2 * Math.PI * f * k * t + j) * Math.exp(-t * (0.7 + j * 0.55)) * Math.min(1, t / 0.02) / (1 + j * 0.8); } }); return n.map((v) => v * 0.4); }
function trong_(f, s) { return im(s).map((_, i) => { const t = i / SR; return Math.sin(2 * Math.PI * (f * t + 14 * (1 - Math.exp(-t * 25)) / 25 * 1)) * Math.exp(-t * 7) * 0.9 + (rnd() * 2 - 1) * Math.exp(-t * 90) * 0.25; }); }
function vang(x, g = 0.3) { const y = Float32Array.from(x); for (const [d, k] of [[0.031, 0.5], [0.047, 0.45], [0.079, 0.4], [0.127, 0.33], [0.211, 0.26]]) { const D = Math.round(d * SR), z = Float32Array.from(x); for (let i = D; i < z.length; i++) z[i] += z[i - D] * (0.55 + k * 0.4); for (let i = D; i < y.length; i++) y[i] += thapMot(z, i - D) * g * k; } return y; }
const thapMot = (z, i) => i > 0 ? (z[i] + z[i - 1]) / 2 : z[i];
const vong = (x, s) => { const F = Math.round(s * SR), n = x.length - F, y = x.slice(0, n); for (let i = 0; i < F; i++) { const k = i / F; y[i] = x[i] * Math.sqrt(k) + x[n + i] * Math.sqrt(1 - k); } return y; };
function ghi(ten, x, dinh) {
  const f = path.join(RA, ten + '.mp3'); if (fs.existsSync(f) && !process.argv.includes('--lai')) return console.log('giữ', ten);
  let m = 0; for (const v of x) m = Math.max(m, Math.abs(v)); const g = dinh / (m || 1), b = Buffer.alloc(x.length * 2);
  for (let i = 0; i < x.length; i++) b.writeInt16LE(Math.round(x[i] * g * 32767), i * 2);
  const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 's16le', '-ar', String(SR), '-ac', '1', '-i', '-', '-b:a', '96k', f], {input: b});
  if (r.status) throw new Error(String(r.stderr)); console.log('tạo', ten, (x.length / SR).toFixed(1) + 's');
}
// thang ngũ cung Rê: D E G A B
const NC = [2, 4, 7, 9, 11], not = (b, q = 0) => 440 * 2 ** (((NC[((b % 5) + 5) % 5] + 12 * Math.floor(b / 5) + 12 * q) - 9) / 12);
function bai(giai, s, coSao = true) { // giai: [giây, bậc, độ mạnh]
  const x = im(s); for (const [t, b, g] of giai) { cong(x, day(not(b), 4.5, 0.4), t, g); }
  if (coSao) for (const [t, b, d] of coSao) cong(x, sao(not(b, 1), d), t, 0.16);
  return vang(x).map((v, i) => v * Math.min(1, (x.length - i) / (2.2 * SR)));
}
ghi('nhac-lang-1', bai([[0.2, 0, .8], [0.5, 2, .5], [1.7, 3, .7], [2.9, 5, .8], [4.4, 4, .6], [5.0, 3, .5], [6.4, 2, .8], [7.8, 0, .6], [8.1, 3, .4], [9.6, 1, .7], [10.9, 2, .6], [12.3, 0, .8], [12.6, -5, .5]], 16.5, [[1.7, 3, 2.4], [4.4, 4, 1.8], [6.4, 2, 2.6], [9.6, 1, 2.3], [12.3, 0, 3.4]]), 0.6);
ghi('nhac-lang-2', bai([[0.2, -3, .8], [0.5, 0, .5], [2.0, 1, .7], [3.3, 2, .6], [4.0, 1, .5], [5.4, 0, .8], [7.0, -2, .7], [8.4, 0, .6], [8.7, 2, .5], [10.2, 1, .7], [11.8, -1, .6], [12.9, -3, .8], [13.2, -5, .5]], 17, [[2.0, 1, 3.0], [5.4, 0, 2.8], [8.4, 0, 1.6], [10.2, 1, 2.2], [12.9, -3, 3.2]]), 0.6);
ghi('nhac-lang-3', bai([[0.2, 2, .7], [0.45, 5, .5], [0.7, 7, .5], [2.0, 6, .7], [3.0, 5, .6], [4.2, 7, .8], [5.6, 8, .6], [6.6, 7, .5], [7.6, 5, .7], [9.0, 3, .6], [10.0, 4, .6], [11.2, 5, .8], [11.5, 2, .5], [12.9, 0, .7]], 16.5, [[2.0, 1, 2.0], [4.2, 2, 2.6], [7.6, 0, 2.6], [11.2, 0, 3.6]]), 0.6);
{ const x = im(5); cong(x, chieng(98, 5), 0, 0.7); [[0.9, 0], [1.15, 2], [1.4, 3], [1.9, 5]].forEach(([t, b]) => cong(x, day(not(b), 3, .5), t, .6)); ghi('mo-hoi', vang(x), 0.5); }
ghi('nhac-ket', bai([[0.1, 0, .8], [0.35, 2, .6], [0.6, 3, .6], [0.85, 5, .8], [2.2, 7, .7], [3.0, 5, .6], [3.9, 3, .6], [4.8, 5, .8], [4.95, 0, .7], [5.1, -5, .7]], 9, [[2.2, 2, 1.8], [4.8, 0, 3]]), 0.6);
{ const n = on(26); let b = thap(n, 700), h = cao(thap(n, 2600), 500); const x = b.map((v, i) => { const t = i / SR; return v * (0.8 + 0.3 * Math.sin(t * 0.72) + 0.15 * Math.sin(t * 1.9)) + h[i] * 0.22 * (0.6 + 0.4 * Math.sin(t * 1.27 + 1)); }); ghi('nuoc-chay', vong(x, 2), 0.35); }
{ const n = cao(thap(thap(on(26), 520), 900), 120); ghi('gio', vong(n.map((v, i) => { const t = i / SR; return v * (0.45 + 0.35 * Math.sin(t * 0.55) + 0.2 * Math.sin(t * 1.31 + 2)); }), 2), 0.32); }
{ const x = im(20.5); for (let t = 0.2; t < 20; t += 0.75 + rnd() * 0.5) { const f = 4100 + rnd() * 300; for (let k = 0; k < 4; k++) cong(x, im(0.035).map((_, i) => Math.sin(2 * Math.PI * f * i / SR) * Math.sin(Math.PI * i / (0.035 * SR))), t + k * 0.055, 0.4 + rnd() * 0.3); } ghi('de-dem', x, 0.12); }
{ const x = im(4); for (let t = 0; t < 3.4; t += 0.28) for (let k = 0; k < 3; k++) { const f = 2300 + rnd() * 1500; cong(x, im(0.35).map((_, i) => { const u = i / SR; return (Math.sin(2 * Math.PI * f * u) + 0.4 * Math.sin(2 * Math.PI * f * 2.7 * u)) * Math.exp(-u * 16); }), t + rnd() * 0.12, 0.3 * (1 - t / 5)); } ghi('nhac-ngua', x, 0.3); }
{ const x = thap(on(14), 400).map((v) => v * 0.8); for (let i = 0; i < 260; i++) cong(x, cao(on(0.012 + rnd() * 0.02), 900).map((v, j, a) => v * (1 - j / a.length)), rnd() * 14, 0.1 + rnd() * 0.5); ghi('lua-chay', vong(x, 1), 0.35); }
{ const x = im(5); [0, .5, 1, 1.25, 1.5, 2, 2.25, 2.5].forEach((t) => cong(x, trong_(72, 0.8), t, .8)); cong(x, chieng(130, 4), 0, .5); cong(x, chieng(130, 3), 2.5, .5); ghi('chieng-trong', x, 0.5); }
ghi('vut', cao(on(0.5), 1200).map((v, i, a) => v * Math.sin(Math.PI * i / a.length) ** 3), 0.3);
{ const x = im(6); for (let t = 0; t < 5.6; t += 1.15) cong(x, im(0.25).map((_, i) => { const u = i / SR; return (Math.sin(2 * Math.PI * 610 * u) + 0.5 * Math.sin(2 * Math.PI * 1370 * u)) * Math.exp(-u * 32); }), t, .6); ghi('go-mo', x, 0.3); }

// ---- nhạc phần mở đầu ----
const hz = (n) => 440 * 2 ** ((n - 69) / 12); // số phím đàn, 62 = Rê giữa
// 1: đàn thong thả, sáng, cho đoạn bình yên
ghi('md-1-em-dem', bai([[0.1, 5, .7], [0.4, 7, .5], [1.5, 8, .6], [2.4, 7, .6], [3.2, 5, .7], [4.4, 3, .6], [4.7, 5, .5], [5.9, 6, .7], [6.9, 5, .6], [7.7, 3, .6], [8.7, 2, .7], [9.0, 5, .5], [10.0, 3, .6], [10.9, 2, .6], [11.9, 0, .8], [12.2, 5, .5]], 16, [[1.5, 3, 2.4], [5.9, 1, 2.4], [8.7, 0, 2.8], [11.9, 0, 3]]), 0.6);
// 2: dồn dập dần trong khoảng 21 giây: tiếng trầm giữ nền, trống nhanh dần, đàn rải giọng thứ dày và mạnh dần
{ const S = 26, x = im(S), len = (t) => Math.min(1, 0.25 + t / 24);
  let p1 = 0, p2 = 0; const nen = thap(im(S).map((_, i) => { const t = i / SR; p1 += hz(38) / SR; p2 += hz(45) * (1 + 0.002 * Math.sin(t * 5)) / SR; return ((p1 % 1) - 0.5) * 0.7 + ((p2 % 1) - 0.5) * 0.4; }), 320);
  for (let i = 0; i < x.length; i++) x[i] += nen[i] * 0.75 * len(i / SR);
  for (let t = 0, n = 0; t < S - 1; n++) { cong(x, trong_(n % 2 ? 62 : 52, 0.8), t, 0.85 * len(t) * (n % 2 ? 0.6 : 1)); t += t < 7 ? 1.0 : t < 14 ? 0.75 : 0.5; }
  const M = [[50, 57, 53, 57], [50, 57, 55, 57], [46, 53, 50, 53], [48, 55, 52, 55]];
  for (let t = 0, n = 0; t < S - 2; t += 0.25, n++) { if (t < 7 && n % 2) continue; const c = M[Math.floor(t / 4) % 4]; cong(x, day(hz(c[n % 4] + (t > 14 && n % 8 > 3 ? 12 : 0)), 1.2, 0.35), t, 0.42 * len(t)); }
  ghi('md-2-don-dap', vang(x, 0.2), 0.7); }
// 3: sáo vắng, vài tiếng đàn
ghi('md-3-di-tim', bai([[0.1, 0, .6], [0.4, 3, .4], [2.4, 1, .5], [4.3, 2, .5], [4.6, 5, .5], [6.6, 0, .6]], 11, [[0.3, 3, 2.2], [2.4, 1, 2.0], [4.3, 2, 2.2], [6.6, 0, 3.2]]), 0.6);
// tiếng nhấn khi cắt cảnh: trống trầm; bản mạnh có thêm chiêng
{ const x = im(1.4); cong(x, trong_(58, 1.2), 0, 1); cong(x, thap(on(0.05), 1800).map((v, i, a) => v * (1 - i / a.length)), 0, 0.8); ghi('nhan-nhe', vang(x, 0.25), 0.7); }
{ const x = im(4); cong(x, trong_(48, 1.4), 0, 1); cong(x, trong_(66, 1), 0.03, 0.6); cong(x, chieng(87, 4), 0, 0.7); ghi('nhan-manh', vang(x, 0.3).map((v, i) => v * Math.min(1, (x.length - i) / SR)), 0.7); }

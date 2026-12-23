import {Audio as AmThat} from '@remotion/media';
import React, {createContext, useContext} from 'react';
import {AbsoluteFill, Easing, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {doiMoc, HOA, NguCanh, useMoc, type CanhXep, type HoiXep, type Moc, type NhacNen} from '../lib/gio';
import {CauTho, TheHoi, ThoLang} from './Chu';

/** Bật khi chụp ảnh soát: bỏ mọi âm thanh cho nhanh. */
export const Im = createContext(false);
const Audio: typeof AmThat = ((p: React.ComponentProps<typeof AmThat>) => useContext(Im) ? null : <AmThat {...p} />) as typeof AmThat;

const kep = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
/** File giọng có chỗ chạm +1,6 dB, nên hạ 2,5 dB cho cả phim để cộng thêm nhạc không bị rè. */
const TO_GIONG = 0.75;
const TO = {'de-dem': 0.3, 'lua-chay': 0.3, 'nuoc-chay': 0.2};

const VaoCanh = ({c}: {c: CanhXep}) => {
  const k = useCurrentFrame(), v = c.vao ?? 'hoa';
  const o = v === 'hoa' && c.tuKhung > 0 ? interpolate(k, [0, HOA], [0, 1], {...kep, easing: Easing.inOut(Easing.quad)}) : 1;
  const den = v === 'den' ? interpolate(k, [0, 20], [1, 0], kep) : 0;
  return (
    <NguCanh.Provider value={c}>
      <AbsoluteFill style={{opacity: o, overflow: 'hidden'}}>{c.hinh}</AbsoluteFill>
      {den > 0 && <AbsoluteFill style={{background: '#0F0A08', opacity: den}} />}
    </NguCanh.Provider>
  );
};

/** Tiếng động đặt trong cảnh, theo mốc lời đọc. */
export const Tieng = ({ten, luc = 0, to = 0.5, giay}: {ten: string; luc?: Moc; to?: number; giay?: number}) => (
  <Sequence from={useMoc(luc)} layout="none" name={`tiếng: ${ten}`} durationInFrames={giay ? Math.round(giay * 30) : undefined}>
    <Audio src={staticFile(`am/${ten}.mp3`)} volume={to} />
  </Sequence>
);

const AmNen = ({ten, dai, nhan = 1}: {ten: keyof typeof TO; dai: number; nhan?: number}) => (
  <Audio loop src={staticFile(`am/${ten}.mp3`)} volume={(k) => TO[ten] * nhan * interpolate(k, [0, 24, Math.max(25, dai - 24), Math.max(26, dai)], [0, 1, 1, 0], kep)} />
);

const NhacXuyen = ({n, h}: {n: NhacNen; h: HoiXep}) => {
  const cho = ([id, m = 0]: [string, Moc?]) => { const c = h.canhXep.find((x) => x.id === id); if (!c) throw new Error(`Nhạc ${n.ten}: không có cảnh ${id}`); return c.tuKhung + doiMoc(c, m); };
  const a = cho(n.tu), dai = n.den ? cho(n.den) - a : n.giay ? Math.round(n.giay * 30) : undefined, vao = Math.max(1, (n.vao ?? 0) * 30), ra = Math.max(1, (n.ra ?? 0.3) * 30);
  return (
    <Sequence from={a} durationInFrames={dai} layout="none" name={`nhạc: ${n.ten}`}>
      <Audio src={staticFile(`am/${n.ten}.mp3`)} volume={(k) => n.to * Math.min(1, n.vao ? k / vao : 1) * (n.den && dai ? Math.max(0, Math.min(1, (dai - k) / ra)) : 1)} />
    </Sequence>
  );
};

export const HoiPhim = ({h}: {h: HoiXep}) => {
  const k = useCurrentFrame();
  let iLang = 0;
  return (
    <AbsoluteFill style={{background: '#0F0A08'}}>
      {h.canhXep.map((c) => (
        <Sequence key={c.id} name={c.id} from={c.tuKhung} durationInFrames={c.daiHoa} premountFor={30}><VaoCanh c={c} /></Sequence>
      ))}
      {h.capTho.map((p, i) => <Sequence key={i} name={`thơ: ${p.dong[0].chu}`} from={p.tuKhung} durationInFrames={p.dai}><CauTho cap={p} /></Sequence>)}
      {h.canhXep.filter((c) => c.langTho || (c.lang && c.nhac)).map((c) => (
        <Sequence key={c.id} name={`lặng: ${c.id}`} from={c.tuKhung} durationInFrames={c.dai}>
          {c.langTho && <ThoLang dong={c.langTho} dai={c.dai} x={c.tho?.x} y={c.tho?.y} />}
          <Audio src={staticFile(`am/${c.nhac ?? `nhac-lang-${iLang++ % 3 + 1}`}.mp3`)} volume={(f) => 0.42 * interpolate(f, [0, 15, c.dai - 45, c.dai], [0, 1, 1, 0], kep)} />
        </Sequence>
      ))}
      {h.the && h.so && (
        <Sequence name={`thẻ: ${h.ten}`} durationInFrames={Math.round(h.dau * 30)}>
          <TheHoi so={h.so} ten={h.ten} dai={Math.round(h.dau * 30)} />
          <Audio src={staticFile('am/mo-hoi.mp3')} volume={0.4} />
        </Sequence>
      )}
      <AbsoluteFill style={{background: '#0F0A08', opacity: interpolate(k, [0, 12, h.dai - 14, h.dai - 1], [1, 0, 0, 1], kep), pointerEvents: 'none'}} />
      {h.loi.map((l) => <Sequence key={l.ten} name={`giọng: ${l.ten}`} from={l.tuKhung} durationInFrames={l.dai + 6}><Audio src={staticFile(`giong/${l.ten}.mp3`)} volume={TO_GIONG} /></Sequence>)}
      {h.nen.map((n, i) => <Sequence key={i} name={`nền: ${n.ten}`} from={n.tuKhung} durationInFrames={n.dai}><AmNen ten={n.ten} dai={n.dai} nhan={h.amTo} /></Sequence>)}
      {h.nhac?.map((n, i) => <NhacXuyen key={i} n={n} h={h} />)}
    </AbsoluteFill>
  );
};

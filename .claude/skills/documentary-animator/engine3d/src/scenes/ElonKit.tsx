/* Elon full video - shared kit: time DSL, 2D overlays (paper props with counters ON them, date tags, typed cards, stamps, chapter cards,
 * big counters), hero-TV textures, cast helper. Everything here is drawn over / into the 3D world; the locked paper PNGs and tags come from
 * the Python bridge (public/elon-trillionaire/full/). */
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import * as THREE from 'three';
import {Actor3, V3, W, H} from '../World3D';
import {drawTex, FONT, GOLD, ORANGE, NAVY, INK} from '../kit3d';
import {clamp, eout, ein, prog, lerp} from '../math';
import {Row, boardTex} from './ElonPlaces';
import {classPhotoTex} from './ElonItems';

export type Timing = {video: string; scene: string; fps: number; dur: number; estimate: boolean; lines: Record<string, {t0: number; dur: number; text: string; speaker: string}>;
  caps: any[]; chapters: {t0: number; t1: number; title: string}[]; title: [number, number] | null; outro: [number, number] | null; endscreen: [number, number] | null;
  cast: Record<string, {imgW: number; imgH: number; footX: number; footY: number; figPx: number; idle: number; spans: {n: number; t0: number; dir: string}[]}>;
  papers: Record<string, {w: number; h: number}>; tags: Record<string, {src: string; w: number; h: number}>};
export const BASE = 'elon-trillionaire/full';
/** time DSL: 'n029' = start of the line, 'n029@.4' = 40 % into it, 'n029+1.2' = 1.2 s after its start, 'n029$' = its end */
export const ts = (T: Timing, s: string): number => {
  const m = s.match(/^(n\d+)(?:@([\d.]+)|\+(-?[\d.]+)|(\$))?$/); if (!m) throw new Error('bad time ' + s); const L = T.lines[m[1]];
  return m[2] ? L.t0 + L.dur * parseFloat(m[2]) : m[3] ? L.t0 + parseFloat(m[3]) : m[4] ? L.t0 + L.dur : L.t0;
};
export const lineAt = (T: Timing, t: number): string | null => { let r: string | null = null; for (const k in T.lines) if (T.lines[k].t0 <= t + 0.001) r = k; return r; };

// ------------------------------------------------------------------ cast: our locked characters, speaking window frames or the 2 s idle loop
export const cast = (T: Timing, t: number, key: string, at: V3, h = 1.75, o: {hide?: number; flip?: boolean; over?: boolean} = {}): Actor3 => {
  const c = T.cast[key]; let src = staticFile(`${BASE}/cast/${key}/idle/f_${String(Math.floor(t * 30) % c.idle).padStart(5, '0')}.png`);
  for (const s of c.spans) if (t >= s.t0 && t < s.t0 + s.n / 30) src = staticFile(`${BASE}/${s.dir}/f_${String(Math.min(s.n - 1, Math.floor((t - s.t0) * 30))).padStart(5, '0')}.png`);
  return {at, src, heightM: h, figPx: c.figPx, imgW: c.imgW, imgH: c.imgH, footX: c.footX, footY: c.footY, key, hideBelowM: o.hide, overFront: o.over};
};

// ------------------------------------------------------------------ 2D overlays
const pos = (p: {x: number; y: number}) => ({left: p.x * W, top: p.y * H});
export const money = (v: number, unit = '$') => unit + Math.round(v).toLocaleString('en-US');
/** a number that lives ON an object: navy plate, digits in the counter font, gold (money) or orange (loss), centred with padding */
export const CounterPlate: React.FC<{text: string; col?: string; w?: number; px?: number}> = ({text, col = GOLD, w = 460, px = 64}) => {
  const cw = Math.max(w, text.length * px * 0.62 + 70);
  return <div style={{width: cw, height: px + 40, background: NAVY, border: `5px solid ${col}`, borderRadius: 14, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 8px 20px rgba(0,0,0,.45)'}}>
    <span style={{font: `${px}px "${FONT.counter}"`, color: col, letterSpacing: 2, lineHeight: 1}}>{text}</span></div>;
};
export type PaperSpec = {k: 'paper'; n: string; at: string; out?: string; x?: number; y?: number; s?: number; rot?: number; from?: 'l' | 'r' | 'b' | 't' | 'pop';
  counter?: {to: number; from?: number; at?: number; dur?: number; col?: string; unit?: string; px?: number; dy?: number}; stamp?: {txt: string; at: string; col?: string; dx?: number; dy?: number}};
export const Paper: React.FC<{t: number; T: Timing; o: PaperSpec}> = ({t, T, o}) => {
  const t0 = ts(T, o.at), t1 = o.out ? ts(T, o.out) : 1e9; if (t < t0 - 0.02 || t > t1 + 0.4) return null;
  const P = T.papers[o.n], s = o.s ?? 0.8, k = eout(prog(t, t0, t0 + 0.45)), kout = ein(prog(t, t1, t1 + 0.35)); const x = o.x ?? 0.5, y = o.y ?? 0.5;
  const dir = o.from ?? 'b'; const off = dir === 'pop' ? 0 : (1 - k) * 0.9 + kout * 0.9, ox = dir === 'l' ? -off * W : dir === 'r' ? off * W : 0, oy = dir === 'b' ? off * H : dir === 't' ? -off * H : 0;
  const sc = dir === 'pop' ? (0.6 + 0.4 * k) * (1 - kout * 0.5) : 1; const c = o.counter, st = o.stamp;
  const cv = c ? lerp(c.from ?? 0, c.to, eout(prog(t, t0 + (c.at ?? 0.5), t0 + (c.at ?? 0.5) + (c.dur ?? 1.6)))) : 0;
  const stK = st ? prog(t, ts(T, st.at), ts(T, st.at) + 0.18) : 0, stShake = st && t > ts(T, st.at) && t < ts(T, st.at) + 0.35 ? Math.sin(t * 90) * 4 * (1 - prog(t, ts(T, st.at), ts(T, st.at) + 0.35)) : 0;
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) translate(${ox}px,${oy}px) rotate(${o.rot ?? 0}deg) scale(${s * sc})`, opacity: dir === 'pop' ? clamp(k * 2) * (1 - kout) : 1, filter: 'drop-shadow(0 18px 24px rgba(0,0,0,.45))'}}>
    <Img src={staticFile(`${BASE}/papers/${o.n}.png`)} style={{width: P.w, height: P.h}} />
    {c && <div style={{position: 'absolute', left: '50%', top: `${50 + (c.dy ?? 0)}%`, transform: 'translate(-50%,-50%)'}}><CounterPlate text={money(cv, c.unit ?? '$')} col={c.col === 'o' ? ORANGE : GOLD} px={c.px ?? 54} /></div>}
    {st && stK > 0 && <div style={{position: 'absolute', left: `${50 + (st.dx ?? 0)}%`, top: `${50 + (st.dy ?? 0)}%`, transform: `translate(-50%,-50%) translate(${stShake}px,0) rotate(-9deg) scale(${1 + (1 - clamp(stK)) * 1.4})`, opacity: clamp(stK * 2.5)}}>
      <div style={{border: `9px solid ${st.col === 'o' ? ORANGE : GOLD}`, borderRadius: 10, padding: '4px 26px', font: `110px "${FONT.title}"`, color: st.col === 'o' ? ORANGE : GOLD, background: 'rgba(11,18,48,.55)', letterSpacing: 4}}>{st.txt}</div></div>}
  </div>;
};
/** split-flap style date plate, top right: flips in, holds, flips out */
export const DateTag: React.FC<{t: number; at: number; text: string; hold?: number; col?: string}> = ({t, at, text, hold = 3.2, col = GOLD}) => {
  if (t < at || t > at + hold + 0.4) return null; const k = eout(prog(t, at, at + 0.35)), o = ein(prog(t, at + hold, at + hold + 0.3));
  return <div style={{position: 'absolute', right: 70, top: 60, transform: `perspective(600px) rotateX(${(1 - k) * -80 + o * 80}deg)`, opacity: 1 - o * 0.6, transformOrigin: 'top'}}>
    <div style={{background: NAVY, border: `4px solid ${col}`, borderRadius: 12, padding: '10px 30px', font: `64px "${FONT.title}"`, color: col, letterSpacing: 3, boxShadow: '0 8px 22px rgba(0,0,0,.5)'}}>{text}</div></div>;
};
/** typed card on a paper-like plate (typewriter font); gold word; x/y centre in 0..1 */
export const TypedCard: React.FC<{t: number; at: number; text: string; gold?: string; x?: number; y?: number; w?: number; hold?: number; px?: number; dark?: boolean; cps?: number}> =
({t, at, text, gold, x = 0.5, y = 0.5, w = 1180, hold = 99, px = 62, dark = false, cps = 32}) => {
  if (t < at || t > at + hold + 0.4) return null; const n = Math.floor((t - at) * cps), shown = text.slice(0, n), out = ein(prog(t, at + hold, at + hold + 0.35));
  const parts = gold && shown.includes(gold.slice(0, 1)) ? shown.split(gold) : [shown]; const k = eout(prog(t, at, at + 0.3));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) scale(${0.92 + 0.08 * k})`, opacity: k * (1 - out), width: w, background: dark ? 'rgba(11,18,48,.88)' : '#F4EFE2', border: `6px solid ${dark ? GOLD : INK}`, borderRadius: 12, padding: '34px 50px', boxShadow: '0 16px 40px rgba(0,0,0,.5)'}}>
    <div style={{font: `${px}px "${FONT.type}"`, color: dark ? '#F4EFE2' : INK, lineHeight: 1.22, textAlign: 'center'}}>
      {parts.length === 2 ? <>{parts[0]}<span style={{color: GOLD, background: INK, padding: '0 10px'}}>{gold}</span>{parts[1]}</> : shown.replace(gold ?? '\u0000', gold ?? '')}<span style={{opacity: Math.floor(t * 2) % 2 ? 1 : 0}}>▌</span></div></div>;
};
export const Stamp: React.FC<{t: number; at: number; txt: string; x?: number; y?: number; col?: string; hold?: number}> = ({t, at, txt, x = 0.5, y = 0.5, col = GOLD, hold = 2.6}) => {
  if (t < at || t > at + hold + 0.3) return null; const k = prog(t, at, at + 0.16), sh = t < at + 0.4 ? Math.sin(t * 90) * 5 * (1 - prog(t, at, at + 0.4)) : 0, o = ein(prog(t, at + hold, at + hold + 0.25));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) translate(${sh}px,0) rotate(-8deg) scale(${1 + (1 - clamp(k)) * 1.5})`, opacity: clamp(k * 3) * (1 - o)}}>
    <div style={{border: `10px solid ${col}`, borderRadius: 12, padding: '6px 34px', font: `140px "${FONT.title}"`, color: col, background: 'rgba(11,18,48,.6)', letterSpacing: 5}}>{txt}</div></div>;
};
export const BigCounter: React.FC<{t: number; at: number; to: number; from?: number; dur?: number; col?: string; x?: number; y?: number; px?: number; unit?: string; hold?: number}> =
({t, at, to, from = 0, dur = 1.8, col = GOLD, x = 0.5, y = 0.5, px = 110, unit = '$', hold = 99}) => {
  if (t < at || t > at + hold) return null; const k = eout(prog(t, at, at + 0.3)); const v = lerp(from, to, eout(prog(t, at + 0.2, at + 0.2 + dur)));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * k})`, opacity: k}}><CounterPlate text={(to < 0 ? '-' : '') + money(Math.abs(v), unit)} col={col} px={px} w={700} /></div>;
};
export const Chapter: React.FC<{t: number; t0: number; t1: number; title: string; n: number}> = ({t, t0, t1, title, n}) => {
  if (t < t0 || t > t1) return null; const k = eout(prog(t, t0, t0 + 0.45)), o = ein(prog(t, t1 - 0.4, t1));
  return <AbsoluteFill style={{background: NAVY, opacity: 1 - o * 0.0, alignItems: 'center', justifyContent: 'center'}}>
    <div style={{textAlign: 'center', transform: `translateY(${(1 - k) * 60}px)`, opacity: k * (1 - o)}}>
      <div style={{font: `54px "${FONT.label}"`, color: '#9FB2D8', letterSpacing: 14}}>CHAPTER {n}</div>
      <div style={{font: `150px "${FONT.title}"`, color: GOLD, marginTop: 12, textShadow: '0 8px 0 #7A5A20'}}>{title.toUpperCase()}</div>
      <div style={{height: 8, width: 520 * k, background: GOLD, margin: '28px auto 0'}} /></div></AbsoluteFill>;
};

// ------------------------------------------------------------------ the HERO TV (richest-people list) - states
export const R20: Row[] = [['BEZOS', '$187B'], ['MUSK', '$185B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
export const R21: Row[] = [['MUSK', '$188B'], ['BEZOS', '$187B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
export const R22: Row[] = [['ARNAULT', ''], ['MUSK', ''], ['BEZOS', ''], ['GATES', ''], ['ELLISON', '']];
export const R22b: Row[] = [['MUSK', ''], ['ARNAULT', ''], ['BEZOS', ''], ['GATES', ''], ['ELLISON', '']];
export const R26: Row[] = [['MUSK', '$887B'], ['BEZOS', ''], ['PAGE', ''], ['BRIN', ''], ['ELLISON', '']];
export const R26dark: Row[] = [['MUSK', '$887B'], ['', ''], ['', ''], ['', ''], ['', '']];
export type TVSpec = {m: 'list'; title?: string; year: string; from: Row[]; to: Row[]; at: string; hi?: number} | {m: 'card'; text: string; gold?: string; at: string} |
  {m: 'counter'; to: number; from?: number; at: string; col?: string; sub?: string; neg?: boolean} | {m: 'spcx'; at?: string} | {m: 'photo'} | {m: 'dark'; keep?: number; at: string};
const wrap = (g: CanvasRenderingContext2D, txt: string, w: number, font: string) => { g.font = font; const out: string[] = []; let cur = ''; for (const wd of txt.split(' ')) { const t = cur ? cur + ' ' + wd : wd; if (g.measureText(t).width > w && cur) { out.push(cur); cur = wd; } else cur = t; } out.push(cur); return out; };
export const tvTex = (t: number, T: Timing, s: TVSpec): THREE.Texture => {
  const bar = (g: CanvasRenderingContext2D, w: number, h: number, title: string) => { const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#16244A'); bg.addColorStop(1, '#0B1230'); g.fillStyle = bg; g.fillRect(0, 0, w, h);
    g.fillStyle = GOLD; g.fillRect(0, 0, w, 120); g.font = `70px "${FONT.title}"`; g.fillStyle = NAVY; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(title, 50, 64); g.fillStyle = '#E63946'; g.beginPath(); g.arc(w - 120, 62, 14, 0, 7); g.fill(); };
  if (s.m === 'list') return boardTex(t, s.title ?? "WORLD'S RICHEST", s.year, s.from, s.to, ts(T, s.at), s.hi ?? 0);
  if (s.m === 'card') { const t0 = ts(T, s.at), n = Math.max(0, Math.floor((t - t0) * 30)), shown = s.text.slice(0, n);
    return drawTex(`tvc/${s.text}/${Math.min(n, s.text.length)}`, 1600, 900, (g, w, h) => { bar(g, w, h, 'BREAKING'); const font = `92px "${FONT.type}"`; const lines = wrap(g, shown, w - 200, font); g.font = font; g.textAlign = 'center'; g.fillStyle = '#F4EFE2';
      lines.forEach((l, i) => { const gold = s.gold && l.includes(s.gold); g.fillStyle = gold ? GOLD : '#F4EFE2'; g.fillText(l, w / 2, 330 + i * 120); }); }, false); }
  if (s.m === 'counter') { const t0 = ts(T, s.at), v = lerp(s.from ?? 0, s.to, eout(prog(t, t0 + 0.2, t0 + 2.2))); const txt = (s.neg ? '-' : '') + money(Math.abs(v)); const col = s.col === 'o' ? ORANGE : GOLD;
    return drawTex(`tvn/${txt}/${col}/${s.sub ?? ''}`, 1600, 900, (g, w, h) => { bar(g, w, h, s.sub ?? 'NET WORTH'); g.textAlign = 'center'; g.textBaseline = 'middle'; let px = 190; g.font = `${px}px "${FONT.counter}"`; while (g.measureText(txt).width > w - 160) { px -= 6; g.font = `${px}px "${FONT.counter}"`; }
      g.strokeStyle = col; g.lineWidth = 10; g.strokeRect(70, 260, w - 140, 460); g.fillStyle = col; g.fillText(txt, w / 2, 490); }, false); }
  if (s.m === 'spcx') return drawTex('tv/spcx', 1600, 900, (g, w, h) => { bar(g, w, h, 'MARKETS'); g.textAlign = 'center'; g.fillStyle = '#F4EFE2'; g.font = `200px "${FONT.title}"`; g.fillText('SPCX', w / 2, 400); g.font = `110px "${FONT.label}"`; g.fillStyle = GOLD; g.fillText('$135 → $161', w / 2, 600); }, false);
  if (s.m === 'dark') return boardTex(t, "WORLD'S RICHEST", 'DEC 2026', R26, R26dark, ts(T, s.at), 0);
  return classPhotoTex();
};

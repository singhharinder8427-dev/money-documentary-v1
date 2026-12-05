/* Elon full video - shared kit: time DSL, 2D overlays (paper props with counters ON them, date tags, typed cards, stamps, chapter cards,
 * big counters), hero-TV textures, cast helper. Everything here is drawn over / into the 3D world; the locked paper PNGs and tags come from
 * the Python bridge (public/elon-trillionaire/full/).
 * LIGHT LOOK (owner, 5 Dec 2026: "ignore the brand colour for once, make things easy to read, easy on the eyes"): every graphic is
 * paper-white with dark ink type; blue = money going up, coral = loss / alert. No navy plates, no gold-on-navy. */
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import * as THREE from 'three';
import {Actor3, V3, W, H} from '../World3D';
import {drawTex, FONT, GOLD, ORANGE, LT, gridPaper, gridCss, img} from '../kit3d';
import {clamp, eout, ein, prog, lerp, pop, bump} from '../math';
import {Row, boardTex} from './ElonPlaces';
import {classPhotoTex} from './ElonItems';
import {drawSpcx} from './ElonPlaces2';

export type Timing = {video: string; scene: string; fps: number; dur: number; estimate: boolean; lines: Record<string, {t0: number; dur: number; text: string; speaker: string}>;
  caps: any[]; chapters: {t0: number; t1: number; title: string}[]; title: [number, number] | null; outro: [number, number] | null; endscreen: [number, number] | null;
  cast: Record<string, {imgW: number; imgH: number; footX: number; footY: number; figPx: number; idle: number; spans: {n: number; t0: number; dir: string}[]}>;
  papers: Record<string, {w: number; h: number}>; tags: Record<string, {src: string; w: number; h: number; name?: string; role?: string}>};
export const BASE = 'elon-trillionaire/full';
/** time DSL: 'n029' = start of the line, 'n029@.4' = 40 % into it, 'n029+1.2' = 1.2 s after its start, 'n029$' = its end */
export const ts = (T: Timing, s: string): number => {
  const m = s.match(/^(n\d+)(?:@([\d.]+)|\+(-?[\d.]+)|(\$))?$/); if (!m) throw new Error('bad time ' + s); const L = T.lines[m[1]];
  return m[2] ? L.t0 + L.dur * parseFloat(m[2]) : m[3] ? L.t0 + parseFloat(m[3]) : m[4] ? L.t0 + L.dur : L.t0;
};
export const lineAt = (T: Timing, t: number): string | null => { let r: string | null = null; for (const k in T.lines) if (T.lines[k].t0 <= t + 0.001) r = k; return r; };

// ------------------------------------------------------------------ cast: our locked characters, speaking / acting window frames or the 2 s idle loop
export const cast = (T: Timing, t: number, key: string, at: V3, h = 1.75, o: {hide?: number; flip?: boolean; over?: boolean} = {}): Actor3 => {
  const c = T.cast[key]; let src = staticFile(`${BASE}/cast/${key}/idle/f_${String(Math.floor(t * 30) % c.idle).padStart(5, '0')}.png`);
  for (const s of c.spans) if (t >= s.t0 && t < s.t0 + s.n / 30) src = staticFile(`${BASE}/${s.dir}/f_${String(Math.min(s.n - 1, Math.floor((t - s.t0) * 30))).padStart(5, '0')}.png`);
  return {at, src, heightM: h, figPx: c.figPx, imgW: c.imgW, imgH: c.imgH, footX: c.footX, footY: c.footY, key, hideBelowM: o.hide, overFront: o.over};
};
/** public path of a cast frame (for drawing our characters INTO a canvas: a TV portrait, a class photo) */
export const castImg = (key: string, f = 0) => `${BASE}/cast/${key}/idle/f_${String(f).padStart(5, '0')}.png`;

// ------------------------------------------------------------------ 2D overlays (light)
const pos = (p: {x: number; y: number}) => ({left: p.x * W, top: p.y * H});
export const money = (v: number, unit = '$') => unit + Math.round(v).toLocaleString('en-US');
const isLoss = (col?: string) => col === 'o' || col === ORANGE || col === LT.coral;
/** a number that lives ON an object: white plate, digits in the counter font, blue (money) or coral (loss), centred with padding */
export const CounterPlate: React.FC<{text: string; col?: string; w?: number; px?: number}> = ({text, col, w = 460, px = 64}) => {
  const cw = Math.max(w, text.length * px * 0.62 + 70), c = isLoss(col) ? LT.coral : LT.blue;
  return <div style={{width: cw, height: px + 40, background: isLoss(col) ? LT.coralBg : LT.blueBg, border: `5px solid ${c}`, borderRadius: 14, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 8px 18px rgba(20,30,60,.22)'}}>
    <span style={{font: `${px}px "${FONT.counter}"`, color: c, letterSpacing: 2, lineHeight: 1}}>{text}</span></div>;
};
export type PaperSpec = {k: 'paper'; n: string; at: string; out?: string; x?: number; y?: number; s?: number; rot?: number; from?: 'l' | 'r' | 'b' | 't' | 'pop';
  counter?: {to: number; from?: number; at?: number; dur?: number; col?: string; unit?: string; px?: number; dy?: number}; stamp?: {txt: string; at: string; col?: string; dx?: number; dy?: number}};
/** an ink stamp: coral ink, no plate behind it (it is pressed INTO the paper) */
const Ink: React.FC<{txt: string; px: number}> = ({txt, px}) => <div style={{border: `${Math.round(px / 12)}px solid ${LT.coral}`, borderRadius: 12, padding: '2px 26px', font: `${px}px "${FONT.title}"`, color: LT.coral, letterSpacing: 4, opacity: 0.92, mixBlendMode: 'multiply'}}>{txt}</div>;
export const Paper: React.FC<{t: number; T: Timing; o: PaperSpec}> = ({t, T, o}) => {
  const t0 = ts(T, o.at), t1 = o.out ? ts(T, o.out) : 1e9; if (t < t0 - 0.02 || t > t1 + 0.4) return null;
  const P = T.papers[o.n], s = o.s ?? 0.8, k = eout(prog(t, t0, t0 + 0.45)), kout = ein(prog(t, t1, t1 + 0.35)); const x = o.x ?? 0.5, y = o.y ?? 0.5;
  const dir = o.from ?? 'b'; const off = dir === 'pop' ? 0 : (1 - k) * 0.9 + kout * 0.9, ox = dir === 'l' ? -off * W : dir === 'r' ? off * W : 0, oy = dir === 'b' ? off * H : dir === 't' ? -off * H : 0;
  const sc = dir === 'pop' ? (0.6 + 0.4 * k) * (1 - kout * 0.5) : 1; const c = o.counter, st = o.stamp;
  const cv = c ? lerp(c.from ?? 0, c.to, eout(prog(t, t0 + (c.at ?? 0.5), t0 + (c.at ?? 0.5) + (c.dur ?? 1.6)))) : 0;
  const stK = st ? prog(t, ts(T, st.at), ts(T, st.at) + 0.18) : 0, stShake = st && t > ts(T, st.at) && t < ts(T, st.at) + 0.35 ? Math.sin(t * 90) * 4 * (1 - prog(t, ts(T, st.at), ts(T, st.at) + 0.35)) : 0;
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) translate(${ox}px,${oy}px) rotate(${o.rot ?? 0}deg) scale(${s * sc})`, opacity: dir === 'pop' ? clamp(k * 2) * (1 - kout) : 1, filter: 'drop-shadow(0 16px 20px rgba(20,30,60,.30))'}}>
    <Img src={staticFile(`${BASE}/papers/${o.n}.png`)} style={{width: P.w, height: P.h}} />
    {c && <div style={{position: 'absolute', left: '50%', top: `${50 + (c.dy ?? 0)}%`, transform: 'translate(-50%,-50%)'}}><CounterPlate text={money(cv, c.unit ?? '$')} col={c.col} px={c.px ?? 54} /></div>}
    {st && stK > 0 && <div style={{position: 'absolute', left: `${50 + (st.dx ?? 0)}%`, top: `${50 + (st.dy ?? 0)}%`, transform: `translate(-50%,-50%) translate(${stShake}px,0) rotate(-9deg) scale(${1 + (1 - clamp(stK)) * 1.4})`, opacity: clamp(stK * 2.5)}}>
      <Ink txt={st.txt} px={110} /></div>}
  </div>;
};
/** a tear-off calendar page, top right: flips in, holds, flips out (white page, coral top band, dark date) */
export const DateTag: React.FC<{t: number; at: number; text: string; hold?: number; col?: string}> = ({t, at, text, hold = 3.2}) => {
  if (t < at || t > at + hold + 0.4) return null; const k = eout(prog(t, at, at + 0.35)), o = ein(prog(t, at + hold, at + hold + 0.3));
  return <div style={{position: 'absolute', right: 70, top: 56, transform: `perspective(600px) rotateX(${(1 - k) * -80 + o * 80}deg)`, opacity: 1 - o * 0.6, transformOrigin: 'top'}}>
    <div style={{background: LT.card, borderRadius: 12, overflow: 'hidden', boxShadow: '0 10px 24px rgba(20,30,60,.28)', textAlign: 'center'}}>
      <div style={{height: 22, background: LT.coral}} />
      <div style={{padding: '8px 34px 12px', font: `64px "${FONT.title}"`, color: LT.ink, letterSpacing: 2}}>{text}</div></div></div>;
};
/** typed card on white paper (typewriter font, dark ink); the key word in coral */
export const TypedCard: React.FC<{t: number; at: number; text: string; gold?: string; x?: number; y?: number; w?: number; hold?: number; px?: number; dark?: boolean; cps?: number}> =
({t, at, text, gold, x = 0.5, y = 0.5, w = 1180, hold = 99, px = 62, cps = 32}) => {
  if (t < at || t > at + hold + 0.4) return null; const n = Math.floor((t - at) * cps), shown = text.slice(0, n), out = ein(prog(t, at + hold, at + hold + 0.35));
  const parts = gold && shown.includes(gold) ? shown.split(gold) : [shown]; const k = eout(prog(t, at, at + 0.3));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) scale(${0.92 + 0.08 * k})`, opacity: k * (1 - out), width: w, background: LT.card, border: `3px solid ${LT.line}`, borderRadius: 12, padding: '30px 50px', boxShadow: '0 14px 34px rgba(20,30,60,.25)'}}>
    <div style={{font: `${px}px "${FONT.type}"`, color: LT.ink, lineHeight: 1.22, textAlign: 'center'}}>
      {parts.length === 2 ? <>{parts[0]}<span style={{color: LT.coral}}>{gold}</span>{parts[1]}</> : shown}<span style={{opacity: n < text.length && Math.floor(t * 2) % 2 ? 1 : 0, color: LT.soft}}>▌</span></div></div>;
};
export const Stamp: React.FC<{t: number; at: number; txt: string; x?: number; y?: number; col?: string; hold?: number}> = ({t, at, txt, x = 0.5, y = 0.5, hold = 2.6}) => {
  if (t < at || t > at + hold + 0.3) return null; const k = prog(t, at, at + 0.16), sh = t < at + 0.4 ? Math.sin(t * 90) * 5 * (1 - prog(t, at, at + 0.4)) : 0, o = ein(prog(t, at + hold, at + hold + 0.25));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) translate(${sh}px,0) rotate(-8deg) scale(${1 + (1 - clamp(k)) * 1.5})`, opacity: clamp(k * 3) * (1 - o)}}><Ink txt={txt} px={140} /></div>;
};
export const BigCounter: React.FC<{t: number; at: number; to: number; from?: number; dur?: number; col?: string; x?: number; y?: number; px?: number; unit?: string; hold?: number}> =
({t, at, to, from = 0, dur = 1.8, col, x = 0.5, y = 0.5, px = 110, unit = '$', hold = 99}) => {
  if (t < at || t > at + hold) return null; const k = eout(prog(t, at, at + 0.3)); const v = lerp(from, to, eout(prog(t, at + 0.2, at + 0.2 + dur)));
  return <div style={{position: 'absolute', ...pos({x, y}), transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * k})`, opacity: k}}><CounterPlate text={(to < 0 ? '-' : '') + money(Math.abs(v), unit)} col={col} px={px} w={700} /></div>;
};
/** chapter page: graph paper, small slate CHAPTER n, the title in dark ink, a blue rule that draws */
export const Chapter: React.FC<{t: number; t0: number; t1: number; title: string; n: number}> = ({t, t0, t1, title, n}) => {
  if (t < t0 || t > t1) return null; const k = eout(prog(t, t0, t0 + 0.45)), o = ein(prog(t, t1 - 0.4, t1));
  return <AbsoluteFill style={{background: gridCss(), alignItems: 'center', justifyContent: 'center'}}>
    <div style={{textAlign: 'center', transform: `translateY(${(1 - k) * 60}px)`, opacity: k * (1 - o)}}>
      <div style={{font: `54px "${FONT.label}"`, color: LT.soft, letterSpacing: 14}}>CHAPTER {n}</div>
      <div style={{font: `150px "${FONT.title}"`, color: LT.ink, marginTop: 12}}>{title.toUpperCase()}</div>
      <div style={{height: 10, borderRadius: 5, width: 520 * k, background: LT.blue, margin: '28px auto 0'}} /></div></AbsoluteFill>;
};

// ------------------------------------------------------------------ the HERO TV - states (light screens)
export const R20: Row[] = [['BEZOS', '$187B'], ['MUSK', '$185B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
export const R21: Row[] = [['MUSK', '$188B'], ['BEZOS', '$187B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
export const R22: Row[] = [['ARNAULT', ''], ['MUSK', ''], ['BEZOS', ''], ['GATES', ''], ['ELLISON', '']];
export const R22b: Row[] = [['MUSK', ''], ['ARNAULT', ''], ['BEZOS', ''], ['GATES', ''], ['ELLISON', '']];
export const R26: Row[] = [['MUSK', '$887B'], ['BEZOS', ''], ['PAGE', ''], ['BRIN', ''], ['ELLISON', '']];
export const R26dark: Row[] = [['MUSK', '$887B'], ['', ''], ['', ''], ['', ''], ['', '']];
export type TVSpec = {m: 'list'; title?: string; year: string; from: Row[]; to: Row[]; at: string; hi?: number} | {m: 'card'; text: string; gold?: string; at: string} |
  {m: 'counter'; to: number; from?: number; at: string; col?: string; sub?: string; neg?: boolean} | {m: 'spcx'; at?: string} | {m: 'photo'} | {m: 'dark'; keep?: number; at: string} |
  // the opening (round 4): closing-bell clock -> Musk's portrait -> counter -> badge;  FIRST EVER headline;  rewind -> class photo with our kid;  there -> here
  {m: 'worth'; spcx: string; clock: string; man: string; count: string; badge: string; to: number} | {m: 'first'; at: string} |
  {m: 'kid'; rew: string; photo: string; circle: string; shove: string; bonk: string} | {m: 'there'; at: string; there: string; here: string};
const wrap = (g: CanvasRenderingContext2D, txt: string, w: number, font: string) => { g.font = font; const out: string[] = []; let cur = ''; for (const wd of txt.split(' ')) { const t = cur ? cur + ' ' + wd : wd; if (g.measureText(t).width > w && cur) { out.push(cur); cur = wd; } else cur = t; } out.push(cur); return out; };
/** light TV frame: graph-paper screen, a coloured header strip with white text, a live dot */
const screen = (g: CanvasRenderingContext2D, w: number, h: number, title: string, col = LT.blue, right = '') => {
  gridPaper(g, w, h, 56); g.fillStyle = col; g.fillRect(0, 0, w, 120); g.font = `72px "${FONT.label}"`; g.fillStyle = '#FFFFFF'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(title, 50, 64);
  if (right) { g.textAlign = 'right'; g.font = `58px "${FONT.label}"`; g.fillText(right, w - 110, 66); }
  g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(w - 60, 62, 15, 0, 7); g.fill(); g.fillStyle = LT.coral; g.beginPath(); g.arc(w - 60, 62, 10, 0, 7); g.fill(); };
/** digits in a rounded box that fits them (blue money / coral loss) */
const digitBox = (g: CanvasRenderingContext2D, txt: string, x: number, y: number, bw: number, bh: number, loss = false, px0 = 190) => {
  const c = loss ? LT.coral : LT.blue; g.fillStyle = loss ? LT.coralBg : LT.blueBg; g.strokeStyle = c; g.lineWidth = 10; g.beginPath(); g.roundRect(x, y, bw, bh, 26); g.fill(); g.stroke();
  // clear bold digits (owner: easy to read); size fitted on an all-zero copy so it does not jump while counting
  const fit = txt.replace(/\d/g, '0'); let px = px0; g.font = `${px}px "${FONT.label}"`; while (g.measureText(fit).width > bw - 110) { px -= 4; g.font = `${px}px "${FONT.label}"`; }
  g.fillStyle = c; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, x + bw / 2, y + bh / 2 + 4); };
const pill = (g: CanvasRenderingContext2D, txt: string, cx: number, cy: number, s: number, col = LT.coral, px = 70) => { if (s <= 0.01) return;
  g.save(); g.translate(cx, cy); g.scale(s, s); g.font = `${px}px "${FONT.title}"`; const tw = g.measureText(txt).width + 80; g.fillStyle = col; g.beginPath(); g.roundRect(-tw / 2, -px * 0.8, tw, px * 1.6, px * 0.8); g.fill();
  g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 4); g.restore(); };
/** Nasdaq-screen look (teal) - the TV opens on it so the push into the Nasdaq tower hands over to the bank TV */
/** the class photo with OUR kid (locked cast frame) in the front row; marker circle, the shove, the paper ball */
const drawClassPhoto = (g: CanvasRenderingContext2D, w: number, h: number, o: {circle: number; shove: number; bonk: number; t: number}) => {
  g.fillStyle = '#F6F1E6'; g.fillRect(0, 0, w, h); const m = 34; const bg = g.createLinearGradient(0, m, 0, h - m); bg.addColorStop(0, '#CFE0EE'); bg.addColorStop(1, '#9DB7CC'); g.fillStyle = bg; g.fillRect(m, m, w - 2 * m, h - 2 * m - 90);
  g.fillStyle = '#8A6A4A'; g.fillRect(m, h * 0.6, w - 2 * m, 30); g.fillStyle = '#6E5236'; g.fillRect(m, h * 0.86, w - 2 * m, 24);           // two benches
  const kid = (x: number, feet: number, sc: number, i: number, lean = 0) => { g.save(); g.translate(x, feet); g.rotate(lean); g.scale(sc, sc);
    g.fillStyle = '#23262F'; g.fillRect(-26, -70, 20, 70); g.fillRect(6, -70, 20, 70);
    g.fillStyle = ['#2B3A67', '#3D4F7D', '#2B3A67', '#4A3F6B'][i % 4]; g.beginPath(); g.roundRect(-52, -210, 104, 150, 30); g.fill();
    g.fillStyle = '#FFFFFF'; g.beginPath(); g.moveTo(-14, -210); g.lineTo(0, -170); g.lineTo(14, -210); g.fill();
    g.fillStyle = ['#F0D2B4', '#C99A70', '#E8C4A0', '#8D5E3C'][i % 4]; g.beginPath(); g.arc(0, -258, 48, 0, 7); g.fill();
    g.fillStyle = ['#3A2A1E', '#7A5638', '#C9A24A', '#1E1A18'][(i * 3) % 4]; g.beginPath(); g.arc(0, -268, 50, Math.PI * 1.02, -0.02); g.fill(); g.restore(); };
  const back = h * 0.6, front = h * 0.86, sh = o.shove, wob = (i: number) => Math.sin(o.t * 22 + i) * 0.035 * clamp(sh * 2);
  for (let i = 0; i < 7; i++) kid(w * (0.17 + i * 0.11), back, 1.15, i + 3, wob(i));                                    // back row (laughing = shaking)
  const ex = w * 0.42, slot = w * 0.115;
  [-2, -1, 1, 2, 3].forEach((s, j) => { const near = Math.abs(s) === 1; const lean = near ? -Math.sign(s) * 0.28 * sh : wob(j + 9);
    kid(ex + s * slot - (near ? Math.sign(s) * 28 * sh : 0), front, 1.0, j, lean); });
  const im = img(castImg(sh > 0.3 ? 'elon_kid_hurt' : 'elon_kid')); if (im) {                                            // OUR kid: the locked cast frame
    const fig = 942, s = 300 / fig; g.save(); g.translate(ex + 18 * sh, front); g.rotate(-0.16 * sh); g.drawImage(im, -650 * s, -1100 * s, 1300 * s, 1150 * s); g.restore(); }
  if (o.circle > 0) { g.strokeStyle = LT.coral; g.lineWidth = 14; g.lineCap = 'round'; g.beginPath(); g.ellipse(ex + 4, front - 165, 112, 178, -0.08, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2.08 * o.circle); g.stroke(); }
  if (o.bonk > 0 && o.bonk < 1.6) { const u = Math.min(o.bonk, 1), x = lerp(w * 0.95, ex + 30, u), y = lerp(h * 0.25, front - 290, u) - Math.sin(Math.PI * u) * 120 + (o.bonk > 1 ? (o.bonk - 1) * 400 : 0);
    g.fillStyle = '#FFFFFF'; g.strokeStyle = '#B9B4A8'; g.lineWidth = 4; g.beginPath(); for (let a = 0; a < 7; a++) { const r = 30 + (a % 2) * 9; g.lineTo(x + Math.cos(a * 0.9 + o.t) * r, y + Math.sin(a * 0.9 + o.t) * r); } g.closePath(); g.fill(); g.stroke();
    if (o.bonk > 1 && o.bonk < 1.3) { g.strokeStyle = LT.coral; g.lineWidth = 8; for (let a = 0; a < 5; a++) { const an = -2.4 + a * 0.4; g.beginPath(); g.moveTo(ex + 30 + Math.cos(an) * 90, front - 300 + Math.sin(an) * 90); g.lineTo(ex + 30 + Math.cos(an) * 140, front - 300 + Math.sin(an) * 140); g.stroke(); } } }
  g.fillStyle = '#FFFFFF'; g.fillRect(m, h - m - 90, w - 2 * m, 90);   // print border (place + year come from the name tag and the 1981 label)
};
export const tvTex = (t: number, T: Timing, s: TVSpec): THREE.Texture => {
  if (s.m === 'list') return boardTex(t, s.title ?? "WORLD'S RICHEST", s.year, s.from, s.to, ts(T, s.at), s.hi ?? 0);
  if (s.m === 'card') { const t0 = ts(T, s.at), n = Math.max(0, Math.floor((t - t0) * 30)), shown = s.text.slice(0, n);
    return drawTex(`tvc/${s.text}/${Math.min(n, s.text.length)}`, 1600, 900, (g, w, h) => { screen(g, w, h, 'BREAKING', LT.coral); const font = `104px "${FONT.label}"`; const lines = wrap(g, shown, w - 220, font); g.font = font; g.textAlign = 'center';
      lines.forEach((l, i) => { g.fillStyle = s.gold && l.includes(s.gold) ? LT.blue : LT.ink; g.fillText(l, w / 2, 360 + i * 130); }); }, false); }
  if (s.m === 'counter') { const t0 = ts(T, s.at), v = lerp(s.from ?? 0, s.to, eout(prog(t, t0 + 0.2, t0 + 2.2))); const txt = (s.neg ? '-' : '') + money(Math.abs(v)); const loss = isLoss(s.col);
    return drawTex(`tvn/${txt}/${loss}/${s.sub ?? ''}`, 1600, 900, (g, w, h) => { screen(g, w, h, s.sub ?? 'NET WORTH', loss ? LT.coral : LT.blue); digitBox(g, txt, 70, 250, w - 140, 480, loss); }, false); }
  if (s.m === 'spcx') return drawTex('tv/spcx', 1600, 900, (g, w, h) => drawSpcx(g, w, h, 1), false);
  if (s.m === 'dark') return boardTex(t, "WORLD'S RICHEST", 'DEC 2026', R26, R26dark, ts(T, s.at), 0);
  if (s.m === 'worth') {
    const tS = ts(T, s.spcx), tC = ts(T, s.clock), tM = ts(T, s.man), tN = ts(T, s.count), tB = ts(T, s.badge);
    if (t < tC) return drawTex('tv/spcx', 1600, 900, (g, w, h) => drawSpcx(g, w, h, 1), false);
    const hrs = 9.5 + 6.5 * eout(prog(t, tC, tC + 1.3)); const v = s.to * eout(prog(t, tN, tN + 2.0)); const bs = pop(t, tB, 0.4), mk = eout(prog(t, tM, tM + 0.35));
    return drawTex(`tvw/${hrs.toFixed(2)}/${Math.round(v / 1e8)}/${bs.toFixed(2)}/${mk.toFixed(2)}/${img(castImg('elon')) ? 1 : 0}`, 1600, 900, (g, w, h) => {
      screen(g, w, h, t < tM ? 'MARKETS · NEW YORK' : 'NET WORTH · ELON MUSK', LT.blue, t < tM ? '' : '4:00 PM');
      if (t < tM) {                                                                    // the closing bell: a wall clock whose hands run to 4:00
        const cx = w / 2, cy = 480, r = 270; g.fillStyle = '#FFFFFF'; g.strokeStyle = LT.ink; g.lineWidth = 16; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fill(); g.stroke();
        for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; g.lineWidth = i % 3 ? 6 : 12; g.beginPath(); g.moveTo(cx + Math.sin(a) * r * 0.82, cy - Math.cos(a) * r * 0.82); g.lineTo(cx + Math.sin(a) * r * 0.94, cy - Math.cos(a) * r * 0.94); g.stroke(); }
        const ha = (hrs % 12) / 12 * Math.PI * 2, ma = (hrs % 1) * Math.PI * 2; g.lineCap = 'round';
        g.lineWidth = 22; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.sin(ha) * r * 0.5, cy - Math.cos(ha) * r * 0.5); g.stroke();
        g.strokeStyle = LT.coral; g.lineWidth = 12; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.sin(ma) * r * 0.78, cy - Math.cos(ma) * r * 0.78); g.stroke();
        g.fillStyle = LT.ink; g.beginPath(); g.arc(cx, cy, 20, 0, 7); g.fill();
        if (hrs > 15.95) { g.font = `86px "${FONT.title}"`; g.fillStyle = LT.coral; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('CLOSING BELL', cx, 830); }
        return; }
      const im = img(castImg('elon'));                                                // OUR Musk (locked cast) in a round portrait
      g.save(); g.globalAlpha = mk; g.translate(-80 * (1 - mk), 0); g.fillStyle = LT.blueBg; g.beginPath(); g.arc(250, 330, 150, 0, 7); g.fill(); g.clip();
      if (im) g.drawImage(im, 650 - 330, 150, 660, 760, 250 - 165, 330 - 150, 330, 380); g.restore();
      g.strokeStyle = LT.blue; g.lineWidth = 10; g.globalAlpha = mk; g.beginPath(); g.arc(250, 330, 150, 0, 7); g.stroke(); g.globalAlpha = 1;
      g.fillStyle = LT.ink; g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = `110px "${FONT.title}"`; g.globalAlpha = mk; g.fillText('ELON MUSK', 450, 300); g.font = `60px "${FONT.label}"`; g.fillStyle = LT.soft; g.fillText('SPACEX  ·  TESLA', 455, 395); g.globalAlpha = 1;
      if (t >= tN) digitBox(g, money(v), 70, 520, w - 140, 300, false, 170);
      pill(g, 'OVER $1 TRILLION', w - 400, 520, bs, LT.coral, 64);
    }, false); }
  if (s.m === 'first') { const t0 = ts(T, s.at), a = pop(t, t0, 0.35), b = pop(t, t0 + 0.7, 0.4);
    return drawTex(`tvf/${a.toFixed(2)}/${b.toFixed(2)}`, 1600, 900, (g, w, h) => { screen(g, w, h, 'BREAKING', LT.coral);
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.save(); g.translate(w / 2, 380); g.scale(a, a); g.font = `128px "${FONT.title}"`; g.fillStyle = LT.ink; g.fillText('FIRST PERSON EVER', 0, 0); g.restore();
      g.save(); g.translate(w / 2, 600); g.scale(b, b); g.font = `120px "${FONT.title}"`; g.textAlign = 'left'; const w1 = g.measureText('WORTH ').width, w2 = g.measureText('$1 TRILLION').width;
      g.fillStyle = LT.ink; g.fillText('WORTH ', -(w1 + w2) / 2, 0); g.fillStyle = LT.blue; g.fillText('$1 TRILLION', -(w1 + w2) / 2 + w1, 0); g.restore(); }, false); }
  if (s.m === 'kid') { const tR = ts(T, s.rew), tP = ts(T, s.photo);
    if (t < tP) { const u = eout(prog(t, tR, tP - 0.1)); const yr = Math.round(lerp(2026, 1981, u)), v = 1.1e12 * (1 - u);       // REWIND: the year and the money run back to zero
      return drawTex(`tvr/${yr}/${Math.round(v / 1e9)}/${Math.floor(t * 8) % 2}`, 1600, 900, (g, w, h) => { screen(g, w, h, '◀◀  REWIND', LT.soft);
        g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `300px "${FONT.title}"`; g.fillStyle = LT.ink; g.fillText(String(yr), w / 2, 390);
        digitBox(g, money(v), 170, 600, w - 340, 210, false, 120);
        g.fillStyle = 'rgba(30,36,51,.06)'; for (let y = 130 + (Math.floor(t * 60) % 12); y < h; y += 12) g.fillRect(0, y, w, 4); }, false); }
    const o = {circle: eout(prog(t, ts(T, s.circle), ts(T, s.circle) + 0.6)), shove: eout(prog(t, ts(T, s.shove), ts(T, s.shove) + 0.35)), bonk: t < ts(T, s.bonk) ? 0 : (t - ts(T, s.bonk)) / 0.45, t};
    return drawTex(`tvk/${o.circle.toFixed(2)}/${o.shove.toFixed(2)}/${o.bonk.toFixed(2)}/${Math.floor(t * 30)}/${img(castImg('elon_kid')) ? 1 : 0}`, 2048, 1152, (g, w, h) => drawClassPhoto(g, w, h, o), false); }
  if (s.m === 'there') { const t0 = ts(T, s.at), tT = ts(T, s.there), tH = ts(T, s.here), line = eout(prog(t, tT - 0.2, tH)), pT = bump(t, tT, tT + 0.5), pH = bump(t, tH, tH + 0.5);
    return drawTex(`tvt/${line.toFixed(2)}/${pT.toFixed(2)}/${pH.toFixed(2)}/${img(castImg('elon_kid')) ? 1 : 0}`, 2048, 1152, (g, w, h) => {
      gridPaper(g, w, h, 64);
      g.save(); g.translate(430, 560); g.rotate(-0.05); g.scale(1 + 0.06 * pT, 1 + 0.06 * pT); g.translate(-380, -240);                     // THERE: the class photo, small
      const pc = document.createElement('canvas'); pc.width = 2048; pc.height = 1152; drawClassPhoto(pc.getContext('2d')!, 2048, 1152, {circle: 1, shove: 0, bonk: 0, t: 0});
      g.shadowColor = 'rgba(20,30,60,.3)'; g.shadowBlur = 30; g.drawImage(pc, 0, 0, 760, 428); g.shadowBlur = 0; g.restore();
      g.save(); g.translate(1580, 560); g.scale(1 + 0.06 * pH, 1 + 0.06 * pH); digitBox(g, '$1,100,000,000,000', -420, -130, 840, 260, false, 110); g.restore();   // HERE: the trillion
      g.font = `70px "${FONT.label}"`; g.fillStyle = LT.soft; g.textAlign = 'center'; g.fillText('1981', 430, 880); g.fillText('2026', 1580, 780);
      const x0 = 860, x1 = 1140; g.strokeStyle = LT.coral; g.lineWidth = 14; g.setLineDash([10, 26]); g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, 560); g.lineTo(lerp(x0, x1, line), 560 - Math.sin(Math.PI * line) * 0); g.stroke(); g.setLineDash([]);
      if (line > 0.05) { const xh = lerp(x0, x1, line); g.fillStyle = LT.coral; g.beginPath(); g.moveTo(xh + 34, 560); g.lineTo(xh - 8, 532); g.lineTo(xh - 8, 588); g.fill(); }
    }, false); }
  return classPhotoTex();
};
/** the teller's terminal screen: Musk's net worth, then each zero is ticked off (the banker's "Count the zeros") */
const NET = '$1,100,000,000,000', ZEROS = NET.split('0').length - 1;   // 11 zeros (a whole trillion would have 12)
export const monitorTex = (t: number, zerosAt: number) => { const n = Math.max(0, Math.min(ZEROS, Math.floor((t - zerosAt) / 0.065) + 1)), done = t > zerosAt + ZEROS * 0.065 + 0.1;
  return drawTex(`mon/${t < zerosAt ? 0 : n}/${done}`, 1280, 800, (g, w, h) => {
    g.fillStyle = '#FFFFFF'; g.fillRect(0, 0, w, h); g.fillStyle = LT.blue; g.fillRect(0, 0, w, 96); g.font = `58px "${FONT.label}"`; g.fillStyle = '#FFFFFF'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText('MARKETS  ·  NET WORTH', 36, 50);
    g.font = `66px "${FONT.label2}"`; g.fillStyle = LT.soft; g.fillText('ELON MUSK', 60, 200);
    const s = NET; g.font = `150px "${FONT.label}"`; const tw = g.measureText(s).width; let x = (w - tw) / 2; let z = 0;
    for (const ch of s) { const cw = g.measureText(ch).width; if (ch === '0' && t >= zerosAt) { z++; if (z <= n) { g.fillStyle = LT.coralBg; g.beginPath(); g.roundRect(x - 2, 330, cw + 4, 190, 12); g.fill(); g.fillStyle = LT.coral; g.font = `40px "${FONT.label}"`; g.textAlign = 'center'; g.fillText(String(z), x + cw / 2, 300); g.font = `150px "${FONT.label}"`; g.textAlign = 'left'; } }
      g.fillStyle = ch === '0' && z <= n && t >= zerosAt ? LT.coral : LT.ink; g.fillText(ch, x, 430); x += cw; }
    if (done) { g.font = `86px "${FONT.title}"`; g.fillStyle = LT.coral; g.textAlign = 'center'; g.fillText(`${ZEROS} ZEROS`, w / 2, 650); }
  }, false); };

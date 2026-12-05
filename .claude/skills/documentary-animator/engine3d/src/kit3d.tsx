/* Dirty Dollar engine3d kit: brand fonts, code-drawn textures (signs, screens, photos, counters), image textures from the
 * Python bridge, light glows, the brand vignette, captions and name tags. Everything here follows BRAND.md / CLAUDE.md:
 * navy #0B1230, gold #FCA311 (money), orange #F35B04 (losses only), no green in graphics (real flags / logos only). */
import React, {useEffect, useMemo, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';
import * as THREE from 'three';
import {W, H, V3} from './World3D';
import {clamp, eout, smooth} from './math';

export const NAVY = '#0B1230', NAVY2 = '#14213D', GOLD = '#FCA311', ORANGE = '#F35B04', WHITE = '#FFFFFF', INK = '#1B2340';
/** LIGHT graphics (owner, 5 Dec 2026, Elon video: "ignore the brand colour for once, easy to read, easy on the eyes"): paper-white
 *  grounds, dark ink type, blue = money up, coral = loss / alert (the owner's picked stills: still3_3, still4_2/3/4). */
export const LT = {paper: '#FBF8F1', card: '#FFFFFF', ink: '#1E2433', soft: '#5B6478', line: '#D9DEE8', grid: '#E4ECF6', blue: '#2563C9', blueBg: '#E8F0FC', coral: '#E5484D', coralBg: '#FDECEC'};
/** graph-paper ground (the owner's favourite text background) drawn into a canvas */
export const gridPaper = (g: CanvasRenderingContext2D, w: number, h: number, step = 48) => {
  g.fillStyle = LT.paper; g.fillRect(0, 0, w, h); g.strokeStyle = LT.grid; g.lineWidth = 2;
  for (let x = step; x < w; x += step) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
  for (let y = step; y < h; y += step) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
};
/** CSS version of the graph-paper ground for HTML cards */
export const gridCss = (step = 48) => `linear-gradient(${LT.grid} 2px, transparent 2px) 0 0 / ${step}px ${step}px, linear-gradient(90deg, ${LT.grid} 2px, transparent 2px) 0 0 / ${step}px ${step}px, ${LT.paper}`;

// ------------------------------------------------------------------------------------------------ images for canvas textures
const imgEls = new Map<string, HTMLImageElement>();
/** preload images from public/ so canvas textures can draw them (our cast frames on a TV, a photo); delays the frame until loaded */
export const useImages = (paths: string[]) => {
  const [, bump] = useState(0);
  useEffect(() => {
    const miss = paths.filter((p) => !imgEls.has(p)); if (!miss.length) return; const h = delayRender('images');
    Promise.all(miss.map((p) => new Promise<void>((ok) => { const im = new Image(); im.onload = () => { imgEls.set(p, im); ok(); }; im.onerror = () => { console.error('missing image', p); ok(); }; im.src = staticFile(p); })))
      .then(() => { bump((x) => x + 1); continueRender(h); });
  }, [paths.join('|')]);
  return paths.every((p) => imgEls.has(p));
};
export const img = (p: string) => imgEls.get(p) ?? null;
export const NIGHT = {sky: '#0B1230', sky2: '#3A2E6E', wall: '#2E3770', warm: '#FFC060', warm2: '#FFD58A'};

// ------------------------------------------------------------------------------------------------ fonts (locked, BRAND.md)
export const FONT = {title: 'DD Alfa', type: 'DD Elite', label: 'DD Barlow', label2: 'DD BarlowSB', counter: 'DD Seg', hand: 'DD Caveat', marker: 'DD Marker'};
const FONT_FILES: [string, string][] = [[FONT.title, 'AlfaSlabOne-Regular.ttf'], [FONT.type, 'SpecialElite-Regular.ttf'], [FONT.label, 'BarlowCondensed-Bold.ttf'],
  [FONT.label2, 'BarlowCondensed-SemiBold.ttf'], [FONT.counter, 'DSEG7Classic-Bold.ttf'], [FONT.hand, 'CaveatBrush-Regular.ttf'], [FONT.marker, 'PermanentMarker-Regular.ttf']];
let fontsDone = false; let fontsP: Promise<void> | null = null;
const loadFonts = () => fontsP ??= Promise.all(FONT_FILES.map(async ([fam, file]) => {
  const f = new FontFace(fam, `url(${staticFile('fonts/' + file)})`); await f.load(); (document.fonts as any).add(f);
})).then(() => { fontsDone = true; });
/** renders its children only once the channel fonts are loaded (canvas textures need them on the first frame) */
export const FontGate: React.FC<{children?: React.ReactNode}> = ({children}) => {
  const [ok, setOk] = useState(fontsDone);
  useEffect(() => { if (fontsDone) return; const h = delayRender('fonts'); loadFonts().then(() => { setOk(true); continueRender(h); }); }, []);
  return ok ? <>{children}</> : null;
};

// ------------------------------------------------------------------------------------------------ canvas textures
const canvasCache = new Map<string, THREE.CanvasTexture>();
/** texture drawn with the 2D canvas API. key must change whenever the picture changes (e.g. include a frame number). */
export const drawTex = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D, w: number, h: number) => void, keep = true) => {
  const hit = canvasCache.get(key); if (hit) return hit;
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d')!; draw(g, w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  // per-frame textures (2048 px screens) must be freed or Chrome runs out of GPU memory mid-render; a disposed one re-uploads if still used
  const q = keep ? canvasCache : transient; q.set(key, t);
  if (q.size > (keep ? 80 : 16)) { const k0 = q.keys().next().value; if (k0) { q.get(k0)?.dispose(); q.delete(k0); } }
  return t;
};
const transient = new Map<string, THREE.CanvasTexture>();
/** soft radial light (for glows, lamp halos, flashes) */
export const glowTex = (col = '#FFD58A') => drawTex('glow/' + col, 128, 128, (g) => {
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, col); r.addColorStop(0.25, col + 'AA'); r.addColorStop(1, col + '00');
  g.fillStyle = r; g.fillRect(0, 0, 128, 128);
});
/** vertical soft gradient (flat-vector look: light top, darker bottom) */
export const gradTex = (top: string, bot: string) => drawTex(`grad/${top}/${bot}`, 4, 256, (g, w, h) => {
  const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, top); r.addColorStop(1, bot); g.fillStyle = r; g.fillRect(0, 0, w, h);
});

// ------------------------------------------------------------------------------------------------ image textures (bridge PNGs)
const imgCache = new Map<string, THREE.Texture>();
/** texture from an image in public/ (paper props, stamps, photos exported by the Python bridge). null until loaded. */
export const useImgTex = (path: string | null) => {
  const [, bump] = useState(0);
  useEffect(() => {
    if (!path || imgCache.has(path)) return; const h = delayRender('tex ' + path);
    new THREE.TextureLoader().load(staticFile(path), (t) => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; imgCache.set(path, t); bump((x) => x + 1); continueRender(h); },
      undefined, () => { console.error('missing texture', path); continueRender(h); });
  }, [path]);
  return path ? imgCache.get(path) ?? null : null;
};

// ------------------------------------------------------------------------------------------------ meshes
/** flat picture in the world (paper prop, photo, screen, sign). size in metres, standing upright at pos (centre). */
export const Pic: React.FC<{map: THREE.Texture | null; size: [number, number]; pos?: V3; rot?: V3; opacity?: number; glow?: number; lit?: boolean; shadow?: boolean}> =
  ({map, size, pos = [0, 0, 0], rot = [0, 0, 0], opacity = 1, glow = 0, lit = true, shadow = false}) => {
    if (!map) return null;
    return <mesh position={pos} rotation={rot} castShadow={shadow} receiveShadow={lit}><planeGeometry args={size} />
      {lit ? <meshStandardMaterial map={map} transparent alphaTest={0.02} opacity={opacity} roughness={0.9} emissive={'#FFFFFF'} emissiveMap={map} emissiveIntensity={glow} side={THREE.DoubleSide} />
        : <meshBasicMaterial map={map} transparent opacity={opacity} toneMapped={false} side={THREE.DoubleSide} />}</mesh>;
  };
/** light glow that always faces the camera (additive) */
export const Glow: React.FC<{pos: V3; size: number; color?: string; a?: number}> = ({pos, size, color = '#FFD58A', a = 1}) => a <= 0.005 ? null :
  <sprite position={pos} scale={[size, size, 1]}><spriteMaterial map={glowTex(color)} transparent opacity={clamp(a, 0, 1)} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} /></sprite>;
/** a soft cone of light (projector beam, spotlight): from `from` toward `to`, radius r at the far end */
export const Beam: React.FC<{from: V3; to: V3; r: number; color?: string; a?: number}> = ({from, to, r, color = '#FFE7B0', a = 0.16}) => {
  const f = new THREE.Vector3(...from), t = new THREE.Vector3(...to); const len = f.distanceTo(t);
  const mid = f.clone().add(t).multiplyScalar(0.5); const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), t.clone().sub(f).normalize());
  return <mesh position={mid} quaternion={q}><cylinderGeometry args={[r, 0.06, len, 40, 1, true]} />
    <meshBasicMaterial color={color} transparent opacity={a} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} toneMapped={false} /></mesh>;
};

// ------------------------------------------------------------------------------------------------ overlays (HTML, over the 3D place)
/** brand vignette (LOCKED 3 Dec 2026): the place fades into navy at the edges, a soft gold light behind the subject.
 *  Goes in World's `between` slot so characters and graphics stay untouched on top. */
export const BrandVig: React.FC<{subject?: [number, number]; k?: number; gold?: number}> = ({subject = [W / 2, H * 0.48], k = 1, gold = 0.12}) =>
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    <AbsoluteFill style={{background: `radial-gradient(ellipse 70% 62% at ${subject[0] / W * 100}% ${subject[1] / H * 100}%, rgba(252,163,17,${gold}) 0%, rgba(252,163,17,0) 55%)`, mixBlendMode: 'screen'}} />
    <AbsoluteFill style={{background: `radial-gradient(ellipse 78% 74% at ${subject[0] / W * 100}% ${subject[1] / H * 100}%, rgba(11,18,48,0) 52%, rgba(11,18,48,${0.62 * k}) 100%)`}} />
  </AbsoluteFill>;
/** fades the whole frame to a colour (used inside through-object transitions; 0 = clear, 1 = solid) */
export const Fill: React.FC<{a: number; color?: string}> = ({a, color = '#000'}) => a <= 0.001 ? null : <AbsoluteFill style={{background: color, opacity: clamp(a)}} />;

export type Cap = {t0: number; t1: number; words: [string, number, number][]};
/** small burned-in captions (engine/captions.py look): Barlow SemiBold 50, white with a dark outline, spoken word gold */
export const Captions: React.FC<{t: number; caps: Cap[]; y?: number}> = ({t, caps, y = 1045}) => {
  const c = caps.find((c) => c.t0 <= t && t < c.t1); if (!c) return null;
  return <div style={{position: 'absolute', left: 0, width: W, top: y - 50, textAlign: 'center', fontFamily: FONT.label2, fontSize: 50, lineHeight: '60px', whiteSpace: 'nowrap'}}>
    {c.words.map(([w, a, b], i) => <span key={i} style={{color: a <= t && t < b ? GOLD : WHITE, WebkitTextStroke: '9px #0A1124', paintOrder: 'stroke fill', marginRight: 13}}>{w}</span>)}
  </div>;
};
/** name + role tag (engine/widgets.lower_third look, exported as an image by the bridge): scales in, holds, slides out */
export const LowerThird: React.FC<{t: number; at: number; src: string; x?: number; y?: number; hold?: number; out?: number}> = ({t, at, src, x = 80, y = 790, hold = 3.6, out: od = 0.5}) => {
  const u = t - at; if (u < 0 || u > hold + od) return null;
  const k = u < 0.4 ? backOut(u / 0.4) : 1; const out = u > hold ? smooth((u - hold) / od) : 0;
  return <Img src={staticFile(src)} style={{position: 'absolute', left: x - 120 * out, top: y, transformOrigin: '0 0', transform: `scaleX(${k})`, opacity: 1 - out}} />;
};
/** LIGHT name + role tag (Elon video): white card, dark name, blue role line, a blue edge bar; scales in, holds, slides out */
export const LightTag: React.FC<{t: number; at: number; name: string; role: string; x?: number; y?: number; hold?: number}> = ({t, at, name, role, x = 80, y = 800, hold = 3.6}) => {
  const u = t - at; if (u < 0 || u > hold + 0.5) return null; const k = u < 0.4 ? backOut(u / 0.4) : 1, out = u > hold ? smooth((u - hold) / 0.5) : 0;
  return <div style={{position: 'absolute', left: x - 120 * out, top: y, transformOrigin: '0 0', transform: `scaleX(${k})`, opacity: 1 - out, background: LT.card, borderLeft: `14px solid ${LT.blue}`, borderRadius: 10, padding: '14px 34px 16px 26px', boxShadow: '0 10px 26px rgba(20,30,60,.28)'}}>
    <div style={{font: `76px "${FONT.label}"`, color: LT.ink, lineHeight: 1, letterSpacing: 1}}>{name.toUpperCase()}</div>
    <div style={{font: `42px "${FONT.label2}"`, color: LT.blue, lineHeight: 1.1, marginTop: 6, letterSpacing: 1}}>{role.toUpperCase()}</div></div>;
};
const backOut = (u: number) => { u = clamp(u); const c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); };

// ------------------------------------------------------------------------------------------------ small helpers
/** our cast frame for the actor `who` at frame f (exported by bridge3d.py as public/<video>/cast/<who>/f_00000.png) */
export const castSrc = (video: string, who: string, f: number, n: number) => staticFile(`${video}/cast/${who}/f_${String(Math.max(0, Math.min(n - 1, f))).padStart(5, '0')}.png`);
export const seeded = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export const flicker = (t: number, seed: number) => 0.85 + 0.15 * Math.sin(t * 7.3 + seed * 3.1) * Math.sin(t * 3.7 + seed);
export {eout};

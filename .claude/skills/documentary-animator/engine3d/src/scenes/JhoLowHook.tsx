/* Jho Low - the hook (n001-n008) as ONE continuous camera ride (owner test of the new 3D engine, 4 Dec 2026).
 * Python side (cast, papers, tags, timing, sound): videos/jho-low/scenes3d/hook.py -> public/jho-low/hook/ (bridge3d.py).
 * Every place hands over to the next THROUGH an object (owner's favourite technique, "point 2"):
 *   red carpet -> doors -> cinema -> projector beam -> booth window -> desk + gold DOJ stamp -> rear window -> WALL ST ->
 *   up into the sky -> globe -> Malaysia -> dive -> Kuala Lumpur -> it is a photo on the FBI board -> vault photo -> the vault.
 * Hero object (returns all video long): the 1MDB vault, empty, its own display counting the missing money. */
import React from 'react';
import {AbsoluteFill, Audio, staticFile, useCurrentFrame} from 'remotion';
import * as THREE from 'three';
import {World, cam3At, Cam3Key, Cam3, V3, FPS, W, H, Actor3} from '../World3D';
import {BrandVig, Captions, LowerThird, Pic, Glow, Beam, useImgTex, drawTex, FONT, GOLD, ORANGE, NAVY, seeded, Cap, Fill} from '../kit3d';
import {Tower, Skyline, Sign, Bulbs, Silhouette, Wall, EmMat, Box, Cyl, Ball, Ground} from '../places';
import {clamp, eio, eout, ein, smooth, lerp, prog, bump} from '../math';

export type Timing = {video: string; scene: string; fps: number; dur: number; estimate: boolean;
  lines: Record<string, {t0: number; dur: number; text: string; speaker: string}>; ev: Record<string, number>; caps: Cap[];
  cast: Record<string, {n: number; t0: number; imgW: number; imgH: number; footX: number; footY: number; figPx: number}>;
  papers: Record<string, {w: number; h: number}>; tags: Record<string, {src: string; w: number; h: number}>};
type P = {t: number; T: Timing};
const base = (T: Timing) => `${T.video}/${T.scene}`;
const paper = (T: Timing, n: string) => `${base(T)}/papers/${n}.png`;
const K = (t: number, ...ks: [number, V3, V3, number][]): Cam3 => cam3At(t, ks.map(([tt, pos, look, fov]) => [tt, {pos, look, fov}] as Cam3Key), eio);
const L = (T: Timing, id: string) => T.lines[id];
const end = (T: Timing, id: string) => T.lines[id].t0 + T.lines[id].dur;
const NIGHT_LIGHT = {sun: [-3, 6, 5] as V3, sunColor: '#9FB2F0', sunI: 0.9, sky: '#5A68B0', bounce: '#2A2350', ambI: 0.9};

// =========================================================================================== 1. the red carpet, New York, Dec 2013
const Carpet: React.FC<P> = ({t, T}) => {
  const e = T.ev; const doorK = eout(prog(t, e.doors, e.doors + 0.8));
  const cam = K(t, [0, [0.9, 0.85, 8.5], [0, 2.4, -22], 40], [e.doors, [0.2, 1.45, -13.5], [0, 1.9, -22], 38], [e.thru_doors, [0, 1.9, -23.4], [0, 3.6, -50], 46]);
  const flashes = Array.from({length: 14}, (_, i) => ({x: (i % 2 ? 1 : -1) * (3.0 + seeded(i) * 1.6), z: -2 - seeded(i + 40) * 17, at: 0.1 + seeded(i + 9) * (e.thru_doors - 0.3)}));
  const flashA = (f: {at: number}) => Math.max(0, 1 - Math.abs(t - f.at) / 0.12);
  const taxiX = lerp(-26, 26, prog(t, e.taxi, e.taxi + 2.4));
  const light = {...NIGHT_LIGHT, sunI: 0.7, fog: ['#2E2A62', 30, 95] as [string, number, number], focus: [0, 0, -10] as V3, span: 18, ambI: 0.75 + 0.5 * Math.max(...flashes.map(flashA))};
  const scene = <>
    <Ground size={[80, 60]} at={[0, -10]} color="#2B2F45" rough={1} />                                       {/* sidewalk */}
    <Ground size={[80, 7]} at={[0, 6.5]} y={0.01} color="#20233A" rough={1} />                               {/* the street */}
    {[-12, -6, 0, 6, 12].map((x) => <Ground key={x} size={[2.4, 0.18]} at={[x, 6.5]} y={0.02} color="#C8B26A" />)}
    <Ground size={[3.2, 26]} at={[0, -9]} y={0.03} color="#9E1B2E" rough={0.95} />                          {/* the red carpet */}
    {Array.from({length: 9}, (_, i) => -1.5 - i * 2.4).map((z) => [-2.1, 2.1].map((x) => <group key={`${x}${z}`}>
      <Cyl pos={[x, 0, z]} r={0.05} h={1.0} color={GOLD} metal={0.6} rough={0.35} /><Ball pos={[x, 1.03, z]} r={0.075} color={GOLD} metal={0.6} rough={0.35} />
      <Box pos={[x, 0.78, z - 1.2]} size={[0.07, 0.08, 2.3]} r={0.03} color="#7A1424" /></group>))}
    {flashes.map((f, i) => <group key={i}><Silhouette pos={[f.x, 0, f.z]} h={1.7 + seeded(i + 3) * 0.15} seed={i} />
      <Box pos={[f.x - Math.sign(f.x) * 0.25, 1.45, f.z]} size={[0.2, 0.15, 0.14]} r={0.02} color="#0C0F1E" />
      <Glow pos={[f.x - Math.sign(f.x) * 0.3, 1.55, f.z + 0.1]} size={2.4} color="#FFFFFF" a={flashA(f)} />
</group>)}
    {[-1, 1].map((s) => { const on = flashes.filter((f) => Math.sign(f.x) === s); const a = Math.max(0, ...on.map(flashA)); const fz = on.reduce((b, f) => flashA(f) > flashA(b) ? f : b, on[0]);
      return <pointLight key={s} position={[s * 3, 1.6, fz ? fz.z : -8]} intensity={60 * a} distance={10} decay={2} color="#FFFFFF" />; })}
    {/* the theatre: facade, doors, marquee */}
    <Box pos={[-6.475, 0, -23]} size={[9.05, 10, 1]} r={0.04} color="#3A3560" rough={0.9} />
    <Box pos={[6.475, 0, -23]} size={[9.05, 10, 1]} r={0.04} color="#3A3560" rough={0.9} />
    <Box pos={[0, 2.9, -23]} size={[3.9, 7.1, 1]} r={0.02} color="#3A3560" rough={0.9} />
    <group position={[0, 0, -26]}><CinemaRoom t={t} grab={0} backWall={false} /></group>    {/* the real auditorium, seen through the doors */}
    <Box pos={[-7.5, 0, -22.4]} size={[2.2, 3.2, 0.2]} r={0.03} color="#1C1E36" /><Box pos={[7.5, 0, -22.4]} size={[2.2, 3.2, 0.2]} r={0.03} color="#1C1E36" />
    <Sign pos={[-7.5, 1.65, -22.25]} size={[1.9, 2.9]} bg="#14213D" glow={0.55} lines={[['THE WOLF', FONT.title, 70, '#F4EFE2'], ['OF', FONT.title, 50, GOLD], ['WALL STREET', FONT.title, 50, '#F4EFE2'], ]} />
    <Sign pos={[7.5, 1.65, -22.25]} size={[1.9, 2.9]} bg="#14213D" glow={0.55} lines={[['THE WOLF', FONT.title, 70, '#F4EFE2'], ['OF', FONT.title, 50, GOLD], ['WALL STREET', FONT.title, 50, '#F4EFE2']]} />
    {[-1, 1].map((s) => <group key={s} position={[s * 1.95, 0, -22.35]} rotation={[0, -s * doorK * 1.35, 0]}>
      <mesh position={[-s * 0.95, 1.45, 0]}><boxGeometry args={[1.9, 2.9, 0.06]} /><meshStandardMaterial color="#9FB2D8" transparent opacity={0.45} roughness={0.15} metalness={0.3} emissive="#FFC060" emissiveIntensity={0.08} /></mesh>
      <Box pos={[-s * 0.25, 1.0, 0.05]} size={[0.05, 0.9, 0.05]} r={0.02} color={GOLD} metal={0.7} /></group>)}
    <Box pos={[0, 3.3, -22.0]} size={[10, 2.6, 1.6]} r={0.06} color="#1E2246" />
    <Sign pos={[0, 4.6, -21.18]} size={[9, 2.2]} bg="#F4EFE2" glow={0.9} lines={[['THE WOLF OF WALL STREET', FONT.title, 120, '#1B2340'], ['WORLD PREMIERE  ·  DEC 2013', FONT.label, 96, '#9E1B2E']]} />
    <Bulbs x={[-4.75, 4.75]} y={[3.42, 5.78]} z={-21.15} t={t} />
    <Glow pos={[0, 4.6, -20.8]} size={13} color="#FFD58A" a={0.45} />
    <pointLight position={[0, 3.4, -19]} intensity={90} distance={16} decay={2} color="#FFD58A" />
    {/* New York around it */}
    <Skyline n={26} x={[-60, 60]} z={[-95, -60]} h={[18, 70]} seed={3} />
    <Tower pos={[-17, 0, -26]} size={[10, 26, 8]} seed={11} /><Tower pos={[17, 0, -27]} size={[11, 32, 8]} seed={12} />
    <group position={[-5.2, 0, 3.2]}><Cyl pos={[0, 0, 0]} r={0.06} h={3.1} color="#3E4560" metal={0.4} />
      <Sign pos={[0.55, 3.0, 0]} size={[1.2, 0.3]} bg="#1B6B3A" lines={[['W 54 ST', FONT.label, 34, '#FFFFFF']]} /></group>
    {/* a yellow cab passes in front of the lens */}
    <group position={[taxiX, 0, 6.2]}>
      <Box pos={[0, 0.25, 0]} size={[4.6, 0.75, 1.8]} r={0.22} color="#F2B705" rough={0.5} /><Box pos={[-0.2, 1.0, 0]} size={[2.4, 0.6, 1.6]} r={0.2} color="#F2B705" rough={0.5} />
      <Box pos={[-0.2, 1.05, 0]} size={[2.2, 0.45, 1.65]} r={0.15} color="#22283F" rough={0.2} />
      {[-1.5, 1.5].map((x) => [-0.85, 0.85].map((z) => <Cyl key={`${x}${z}`} pos={[x, 0.34, z]} rot={[Math.PI / 2, 0, 0]} r={0.34} h={0.25} color="#111" />))}
      <Glow pos={[2.35, 0.65, 0.6]} size={1.2} color="#FFF3D0" a={0.9} /><Glow pos={[2.35, 0.65, -0.6]} size={1.2} color="#FFF3D0" a={0.9} /></group>
  </>;
  return <World cam={cam} light={light} sky={['#0B1230', '#3A2E6E']} scene={scene} between={<BrandVig subject={[W / 2, H * 0.4]} />} />;
};

// =========================================================================================== 2. the cinema: the screen tells the movie
const movieTex = (t: number, grab: number) => drawTex(`movie/${Math.round(t * 30)}`, 960, 420, (g, w, h) => {
  const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, '#2C3E6E'); r.addColorStop(1, '#141B38'); g.fillStyle = r; g.fillRect(0, 0, w, h);
  g.fillStyle = '#3A4E86'; for (let i = 0; i < 6; i++) g.fillRect(40 + i * 150, 60, 110, 70);                  // a trading floor, windows
  const u = clamp(grab); const bx = 640, by = 300;                                                          // the broker (generic, no face)
  g.fillStyle = '#0E1226'; g.beginPath(); g.roundRect(bx - 60, by - 120, 120, 170, 26); g.fill();
  g.fillStyle = '#E9C09A'; g.beginPath(); g.arc(bx, by - 160, 42, 0, 7); g.fill(); g.fillStyle = '#1A1414'; g.beginPath(); g.arc(bx, by - 178, 40, Math.PI, 0); g.fill();
  g.strokeStyle = '#0E1226'; g.lineWidth = 22; g.lineCap = 'round'; g.beginPath(); g.moveTo(bx - 50, by - 90); g.lineTo(bx - 140 - 60 * u, by - 70 - 30 * u); g.stroke();
  for (let i = 0; i < 7; i++) {                                                                             // the crowd: raised hands with cash
    const hx = 60 + i * 62, hy = 340 - (i % 2) * 20 + Math.sin(t * 5 + i) * 6;
    g.fillStyle = '#5A6488'; g.beginPath(); g.arc(hx, 400, 34, Math.PI, 0); g.fill();
    g.strokeStyle = '#5A6488'; g.lineWidth = 14; g.beginPath(); g.moveTo(hx, 380); g.lineTo(hx + 10, hy); g.stroke();
    const k = clamp(u * 1.4 - i * 0.08); const cx = lerp(hx + 10, bx - 150, eout(k)), cy = lerp(hy - 18, by - 90 - 80 * Math.sin(k * Math.PI), eout(k));
    if (k < 0.98) { g.save(); g.translate(cx, cy); g.rotate(k * 3 + i); g.fillStyle = '#8FBF7A'; g.fillRect(-26, -12, 52, 24); g.fillStyle = '#5E8F52'; g.fillRect(-8, -6, 16, 12); g.restore(); }
  }
  if (u > 0.6) { g.fillStyle = '#8FBF7A'; for (let i = 0; i < 5; i++) g.fillRect(bx - 200 + i * 6, by - 30 - i * 14, 70, 26); }   // the pile he took
}, false);
// ---- "follow the money" (owner, 4 Dec 2026: the beam move "has no meaning"): one banknote flutters out of the screen, over the
// audience and in through the booth window; the camera chases it (n003 "...the money that paid for it was stolen" -> n005 "We followed the money").
const flyAt = (e: Record<string, number>) => e.turn_beam - 0.35;
const bez = (p: V3[], u: number): V3 => { const a = 1 - u; const w = [a * a * a, 3 * a * a * u, 3 * a * u * u, u * u * u];
  return [0, 1, 2].map((k) => w[0] * p[0][k] + w[1] * p[1][k] + w[2] * p[2][k] + w[3] * p[3][k]) as V3; };
const BILL_PATH: V3[] = [[0, 3.7, -25.5], [2.6, 3.0, -14], [2.3, 4.3, -3], [0, 6.35, 2.7]];   // passes to the RIGHT of the camera (no straight-up look)
const billAt = (t: number, e: Record<string, number>) => { const a = flyAt(e), b = e.thru_window; if (t < a || t > b) return null;
  const u = smooth(prog(t, a, b)); return {u, pos: bez(BILL_PATH, u), rot: [Math.sin(t * 9) * 0.6, t * 4, Math.sin(t * 7) * 0.5] as V3}; };
const BILL_PASS = (() => { let best = 0; for (let i = 0; i <= 200; i++) { const z = bez(BILL_PATH, i / 200)[2]; if (z <= -7.5) best = i / 200; } return best; })();   // where it passes the camera
const chaseCam = (t: number, e: Record<string, number>, base: Cam3): Cam3 => {
  const a = flyAt(e); if (t < a) return base; const B = billAt(t, e); if (!B) return {pos: [0, 6.05, 1.0], look: [0, 6.35, 2.7], fov: 44};
  const C0: V3 = [0, 2.4, -7.5], L0: V3 = [0, 4.4, -24];
  const w = smooth(prog(B.u, BILL_PASS - 0.08, BILL_PASS + 0.3)); const behind: V3 = [B.pos[0], B.pos[1] - 0.3, B.pos[2] - 1.7];
  const lw = smooth(prog(B.u, 0, 0.12));
  return {pos: [lerp(C0[0], behind[0], w), lerp(C0[1], behind[1], w), lerp(C0[2], behind[2], w)],
    look: [lerp(L0[0], B.pos[0], lw), lerp(L0[1], B.pos[1], lw), lerp(L0[2], B.pos[2], lw)], fov: lerp(40, 44, B.u)};
};
const billTex = () => drawTex('bill', 312, 132, (g, w, h) => {                                  // a simplified banknote (real object: green cash)
  const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, '#C4DDB2'); r.addColorStop(1, '#9EC28A'); g.fillStyle = r; g.fillRect(0, 0, w, h);
  g.strokeStyle = '#5E8F52'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.lineWidth = 2; g.strokeRect(14, 14, w - 28, h - 28);
  g.fillStyle = '#8FBF7A'; g.beginPath(); g.ellipse(w / 2, h / 2, 34, 42, 0, 0, 7); g.fill(); g.strokeStyle = '#5E8F52'; g.lineWidth = 4; g.stroke();
  g.fillStyle = '#3E6B3A'; g.font = `30px "${FONT.label}"`; g.textBaseline = 'middle'; g.fillText('100', 22, 34); g.textAlign = 'right'; g.fillText('100', w - 22, h - 34);
});
/** the banknote (1.3x real size so it reads in flight), with a soft gold glow = money */
const Bill: React.FC<{pos: V3; rot: V3; glow?: number}> = ({pos, rot, glow = 0.5}) => <group>
  <mesh position={pos} rotation={rot}><planeGeometry args={[0.2, 0.086]} /><meshStandardMaterial map={billTex()} emissive="#FFFFFF" emissiveMap={billTex()} emissiveIntensity={0.45} roughness={0.9} side={THREE.DoubleSide} /></mesh>
  {glow > 0 ? <Glow pos={pos} size={0.7} color={GOLD} a={glow} /> : null}</group>;

/** the auditorium itself (local coords: back wall z = 3, screen z = -25.8). Used twice: as the Cinema place, and seen through
 *  the open doors of the theatre (shifted 26 m back, no back wall), so the door hand-over shows the real room (owner, 4 Dec 2026). */
const CinemaRoom: React.FC<{t: number; grab: number; backWall?: boolean}> = ({t, grab, backWall = true}) => {
  const mt = movieTex(t, grab);
  const seats: [number, number][] = []; for (let z = -4; z >= -18; z -= 1.15) for (let x = -8; x <= 8; x += 0.75) if (Math.abs(x) > 1.0) seats.push([x, z]);
  return <>
    <Ground size={[22, 34]} at={[0, -10]} color="#2A1E3A" rough={1} />
    <Ground size={[1.8, 30]} at={[0, -9]} y={0.01} color="#5A1A2E" />
    <Wall pos={[0, 5, -26]} size={[22, 10]} top="#1A1838" bot="#0E0C22" />
    <Wall pos={[-10, 5, -10]} rot={[0, Math.PI / 2, 0]} size={[34, 10]} top="#241E44" bot="#120E26" />
    <Wall pos={[10, 5, -10]} rot={[0, -Math.PI / 2, 0]} size={[34, 10]} top="#241E44" bot="#120E26" />
    <Wall pos={[0, 10, -10]} rot={[Math.PI / 2, 0, 0]} size={[22, 34]} top="#120E26" bot="#120E26" />
    {backWall ? <Wall pos={[0, 5, 3]} rot={[0, Math.PI, 0]} size={[22, 10]} top="#1E1A3C" bot="#100E24" /> : null}
    {[-1, 1].map((s) => Array.from({length: 5}, (_, i) => <group key={`${s}${i}`}><Glow pos={[s * 9.8, 3.2, -2 - i * 5]} size={1.4} color="#FFC060" a={0.5} />
      <Box pos={[s * 9.85, 2.9, -2 - i * 5]} size={[0.15, 0.6, 0.4]} r={0.05} color="#FFD58A" emissive="#FFC060" glow={1.2} /></group>))}
    <mesh position={[0, 4.6, -25.8]}><planeGeometry args={[15, 6.6]} /><meshBasicMaterial map={mt} toneMapped={false} /></mesh>
    <Glow pos={[0, 4.6, -25]} size={22} color="#9FB2F0" a={0.22} />
    <pointLight position={[0, 4, -18]} intensity={140} distance={30} decay={2} color="#AFC0F4" />
    {seats.map(([x, z], i) => <group key={i}><Box pos={[x, 0, z]} size={[0.6, 0.95, 0.12]} r={0.05} color="#7A1E36" rough={0.9} />
      {seeded(i) < 0.55 ? <Ball pos={[x, 1.12, z - 0.12]} r={0.13} color="#0C0A1C" rough={1} /> : null}</group>)}
    <Box pos={[0, 6.0, 2.85]} size={[1.8, 0.9, 0.2]} r={0.02} color="#FFE7B0" emissive="#FFC060" glow={2.0} />     {/* the booth window */}
    <Glow pos={[0, 6.4, 2.6]} size={3.2} color="#FFE7B0" a={0.85} />
    <Beam from={[0, 6.4, 2.7]} to={[0, 4.6, -25.6]} r={4.4} a={0.07} />
    <Beam from={[0, 6.4, 2.7]} to={[0, 4.6, -25.6]} r={2.4} a={0.06} />
    {Array.from({length: 40}, (_, i) => { const u = (seeded(i) + t * 0.03) % 1; return <Ball key={i} pos={[lerp(0, (seeded(i + 1) - 0.5) * 7, u), lerp(6.4, 4.6 + (seeded(i + 2) - 0.5) * 5, u), lerp(2.7, -25, u)]} r={0.025} color="#FFF3D0" emissive="#FFF3D0" glow={2} cast={false} />; })}
  </>;
};
const Cinema: React.FC<P> = ({t, T}) => {
  const e = T.ev;
  const cam = chaseCam(t, e, K(t, [e.thru_doors, [0, 1.9, 2.6], [0, 3.6, -24], 46], [flyAt(e), [0, 2.4, -7.5], [0, 4.4, -24], 40]));
  const b = billAt(t, e);
  const scene = <>
    <CinemaRoom t={t} grab={prog(t, e.screen_grab, e.cash_fly + 0.8)} />
    {b ? <Bill pos={b.pos} rot={b.rot} /> : null}
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, sunI: 0.25, ambI: 0.55, fog: ['#120E26', 20, 60]}} sky={['#0E0C22', '#120E26']} scene={scene} between={<BrandVig k={0.8} gold={0.06} />} />;
};

// =========================================================================================== 3. the projection booth: the money that paid for it
const Booth: React.FC<P> = ({t, T}) => {
  const e = T.ev; const budget = useImgTex(paper(T, 'budget')), folder = useImgTex(paper(T, 'doj_folder')), stampT = useImgTex(paper(T, 'stamp'));
  const deskY = 0.78, dz = 1.9, dx = 0.85;
  const ts = t - e.stamp; const sk = ts >= 0 && ts < 0.35 ? (1 - ts / 0.35) : 0; const shake: V3 = [Math.sin(ts * 90) * 0.012 * sk, Math.cos(ts * 77) * 0.012 * sk, 0];
  const add = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
  const cam0 = K(t, [e.thru_window, [-0.2, 1.7, -2.8], [0.6, 1.0, 1.6], 52], [e.thru_window + 0.9, [0.4, 1.95, 0.55], [dx, deskY, dz], 46],
    [e.stamp - 0.5, [dx, 1.95, dz - 0.45], [dx, deskY, dz + 0.02], 42], [e.out_window - 0.65, [dx, 1.9, dz - 0.4], [dx, deskY, dz + 0.05], 40],
    [e.out_window - 0.2, [0.4, 1.62, 1.6], [0.4, 1.62, 3.4], 44], [e.out_window, [0.4, 1.62, 2.88], [0.4, 1.62, 4], 40]);
  const cam = {...cam0, pos: add(cam0.pos, shake), look: add(cam0.look, shake)};
  const sd = clamp(ts / 0.2); const sScale = ts < 0 ? 0 : lerp(1.7, 1, eout(sd));
  const spin = t * 2.2;
  const bu = prog(t, e.thru_window, e.thru_window + 0.85); const land: V3 = [dx - 0.12, deskY + 0.017, dz + 0.1];
  const bp = bez([[-0.15, 1.72, -2.55], [0.2, 1.9, -1.2], [0.6, 1.4, 0.6], land], smooth(bu));
  const brot: V3 = bu < 1 ? [Math.sin(t * 9) * 0.6 * (1 - bu) - Math.PI / 2 * bu, t * 4 * (1 - bu), Math.sin(t * 7) * 0.5 * (1 - bu) + 0.5 * bu] : [-Math.PI / 2, 0, 0.5];
  const scene = <>
    <Bill pos={bp} rot={brot} glow={0.5 * (1 - bu)} />
    <Ground size={[7, 7]} color="#3A2E2A" rough={1} />
    <Wall pos={[0, 1.6, -3]} size={[7, 3.2]} top="#4A3C5E" bot="#2E2440" />
    <Wall pos={[0, 1.6, 3]} rot={[0, Math.PI, 0]} size={[7, 3.2]} top="#4A3C5E" bot="#2E2440" />
    <Wall pos={[-3, 1.6, 0]} rot={[0, Math.PI / 2, 0]} size={[6, 3.2]} top="#43365A" bot="#2A213C" />
    <Wall pos={[3, 1.6, 0]} rot={[0, -Math.PI / 2, 0]} size={[6, 3.2]} top="#43365A" bot="#2A213C" />
    <Box pos={[-0.2, 1.3, -2.98]} size={[1.6, 0.8, 0.04]} r={0.01} color="#9FB2F0" emissive="#AFC0F4" glow={0.9} />     {/* window to the screen */}
    {/* the projector */}
    <group position={[-0.9, 0, -1.6]}>
      <Box pos={[0, 0, 0]} size={[0.7, 1.1, 0.7]} r={0.06} color="#2E3346" metal={0.3} />
      <Box pos={[0, 1.1, 0]} size={[0.55, 0.5, 0.9]} r={0.08} color="#4A5068" metal={0.4} rough={0.5} />
      <Cyl pos={[0, 1.33, -0.55]} rot={[Math.PI / 2, 0, 0]} r={0.1} h={0.3} color="#1A1D2A" emissive="#FFE7B0" glow={0.6} />
      {[0.2, -0.25].map((z, i) => <group key={i} position={[0, 1.95, z]} rotation={[spin * (i ? -1 : 1), 0, 0]}><mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.36, 0.36, 0.06, 40]} /><meshStandardMaterial color="#B9C0CE" metalness={0.6} roughness={0.35} /></mesh>
        {[0, 1, 2].map((k) => <mesh key={k} rotation={[k * 2.1, 0, 0]} position={[0.035, 0, 0]}><boxGeometry args={[0.01, 0.5, 0.12]} /><meshStandardMaterial color="#2A2E3A" /></mesh>)}</group>)}
      <Glow pos={[0, 1.33, -0.75]} size={0.8} color="#FFE7B0" a={0.9} />
    </group>
    {/* the desk under the rear window: film can, DOJ case file, the film's budget */}
    <Box pos={[dx, 0, dz]} size={[1.9, deskY, 0.9]} r={0.03} color="#7A5236" rough={0.8} />
    <Cyl pos={[dx - 0.62, deskY, dz - 0.1]} r={0.2} h={0.05} color="#B9C0CE" metal={0.6} rough={0.35} />
    <Pic map={folder} size={[0.55, 0.68]} pos={[dx + 0.05, deskY + 0.006, dz + 0.04]} rot={[-Math.PI / 2, 0, Math.PI + 0.06]} />
    <Pic map={budget} size={[0.36, 0.47]} pos={[dx + 0.02, deskY + 0.012, dz + 0.0]} rot={[-Math.PI / 2, 0, Math.PI - 0.04]} />
    {ts >= 0 ? <group position={[dx + 0.02, deskY + 0.02 + 0.25 * (1 - eout(sd)), dz + 0.08]} scale={sScale}><Pic map={stampT} size={[0.62, 0.177]} rot={[-Math.PI / 2, 0, Math.PI]} /></group> : null}
    <Cyl pos={[dx + 0.7, deskY, dz + 0.2]} r={0.07} h={0.02} color="#2A2E3A" /><Cyl pos={[dx + 0.7, deskY + 0.02, dz + 0.2]} r={0.012} h={0.4} color="#2A2E3A" />
    <Ball pos={[dx + 0.62, deskY + 0.44, dz + 0.15]} r={0.07} color="#FFE7B0" emissive="#FFC060" glow={2.5} cast={false} />
    <pointLight position={[dx + 0.5, deskY + 0.55, dz]} intensity={6} distance={4} decay={2} color="#FFC060" />
    <Glow pos={[dx + 0.62, deskY + 0.44, dz + 0.1]} size={0.9} color="#FFC060" a={0.8} />
    {/* rear window: the city at night outside */}
    {(() => { const city = drawTex('boothcity', 512, 340, (g, w, h) => {
      const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, '#0B1230'); r.addColorStop(1, '#3A2E6E'); g.fillStyle = r; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 18; i++) { const bx = i * 30 - 10, bh = 80 + seeded(i) * 200; g.fillStyle = '#2E3770'; g.fillRect(bx, h - bh, 28, bh); g.fillStyle = '#FFC060';
        for (let y = h - bh + 8; y < h - 6; y += 14) if (seeded(i * 9 + y) < 0.5) g.fillRect(bx + 6, y, 5, 6); }
    }); return <Box pos={[0.4, 1.15, 2.97]} size={[1.5, 1.0, 0.03]} r={0.005} color="#FFFFFF" map={city} emap={city} emissive="#FFFFFF" glow={0.9} />; })()}
    {[[0.4, 1.15], [0.4, 2.15]].map(([x, y], i) => <Box key={i} pos={[x, y, 2.96]} size={[1.6, 0.06, 0.06]} r={0.01} color="#2A2134" />)}
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, sunI: 0.35, ambI: 0.7, fog: ['#1A1430', 6, 18], focus: [0, 0, 0], span: 5}} sky={['#2E2440', '#2E2440']} scene={scene}
    between={<BrandVig subject={[W / 2, H / 2]} k={0.7} gold={0.08} />} />;
};

// =========================================================================================== 4. New York at night: Wall Street, then up into the sky
const Manhattan: React.FC<P> = ({t, T}) => {
  const e = T.ev; const g0 = e.rise + 0.7;
  const cam = K(t, [e.out_window, [0.6, 8.2, 9.5], [-1.5, 4.0, -6], 44], [e.rise, [-0.6, 3.7, 0.2], [-2.6, 3.1, -4.5], 42], [g0, [-1, 70, -12], [-1, 140, -60], 50]);
  const scene = <>
    <Ground size={[60, 140]} at={[0, -40]} color="#23263E" rough={1} />
    <Ground size={[8, 140]} at={[0, -40]} y={0.01} color="#1B1D30" />
    {Array.from({length: 12}, (_, i) => <group key={i}><Tower pos={[-12, 0, -8 - i * 11]} size={[10, 30 + seeded(i) * 50, 10]} seed={60 + i} lit={0.5} /><Tower pos={[12, 0, -8 - i * 11]} size={[10, 26 + seeded(i + 30) * 60, 10]} seed={90 + i} lit={0.5} /></group>)}
    <Skyline n={30} x={[-80, 80]} z={[-200, -140]} h={[40, 120]} seed={8} />
    {/* the columned stock-exchange facade on Wall Street (generic, no logo) */}
    <group position={[6.2, 0, -7]}><Box pos={[0, 0, 0]} size={[2.4, 9, 10]} r={0.05} color="#C9C3B4" />
      {Array.from({length: 6}, (_, i) => <Cyl key={i} pos={[-1.35, 1.2, -3.6 + i * 1.45]} r={0.32} h={6.2} color="#E6E0D0" rough={0.7} />)}
      <Box pos={[-1.5, 7.4, 0]} size={[0.8, 1.2, 9.8]} r={0.05} color="#D9D2C2" />
      <Box pos={[-1.2, 0, 0]} size={[1.6, 1.2, 9.6]} r={0.05} color="#B9B2A2" /></group>
    {/* the street sign: WALL ST (real NYC sign colours) */}
    <group position={[-2.6, 0, -4.5]}><Cyl pos={[0, 0, 0]} r={0.07} h={3.5} color="#3E4560" metal={0.4} />
      <Sign pos={[0, 3.25, 0.62]} rot={[0, Math.PI / 2 - 0.25, 0]} size={[1.3, 0.34]} bg="#1B6B3A" glow={0.35} lines={[['WALL ST', FONT.label, 40, '#FFFFFF']]} />
      <Sign pos={[0.0, 2.92, 0.02]} rot={[0, -0.25, 0]} size={[1.3, 0.34]} bg="#1B6B3A" glow={0.35} lines={[['BROAD ST', FONT.label, 40, '#FFFFFF']]} /></group>
    {[-6, 6].map((x) => [-2, -14, -26].map((z) => <group key={`${x}${z}`}><Cyl pos={[x * 0.62, 0, z]} r={0.08} h={5} color="#3E4560" /><Glow pos={[x * 0.62, 5.1, z]} size={2.6} color="#FFD58A" a={0.8} />
      <pointLight position={[x * 0.62, 5, z]} intensity={25} distance={10} decay={2} color="#FFC060" /></group>))}
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, fog: ['#2E2A62', 25, 170], focus: [0, 0, -6], span: 16}} sky={['#05081C', '#3A2E6E']} scene={scene} between={<BrandVig subject={[W * 0.4, H * 0.45]} />} />;
};

// =========================================================================================== 5. the globe: from America to Malaysia
const Globe: React.FC<P> = ({t, T}) => {
  const e = T.ev; const g0 = e.rise + 0.6; const tex = useImgTex(paper(T, 'globe')), my = useImgTex(paper(T, 'globe_my'));
  // map layout (jl_props._LAND, 1920x1080 equirect-ish): New York x=520 -> lon -82.5; KL x=1420 -> lon 86.3, y=560 -> lat -3.3
  const lonNY = -82.5, lonKL = 86.3, latKL = -3.3;
  const u = eio(prog(t, g0 + 0.1, e.malaysia)); const lon = lerp(lonNY, lonKL, u);
  const rotY = -(lon + 90) * Math.PI / 180;                       // sphere UV seam at lon -180; this turns `lon` to face +z
  const tilt = lerp(35 * Math.PI / 180, latKL * Math.PI / 180, u);
  const dive = ein(prog(t, e.dive - 0.15, e.dive + 0.55));
  const cam = {pos: [0, 0, lerp(17, 6.4, dive)] as V3, look: [0, 0, 0] as V3, fov: lerp(36, 22, dive)};
  const myA = smooth(prog(t, e.malaysia - 0.1, e.malaysia + 0.35)) * (0.75 + 0.25 * Math.sin(t * 8));
  const stars = Array.from({length: 120}, (_, i) => [(seeded(i) - 0.5) * 160, (seeded(i + 200) - 0.5) * 90, -60 - seeded(i + 400) * 30] as V3);
  const scene = <>
    {stars.map((p, i) => <Ball key={i} pos={p} r={0.12 + seeded(i + 7) * 0.15} color="#FFFFFF" emissive="#FFE7B0" glow={1.5} cast={false} />)}
    <group rotation={[tilt, 0, 0]}><group rotation={[0, rotY, 0]}>
      {tex ? <mesh><sphereGeometry args={[5, 96, 64]} /><meshStandardMaterial map={tex} roughness={0.9} emissive="#FFFFFF" emissiveMap={tex} emissiveIntensity={0.35} /></mesh> : null}
      {my ? <mesh><sphereGeometry args={[5.02, 96, 64]} /><meshBasicMaterial map={my} transparent opacity={myA} toneMapped={false} depthWrite={false} /></mesh> : null}
    </group></group>
    <mesh><sphereGeometry args={[5.35, 64, 48]} /><meshBasicMaterial color="#6E8CFF" transparent opacity={0.08} side={THREE.BackSide} /></mesh>
  </>;
  const label = myA > 0.05 ? <div style={{position: 'absolute', left: W / 2 - 13, top: H / 2 - 40, opacity: clamp(myA * 1.3), fontFamily: FONT.label, fontSize: 64, color: '#FFFFFF',
    letterSpacing: 2, transform: `scale(${lerp(0.9, 1, clamp(myA))})`, textShadow: '0 4px 12px rgba(5,8,26,.8)'}}><span style={{display: 'inline-block', width: 26, height: 26, borderRadius: 13, background: GOLD, marginRight: 14}} />MALAYSIA</div> : null;
  return <AbsoluteFill>
    <World cam={cam} light={{sun: [-6, 3, 8], sunColor: '#FFFFFF', sunI: 1.6, sky: '#8090D0', bounce: '#203060', ambI: 0.9, fog: ['#05081C', 200, 400]}} sky={['#05081C', '#0B1230']} scene={scene} />
    {label}
  </AbsoluteFill>;
};

// =========================================================================================== 6. Kuala Lumpur at night: the Petronas Towers
const KL: React.FC<P> = ({t, T}) => {
  const e = T.ev; const k0 = e.dive + 0.1;
  const cam = K(t, [k0, [0, 260, 120], [0, 40, -40], 50], [e.to_photo - 0.05, [0, 48, 205], [0, 46, -40], 32], [e.to_photo + 0.3, [0, 48, 200], [0, 46, -40], 32]);
  const tower = (x: number) => <group position={[x, 0, -40]}>
    {Array.from({length: 8}, (_, k) => <Cyl key={k} pos={[0, k * 10.5, 0]} r={6.6 - k * 0.55} rTop={6.6 - (k + 1) * 0.55 + 0.25} h={10.5} seg={16} color={k % 2 ? '#C9D3E6' : '#AEB9D0'} metal={0.5} rough={0.35} emissive="#FFE7B0" glow={0.12} />)}
    <Cyl pos={[0, 84, 0]} r={1.1} rTop={0.15} h={24} color="#DDE4F2" metal={0.6} emissive="#FFFFFF" glow={0.4} />
    <Glow pos={[0, 108, 0]} size={6} color="#FFFFFF" a={0.6 + 0.4 * Math.sin(t * 4)} />
  </group>;
  const scene = <>
    <Ground size={[600, 600]} at={[0, -100]} color="#1B1D36" />
    {tower(-11)}{tower(11)}
    <Box pos={[0, 38, -40]} size={[14, 2.0, 3]} r={0.3} color="#DDE4F2" metal={0.5} emissive="#FFE7B0" glow={0.3} />
    <Skyline n={60} x={[-200, 200]} z={[-160, 40]} h={[10, 45]} w={[8, 18]} seed={21} lit={0.5} />
    <pointLight position={[0, 20, 10]} intensity={4000} distance={140} decay={2} color="#FFE7B0" />
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, fog: ['#2E2A62', 120, 420], focus: [0, 30, -40], span: 60}} sky={['#0B1230', '#3A2E6E']} scene={scene} between={<BrandVig subject={[W / 2, H * 0.45]} />} />;
};

// =========================================================================================== 7. the FBI case board: Agent + Analyst
const Board: React.FC<P> = ({t, T}) => {
  const e = T.ev; const m = useImgTex(paper(T, 'photo_movie')), kl = useImgTex(paper(T, 'photo_kl')), vt = useImgTex(paper(T, 'photo_vault'));
  const l5 = L(T, 'n005'), l6 = L(T, 'n006'), l7 = L(T, 'n007');
  const bz = -3, py = 2.05;
  const pM: V3 = [-1.05, py, bz + 0.06], pK: V3 = [0.02, py + 0.05, bz + 0.06], pV: V3 = [1.08, py - 0.02, bz + 0.06];
  const cam = K(t, [e.to_photo, [pK[0], pK[1] - 0.02, bz + 0.62], [pK[0], pK[1] - 0.02, bz], 30],
    [e.to_photo + 0.9, [0.0, 1.7, 3.2], [0.0, 1.6, bz], 38],                              // pull back: the board, both of them
    [l5.t0 + l5.dur, [-0.3, 1.66, 2.3], [-0.5, 1.58, bz], 36],                           // n005 (Agent) plays on the wide, slow push
    [l6.t0 + 0.25, [-1.0, 1.62, 1.4], [1.1, 1.55, -1.6], 31],                            // n006: onto the Analyst...
    [l6.t0 + l6.dur + 0.45, [-0.95, 1.62, 1.25], [1.12, 1.55, -1.6], 30],                // ...and stay on him (line + reaction)
    [l7.t0 + 0.35, [0.35, 1.66, 1.3], [-1.2, 1.5, -1.7], 32],                            // n007: back to the Agent
    [Math.max(l7.t0 + 0.6, e.string2 - 0.05), [0.3, 1.66, 1.15], [-1.2, 1.52, -1.7], 31], // hold on him until the string starts
    [e.string2 + 0.25, [0.4, 2.85, 0.2], [0.6, 2.1, bz], 34],                            // up, high over their heads...
    [e.string2 + 0.6, [0.9, 2.35, -1.1], [1.08, 2.02, bz], 32],                           // ...then in, past them, to the vault photo
    [e.into_vault, [pV[0], pV[1] - 0.02, bz + 0.6], [pV[0], pV[1] - 0.02, bz], 30]);
  const str = (a: V3, b: V3, k: number, key: string) => { if (k <= 0) return null; const bb: V3 = [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...bb); const len = A.distanceTo(B); const mid = A.clone().add(B).multiplyScalar(0.5);
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
    return <mesh key={key} position={[mid.x, mid.y, mid.z + 0.03]} quaternion={q}><cylinderGeometry args={[0.016, 0.016, len, 10]} /><meshBasicMaterial color="#C8202A" /></mesh>; };
  const pin = (p: V3) => <Ball pos={[p[0], p[1] + 0.25, p[2] + 0.03]} r={0.025} color="#D8262E" />;
  const s1 = eout(prog(t, e.string, e.string + 0.9)), s2 = eout(prog(t, e.string2, e.string2 + 0.8));
  const C = T.cast;
  const actor = (who: string, at: V3): Actor3 | null => { const c = C[who]; if (!c) return null; const f = Math.round((t - c.t0) * FPS);
    return {at, src: staticFile(`${base(T)}/cast/${who}/f_${String(clamp(f, 0, c.n - 1)).padStart(5, '0')}.png`), heightM: 1.72, figPx: c.figPx, imgW: c.imgW, imgH: c.imgH, footX: c.footX, footY: c.footY, key: who}; };
  const actors = [actor('agent', [-1.25, 0, -1.7]), actor('analyst', [1.25, 0, -1.7])].filter(Boolean) as Actor3[];
  const scene = <>
    <Ground size={[12, 10]} color="#3A3550" rough={1} />
    <Wall pos={[0, 1.8, bz]} size={[10, 3.6]} top="#4C5590" bot="#2E3770" />
    <Wall pos={[-4.5, 1.8, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 3.6]} top="#46508A" bot="#283066" />
    <Box pos={[0, 1.15, bz]} size={[3.4, 1.75, 0.06]} r={0.02} color="#B98A5A" receive={false} cast={false} map={drawTex('cork', 256, 256, (g) => { g.fillStyle = '#C9965E'; g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 2400; i++) { g.fillStyle = seeded(i) < 0.5 ? '#B07E4C' : '#D8A876'; g.fillRect(seeded(i + 1) * 256, seeded(i + 2) * 256, 2, 2); } })} />
    <Box pos={[0, 1.1, bz + 0.01]} size={[3.5, 1.85, 0.04]} r={0.02} color="#5A3E28" receive={false} cast={false} />
    <Pic map={m} size={[0.62, 0.56]} pos={pM} rot={[0, 0, 0.05]} /><Pic map={kl} size={[0.76, 0.62]} pos={pK} rot={[0, 0, -0.02]} /><Pic map={vt} size={[0.62, 0.56]} pos={pV} rot={[0, 0, -0.04]} />
    {pin(pM)}{pin([pK[0], pK[1] + 0.03, pK[2]])}{pin(pV)}
    {str([pM[0], pM[1] + 0.25, bz + 0.07], [pK[0], pK[1] + 0.28, bz + 0.07], s1, 'a')}{str([pK[0], pK[1] + 0.28, bz + 0.07], [pV[0], pV[1] + 0.25, bz + 0.07], s2, 'b')}
    {/* office: window with blinds (city glow), filing cabinet, flag, clock, desk lamp */}
    <Box pos={[-4.45, 1.0, -0.6]} size={[0.05, 1.5, 1.8]} r={0.005} color="#0B1230" emissive="#3A2E6E" glow={0.8} />
    {Array.from({length: 10}, (_, i) => <Box key={i} pos={[-4.42, 1.0 + i * 0.15, -0.6]} size={[0.03, 0.03, 1.8]} r={0.005} color="#D9DEE8" />)}
    <Box pos={[3.1, 0, -2.6]} size={[0.8, 1.3, 0.6]} r={0.03} color="#5E6678" metal={0.3} />
    {[0.3, 0.75, 1.1].map((y) => <Box key={y} pos={[3.1, y, -2.29]} size={[0.3, 0.05, 0.02]} r={0.01} color="#C9CED8" />)}
    <Cyl pos={[-3.2, 0, -2.6]} r={0.03} h={2.2} color={GOLD} metal={0.6} />
    <Box pos={[-3.2 + 0.4, 1.5, -2.6]} size={[0.8, 0.5, 0.02]} r={0.003} color="#FFFFFF" map={drawTex('usflag', 190, 100, (g) => {
      for (let i = 0; i < 13; i++) { g.fillStyle = i % 2 ? '#FFFFFF' : '#B22234'; g.fillRect(0, i * 100 / 13, 190, 100 / 13 + 1); }
      g.fillStyle = '#3C3B6E'; g.fillRect(0, 0, 76, 54); g.fillStyle = '#FFFFFF'; for (let i = 0; i < 6; i++) for (let j = 0; j < 5; j++) g.fillRect(6 + i * 12, 5 + j * 10, 3, 3); })} />
    <group position={[2.3, 2.85, bz + 0.04]}><mesh><circleGeometry args={[0.2, 40]} /><meshStandardMaterial color="#F4EFE2" /></mesh><mesh position={[0, 0, -0.005]}><circleGeometry args={[0.23, 40]} /><meshStandardMaterial color="#2A2E3A" /></mesh>
      <mesh position={[0, 0.05, 0.01]}><boxGeometry args={[0.015, 0.11, 0.005]} /><meshStandardMaterial color="#1B2340" /></mesh><mesh position={[0.06, 0, 0.01]} rotation={[0, 0, Math.PI / 2]}><boxGeometry args={[0.012, 0.13, 0.005]} /><meshStandardMaterial color="#1B2340" /></mesh></group>
    <pointLight position={[0, 2.8, 0.5]} intensity={16} distance={8} decay={2} color="#FFE7B0" />
    <Glow pos={[0, 2.95, 0.5]} size={1.2} color="#FFE7B0" a={0.6} />
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, sunI: 0.6, ambI: 1.0, fog: ['#1A1D40', 8, 22], focus: [0, 0, -1.5], span: 5}} sky={['#2E3770', '#2E3770']} scene={scene} actors={actors}
    between={<BrandVig subject={[W / 2, H * 0.42]} k={0.8} />} />;
};

// =========================================================================================== 8. the 1MDB vault: open, empty, counting what is missing
const counterTex = (v: number) => drawTex(`cnt/${v.toFixed(1)}`, 900, 220, (g, w, h) => {
  g.fillStyle = '#0B0E1C'; g.fillRect(0, 0, w, h); g.strokeStyle = '#2A2E3A'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  const digits = v.toFixed(1); g.textBaseline = 'middle';
  g.font = `110px "${FONT.counter}"`; const dw = g.measureText(digits).width; g.font = `96px "${FONT.label}"`; const sw = g.measureText('$').width, bw = g.measureText(' BILLION').width;
  const total = sw + dw + bw; let x = (w - total) / 2; const y = h / 2 + 4;                                    // centred on the real ink, padding all round (4c.7)
  g.fillStyle = ORANGE; g.shadowColor = ORANGE; g.shadowBlur = 18;
  g.font = `96px "${FONT.label}"`; g.fillText('$', x, y); x += sw; g.font = `110px "${FONT.counter}"`; g.fillText(digits, x, y); x += dw; g.font = `96px "${FONT.label}"`; g.fillText(' BILLION', x, y);
});
const Vault: React.FC<P> = ({t, T}) => {
  const e = T.ev; const plate = useImgTex(paper(T, 'mdb_plate')), flag = useImgTex(paper(T, 'my_flag'));
  const open = eio(prog(t, e.vault_open, e.vault_open + 1.4)); const lt = t - e.lights;
  const lamp = lt < 0 ? 0 : lt < 0.5 ? (Math.sin(lt * 60) > 0 ? 1 : 0.15) : 1;
  const v = 4.5 * eout(prog(t, e.count, e.count_end));
  const cam = K(t, [e.into_vault, [0, 2.6, 7.2], [0, 2.55, 0], 34], [e.vault_open + 0.2, [0, 2.2, 5.4], [0, 2.1, 0], 36],
    [e.count, [0, 1.7, -0.6], [0, 2.1, -8], 46], [e.count_end + 0.6, [0, 1.95, -2.6], [0, 2.7, -8], 40], [T.dur, [0, 2.0, -3.1], [0, 2.75, -8], 38]);
  const shelves: React.ReactNode[] = [];
  for (const s of [-1, 1]) for (let i = 0; i < 5; i++) shelves.push(<Box key={`u${s}${i}`} pos={[s * 3.1, 0, -1.25 - i * 1.6]} size={[1.0, 3.3, 0.06]} r={0.01} color="#5E6678" metal={0.4} />);
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) for (let k = 0; k < 4; k++) shelves.push(<Box key={`${s}${i}${k}`} pos={[s * 3.1, 0.35 + k * 0.85, -2 - i * 1.6]} size={[1.0, 0.05, 1.5]} r={0.01} color="#8A92A4" metal={0.4} />);
  const scene = <>
    <Ground size={[14, 20]} at={[0, -4]} color="#2A2E3A" rough={0.9} />
    {/* the wall with the round door */}
    <mesh position={[0, 2.2, 0]}><shapeGeometry args={[(() => { const s = new THREE.Shape(); s.moveTo(-6, -2.2); s.lineTo(6, -2.2); s.lineTo(6, 2.8); s.lineTo(-6, 2.8); s.closePath();
      const hole = new THREE.Path(); hole.absarc(0, -0.4, 1.55, 0, Math.PI * 2, true); s.holes.push(hole); return s; })()]} /><meshStandardMaterial color="#5E6678" metalness={0.4} roughness={0.6} side={THREE.DoubleSide} /></mesh>
    <mesh position={[0, 1.8, 0.02]}><ringGeometry args={[1.55, 1.85, 64]} /><meshStandardMaterial color="#8A92A4" metalness={0.6} roughness={0.35} /></mesh>
    <group position={[1.55, 1.8, 0.05]} rotation={[0, -open * 1.75, 0]}>
      <group position={[-1.55, 0, 0.18]}>
        <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[1.52, 1.52, 0.36, 64]} /><meshStandardMaterial color="#B9C0CE" metalness={0.55} roughness={0.35} /></mesh>
        <mesh position={[0, 0, 0.19]}><circleGeometry args={[1.25, 64]} /><meshStandardMaterial color="#A3ABBB" metalness={0.5} roughness={0.4} /></mesh>
        {Array.from({length: 4}, (_, k) => <mesh key={k} position={[0, 0, 0.24]} rotation={[0, 0, k * Math.PI / 4 + open * 2]}><boxGeometry args={[1.5, 0.09, 0.08]} /><meshStandardMaterial color="#5E6678" metalness={0.6} /></mesh>)}
        <mesh position={[0, 0, 0.27]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.22, 0.22, 0.1, 32]} /><meshStandardMaterial color="#D9DEE8" metalness={0.7} roughness={0.25} /></mesh>
      </group></group>
    <Pic map={plate} size={[1.5, 0.61]} pos={[0, 4.15, 0.06]} glow={0.25} />
    <Pic map={flag} size={[0.9, 0.45]} pos={[-2.6, 4.0, 0.06]} glow={0.2} />
    {/* inside: an empty vault - dust outlines where the money stood */}
    <Wall pos={[0, 2.5, -9]} size={[8, 5]} top="#3A3F52" bot="#23263A" />
    <Wall pos={[-3.8, 2.5, -4.5]} rot={[0, Math.PI / 2, 0]} size={[9, 5]} top="#353A4C" bot="#1F2234" /><Wall pos={[3.8, 2.5, -4.5]} rot={[0, -Math.PI / 2, 0]} size={[9, 5]} top="#353A4C" bot="#1F2234" />
    {shelves}
    {Array.from({length: 10}, (_, i) => <Box key={i} pos={[(i % 2 ? 1 : -1) * 3.1, 0.4 + (i % 4) * 0.85, -2.2 - Math.floor(i / 2) * 1.4]} size={[0.8, 0.004, 0.5]} r={0} color="#B9B09A" opacity={0.35} />)}
    {[0.3, -0.7, 1.4].map((x, i) => <Box key={i} pos={[x, 0.005, -3 - i * 1.3]} rot={[0, i * 0.8, 0]} size={[0.32, 0.004, 0.14]} r={0} color="#8FBF7A" />)}
    {[-2, -5, -8].map((z) => <group key={z}><Box pos={[0, 4.8, z]} size={[1.6, 0.08, 0.3]} r={0.02} color="#FFFFFF" emissive="#FFF3D0" glow={2.2 * lamp} /><Glow pos={[0, 4.6, z]} size={2.6} color="#FFF3D0" a={0.6 * lamp} />
      <pointLight position={[0, 4.4, z]} intensity={40 * lamp} distance={9} decay={2} color="#FFF3D0" /></group>)}
    <mesh position={[0, 3.2, -8.9]}><planeGeometry args={[3.6, 0.88]} /><meshBasicMaterial map={counterTex(v)} toneMapped={false} /></mesh>
    <Glow pos={[0, 3.2, -8.7]} size={4.5} color="#F35B04" a={0.25 * clamp(prog(t, e.count, e.count + 0.3))} />
    <pointLight position={[-3, 4.5, 4]} intensity={14} distance={12} decay={2} color="#AFC0F4" />
  </>;
  return <World cam={cam} light={{...NIGHT_LIGHT, sunI: 0.4, ambI: 0.75, fog: ['#141828', 10, 30], focus: [0, 0, -3], span: 9}} sky={['#141828', '#141828']} scene={scene}
    between={<BrandVig subject={[W / 2, H * 0.4]} k={0.8} gold={0.05} />} />;
};

// =========================================================================================== the ride: places joined through objects
type Seg = {from: number; to: number; C: React.FC<P>; into?: 'push' | 'dissolve'};
export const JhoLowHook: React.FC<{timing: Timing; audio?: boolean; captions?: boolean}> = ({timing: T, audio = true, captions = true}) => {
  const t = useCurrentFrame() / FPS; const e = T.ev;
  const segs: Seg[] = [
    {from: 0, to: e.thru_doors, C: Carpet},
    {from: e.thru_doors, to: e.thru_window, C: Cinema, into: 'dissolve'},
    {from: e.thru_window, to: e.out_window, C: Booth, into: 'push'},
    {from: e.out_window, to: e.rise + 0.6, C: Manhattan, into: 'push'},
    {from: e.rise + 0.6, to: e.dive + 0.3, C: Globe, into: 'dissolve'},
    {from: e.dive + 0.3, to: e.to_photo, C: KL, into: 'push'},
    {from: e.to_photo, to: e.into_vault, C: Board, into: 'dissolve'},
    {from: e.into_vault, to: T.dur + 1, C: Vault, into: 'dissolve'},
  ];
  const X = 0.22;                                                   // half-length of a through-object hand-over (s)
  const layers: React.ReactNode[] = [];
  segs.forEach((s, i) => {
    const nxt = segs[i + 1]; const showFrom = s.from - (s.into ? X : 0), showTo = nxt ? nxt.from + X : s.to;
    if (t < showFrom || t >= showTo) return;
    let style: React.CSSProperties = {};
    if (nxt && t > nxt.from - X) {                                  // outgoing: keeps pushing in, blurs, fades out
      const u = prog(t, nxt.from - X, nxt.from + X); style = {transform: `scale(${1 + 0.18 * ein(u)})`, filter: `blur(${(nxt.into === 'push' ? 6 : 1.5) * u}px)`, opacity: 1 - smooth(u)};
    }
    if (s.into && t < s.from + X) {                                 // incoming: arrives from slightly closer, sharpens
      const u = prog(t, s.from - X, s.from + X); style = {transform: `scale(${lerp(s.into === 'push' ? 0.9 : 1.04, 1, eout(u))})`, filter: `blur(${(1 - u) * (s.into === 'push' ? 5 : 1)}px)`};
    }
    layers.push(<AbsoluteFill key={i} style={{...style, zIndex: i}}><s.C t={t} T={T} /></AbsoluteFill>);
  });
  const t5 = L(T, 'n005'), t6 = L(T, 'n006'); const tagA = Math.max(t5.t0 + 0.25, e.to_photo + 0.6), tagB = t6.t0 + 0.25;
  return <AbsoluteFill style={{background: NAVY}}>
    {layers}
    <AbsoluteFill style={{zIndex: 100}}>
    {captions ? <Captions t={t} caps={T.caps} /> : null}
    {/* tags only while that person is on screen (A10), one at a time: the Agent's from the wide reveal, the Analyst's on his first line */}
    {T.tags.agent ? <LowerThird t={t} at={tagA} hold={Math.max(0.9, Math.min(3.6, t5.t0 + t5.dur - 0.1 - tagA))} out={0.25} src={T.tags.agent.src} x={80} y={780} /> : null}
    {T.tags.analyst ? <LowerThird t={t} at={tagB} hold={Math.max(0.8, t6.t0 + t6.dur + 0.2 - tagB)} out={0.25} src={T.tags.analyst.src} x={80} y={780} /> : null}
    </AbsoluteFill>
    {audio ? <Audio src={staticFile(`${base(T)}/mix.wav`)} /> : null}
    {T.estimate ? <div style={{position: 'absolute', right: 24, top: 18, fontFamily: FONT.label, fontSize: 26, color: '#FFFFFF88'}}>ESTIMATED TIMING</div> : null}
  </AbsoluteFill>;
};

/* "How Elon Musk Became the First Trillionaire" - places + 3D props, step 2c (5 Dec 2026). Researched checklists first (CLAUDE.md 3f), grounded
 * (nothing floats, furniture complete).
 *  FARM        Saskatchewan prairie: flat gold wheat, huge sky, red barn with white trim, silver grain bin, tractor, fence posts, gravel road, farmhouse
 *  MILL        open-sided sawmill shed, log pile, conveyor + circular saw, stacked planks, sawdust, hard-hat peg
 *  DORM        cinder-block walls, single bed + blanket, desk + chair + lamp + books, window, poster, mini-fridge, duffel, door
 *  ZIP2        tiny rented office: 2 desks, beige CRT monitors + keyboards, chairs, a COUCH with pillow + blanket in the corner, blinds, wall map,
 *              pizza box, bin, whiteboard, towel on a chair (showers at the Y), ZIP2 sign
 *  LAUNCH PAD  Pacific atoll (Omelek, 2006-08): sand, palms, ocean to the horizon, concrete pad + steel launcher, small white rocket, hangar,
 *              antenna mast, scorch marks, a tally board 0 FOR 3
 *  TESLA SHOP  2008 workshop: concrete floor, roadster body on stands, workbench + tools, parts shelves, roll-up door, TV with a falling chart,
 *              Christmas lights, calendar DEC 2008
 *  NASA OFFICE desk + nameplate, desk phone, US + NASA flags, space-station model, meatball poster, bookshelf, window to a city, mug
 *  SHAREHOLDER hall: rows of chairs, aisle, stage with a big screen (FOR / AGAINST), podium, banner, mic stands, voting cards
 *  NASDAQ      Times Square tower: curved blue LED screen (SPCX), ticker band, street, crosswalk, billboards, crowd silhouettes */
import React from 'react';
import {staticFile, useCurrentFrame} from 'remotion';
import * as THREE from 'three';
import {World, cam3At, Cam3Key, V3, FPS, W, H, Actor3} from '../World3D';
import {BrandVig, Glow, drawTex, FONT, GOLD, ORANGE, seeded} from '../kit3d';
import {Wall, Box, Cyl, Ball, Ground, Silhouette, Tower, Skyline} from '../places';
import {eio, clamp, lerp} from '../math';

const DAY = {sun: [-5, 8, 6] as V3, sunColor: '#FFF4DE', sunI: 2.2, sky: '#CFE6FF', bounce: '#B8A88E', ambI: 1.2};
const IN = {sun: [-3, 7, 5] as V3, sunColor: '#FFF1D8', sunI: 1.0, sky: '#F4EEE0', bounce: '#B8A88E', ambI: 1.1};
const NIGHT = {sun: [-3, 6, 5] as V3, sunColor: '#9FB2F0', sunI: 0.8, sky: '#5A68B0', bounce: '#2A2350', ambI: 0.95};
const K = (t: number, ks: [number, V3, V3, number][]) => cam3At(t, ks.map(([a, p, l, f]) => [a, {pos: p, look: l, fov: f}] as Cam3Key), eio);
const spr = (n: string, at: V3, h = 1.75): Actor3 => ({at, src: staticFile(`elon-trillionaire/preview/${n}.png`), heightM: h, figPx: 942, imgW: 1300, imgH: 1150, footX: 650, footY: 1100, key: n});
const label = (txt: string, w: number, h: number, bg: string, fg: string, px = 100) => drawTex(`lbl/${txt}/${bg}`, 600, Math.round(600 * h / w), (g, W_, H_) => { g.fillStyle = bg; g.fillRect(0, 0, W_, H_); g.font = `${px}px "${FONT.label}"`; g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, W_ / 2, H_ / 2 + 4); });
const Sign3: React.FC<{pos: V3; size: [number, number]; txt: string; bg?: string; fg?: string; rot?: V3; px?: number}> = ({pos, size, txt, bg = '#14213D', fg = GOLD, rot = [0, 0, 0], px = 100}) =>
  <mesh position={pos} rotation={rot}><planeGeometry args={size} /><meshBasicMaterial toneMapped={false} side={THREE.DoubleSide} map={label(txt, size[0], size[1], bg, fg, px)} /></mesh>;

// ================================================================ 3D PROPS (grounded: everything rests on y = 0 or on a visible surface)
export const CashCart: React.FC<{pos: V3; rot?: number; load?: number}> = ({pos, rot = 0, load = 3}) => <group position={pos} rotation={[0, rot, 0]}>
  <Box pos={[0, 0.22, 0]} size={[1.1, 0.08, 0.65]} r={0.02} color="#6A6F7C" metal={0.4} />
  {[[-0.45, -0.25], [0.45, -0.25], [-0.45, 0.25], [0.45, 0.25]].map(([x, z], i) => <Cyl key={i} pos={[x, 0.09, z]} rot={[Math.PI / 2, 0, 0]} r={0.09} h={0.06} color="#1A1A1E" />)}
  <Box pos={[-0.52, 0.3, 0]} size={[0.04, 0.8, 0.65]} r={0.01} color="#6A6F7C" metal={0.4} />
  {Array.from({length: load}, (_, i) => <group key={i}><Box pos={[-0.15 + (i % 2) * 0.4, 0.3 + Math.floor(i / 2) * 0.22, 0]} size={[0.36, 0.2, 0.5]} r={0.01} color="#9CC48A" /><Box pos={[-0.15 + (i % 2) * 0.4, 0.3 + Math.floor(i / 2) * 0.22, 0]} size={[0.08, 0.205, 0.505]} r={0} color={GOLD} /></group>)}
</group>;
export const Rocket: React.FC<{pos: V3; h?: number}> = ({pos, h = 6}) => <group position={pos}>
  <Cyl pos={[0, 0, 0]} r={0.32} h={h * 0.62} color="#F4F4F2" rough={0.4} /><Cyl pos={[0, h * 0.62, 0]} r={0.32} h={h * 0.07} color="#1A1A1E" />
  <Cyl pos={[0, h * 0.69, 0]} r={0.32} h={h * 0.2} color="#F4F4F2" rough={0.4} /><Cyl pos={[0, h * 0.89, 0]} r={0.32} rTop={0.04} h={h * 0.16} color="#F4F4F2" />
  {[0, 1, 2, 3].map((k) => <Box key={k} pos={[Math.cos(k * Math.PI / 2) * 0.38, 0, Math.sin(k * Math.PI / 2) * 0.38]} rot={[0, -k * Math.PI / 2, 0]} size={[0.04, 0.8, 0.3]} r={0} color="#C9CED8" />)}
  <Box pos={[0.18, h * 0.3, 0.3]} size={[0.5, 0.12, 0.01]} r={0} color="#1A1A1E" />
</group>;
export const Roadster: React.FC<{pos: V3; rot?: number; col?: string; chassis?: boolean}> = ({pos, rot = 0, col = '#C0392B', chassis = false}) => <group position={pos} rotation={[0, rot, 0]}>
  <Box pos={[0, 0.2, 0]} size={[3.9, 0.42, 1.65]} r={0.2} color={col} rough={0.3} /><Box pos={[-0.35, 0.5, 0]} size={[1.7, 0.34, 1.45]} r={0.16} color={col} rough={0.3} />
  {!chassis && <><Box pos={[-0.1, 0.6, 0]} size={[1.2, 0.26, 1.5]} r={0.1} color="#1F2A44" rough={0.1} /><Box pos={[-0.5, 0.84, 0]} size={[0.9, 0.06, 1.3]} r={0.03} color={col} /><Box pos={[-1.75, 0.5, 0]} size={[0.12, 0.2, 1.3]} r={0.03} color={col} /></>}
  {[[-1.2, -0.75], [1.2, -0.75], [-1.2, 0.75], [1.2, 0.75]].map(([x, z], i) => <Cyl key={i} pos={[x, 0.3, z]} rot={[Math.PI / 2, 0, 0]} r={0.3} h={0.22} color="#151518" />)}
  <Ball pos={[1.85, 0.28, 0.5]} r={0.1} color="#FFF3D0" emissive="#FFF3D0" glow={1} cast={false} /><Ball pos={[1.85, 0.28, -0.5]} r={0.1} color="#FFF3D0" emissive="#FFF3D0" glow={1} cast={false} />
</group>;
export const Plate: React.FC<{pos: V3; txt: string; full?: boolean}> = ({pos, txt, full = true}) => <group position={pos}>
  <Cyl pos={[0, 0, 0]} r={0.55} rTop={0.62} h={0.05} color="#F4F4F2" rough={0.3} />
  <mesh position={[0, 0.056, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.45, 48]} /><meshBasicMaterial toneMapped={false} map={drawTex('plate' + txt + full, 256, 256, (g, w, h) => { g.fillStyle = '#F4F4F2'; g.fillRect(0, 0, w, h); if (full) { g.fillStyle = '#0B1230'; g.beginPath(); g.arc(128, 128, 120, 0, 7); g.fill(); g.font = `70px "${FONT.title}"`; g.fillStyle = ORANGE; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 128, 134); } })} /></mesh>
  <Box pos={[-0.85, 0, 0]} size={[0.06, 0.02, 0.5]} r={0.01} color="#C9CED8" metal={0.6} /><Box pos={[0.85, 0, 0]} size={[0.06, 0.02, 0.5]} r={0.01} color="#C9CED8" metal={0.6} />
</group>;

// ================================================================ PLACES
const WheatField: React.FC<{z0: number; z1: number}> = ({z0, z1}) => <>
  <Ground size={[90, z1 - z0]} at={[0, (z0 + z1) / 2]} color="#D8B65A" rough={1} map={drawTex('wheat', 256, 256, (g) => { g.fillStyle = '#E6C766'; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 1400; i++) { g.strokeStyle = seeded(i) < 0.5 ? '#C9A24A' : '#F0D488'; g.lineWidth = 2; const x = seeded(i + 1) * 256, y = seeded(i + 2) * 256; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 2, y - 10); g.stroke(); } })} />
</>;
export const Farm: React.FC = () => <>
  <WheatField z0={-60} z1={14} />
  <Ground size={[90, 6]} at={[0, 8]} y={0.01} color="#A89C86" rough={1} />
  {/* barn: red, white trim, gambrel-ish roof, big X-door, hayloft door */}
  <group position={[-9, 0, -16]}><Box pos={[0, 0, 0]} size={[9, 5.2, 7]} r={0.05} color="#A8312A" /><mesh position={[0, 5.2, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[3.5, 3.5, 7.2]} /><meshStandardMaterial color="#8C8E94" roughness={0.7} /></mesh>
    <Box pos={[0, 0, 3.52]} size={[3.2, 3.6, 0.1]} r={0} color="#F4F4F0" /><Box pos={[0, 0.1, 3.58]} size={[2.9, 3.4, 0.05]} r={0} color="#A8312A" />
    <mesh position={[0, 1.9, 3.64]} rotation={[0, 0, Math.PI / 4.6]}><boxGeometry args={[4.2, 0.18, 0.04]} /><meshStandardMaterial color="#F4F4F0" /></mesh><mesh position={[0, 1.9, 3.64]} rotation={[0, 0, -Math.PI / 4.6]}><boxGeometry args={[4.2, 0.18, 0.04]} /><meshStandardMaterial color="#F4F4F0" /></mesh>
    <Box pos={[0, 4.4, 3.55]} size={[1.2, 1.3, 0.08]} r={0} color="#F4F4F0" /><Box pos={[0, 4.5, 3.6]} size={[1.0, 1.0, 0.05]} r={0} color="#3A2A22" /></group>
  {/* grain bin, tractor, fence, farmhouse, mailbox */}
  <Cyl pos={[1.5, 0, -17]} r={1.6} h={3.4} color="#C9CED8" metal={0.5} rough={0.4} /><Cyl pos={[1.5, 3.4, -17]} r={1.6} rTop={0.2} h={1.1} color="#B9BEC8" metal={0.5} />
  <group position={[6, 0, -4]} rotation={[0, 0.4, 0]}><Box pos={[0, 0.5, 0]} size={[2.3, 0.7, 1.2]} r={0.1} color="#2E7A3A" /><Box pos={[-0.3, 1.2, 0]} size={[0.9, 0.9, 0.9]} r={0.06} color="#2E7A3A" /><Box pos={[-0.3, 1.25, 0]} size={[0.7, 0.55, 0.92]} r={0.04} color="#BFD8EC" />
    {[[0.7, 0.45], [-0.8, 0.5]].map(([x, r_], i) => [0.7, -0.7].map((z) => <Cyl key={`${i}${z}`} pos={[x, r_, z]} rot={[Math.PI / 2, 0, 0]} r={r_} h={0.25} color="#151518" />))}</group>
  {Array.from({length: 14}, (_, i) => <group key={i}><Cyl pos={[-30 + i * 4.6, 0, 3.2]} r={0.06} h={1.1} color="#6A4A2E" /></group>)}
  <Box pos={[0, 0.85, 3.2]} size={[64, 0.03, 0.03]} r={0} color="#3A3A3A" /><Box pos={[0, 0.5, 3.2]} size={[64, 0.03, 0.03]} r={0} color="#3A3A3A" />
  <group position={[13, 0, -14]}><Box pos={[0, 0, 0]} size={[5, 2.6, 4]} r={0.04} color="#E8E2D0" /><mesh position={[0, 2.6, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[2.4, 2.4, 4.1]} /><meshStandardMaterial color="#6A5A4A" roughness={0.8} /></mesh>
    <Box pos={[0, 0, 2.02]} size={[0.9, 1.9, 0.06]} r={0} color="#6A4A2E" /><Box pos={[-1.5, 1.0, 2.02]} size={[0.8, 0.8, 0.05]} r={0} color="#BFD8EC" /><Box pos={[1.5, 1.0, 2.02]} size={[0.8, 0.8, 0.05]} r={0} color="#BFD8EC" /></group>
  <Cyl pos={[-3.5, 0, 6.8]} r={0.05} h={1.0} color="#3A3A3A" /><Box pos={[-3.5, 1.0, 6.8]} size={[0.5, 0.3, 0.26]} r={0.05} color="#B8B8BC" />
</>;
export const Sawmill: React.FC<{t: number}> = ({t}) => <>
  <Ground size={[40, 30]} at={[0, -6]} color="#B89C6C" rough={1} map={drawTex('sawdust', 128, 128, (g, w, h) => { g.fillStyle = '#C8AC7C'; g.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { g.fillStyle = seeded(i) < 0.5 ? '#B89462' : '#D8BE90'; g.fillRect(seeded(i + 1) * w, seeded(i + 2) * h, 3, 2); } })} />
  <Wall pos={[0, 3, -12]} size={[22, 6]} top="#C9B58A" bot="#A8946A" />
  <Box pos={[0, 5.9, -6]} size={[22, 0.3, 14]} r={0.02} color="#B9BEC9" />
  {[-10, -3.5, 3.5, 10].map((x) => <Cyl key={x} pos={[x, 0, -2]} r={0.2} h={5.9} color="#6A4A2E" />)}
  {/* log pile: 3 layers of logs lying along x */}
  {[0, 1, 2].map((row) => Array.from({length: 5 - row}, (_, i) => <Cyl key={`${row}${i}`} pos={[-9 + row * 0.5 + i * 1.0, 0.45 + row * 0.8, -9.5]} rot={[0, 0, Math.PI / 2]} r={0.45} h={3.6} color={i % 2 ? '#7A5230' : '#8A6038'} rough={1} />))}
  {/* conveyor with a circular saw + planks coming off it */}
  <Box pos={[1, 0, -5]} size={[9, 0.8, 1.2]} r={0.04} color="#7A8294" metal={0.3} /><Box pos={[1, 0.8, -5]} size={[9, 0.08, 1.0]} r={0.01} color="#C9A66A" />
  <group position={[0, 0.9, -5]}><Cyl pos={[0, 0.9, 0]} rot={[0, 0, Math.PI / 2]} r={0.9} h={0.06} color="#E2E6EE" metal={0.7} /><Box pos={[0, 0, 0]} size={[0.6, 1.6, 0.3]} r={0.02} color="#C0392B" /></group>
  {[3, 4, 5, 6].map((x, i) => <Box key={x} pos={[x - 0.5, 0.9, -5]} size={[1.2, 0.08, 0.28]} r={0.01} color="#D8B878" />)}
  {[[-6, -4], [-6, -2.6]].map(([x, z], i) => Array.from({length: 7}, (_, k) => <Box key={`${i}${k}`} pos={[x, 0.1 + k * 0.16, z]} size={[3.2, 0.14, 0.9]} r={0.01} color={k % 2 ? '#D8B878' : '#CFAE70'} />))}
  {[[7, 0.3], [8.2, 0.2], [5.5, 0.15]].map(([x, s], i) => <Ball key={i} pos={[x + 3, 0.2, -3]} r={0.9 * (1 + s)} scale={[1.4, 0.45, 1]} color="#D2B882" rough={1} />)}
  <Box pos={[9.7, 2.6, -2.1]} size={[0.06, 0.06, 0.4]} r={0} color="#3A3E4A" /><Ball pos={[9.7, 2.5, -2.1]} r={0.2} scale={[1, 0.6, 1]} color="#F2C230" />
  <pointLight position={[0, 4.2, -4]} intensity={55} distance={20} decay={2} color="#FFE9B8" /><pointLight position={[2, 3, 3]} intensity={30} distance={12} decay={2} color="#FFF3DC" />
</>;
export const Dorm: React.FC = () => <>
  <Ground size={[8, 8]} color="#9E8C70" rough={0.9} /><Wall pos={[0, 1.4, -3]} size={[8, 2.8]} top="#E4E0D4" bot="#CFCABB" /><Wall pos={[-3, 1.4, 0]} rot={[0, Math.PI / 2, 0]} size={[6, 2.8]} top="#DCD8CA" bot="#C8C3B2" />
  <Box pos={[0, 1.4, -2.98]} size={[8, 0.02, 0.01]} r={0} color="#B8B2A0" /><Box pos={[0, 0.7, -2.98]} size={[8, 0.02, 0.01]} r={0} color="#B8B2A0" />
  <Box pos={[-1.8, 0, -1.7]} size={[1.0, 0.45, 2.0]} r={0.04} color="#5A6A8A" /><Box pos={[-1.8, 0.45, -1.7]} size={[0.96, 0.14, 1.96]} r={0.05} color="#9AA6C0" /><Box pos={[-1.8, 0.59, -2.45]} size={[0.5, 0.12, 0.3]} r={0.05} color="#F4F4F2" />
  <Box pos={[1.6, 0, -2.5]} size={[1.6, 0.74, 0.7]} r={0.03} color="#8A6A44" /><Box pos={[1.6, 0, -1.7]} size={[0.5, 0.45, 0.5]} r={0.04} color="#4A4E5A" /><Box pos={[1.6, 0.45, -1.5]} size={[0.5, 0.45, 0.05]} r={0.03} color="#4A4E5A" />
  {[0, 1, 2, 3].map((i) => <Box key={i} pos={[1.1 + i * 0.14, 0.74, -2.5]} size={[0.12, 0.3 + (i % 2) * 0.06, 0.2]} r={0.01} color={['#2E5A8A', '#8A3E2E', '#3E7A45', '#C9A24A'][i]} />)}
  <Box pos={[2.0, 0.74, -2.4]} size={[0.5, 0.03, 0.34]} r={0.005} color="#F4EFE2" /><Cyl pos={[2.2, 0.74, -2.7]} r={0.07} h={0.02} color="#2A2E3A" /><Cyl pos={[2.2, 0.76, -2.7]} r={0.012} h={0.36} color="#2A2E3A" /><Ball pos={[2.15, 1.14, -2.65]} r={0.07} color="#FFE7B0" emissive="#FFC060" glow={2} cast={false} />
  <Box pos={[2.7, 0, -2.3]} size={[0.5, 0.85, 0.5]} r={0.03} color="#E8E8EC" /><Box pos={[2.7, 0.55, -2.04]} size={[0.02, 0.3, 0.03]} r={0} color="#8A92A4" />
  <Box pos={[-2.3, 0, -0.1]} size={[0.8, 0.4, 0.5]} r={0.1} color="#3E5A3E" /><Box pos={[-0.2, 1.6, -2.97]} size={[1.4, 1.1, 0.04]} r={0} color="#BFD8EC" emissive="#FFFFFF" glow={0.3} />
  <Sign3 pos={[-1.0, 1.9, -2.96]} size={[0.6, 0.85]} txt="PHYSICS" bg="#1B2A55" fg="#F4EFE2" px={90} /><Sign3 pos={[0.9, 2.15, -2.96]} size={[1.3, 0.5]} txt="PENN" bg="#011F5B" fg="#FFFFFF" px={150} /><Box pos={[0.9, 1.86, -2.965]} size={[1.3, 0.06, 0.01]} r={0} color="#990000" /><Box pos={[2.96, 0, 0.4]} size={[0.05, 2.0, 0.9]} r={0.02} color="#7A5A3A" />
</>;
export const Zip2Office: React.FC = () => <>
  <Ground size={[9, 9]} color="#7A7A80" rough={1} /><Wall pos={[0, 1.5, -3.4]} size={[9, 3]} top="#E2DED2" bot="#CDC8B8" /><Wall pos={[-3.6, 1.5, 0]} rot={[0, Math.PI / 2, 0]} size={[7, 3]} top="#DAD6C8" bot="#C6C1B0" />
  {/* two desks with beige CRT monitors, keyboards, chairs */}
  {[-0.4, 2.0].map((x, i) => <group key={x}><Box pos={[x, 0, -2.6]} size={[1.7, 0.74, 0.8]} r={0.02} color="#8A6A44" />
    <Box pos={[x, 0.74, -2.7]} size={[0.55, 0.42, 0.5]} r={0.04} color="#D9D2BE" /><Box pos={[x, 0.78, -2.43]} size={[0.44, 0.32, 0.03]} r={0.01} color="#1E2A3A" emissive="#4A9ACF" glow={0.5} /><Box pos={[x, 0.74, -2.2]} size={[0.5, 0.03, 0.18]} r={0.01} color="#D9D2BE" />
    <Box pos={[x, 0, -1.8]} size={[0.5, 0.45, 0.5]} r={0.05} color="#3E4658" /><Box pos={[x, 0.45, -1.58]} size={[0.5, 0.5, 0.06]} r={0.03} color="#3E4658" /></group>)}
  <Box pos={[1.15, 0.74, -2.6]} size={[0.3, 0.06, 0.3]} r={0.01} color="#D8A860" /><Box pos={[1.15, 0.8, -2.6]} size={[0.28, 0.02, 0.28]} r={0} color="#C0392B" />
  {/* the couch he sleeps on: seat, back, arms, pillow, blanket */}
  <Box pos={[-2.6, 0, -1.2]} size={[1.0, 0.45, 2.0]} r={0.06} color="#5A6E5A" /><Box pos={[-3.05, 0.45, -1.2]} size={[0.2, 0.55, 2.0]} r={0.06} color="#5A6E5A" /><Box pos={[-2.6, 0, -2.25]} size={[1.0, 0.65, 0.18]} r={0.05} color="#4E6150" /><Box pos={[-2.6, 0, -0.15]} size={[1.0, 0.65, 0.18]} r={0.05} color="#4E6150" />
  <Box pos={[-2.5, 0.45, -1.9]} size={[0.5, 0.14, 0.3]} r={0.06} color="#F4F4F2" /><Box pos={[-2.45, 0.45, -1.0]} size={[0.8, 0.07, 1.0]} r={0.03} color="#A8694A" />
  <Box pos={[3.0, 0, -1.2]} size={[0.55, 0.45, 0.55]} r={0.04} color="#3E4658" /><Box pos={[3.0, 0.45, -1.25]} size={[0.5, 0.05, 0.3]} r={0.01} color="#F4F4F2" />{/* towel on the chair seat */}
  <Box pos={[2.6, 0.74, -2.4]} size={[0.4, 0.05, 0.4]} r={0.01} color="#C0813A" /><Cyl pos={[3.1, 0, -2.7]} r={0.17} rTop={0.2} h={0.4} color="#6A6F7C" />
  <Box pos={[-0.2, 1.6, -3.37]} size={[1.4, 1.1, 0.04]} r={0} color="#BFD8EC" emissive="#FFFFFF" glow={0.3} />{Array.from({length: 8}, (_, i) => <Box key={i} pos={[-0.2, 1.1 + i * 0.14, -3.33]} size={[1.42, 0.035, 0.02]} r={0} color="#E6E2D6" />)}
  <Box pos={[1.8, 1.7, -3.37]} size={[1.5, 1.0, 0.04]} r={0} color="#F4F4F2" /><Sign3 pos={[-1.6, 2.4, -3.36]} size={[1.2, 0.5]} txt="ZIP2" bg="#0B1230" fg={GOLD} px={110} />
  <mesh position={[1.8, 1.7, -3.34]}><planeGeometry args={[1.4, 0.9]} /><meshBasicMaterial toneMapped={false} map={drawTex('zmap', 280, 180, (g, w, h) => { g.fillStyle = '#F4F4F2'; g.fillRect(0, 0, w, h); g.strokeStyle = '#9FB2D8'; g.lineWidth = 6; g.beginPath(); g.moveTo(20, 140); g.lineTo(120, 60); g.lineTo(260, 110); g.stroke(); g.fillStyle = '#E63946'; g.beginPath(); g.arc(120, 60, 10, 0, 7); g.fill(); g.font = `26px "${FONT.label}"`; g.fillStyle = '#1B2340'; g.fillText('MAIN ST', 150, 50); })} /></mesh>
  {Array.from({length: 6}, (_, i) => <Cyl key={i} pos={[-1.2 + i * 0.5, 0.008, -2.0]} rot={[0, 0, Math.PI / 2]} r={0.012} h={0.8} color="#1E1E22" />)}
  <pointLight position={[0, 2.8, -1]} intensity={14} distance={9} decay={2} color="#FFF3DC" />
</>;
export const LaunchPad: React.FC<{t: number; fire?: boolean; rocket?: boolean; tally?: string}> = ({t, fire = false, rocket = true, tally = '0 FOR 3'}) => <>
  <mesh position={[0, -0.02, -40]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[220, 160]} /><meshStandardMaterial color="#2FA3C8" roughness={0.25} metalness={0.1} /></mesh>
  <mesh position={[0, 0.01, -2]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[17, 48]} /><meshStandardMaterial color="#E8D8A8" roughness={1} /></mesh>
  <mesh position={[0, 0.02, -2]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[16, 17.6, 48]} /><meshStandardMaterial color="#F4F0DC" roughness={1} /></mesh>
  <Box pos={[0, 0, -5]} size={[8, 0.25, 8]} r={0.03} color="#9A9A9E" /><mesh position={[0, 0.27, -5]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[1.6, 32]} /><meshBasicMaterial color="#2A2A2E" /></mesh>
  {[[-2.6, -2.6], [2.6, -2.6], [-2.6, 2.6], [2.6, 2.6]].map(([x, z], i) => <Box key={i} pos={[x * 0.9, 0.25, -5 + z * 0.9]} size={[0.2, 3.2, 0.2]} r={0.01} color="#C0392B" />)}
  {rocket && <Rocket pos={[0, 0.25, -5]} h={6.5} />}
  {fire && <><Glow pos={[0, 0.5, -5]} size={9} color="#FFB347" a={0.9} /><Cyl pos={[0, 0.25, -5]} r={0.25} rTop={0.7} h={-1.2} color="#FFD58A" emissive="#FF9A2E" glow={1.5} cast={false} /></>}
  {/* hangar, antenna mast, tally board on posts, palms, tool shed */}
  <group position={[-9, 0, -8]}><Box pos={[0, 0, 0]} size={[6, 3.4, 4]} r={0.05} color="#D8D8DC" /><mesh position={[0, 3.4, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[2.1, 2.1, 4.1]} /><meshStandardMaterial color="#C9CED8" metalness={0.3} roughness={0.5} /></mesh><Box pos={[0, 0, 2.02]} size={[3.2, 2.8, 0.08]} r={0} color="#5E6678" /></group>
  <Cyl pos={[10, 0, -6]} r={0.08} h={9} color="#C9CED8" metal={0.6} />{[2, 4.5, 7].map((y) => <Box key={y} pos={[10, y, -6]} size={[1.2 - y * 0.08, 0.05, 0.05]} r={0} color="#C9CED8" />)}<Ball pos={[10, 9.1, -6]} r={0.12} color="#E63946" emissive="#E63946" glow={1.5} cast={false} />
  {tally && <><Cyl pos={[2.6, 0, 3.4]} r={0.05} h={1.5} color="#6A4A2E" /><Cyl pos={[4.8, 0, 3.4]} r={0.05} h={1.5} color="#6A4A2E" /><Sign3 pos={[3.7, 1.25, 3.4]} size={[2.4, 0.9]} txt={tally} bg="#F4EFE2" fg="#C0392B" px={150} /></>}
  {[[-12, 2, 1], [12, -3, 2], [-6, 4, 3], [14, 3, 5]].map(([x, z, sd], i) => <group key={i} position={[x, 0, z]}><Cyl pos={[0, 0, 0]} r={0.2} rTop={0.12} h={4.4} color="#7A5A3A" rot={[0, 0, (i % 2 ? 0.1 : -0.1)]} />{[0, 1, 2, 3, 4, 5].map((k) => <Box key={k} pos={[Math.cos(k * 1.05) * 1.2, 4.4 - Math.abs(Math.sin(k * 1.05)) * 0.2, Math.sin(k * 1.05) * 1.2]} rot={[0, -k * 1.05, 0.5]} size={[2.2, 0.06, 0.4]} r={0} color="#3E7A45" />)}</group>)}
  <Box pos={[3.4, 0.25, -2.8]} size={[2.2, 0.01, 1.4]} r={0} color="#3A3A3E" opacity={0.6} />
</>;
export const TeslaShop: React.FC = () => <>
  <Ground size={[22, 18]} at={[0, -3]} color="#8C8E94" rough={0.6} /><Wall pos={[0, 3, -9]} size={[22, 6]} top="#9A9CA4" bot="#7A7C84" /><Wall pos={[-9, 3, -2]} rot={[0, Math.PI / 2, 0]} size={[14, 6]} top="#8E9098" bot="#74767E" />
  <Box pos={[0, 5.9, -2]} size={[22, 0.2, 18]} r={0} color="#6A6C74" />{[-6, 0, 6].map((x) => <group key={x}><Box pos={[x, 5.3, -3]} size={[3.4, 0.12, 0.3]} r={0.02} color="#F4F4F2" emissive="#FFF3D0" glow={1.4} cast={false} /><Glow pos={[x, 5.1, -3]} size={4} color="#FFF3D0" a={0.4} /></group>)}
  {/* roadster body on two stands in the middle + chassis behind it */}
  <Roadster pos={[1.5, 0, -3]} rot={0.25} /><Box pos={[-0.4, 0, -1.2]} size={[0.5, 0.6, 0.5]} r={0.03} color="#C0392B" /><Box pos={[-0.4, 0.6, -1.2]} size={[0.56, 0.06, 0.56]} r={0.01} color="#6E4A30" />
  <Roadster pos={[-5.2, 0, -5.5]} rot={-0.4} col="#8A8E98" chassis />
  {/* workbench + tools on a pegboard, parts shelving, roll-up door, TV with a falling chart, Christmas lights, calendar */}
  <Box pos={[-7.5, 0, -2.2]} size={[0.9, 0.95, 3.2]} r={0.02} color="#6E4A30" /><Box pos={[-7.5, 0.95, -2.2]} size={[1.0, 0.06, 3.3]} r={0.01} color="#3E2717" /><Box pos={[-7.9, 1.8, -2.2]} size={[0.06, 1.3, 3.0]} r={0} color="#C9A06A" />
  {[0, 1, 2, 3].map((i) => <Box key={i} pos={[-7.82, 1.5 + (i % 2) * 0.5, -3.1 + i * 0.6]} size={[0.04, 0.4, 0.06]} r={0} color={['#C9CED8', '#C0392B', '#2E5A8A', '#C9CED8'][i]} />)}
  {[0.5, 1.2, 1.9].map((y) => <Box key={y} pos={[6.5, y, -8.4]} size={[3.6, 0.05, 0.7]} r={0} color="#5E6678" />)}{[0, 1, 2, 3].map((k) => <Box key={k} pos={[5.4 + k * 0.7, 0.55, -8.4]} size={[0.5, 0.4, 0.5]} r={0.02} color={['#C9A24A', '#8A3E2E', '#2E5A8A', '#5E6678'][k]} />)}
  <Box pos={[-2.5, 0, -8.9]} size={[4.0, 3.2, 0.12]} r={0} color="#C9CED8" metal={0.4} />{Array.from({length: 10}, (_, i) => <Box key={i} pos={[-2.5, 0.2 + i * 0.3, -8.82]} size={[3.9, 0.025, 0.02]} r={0} color="#8A92A4" />)}
  <Box pos={[3.5, 3.2, -8.9]} size={[2.0, 1.3, 0.2]} r={0.03} color="#1A1A1E" /><mesh position={[3.5, 3.2, -8.79]}><planeGeometry args={[1.8, 1.1]} /><meshBasicMaterial toneMapped={false} map={drawTex('tvchart', 360, 220, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.strokeStyle = '#F35B04'; g.lineWidth = 8; g.beginPath(); g.moveTo(20, 40); g.lineTo(120, 90); g.lineTo(200, 70); g.lineTo(340, 190); g.stroke(); g.font = `34px "${FONT.label}"`; g.fillStyle = '#F4EFE2'; g.fillText('MARKETS  -', 20, 30); })} /></mesh>
  {Array.from({length: 22}, (_, i) => <Ball key={i} pos={[-9 + i * 0.85, 5.0 - Math.abs(Math.sin(i * 0.9)) * 0.25, -8.8]} r={0.07} color={['#E63946', '#FFD58A', '#9CC48A', '#9FB2F0'][i % 4]} emissive={['#E63946', '#FFD58A', '#9CC48A', '#9FB2F0'][i % 4]} glow={1.2} cast={false} />)}
  <mesh position={[-4.6, 2.6, -8.82]}><planeGeometry args={[0.6, 0.7]} /><meshBasicMaterial toneMapped={false} map={drawTex('cal08', 180, 210, (g, w, h) => { g.fillStyle = '#FFFFFF'; g.fillRect(0, 0, w, h); g.fillStyle = '#E0592A'; g.fillRect(0, 0, w, 60); g.font = `46px "${FONT.title}"`; g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.fillText('DEC', w / 2, 46); g.font = `50px "${FONT.label}"`; g.fillStyle = '#1B2340'; g.fillText('2008', w / 2, 130); })} /></mesh>
  <pointLight position={[0, 5, -3]} intensity={140} distance={24} decay={2} color="#FFE9C8" /><pointLight position={[3, 3, 3]} intensity={60} distance={16} decay={2} color="#FFE9C8" />
</>;
export const NasaOffice: React.FC = () => <>
  <Ground size={[9, 9]} color="#6A5A4A" rough={0.8} /><Ground size={[4, 3.4]} at={[0, -0.4]} y={0.01} color="#2E3A5A" rough={1} />
  <Wall pos={[0, 1.8, -3.2]} size={[9, 3.6]} top="#E4E4EA" bot="#CBCBD4" /><Wall pos={[-3.5, 1.8, 0]} rot={[0, Math.PI / 2, 0]} size={[7, 3.6]} top="#DCDCE4" bot="#C4C4CE" />
  {/* chair behind the desk (the official sits in it) */}
  <Box pos={[0, 0, -2.5]} size={[0.6, 0.5, 0.6]} r={0.05} color="#1F2E55" /><Box pos={[0, 0.5, -2.8]} size={[0.6, 0.7, 0.08]} r={0.04} color="#1F2E55" />
  {/* flags on poles: US + NASA blue */}
  {[[-1.8, 'us'], [1.9, 'nasa']].map(([x, c], i) => <group key={i}><Cyl pos={[x as number, 0, -3.0]} r={0.025} h={2.6} color="#C9A24A" metal={0.6} /><mesh position={[(x as number) + 0.32, 1.95, -3.0]}><planeGeometry args={[0.64, 0.9]} /><meshBasicMaterial toneMapped={false} side={THREE.DoubleSide} map={drawTex('flag' + c, 160, 220, (g, w, h) => { if (c === 'us') { for (let k = 0; k < 13; k++) { g.fillStyle = k % 2 ? '#FFFFFF' : '#B22234'; g.fillRect(0, k * h / 13, w, h / 13 + 1); } g.fillStyle = '#3C3B6E'; g.fillRect(0, 0, w * 0.45, h * 7 / 13); g.fillStyle = '#FFF'; for (let a = 0; a < 4; a++) for (let b = 0; b < 3; b++) g.fillRect(8 + b * 22, 8 + a * 22, 4, 4); } else { g.fillStyle = '#0B3D91'; g.fillRect(0, 0, w, h); g.font = `44px "${FONT.title}"`; g.fillStyle = '#FFF'; g.textAlign = 'center'; g.fillText('NASA', w / 2, h / 2 + 12); } })} /></mesh></group>)}
  {/* space-station model on the bookshelf, meatball poster, window to a city, framed Earth photo */}
  <Box pos={[2.9, 0, -2.0]} size={[0.5, 1.9, 1.8]} r={0.02} color="#6A4A2E" />{[0.4, 0.95, 1.5].map((y, r) => Array.from({length: 8}, (_, i) => <Box key={`${r}${i}`} pos={[2.62, y, -2.75 + i * 0.2]} size={[0.2, 0.34 + (i % 3) * 0.04, 0.16]} r={0.005} color={['#2E5A8A', '#C9A24A', '#8A3E2E', '#F4F4F2', '#5A4A7A'][(i + r) % 5]} />))}<group position={[2.7, 1.2, -2.0]}><Box pos={[0, 0.1, 0]} size={[0.06, 0.06, 0.8]} r={0} color="#C9CED8" metal={0.6} />{[-0.3, 0.3].map((z) => <Box key={z} pos={[0, 0.1, z]} size={[0.5, 0.02, 0.18]} r={0} color="#2E5A9A" />)}<Box pos={[0, 0.1, 0]} size={[0.14, 0.14, 0.2]} r={0.03} color="#F4F4F2" /></group>
  <mesh position={[-3.0, 2.2, -3.17]}><planeGeometry args={[0.9, 1.1]} /><meshBasicMaterial toneMapped={false} map={drawTex('meatball', 220, 270, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.fillStyle = '#0B3D91'; g.beginPath(); g.arc(110, 120, 80, 0, 7); g.fill(); for (let i = 0; i < 30; i++) { g.fillStyle = '#FFFFFF'; g.fillRect(40 + seeded(i) * 140, 50 + seeded(i + 9) * 140, 2, 2); } g.strokeStyle = '#E63946'; g.lineWidth = 9; g.beginPath(); g.moveTo(40, 150); g.quadraticCurveTo(110, 60, 180, 140); g.stroke(); g.font = `46px "${FONT.title}"`; g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.fillText('NASA', 110, 240); })} /></mesh>
  <Box pos={[1.0, 1.9, -3.17]} size={[1.6, 1.3, 0.05]} r={0} color="#BFD8EC" emissive="#FFFFFF" glow={0.3} /><Box pos={[1.0, 2.55, -3.15]} size={[1.7, 0.06, 0.06]} r={0} color="#F4F4F0" /><Box pos={[1.0, 1.25, -3.15]} size={[1.7, 0.06, 0.06]} r={0} color="#F4F4F0" />
  <pointLight position={[0, 3, -0.5]} intensity={9} distance={9} decay={2} color="#FFF3DC" />
</>;
/** the desk + phone + nameplate + mug: drawn in the World `front` layer so it really hides the seated official's lower body */
export const NasaDesk: React.FC = () => <>
  <Box pos={[0, 0, -1.8]} size={[2.2, 0.76, 1.0]} r={0.03} color="#5A3E28" /><Box pos={[0, 0.76, -1.8]} size={[2.3, 0.05, 1.1]} r={0.02} color="#3E2717" />
  <Sign3 pos={[0.5, 0.86, -1.45]} size={[0.5, 0.14]} txt="PROGRAM DIRECTOR" bg="#C9A24A" fg="#1B2340" px={64} rot={[-0.5, 0, 0]} />
  <group position={[-0.7, 0.8, -1.85]}><Box pos={[0, 0, 0]} size={[0.28, 0.09, 0.2]} r={0.03} color="#1E1E22" /><Box pos={[0, 0.09, 0]} size={[0.12, 0.05, 0.05]} r={0.02} color="#1E1E22" /><Box pos={[0.2, 0, 0]} size={[0.1, 0.05, 0.1]} r={0.02} color="#1E1E22" /></group>
  <Cyl pos={[0.9, 0.81, -1.7]} r={0.05} h={0.1} color="#F4F4F2" />
  <pointLight position={[0, 3, -0.5]} intensity={9} distance={9} decay={2} color="#FFF3DC" />
</>;
const NASA = '#0B3D91';
export const ShareholderHall: React.FC<{cards?: number}> = ({cards = 0}) => <>
  <Ground size={[26, 26]} at={[0, -4]} color="#6A6A74" rough={0.9} /><Wall pos={[0, 4, -12]} size={[26, 8]} top="#26304E" bot="#161C32" /><Wall pos={[-12, 4, -2]} rot={[0, Math.PI / 2, 0]} size={[22, 8]} top="#202A48" bot="#141A2E" />
  <Box pos={[0, 0, -10.5]} size={[14, 0.9, 5]} r={0.03} color="#5A3E28" />{/* stage platform */}
  <mesh position={[0, 5.3, -11.9]}><planeGeometry args={[10, 4.2]} /><meshBasicMaterial toneMapped={false} map={drawTex('voteboard', 900, 380, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.fillStyle = GOLD; g.fillRect(0, 0, w, 70); g.font = `40px "${FONT.title}"`; g.fillStyle = '#0B1230'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ANNUAL SHAREHOLDER MEETING', w / 2, 38);
    g.font = `70px "${FONT.label}"`; g.fillStyle = '#F4EFE2'; g.fillText('PAY PACKAGE VOTE', w / 2, 130); g.fillStyle = '#2E9A5A'; g.fillRect(70, 190, 330, 120); g.fillStyle = '#C0392B'; g.fillRect(500, 190, 330, 120); g.fillStyle = '#FFF'; g.font = `80px "${FONT.title}"`; g.fillText('FOR', 235, 252); g.fillText('AGAINST', 665, 252); })} /></mesh>
  <Box pos={[-3.2, 0.9, -9.5]} size={[0.9, 1.1, 0.6]} r={0.03} color="#3E2A1C" /><Box pos={[-3.2, 1.9, -9.55]} size={[0.8, 0.05, 0.5]} r={0} color="#3E2A1C" /><Cyl pos={[-3.2, 2.0, -9.4]} r={0.015} h={0.25} color="#1E1E22" />
  {/* rows of chairs with faceless attendees; the front row holds up voting cards */}
  {Array.from({length: 5}, (_, r) => Array.from({length: 11}, (_, i) => { const x = -6 + i * 1.2 + (i > 5 ? 1.6 : 0); const z = -5 + r * 1.5; return <group key={`${r}${i}`}>
    <Box pos={[x, 0, z]} size={[0.5, 0.45, 0.5]} r={0.05} color="#3A4466" /><Box pos={[x, 0.45, z - 0.22]} size={[0.5, 0.5, 0.06]} r={0.03} color="#3A4466" />
    {seeded(r * 11 + i) < 0.82 && <group position={[x, 0.45, z]}><Box pos={[0, 0, 0]} size={[0.38, 0.5, 0.26]} r={0.12} color={['#22283A', '#3E3A4E', '#2E4A52', '#4E3E3A'][(i + r) % 4]} rough={1} /><Ball pos={[0, 0.68, 0]} r={0.15} color="#1E1A18" rough={1} /></group>}
    {r === 0 && i % 2 === 0 && cards > 0 && <Box pos={[x, 1.55, z + 0.05]} size={[0.26, 0.34, 0.01]} r={0} color={i % 4 === 0 ? '#2E9A5A' : '#F4EFE2'} />}</group>; }))}
  {[-9, 9].map((x) => <group key={x}><Cyl pos={[x, 0, -3]} r={0.03} h={1.5} color="#1E1E22" /><Cyl pos={[x, 0, -3]} r={0.2} h={0.05} color="#1E1E22" /><Ball pos={[x, 1.55, -3]} r={0.06} color="#1E1E22" /></group>)}
  {[-8, 0, 8].map((x) => <group key={x}><Box pos={[x, 7.3, -5]} size={[1.2, 0.2, 0.4]} r={0.03} color="#1E1E22" /><Glow pos={[x, 6.9, -5]} size={4} color="#FFF3D0" a={0.4} /></group>)}
  <pointLight position={[0, 6, -4]} intensity={60} distance={22} decay={2} color="#FFE9C8" />
</>;
/** the SPCX price page - drawn the same on the Times Square screen and on the bank TV, so the cut between them matches */
export const drawSpcx = (g: CanvasRenderingContext2D, w: number, h: number, k = 1) => {
  g.fillStyle = '#0092BC'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(255,255,255,.22)'); gr.addColorStop(1, 'rgba(0,0,0,.22)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.2)}px "${FONT.title}"`; g.fillText('SPCX', w / 2, h * 0.34);
  g.font = `${Math.round(h * 0.13)}px "${FONT.label}"`; g.fillText(`$135 → $${Math.round(lerp(135, 161, k))}`, w / 2, h * 0.56); g.fillStyle = '#FFE08A'; g.fillText(`+${Math.round(19 * k)}%`, w / 2, h * 0.72); };
/** show (opening, round 4): the screen tells n001 word by word - date, the rocket company, the bell rings, the price jumps.
 *  Values are progress 0..1 per phase; without show the screen holds the final price (the n068 return). */
export type NqShow = {date: number; rocket: number; bell: number; price: number; flash?: boolean};
export const NasdaqTower: React.FC<{t: number; show?: NqShow}> = ({t, show}) => {
  const ph = !show ? 'price' : show.price > 0 ? 'price' : show.bell > 0 ? 'bell' : show.rocket > 0 ? 'rocket' : 'date';
  const pk = !show ? 1 : show.price, key = `nq/${ph}/${Math.floor(t * 15)}/${pk.toFixed(2)}/${show ? show.rocket.toFixed(2) : 1}`;
  const screen = drawTex(key, 2048, 2048, (g) => { g.scale(2, 2); const w = 1024, h = 1024;
    g.fillStyle = '#0092BC'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(255,255,255,.25)'); gr.addColorStop(1, 'rgba(0,0,0,.25)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle';
    if (ph === 'date') { g.font = `150px "${FONT.title}"`; g.fillText('JUNE 12', w / 2, 330); g.fillText('2026', w / 2, 500); g.font = `56px "${FONT.label}"`; g.fillText('NASDAQ  ·  NEW YORK', w / 2, 650); }
    if (ph === 'rocket') { const r = show!.rocket, y = 700 - 420 * r;                            // the rocket company: a rocket climbs the screen
      g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(w / 2 - 10, y + 120, 20, Math.max(0, 700 - y)); g.fillStyle = '#FFD58A'; g.beginPath(); g.moveTo(w / 2 - 30, y + 110); g.lineTo(w / 2, y + 190 + Math.sin(t * 40) * 14); g.lineTo(w / 2 + 30, y + 110); g.fill();
      g.fillStyle = '#FFFFFF'; g.beginPath(); g.moveTo(w / 2, y - 120); g.quadraticCurveTo(w / 2 + 46, y - 40, w / 2 + 40, y + 110); g.lineTo(w / 2 - 40, y + 110); g.quadraticCurveTo(w / 2 - 46, y - 40, w / 2, y - 120); g.fill();
      g.font = `120px "${FONT.title}"`; g.fillText('SPCX', w * 0.24, 300); g.font = `52px "${FONT.label}"`; g.fillText('SPACEX', w * 0.24, 390); g.fillText('DEBUT', w * 0.76, 390); g.font = `120px "${FONT.title}"`; g.fillText('IPO', w * 0.76, 300); }
    if (ph === 'bell') { const sw = Math.sin(t * 13) * 0.45 * Math.exp(-(show!.bell) * 1.2), cx = w / 2, cy = 430;   // the opening bell swings and rings
      g.save(); g.translate(cx, cy - 170); g.rotate(sw); g.fillStyle = '#FFD58A'; g.beginPath(); g.moveTo(-150, 250); g.quadraticCurveTo(-140, 0, 0, -10); g.quadraticCurveTo(140, 0, 150, 250); g.closePath(); g.fill();
      g.fillRect(-175, 240, 350, 40); g.beginPath(); g.arc(0, 300, 34, 0, 7); g.fill(); g.restore();
      g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 12; g.lineCap = 'round'; for (let i = 0; i < 3; i++) { const rr = 230 + i * 60 + ((t * 300) % 60); g.beginPath(); g.arc(cx, cy, rr, -0.5, 0.5); g.stroke(); g.beginPath(); g.arc(cx, cy, rr, Math.PI - 0.5, Math.PI + 0.5); g.stroke(); }
      g.fillStyle = '#FFFFFF'; g.font = `96px "${FONT.title}"`; g.fillText('OPENING BELL', w / 2, 740); }
    if (ph === 'price') { drawSpcx(g, w, 760, pk); g.fillStyle = '#FFFFFF'; }
    g.fillStyle = '#FFFFFF'; g.fillRect(0, 760, w, 6); g.font = `60px "${FONT.label}"`; g.textAlign = 'left'; for (let i = 0; i < 5; i++) g.fillText(['TSLA  ▲', 'SPCX  ▲', 'NVDA  ▲', 'MSFT  ▼', 'AAPL  ▲'][i], 60 + i * 250 - ((t * 120) % 250), 860); }, false);
  return <>
    <Ground size={[60, 50]} at={[0, -8]} color="#2A2B33" rough={0.9} /><Ground size={[60, 7]} at={[0, 6]} y={0.01} color="#34353E" />
    {Array.from({length: 7}, (_, i) => <Box key={i} pos={[-6 + i * 2, 0.02, 6]} size={[1.0, 0.01, 6]} r={0} color="#F4F4F0" />)}
    <Ground size={[60, 3]} at={[0, 1.3]} y={0.015} color="#8A8A94" />
    {/* the tower: tall curved LED screen on a dark base */}
    <Box pos={[0, 0, -10]} size={[9, 3, 6]} r={0.05} color="#1E2230" />
    <mesh position={[0, 9.5, -6.6]}><cylinderGeometry args={[7, 7, 12, 48, 1, true, -0.8, 1.6]} /><meshBasicMaterial map={screen} toneMapped={false} side={THREE.DoubleSide} /></mesh>
    <Sign3 pos={[0, 2.6, -6.9]} size={[6, 0.8]} txt="NASDAQ" bg="#0A0C14" fg="#0092BC" px={90} />
    <Glow pos={[0, 10, -5.5]} size={22} color="#0092BC" a={0.35} />
    <Skyline n={20} x={[-45, 45]} z={[-50, -22]} h={[20, 70]} seed={4} /><Tower pos={[-14, 0, -14]} size={[9, 30, 8]} seed={31} /><Tower pos={[15, 0, -15]} size={[10, 36, 8]} seed={32} />
    {[[-12, 'AI', '#7A3EC8'], [11, 'TSLA', '#E82127'], [-8, 'SPCX', '#0B1230']].map(([x, txt, bg], i) => <Sign3 key={i} pos={[x as number, 6 + (i % 2) * 3, -9]} size={[3, 1.6]} txt={txt as string} bg={bg as string} fg="#FFFFFF" px={120} />)}
    {Array.from({length: 16}, (_, i) => <Silhouette key={i} pos={[-10 + (i % 8) * 2.6 + seeded(i) * 0.5, 0, 1.5 + Math.floor(i / 8) * 1.6]} h={1.7 + seeded(i + 7) * 0.2} seed={i} col={['#141B38', '#2A2440', '#1E2E3E'][i % 3]} />)}
    {show?.flash && Array.from({length: 16}, (_, i) => ((t * 1.7 + seeded(i + 40) * 9) % 1) < 0.06 ? <Glow key={'f' + i} pos={[-10 + (i % 8) * 2.6 + seeded(i) * 0.5 + 0.2, 2.15, 1.5 + Math.floor(i / 8) * 1.6 - 0.3]} size={1.6} color="#FFFFFF" a={0.95} /> : null)}
    {[-9, -3, 3, 9].map((x) => <group key={x}><Cyl pos={[x, 0, 2.2]} r={0.06} h={4.6} color="#2A2E3A" /><Glow pos={[x, 4.7, 2.2]} size={2.4} color="#FFD58A" a={0.8} /><pointLight position={[x, 4.6, 2.2]} intensity={20} distance={9} decay={2} color="#FFC060" /></group>)}
  </>;
};

// ================================================================ previews: every place, 2 s each
export const ElonPlaces2Preview: React.FC = () => {
  const t = useCurrentFrame() / FPS; const n = Math.floor(t / 2); const u = t - n * 2; const V = (cam: any, light: any, sky: [string, string], scene: React.ReactNode, actors: Actor3[] = [], vig = 0.5, front?: React.ReactNode) =>
    <World cam={cam} light={light} sky={sky} scene={scene} actors={actors} front={front} between={<BrandVig k={vig} gold={0.06} />} />;
  switch (n) {
    case 0: return V(K(u, [[0, [4, 1.8, 12], [-2, 2.5, -14], 50], [2, [3, 1.7, 9], [-2, 2.2, -14], 46]]), {...DAY, fog: ['#CFE6FF', 40, 130], focus: [0, 0, -8], span: 22}, ['#7FB8F0', '#CFE6FF'], <Farm />, [spr('musk_teen', [0.5, 0, 6], 1.7)]);
    case 1: return V(K(u, [[0, [5, 2.2, 8], [-3, 1.8, -7], 56], [2, [4, 2.0, 6], [-3, 1.6, -7], 52]]), {...DAY, sunI: 1.6, ambI: 1.5, fog: ['#B89C6C', 20, 60], focus: [0, 0, -6], span: 14}, ['#CFE6FF', '#CFE6FF'], <Sawmill t={u} />, [spr('musk_teen', [3.2, 0, 1.0], 1.7)]);
    case 2: return V(K(u, [[0, [1.5, 1.5, 3.6], [0, 1.0, -2.4], 54], [2, [1.2, 1.4, 3.0], [0.2, 1.0, -2.4], 50]]), {...IN, fog: ['#E4E0D4', 8, 20], focus: [0, 0, -1.5], span: 5}, ['#E4E0D4', '#E4E0D4'], <Dorm />, [spr('musk_teen', [0.2, 0, -0.6], 1.7)]);
    case 3: return V(K(u, [[0, [1.5, 1.6, 3.8], [0, 1.0, -2.2], 56], [2, [1.2, 1.5, 3.2], [0, 1.0, -2.2], 52]]), {...IN, fog: ['#E2DED2', 9, 22], focus: [0, 0, -1.5], span: 5}, ['#E2DED2', '#E2DED2'], <Zip2Office />, [spr('musk', [0.8, 0, -1.0], 1.85)]);
    case 4: return V(K(u, [[0, [5, 2.2, 12], [0, 3, -5], 54], [2, [4, 2.0, 10], [0, 3, -5], 50]]), {...DAY, fog: ['#9FD8EC', 50, 160], focus: [0, 0, -4], span: 20}, ['#7FC4EC', '#BFE6F4'], <LaunchPad t={u} />, [spr('musk', [-2.5, 0, 3.5], 1.85)]);
    case 5: return V(K(u, [[0, [6, 2.2, 6], [-1, 1.6, -5], 56], [2, [5, 2.0, 5], [-1, 1.5, -5], 52]]), {...NIGHT, sunI: 1.0, ambI: 1.6, fog: ['#6A6C78', 30, 80], focus: [0, 0, -4], span: 12}, ['#6A6C78', '#6A6C78'], <TeslaShop />, [spr('musk_worried', [-1.2, 0, 0.5], 1.85)]);
    case 6: return V(K(u, [[0, [1.2, 1.6, 3.4], [0, 1.2, -2], 54], [2, [1.0, 1.5, 3.0], [0, 1.2, -2], 50]]), {...IN, fog: ['#E4E4EA', 9, 22], focus: [0, 0, -1.5], span: 5}, ['#E4E4EA', '#E4E4EA'], <NasaOffice />, [{...spr('nasa', [0, -0.05, -2.5], 1.75), shadow: false}], 0.5, <NasaDesk />);
    case 7: return V(K(u, [[0, [0.4, 2.7, 8.6], [0.4, 2.2, -11], 54], [2, [0.6, 2.5, 7.0], [0.6, 2.2, -11], 50]]), {...NIGHT, sunI: 0.5, ambI: 1.0, fog: ['#202A48', 24, 60], focus: [0, 0, -5], span: 14}, ['#202A48', '#202A48'], <ShareholderHall cards={1} />, [spr('saver', [1.6, 0, 1.9], 1.65)]);
    default: return V(K(u, [[0, [3, 2.6, 22], [0, 7, -8], 56], [2, [2, 2.4, 19], [0, 7, -8], 52]]), {...NIGHT, fog: ['#2A2440', 40, 120], focus: [0, 0, -4], span: 16}, ['#0B1230', '#3A2E6E'], <NasdaqTower t={u} />, [], 0.7);
  }
};
// props lineup: every 3D prop on a clean floor
export const ElonProps3DPreview: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return <World cam={K(t, [[0, [0.5, 2.6, 14], [0.5, 1.1, 0], 46], [3, [0.5, 2.4, 13], [0.5, 1.1, 0], 46]])} light={{...IN, sunI: 1.6, fog: ['#EDE6D6', 20, 50], focus: [0, 0, 0], span: 8}} sky={['#EDE6D6', '#EDE6D6']}
    scene={<><Ground size={[30, 20]} color="#D8D0BC" rough={0.9} /><group scale={1.5}><CashCart pos={[-3.6, 0, 0.3]} rot={0.5} load={4} /></group><Rocket pos={[-3, 0, -1]} h={4.5} /><Roadster pos={[0.6, 0, 0.5]} rot={0.5} /><Plate pos={[3.6, 0.8, 0.6]} txt="$234" /><Box pos={[3.6, 0, 0.6]} size={[1.9, 0.8, 1.2]} r={0.03} color="#6E4A30" />
      <Sign3 pos={[6, 1.6, 0]} size={[2.6, 1.7]} txt="TWITTER" bg="#FFFFFF" fg="#1DA1F2" px={110} /><Cyl pos={[5.0, 0, 0]} r={0.05} h={1.6} color="#3A3E4A" /><Cyl pos={[7.0, 0, 0]} r={0.05} h={1.6} color="#3A3E4A" /></>} between={<BrandVig k={0.2} gold={0.03} />} />;
};

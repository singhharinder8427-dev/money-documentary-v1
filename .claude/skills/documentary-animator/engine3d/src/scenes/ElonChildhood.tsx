/* "How Elon Musk Became the First Trillionaire" - childhood places (step 2b, 5 Dec 2026). Researched checklists first (CLAUDE.md 3f):
 * 1 Pretoria street + house: jacaranda trees (purple, petals on the road), single-storey red face-brick house, terracotta tile roof, white
 *   windows with burglar bars, low brick garden wall + gate, lawn, 70s sedan in the carport, blue sky.
 * 2 School staircase: face-brick school wall, concrete stairs + metal railing, cream/green painted walls, crest + notice board,
 *   faceless older boys at the top, a dropped school bag on the steps (no violence shown).
 * 3 Hospital room: bed with rails + white sheets, IV pole, bedside cabinet + water jug, curtain on a track, window with blinds, chart.
 * 4 Bedroom (80s): bed, bookshelf + matching encyclopedia set, rocket poster, desk with a beige 80s home computer (VIC-20-style, generic)
 *   on a small TV, joystick, cassette deck, desk lamp, world map with a pin. */
import React from 'react';
import {staticFile, useCurrentFrame, AbsoluteFill} from 'remotion';
import * as THREE from 'three';
import {World, cam3At, Cam3Key, V3, FPS, W, H, Actor3} from '../World3D';
import {BrandVig, Glow, drawTex, FONT, GOLD, seeded} from '../kit3d';
import {Wall, Box, Cyl, Ball, Ground} from '../places';
import {eio} from '../math';

const DAY = {sun: [-5, 8, 6] as V3, sunColor: '#FFF4DE', sunI: 2.2, sky: '#CFE6FF', bounce: '#B8A88E', ambI: 1.2};
const K = (t: number, ks: [number, V3, V3, number][]) => cam3At(t, ks.map(([a, p, l, f]) => [a, {pos: p, look: l, fov: f}] as Cam3Key), eio);
const kid = (at: V3, n = 'musk_kid'): Actor3 => ({at, src: staticFile(`elon-trillionaire/preview/${n}.png`), heightM: 1.35, figPx: 942, imgW: 1300, imgH: 1150, footX: 650, footY: 1100, key: n});

// ---------------------------------------------------------------- 1. Pretoria street + house (1970s)
const Jacaranda: React.FC<{pos: V3; s?: number; seed?: number}> = ({pos, s = 1, seed = 1}) => <group position={pos} scale={s}>
  <Cyl pos={[0, 0, 0]} r={0.22} rTop={0.14} h={2.6} color="#5A4636" rough={1} />
  {Array.from({length: 7}, (_, i) => <Ball key={i} pos={[(seeded(seed * 9 + i) - 0.5) * 3.2, 3.0 + seeded(seed + i) * 1.4, (seeded(seed * 3 + i) - 0.5) * 3.0]} r={1.1 + seeded(i + seed) * 0.5}
    color={i % 3 ? '#9B7FD4' : '#B79BE6'} rough={1} />)}
</group>;
export const PretoriaStreet: React.FC<{t: number}> = ({t}) => <>
  <Ground size={[80, 60]} at={[0, -10]} color="#7FA65A" rough={1} />
  <Ground size={[80, 7]} at={[0, 5]} y={0.01} color="#5C5C62" rough={1} />
  {Array.from({length: 60}, (_, i) => <Box key={i} pos={[(seeded(i) - 0.5) * 30, 0.02, 3 + seeded(i + 50) * 4]} size={[0.12, 0.005, 0.08]} r={0} color="#A88BDD" />)}
  <Ground size={[80, 1.4]} at={[0, 1.2]} y={0.012} color="#BFB6A4" />
  {/* low face-brick garden wall + iron gate */}
  {[-9, 3.8].map((x) => <Box key={x} pos={[x, 0, 0.4]} size={[9.6, 1.1, 0.3]} r={0.03} color="#A9573A" map={drawTex('brick', 256, 128, (g, w, h) => { g.fillStyle = '#E8D2C2'; g.fillRect(0, 0, w, h); for (let j = 0; j < 8; j++) for (let i = -1; i < 9; i++) { g.fillStyle = seeded(i * 7 + j) < 0.5 ? '#B25E3E' : '#A04F33'; g.fillRect(i * 32 + (j % 2) * 16 + 1, j * 16 + 1, 30, 14); } })} />)}
  {Array.from({length: 9}, (_, i) => <Cyl key={i} pos={[-1.9 + i * 0.32, 0, 0.4]} r={0.02} h={1.1} color="#1E1E22" />)}
  <Box pos={[-0.6, 1.05, 0.4]} size={[3.2, 0.05, 0.05]} r={0} color="#1E1E22" />
  {/* the house: single storey, red face brick, terracotta hip roof, white windows with burglar bars, a stoep */}
  <Box pos={[0, 0, -7]} size={[12, 3.0, 6]} r={0.04} color="#B5603F" map={drawTex('brick2', 256, 256, (g) => { g.fillStyle = '#E8D2C2'; g.fillRect(0, 0, 256, 256); for (let j = 0; j < 16; j++) for (let i = -1; i < 9; i++) { g.fillStyle = seeded(i * 5 + j * 3) < 0.5 ? '#B8633F' : '#A65435'; g.fillRect(i * 32 + (j % 2) * 16 + 1, j * 16 + 1, 30, 14); } })} />
  <mesh position={[0, 3.9, -7]}><coneGeometry args={[8.6, 2.0, 4, 1]} /><meshStandardMaterial color="#B5523A" roughness={0.9} /></mesh>
  {[-3.6, 3.6].map((x) => <group key={x}>
    <Box pos={[x, 1.0, -3.98]} size={[2.0, 1.3, 0.05]} r={0} color="#BFD8EC" emissive="#FFFFFF" glow={0.15} />
    {Array.from({length: 6}, (_, i) => <Box key={i} pos={[x - 0.85 + i * 0.34, 1.0, -3.93]} size={[0.03, 1.3, 0.03]} r={0} color="#F4F4F4" />)}
    <Box pos={[x, 2.3, -3.95]} size={[2.2, 0.08, 0.1]} r={0} color="#F4F4F4" /><Box pos={[x, 0.95, -3.95]} size={[2.2, 0.08, 0.12]} r={0} color="#F4F4F4" />
  </group>)}
  <Box pos={[0, 0, -3.95]} size={[1.0, 2.2, 0.06]} r={0.02} color="#5E3A24" />
  <Box pos={[0, 0, -3.4]} size={[4.2, 0.18, 1.2]} r={0.02} color="#9C8C78" />
  {/* carport with a 1970s sedan */}
  <Box pos={[8.2, 2.6, -5]} size={[4.4, 0.1, 5]} r={0} color="#6A6A70" />
  {[6.2, 10.2].map((x) => [-7.3, -2.8].map((z) => <Cyl key={`${x}${z}`} pos={[x, 0, z]} r={0.06} h={2.6} color="#6A6A70" />))}
  <group position={[8.2, 0, -4.8]} rotation={[0, Math.PI / 2, 0]}><Box pos={[0, 0.3, 0]} size={[4.2, 0.6, 1.7]} r={0.12} color="#C9A24A" rough={0.5} /><Box pos={[0.1, 0.9, 0]} size={[2.2, 0.5, 1.55]} r={0.1} color="#C9A24A" /><Box pos={[0.1, 0.95, 0]} size={[2.0, 0.38, 1.6]} r={0.08} color="#2A3346" rough={0.2} />
    {[-1.3, 1.3].map((x) => [-0.8, 0.8].map((z) => <Cyl key={`${x}${z}`} pos={[x, 0.32, z]} rot={[Math.PI / 2, 0, 0]} r={0.32} h={0.22} color="#151515" />))}</group>
  <Jacaranda pos={[-7.5, 0, 2.6]} s={1.25} seed={2} /><Jacaranda pos={[6.5, 0, 2.8]} s={1.15} seed={5} /><Jacaranda pos={[-9, 0, -11]} s={1.4} seed={7} /><Jacaranda pos={[2, 0, -13]} s={1.5} seed={4} />
  <Jacaranda pos={[-16, 0, -8]} s={1.3} seed={9} /><Jacaranda pos={[17, 0, -9]} s={1.2} seed={11} />
  {/* lived-in details: garden path + front steps, porch light, gutters, chimney, mailbox, shrubs + flowers, house number */}
  <Ground size={[1.4, 3.4]} at={[0, -2.2]} y={0.015} color="#C8BFAE" />
  <Box pos={[0, 0, -3.65]} size={[1.6, 0.16, 0.5]} r={0.01} color="#9C8C78" /><Box pos={[0, 0.16, -3.85]} size={[1.4, 0.14, 0.3]} r={0.01} color="#A89880" />
  <Ball pos={[0.75, 2.35, -3.92]} r={0.09} color="#FFE7B0" emissive="#FFC060" glow={1} cast={false} />
  <Box pos={[0, 2.95, -3.9]} size={[12.2, 0.12, 0.16]} r={0.02} color="#E8E4DA" />
  <Box pos={[3.5, 3.6, -8]} size={[0.7, 1.6, 0.7]} r={0.02} color="#A65435" />
  <Cyl pos={[-3.2, 0, 0.75]} r={0.04} h={1.0} color="#3A3A3A" /><Box pos={[-3.2, 1.0, 0.75]} size={[0.42, 0.28, 0.24]} r={0.04} color="#2E4A7A" />
  {[-7, -5.6, -4.2, 2.2, 3.8, 5.6, 7.2].map((x, i) => <group key={x}><Ball pos={[x, 0.4, 0.05]} r={0.45} scale={[1.2, 0.9, 0.8]} color={i % 2 ? '#4E7A40' : '#5E8A48'} rough={1} />
    {[0, 1, 2].map((k) => <Ball key={k} pos={[x - 0.3 + k * 0.3, 0.75, 0.25]} r={0.07} color={['#E8A0C0', '#FFFFFF', '#F4C860'][(i + k) % 3]} cast={false} />)}</group>)}
  {[-3.6, 3.6].map((x) => <Box key={'sill' + x} pos={[x, 0.32, -3.9]} size={[2.3, 0.08, 0.2]} r={0.01} color="#E8E4DA" />)}
  <mesh position={[-0.75, 1.8, -3.92]}><planeGeometry args={[0.3, 0.22]} /><meshBasicMaterial toneMapped={false} map={drawTex('hnum', 120, 90, (g, w, h) => { g.fillStyle = '#F4EFE2'; g.fillRect(0, 0, w, h); g.font = `60px "${FONT.label}"`; g.fillStyle = '#1B2340'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('14', w / 2, h / 2 + 3); })} /></mesh>
  {/* a little 1971 plaque on the gate post (date on an object) */}
  <Box pos={[-4.4, 0, 0.4]} size={[0.5, 1.4, 0.5]} r={0.03} color="#A04F33" />
  <mesh position={[-4.4, 1.1, 0.66]}><planeGeometry args={[0.42, 0.3]} /><meshBasicMaterial toneMapped={false} map={drawTex('plaque71', 160, 110, (g, w, h) => { g.fillStyle = '#F4EFE2'; g.fillRect(0, 0, w, h); g.font = `54px "${FONT.label}"`; g.fillStyle = '#1B2340'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('1971', w / 2, h / 2 + 3); })} /></mesh>
</>;

// ---------------------------------------------------------------- 2. school staircase (no violence shown: shadows + a dropped bag)
export const SchoolStairs: React.FC<{t: number}> = ({t}) => {
  const bagY = Math.max(0.12, 2.4 - t * 1.6), bagZ = Math.min(1.6, -2.6 + t * 1.6);
  return <>
    <Ground size={[30, 30]} color="#B9B2A4" rough={1} />
    <Wall pos={[0, 3.5, -9]} size={[16, 7]} top="#E8E0C8" bot="#6E8A6A" />
    <Box pos={[0, 2.6, -8.95]} size={[16, 1.2, 0.05]} r={0} color="#5E7A5C" />
    <Box pos={[-2.6, 0, -6.2]} size={[4.8, 2.6, 0.3]} r={0.02} color="#C9BFA6" />
    <Wall pos={[-5, 2.5, -1]} rot={[0, Math.PI / 2, 0]} size={[12, 5]} top="#E8E0C8" bot="#6E8A6A" />
    {Array.from({length: 12}, (_, i) => <Box key={i} pos={[1.2, i * 0.22, -3.0 - i * 0.26]} size={[3.2, 0.22, 0.3]} r={0.01} color={i % 2 ? '#A8A49C' : '#B4B0A8'} />)}
    {[-0.4, 2.8].map((x) => <group key={x}>{Array.from({length: 6}, (_, i) => <Cyl key={i} pos={[x, i * 0.44, -3.0 - i * 0.52]} r={0.025} h={1.0} color="#3A4A3A" />)}
      <mesh position={[x, 1.6, -4.4]} rotation={[0.7, 0, 0]}><cylinderGeometry args={[0.03, 0.03, 4.4, 8]} /><meshStandardMaterial color="#3A4A3A" /></mesh></group>)}
    <Box pos={[1.2, 2.6, -7]} size={[3.4, 0.1, 2.0]} r={0} color="#A8A49C" />
    {/* school crest + notice board */}
    <mesh position={[-2.6, 1.6, -6.03]}><planeGeometry args={[1.0, 1.2]} /><meshBasicMaterial toneMapped={false} map={drawTex('crest', 200, 240, (g, w, h) => { g.fillStyle = '#1B2A55'; g.beginPath(); g.moveTo(20, 20); g.lineTo(180, 20); g.lineTo(180, 140); g.quadraticCurveTo(100, 230, 20, 140); g.closePath(); g.fill(); g.strokeStyle = GOLD; g.lineWidth = 8; g.stroke(); g.fillStyle = GOLD; g.beginPath(); g.arc(100, 95, 30, 0, 7); g.fill(); })} /></mesh>
    <Box pos={[-4.95, 1.6, -2.4]} size={[0.06, 1.2, 1.8]} r={0.01} color="#7A5A3A" /><Box pos={[-4.9, 1.65, -2.4]} size={[0.04, 1.0, 1.6]} r={0} color="#C9A06A" />
    {[[-0.3, 0.2], [0.2, -0.3], [-0.2, -0.5]].map(([dy, dz], i) => <Box key={i} pos={[-4.86, 2.0 + dy, -2.4 + dz]} size={[0.01, 0.32, 0.25]} r={0} color={['#F4EFE2', '#FFE48A', '#DCE8F4'][i]} />)}
    {/* corridor details: classroom doors with little windows, a wall clock, a bench, a trash can */}
    {[-4.95].map((x) => [0.6, 3.2].map((z) => <group key={z}><Box pos={[x, 0, z]} size={[0.08, 2.1, 1.0]} r={0.02} color="#7A5A3A" /><Box pos={[x + 0.05, 1.45, z]} size={[0.02, 0.4, 0.5]} r={0} color="#CFE3F0" /></group>))}
    <group position={[-4.9, 3.0, -0.6]} rotation={[0, Math.PI / 2, 0]}><mesh><circleGeometry args={[0.25, 32]} /><meshStandardMaterial color="#F4EFE2" /></mesh><mesh position={[0, 0, -0.01]}><circleGeometry args={[0.28, 32]} /><meshStandardMaterial color="#2A2E3A" /></mesh>
      <mesh position={[0, 0.07, 0.01]}><boxGeometry args={[0.02, 0.15, 0.01]} /><meshStandardMaterial color="#1B2340" /></mesh><mesh position={[0.06, 0, 0.01]} rotation={[0, 0, Math.PI / 2]}><boxGeometry args={[0.02, 0.12, 0.01]} /><meshStandardMaterial color="#1B2340" /></mesh></group>
    <Box pos={[-4.3, 0, 1.9]} size={[0.45, 0.45, 1.6]} r={0.03} color="#6A4A2E" /><Cyl pos={[4.0, 0, -1.0]} r={0.22} rTop={0.25} h={0.6} color="#4A5A4A" />
    {/* the older boys at the top: faceless, only dark shapes against the light */}
    {[0.2, 1.2, 2.2].map((x, i) => <group key={i} position={[x, 2.6, -7.2]}><Box pos={[0, 0, 0]} size={[0.5, 1.15 + i * 0.05, 0.28]} r={0.14} color="#1A2238" rough={1} /><Ball pos={[0, 1.45 + i * 0.05, 0]} r={0.19} color="#1A2238" rough={1} /></group>)}
    <Glow pos={[1.2, 4.2, -7.6]} size={5} color="#FFF3D0" a={0.5} />
    {/* the dropped school bag tumbling down the steps */}
    <group position={[1.0, bagY, bagZ]} rotation={[t * 3, 0.4, t * 1.7]}><Box pos={[0, 0, 0]} size={[0.5, 0.36, 0.2]} r={0.06} color="#5A3A22" /><Box pos={[0, 0.36, 0]} size={[0.24, 0.06, 0.06]} r={0.02} color="#3E2716" /></group>
  </>;
};

// ---------------------------------------------------------------- 3. hospital room (1980s)
export const HospitalRoom: React.FC<{t: number}> = ({t}) => <>
  <Ground size={[12, 12]} color="#D8D4C8" rough={0.6} />
  <Wall pos={[0, 2.0, -3]} size={[12, 4]} top="#D8E6DA" bot="#BCD0C0" />
  <Wall pos={[-3.5, 2.0, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 4]} top="#D2E2D4" bot="#B6CABA" />
  {/* bed: frame, mattress, white sheet, pillow, rails */}
  <Box pos={[0, 0.3, -1.6]} size={[1.1, 0.25, 2.1]} r={0.04} color="#AEB6C2" metal={0.4} />
  <Box pos={[0, 0.55, -1.6]} size={[1.0, 0.18, 2.0]} r={0.05} color="#F4F4F2" />
  <Box pos={[0, 0.72, -2.35]} size={[0.6, 0.14, 0.4]} r={0.06} color="#FFFFFF" />
  <Box pos={[0, 0.66, -1.1]} size={[1.02, 0.08, 1.2]} r={0.04} color="#9FC0D8" />
  {[-0.56, 0.56].map((x) => <Box key={x} pos={[x, 0.6, -1.4]} size={[0.03, 0.3, 1.2]} r={0.01} color="#C9CED8" metal={0.5} />)}
  <Box pos={[0, 0.3, -2.65]} size={[1.1, 0.9, 0.06]} r={0.02} color="#C9CED8" metal={0.4} />
  {[-0.5, 0.5].map((x) => [-2.6, -0.6].map((z) => <Cyl key={`${x}${z}`} pos={[x, 0, z]} r={0.03} h={0.3} color="#8A92A4" />))}
  {/* IV pole + bag, bedside cabinet + jug, chart, curtain, window with blinds */}
  <Cyl pos={[0.9, 0, -2.2]} r={0.02} h={1.9} color="#C9CED8" metal={0.6} /><Box pos={[0.9, 1.88, -2.2]} size={[0.3, 0.025, 0.025]} r={0} color="#C9CED8" metal={0.6} /><Box pos={[1.02, 1.55, -2.2]} size={[0.16, 0.3, 0.05]} r={0.04} color="#DDEFF8" opacity={0.85} /><Cyl pos={[0.42, 0, -1.4]} r={0.25} h={0.04} color="#8A92A4" />
  <Box pos={[-1.0, 0, -2.3]} size={[0.5, 0.65, 0.45]} r={0.03} color="#E8E2D2" />
  <Cyl pos={[-1.0, 0.65, -2.3]} r={0.07} rTop={0.06} h={0.22} color="#CFE3F0" opacity={0.7} />
  <Box pos={[0.25, 0.42, -0.53]} size={[0.26, 0.32, 0.015]} r={0.01} color="#F4EFE2" /><Box pos={[0, 0.3, -0.57]} size={[1.1, 0.5, 0.05]} r={0.02} color="#C9CED8" metal={0.4} />
  <Box pos={[-0.2, 2.9, 0.4]} size={[2.6, 0.04, 0.04]} r={0} color="#C9CED8" />
  <mesh position={[-1.4, 1.75, 0.4]}><planeGeometry args={[0.9, 2.3]} /><meshStandardMaterial color="#C8DCE6" side={THREE.DoubleSide} roughness={1} /></mesh>
  <Box pos={[1.6, 1.2, -2.97]} size={[1.4, 1.3, 0.04]} r={0} color="#BFD8EC" emissive="#FFF6DE" glow={0.25} />
  {Array.from({length: 9}, (_, i) => <Box key={i} pos={[1.6, 1.25 + i * 0.14, -2.94]} size={[1.42, 0.035, 0.02]} r={0} color="#E6E2D6" />)}
  {/* room details: over-bed table, call button on a cord, sink + mirror, TV on a wall bracket, door, flowers + card */}
  <Box pos={[0.75, 0, -0.9]} size={[0.08, 0.95, 0.08]} r={0.01} color="#AEB6C2" /><Box pos={[0.5, 0, -0.9]} size={[0.5, 0.04, 0.4]} r={0.01} color="#AEB6C2" />
  <Box pos={[0.3, 0.95, -0.9]} size={[0.9, 0.04, 0.4]} r={0.01} color="#E8E2D2" /><Cyl pos={[0.5, 0.99, -0.9]} r={0.04} h={0.1} color="#F4F4F2" />
  <Box pos={[-0.35, 0.73, -2.2]} size={[0.06, 0.03, 0.14]} r={0.01} color="#E8E2D2" />
  <Box pos={[-3.25, 0, -1.8]} size={[0.3, 0.8, 0.36]} r={0.03} color="#E8E8E4" /><Box pos={[-3.2, 0.8, -1.8]} size={[0.5, 0.18, 0.6]} r={0.03} color="#F4F4F2" /><Box pos={[-3.45, 1.4, -1.8]} size={[0.02, 0.6, 0.5]} r={0} color="#CFE3F0" />
  <Box pos={[-2.6, 2.25, -2.85]} size={[0.6, 0.4, 0.06]} r={0.02} color="#1E1E22" /><Box pos={[-2.6, 2.1, -2.95]} size={[0.06, 0.2, 0.12]} r={0} color="#8A92A4" />
  <Box pos={[-3.46, 0, 1.2]} size={[0.06, 2.1, 0.95]} r={0.02} color="#C9B89A" />
  <Cyl pos={[-1.1, 0.87, -2.35]} r={0.05} h={0.18} color="#CFE3F0" opacity={0.7} />{[0, 1, 2, 3].map((k) => <Ball key={k} pos={[-1.1 + (k - 1.5) * 0.04, 1.1, -2.35]} r={0.04} color={['#F4C860', '#E8A0C0', '#FFFFFF', '#E8A0C0'][k]} cast={false} />)}
  <Box pos={[-0.88, 0.65, -2.4]} size={[0.14, 0.18, 0.01]} r={0} rot={[0, 0, 0.15]} color="#FFE48A" />
  {/* the school bag on the chair */}
  <Box pos={[-1.9, 0, -1.0]} size={[0.5, 0.45, 0.5]} r={0.03} color="#6A7A8A" /><Box pos={[-1.9, 0.45, -1.2]} size={[0.5, 0.5, 0.06]} r={0.03} color="#6A7A8A" />
  <Box pos={[-1.9, 0.48, -0.95]} size={[0.42, 0.3, 0.18]} r={0.05} color="#5A3A22" />
  <pointLight position={[1.4, 2.0, -1.8]} intensity={4} distance={6} decay={2} color="#FFF3DC" />
</>;

// ---------------------------------------------------------------- 4. his bedroom (early 1980s): the computer
export const KidBedroom: React.FC<{t: number}> = ({t}) => {
  const screen = drawTex(`c64/${Math.floor(t * 4)}`, 320, 240, (g, w, h) => {
    g.fillStyle = '#3A3AA8'; g.fillRect(0, 0, w, h); g.fillStyle = '#7C7CE8'; g.fillRect(16, 16, w - 32, h - 32); g.fillStyle = '#3A3AA8'; g.fillRect(24, 24, w - 48, h - 48);
    g.fillStyle = '#FFFFFF'; g.fillRect(150 + Math.sin(t * 2) * 60, 180, 22, 14);                                 // the player's ship
    for (let i = 0; i < 4; i++) { g.fillStyle = '#FFD24A'; g.fillRect(60 + i * 60, 60 + ((t * 30 + i * 20) % 80), 18, 12); } // enemies
    g.fillStyle = '#FFFFFF'; g.font = '16px monospace'; g.fillText('BLASTAR', 34, 44);
  }, false);
  return <>
    <Ground size={[10, 10]} color="#8A6A4A" rough={0.9} />
    <Wall pos={[0, 1.8, -3]} size={[10, 3.6]} top="#E4D7B8" bot="#CDBF9E" />
    <Wall pos={[-3, 1.8, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 3.6]} top="#DED0B0" bot="#C6B896" />
    {/* desk + beige 80s computer on a small TV, joystick, cassette deck, lamp */}
    <Box pos={[0.6, 0, -2.5]} size={[1.8, 0.75, 0.8]} r={0.03} color="#7A5636" />
    <Box pos={[0.6, 0.75, -2.35]} size={[0.75, 0.09, 0.3]} r={0.03} color="#D9CDB0" /><Box pos={[0.6, 0.84, -2.37]} size={[0.66, 0.012, 0.22]} r={0} color="#5A4A3A" />
    <Box pos={[0.6, 0.75, -2.75]} size={[0.62, 0.48, 0.42]} r={0.06} color="#3A3A42" />
    <mesh position={[0.6, 1.0, -2.53]}><planeGeometry args={[0.44, 0.33]} /><meshBasicMaterial map={screen} toneMapped={false} /></mesh>
    <Glow pos={[0.6, 1.0, -2.45]} size={1.1} color="#8C8CF0" a={0.5} />
    <Box pos={[1.25, 0.75, -2.3]} size={[0.14, 0.05, 0.14]} r={0.02} color="#1E1E22" /><Cyl pos={[1.25, 0.8, -2.3]} r={0.015} h={0.14} color="#1E1E22" /><Ball pos={[1.25, 0.95, -2.3]} r={0.03} color="#C0392B" />
    <Box pos={[-0.05, 0.75, -2.55]} size={[0.3, 0.07, 0.2]} r={0.02} color="#2A2A2E" />
    <Cyl pos={[1.3, 0.75, -2.75]} r={0.08} h={0.02} color="#2A2A2E" /><Cyl pos={[1.3, 0.77, -2.75]} r={0.012} h={0.4} color="#2A2A2E" /><Ball pos={[1.25, 1.17, -2.7]} r={0.07} color="#FFE7B0" emissive="#FFC060" glow={2} cast={false} />
    {/* bookshelf with a matching encyclopedia set */}
    <Box pos={[-2.6, 0, -2.0]} size={[0.4, 2.0, 1.4]} r={0.02} color="#6A4A2E" />
    {[0.45, 0.95, 1.45].map((y, r) => Array.from({length: 9}, (_, i) => <Box key={`${r}${i}`} pos={[-2.45, y, -2.6 + i * 0.13]} size={[0.24, r === 1 ? 0.36 : 0.3 + seeded(i + r * 9) * 0.1, 0.11]} r={0.005}
      color={r === 1 ? '#7A1E24' : ['#2E5A8A', '#C9A24A', '#3E7A45', '#8A3E2E', '#5A4A7A'][(i + r) % 5]} />))}
    {/* a real kid's room: desk chair, rug, wardrobe, nightstand + alarm clock, pillow + headboard, toys + model rocket, blazer on a hook,
        wastebasket, curtains, ceiling light, door */}
    <Box pos={[0.6, 0, -1.75]} size={[0.45, 0.45, 0.45]} r={0.04} color="#5A3E28" /><Box pos={[0.6, 0.45, -1.55]} size={[0.45, 0.5, 0.06]} r={0.03} color="#5A3E28" />
    <Ground size={[2.2, 1.6]} at={[0.0, -0.6]} y={0.01} color="#8E2F3A" /><Ground size={[1.9, 1.3]} at={[0.0, -0.6]} y={0.012} color="#B5464F" />
    <Box pos={[2.55, 0, 0.9]} size={[0.8, 2.0, 1.2]} r={0.03} color="#7A5636" /><Box pos={[2.14, 1.0, 0.75]} size={[0.02, 0.12, 0.04]} r={0} color={GOLD} /><Box pos={[2.14, 1.0, 1.05]} size={[0.02, 0.12, 0.04]} r={0} color={GOLD} />
    <Box pos={[-2.5, 0, 1.6]} size={[0.4, 0.5, 0.4]} r={0.03} color="#7A5636" /><Box pos={[-2.5, 0.5, 1.6]} size={[0.16, 0.1, 0.06]} r={0.02} color="#C0392B" />
    <Box pos={[-1.4, 0, -0.62]} size={[1.0, 0.95, 0.06]} r={0.03} color="#5A3E28" /><Box pos={[-1.4, 0.57, -0.4]} size={[0.6, 0.12, 0.3]} r={0.06} color="#F4F4F2" />
    <Box pos={[-2.45, 1.96, -2.6]} size={[0.06, 0.24, 0.06]} r={0.01} color="#E8E8EC" /><Box pos={[-2.45, 1.96, -2.2]} size={[0.16, 0.16, 0.16]} r={0.03} color="#C0392B" /><Ball pos={[-2.45, 2.03, -1.75]} r={0.08} color="#2E5A8A" />
    <Box pos={[-2.96, 1.5, 0.6]} size={[0.04, 0.04, 0.12]} r={0} color="#3E2716" /><Box pos={[-2.92, 0.95, 0.6]} size={[0.06, 0.55, 0.4]} r={0.08} color="#1F2E55" />
    <Cyl pos={[1.55, 0, -2.2]} r={0.13} rTop={0.15} h={0.3} color="#8A92A4" />
    {[-0.75, 0.75].map((dz) => <Box key={dz} pos={[2.92, 0.95, -0.4 + dz]} size={[0.05, 1.45, 0.35]} r={0.02} color="#2E5A8A" />)}
    <Cyl pos={[0, 3.45, -0.5]} r={0.25} h={0.12} color="#F4EFE2" emissive="#FFF3D0" glow={0.6} />
    <Box pos={[1.2, 0, 2.96]} size={[0.9, 2.1, 0.05]} r={0.02} color="#8A6040" /><Ball pos={[0.9, 1.0, 2.92]} r={0.035} color={GOLD} />
    {/* bed with a patterned cover, rocket poster, world map with a pin, window */}
    <Box pos={[-1.4, 0, 0.4]} size={[1.0, 0.45, 2.0]} r={0.05} color="#5A6A8A" /><Box pos={[-1.4, 0.45, 0.4]} size={[0.98, 0.12, 1.96]} r={0.05} color="#C9A24A" />
    <mesh position={[-1.0, 2.2, -2.97]}><planeGeometry args={[0.7, 1.0]} /><meshBasicMaterial toneMapped={false} map={drawTex('rocketposter', 210, 300, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { g.fillStyle = '#FFFFFF'; g.fillRect(seeded(i) * w, seeded(i + 40) * h, 2, 2); } g.fillStyle = '#E8E8EC'; g.beginPath(); g.moveTo(105, 40); g.lineTo(130, 180); g.lineTo(80, 180); g.closePath(); g.fill(); g.fillStyle = '#E63946'; g.fillRect(85, 180, 40, 30); g.fillStyle = GOLD; g.beginPath(); g.moveTo(90, 210); g.lineTo(105, 270); g.lineTo(120, 210); g.fill(); })} /></mesh>
    <mesh position={[1.9, 2.2, -2.97]}><planeGeometry args={[1.4, 0.8]} /><meshBasicMaterial toneMapped={false} map={drawTex('kidmap', 420, 240, (g, w, h) => { g.fillStyle = '#9FC8E8'; g.fillRect(0, 0, w, h); g.fillStyle = '#E8D9A8';
      [[40, 40, 110, 70], [90, 120, 50, 80], [190, 40, 60, 50], [200, 100, 70, 100], [270, 40, 120, 80], [330, 160, 60, 40]].forEach(([x, y, a, b]) => { g.beginPath(); g.ellipse(x + a / 2, y + b / 2, a / 2, b / 2, 0, 0, 7); g.fill(); });
      g.fillStyle = '#E63946'; g.beginPath(); g.arc(100, 70, 7, 0, 7); g.fill(); g.beginPath(); g.arc(235, 170, 5, 0, 7); g.fillStyle = '#1B2340'; g.fill(); })} /></mesh>
    <Box pos={[2.95, 1.6, -0.4]} size={[0.04, 1.2, 1.2]} r={0} color="#CFE6FF" emissive="#FFFFFF" glow={0.4} />
    <pointLight position={[0.8, 1.5, -1.8]} intensity={4} distance={4} decay={2} color="#AFAFF8" />
  </>;
};

// ---------------------------------------------------------------- preview: the four places, ~2.5 s each, hard cuts
export const ElonChildhoodPreview: React.FC = () => {
  const t = useCurrentFrame() / FPS; const seg = Math.min(3, Math.floor(t / 2.5)); const u = t - seg * 2.5;
  if (seg === 0) return <World cam={K(u, [[0, [2, 2.2, 15], [0, 3, -4], 50], [2.5, [1.0, 1.8, 10.5], [0, 2.6, -4], 46]])} light={{...DAY, fog: ['#CFE6FF', 30, 90], focus: [0, 0, -3], span: 14}} sky={['#7FB8F0', '#CFE6FF']}
    scene={<PretoriaStreet t={u} />} actors={[kid([-0.6, 0, 3.2])]} between={<BrandVig k={0.4} gold={0.08} />} />;
  if (seg === 1) return <World cam={K(u, [[0, [1.2, 0.9, 3.6], [1.2, 2.6, -6], 52], [2.5, [1.1, 0.8, 2.8], [1.2, 2.2, -6], 48]])} light={{...DAY, sunI: 1.6, fog: ['#E8E0C8', 12, 40], focus: [0, 0, -3], span: 8}} sky={['#E8E0C8', '#E8E0C8']}
    scene={<SchoolStairs t={u} />} between={<BrandVig k={0.6} gold={0.05} />} />;
  if (seg === 2) return <World cam={K(u, [[0, [1.8, 1.6, 2.2], [-0.3, 0.7, -1.8], 48], [2.5, [1.3, 1.4, 1.6], [-0.6, 0.7, -1.6], 42]])} light={{...DAY, sunI: 1.2, ambI: 1.1, fog: ['#D8E6DA', 8, 20], focus: [0, 0, -1.5], span: 4}} sky={['#D8E6DA', '#D8E6DA']}
    scene={<HospitalRoom t={u} />} between={<BrandVig k={0.6} gold={0.05} />} />;
  return <World cam={K(u, [[0, [0.6, 1.5, 2.2], [-0.6, 1.1, -2.4], 56], [2.5, [0.7, 1.25, 0.2], [0.6, 1.0, -2.6], 40]])} light={{...DAY, sunI: 0.9, ambI: 0.9, fog: ['#E4D7B8', 8, 20], focus: [0, 0, -1.5], span: 4}} sky={['#E4D7B8', '#E4D7B8']}
    scene={<KidBedroom t={u} />} actors={[kid([0.0, 0, -1.7])]} between={<BrandVig k={0.55} gold={0.06} />} />;
};

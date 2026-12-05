/* Small items + extra places for the Elon video (6 Dec 2026). Research checklist per item (CLAUDE.md 3f), grounded, depth order respected (anything that
 * hides a character goes in the World `front` layer).
 *  CORRIDOR3   wide hall, 3 doors on the back wall with signs SPACEX / TESLA / SOLARCITY, door opens on a bright room, ceiling lights, carpet runner
 *  VAULT ROOM  steel room, safe-deposit box grid on side walls, cash shelves (full / empty), thick round door in the FRONT wall (open), marble lobby outside
 *  NURSERY     dark room, crib with bars, night light glow, mobile of stars, paper crane on a shelf, rocking chair, window with moonlight
 *  SHOP OFFICE glass-walled corner office: desk + chair + phone + checkbook + lamp, payroll window with counter, whiteboard, calendar, Christmas lights
 *  FAX         machine body, paper tray, a page feeding out, small display
 *  DESK PHONE  base, handset on cradle, cord, ring jitter
 *  CLASS PHOTO framed 1980s class photo texture: rows of faceless kids, one circled
 *  KITCHEN     table + cloth, 2 chairs, window, plate + cutlery, wall clock
 *  COURT DESK  raised judge's bench, gavel + block, nameplate, flag, seal, scales
 *  AIRPLANE    cabin wall, oval window with sky + clouds, seat back with tray table, overhead panel
 *  CAMPUS GATE brick pillars, iron gate, plaque, lawn, a bin
 *  SCHOOL HALL lockers both sides, notice board, wall clock, doors with windows, floor tiles
 *  TWITTER TWR night street, tower with a crane, hoisted sign, skyline
 *  FX          rocket launch + fail (lift, wobble, explosion, debris, smoke), confetti, clap silhouettes */
import React from 'react';
import * as THREE from 'three';
import {Box, Cyl, Ball, Ground, V3} from '../World3D';
import {Glow, drawTex, FONT, GOLD, ORANGE, seeded} from '../kit3d';
import {Wall, Silhouette, Skyline, Tower} from '../places';
import {Rocket, CashCart, Plate} from './ElonPlaces2';
import {clamp, eout, ein, prog, smooth, lerp, eio} from '../math';
import {useCurrentFrame, staticFile} from 'remotion';
import {World, cam3At, Cam3Key, FPS} from '../World3D';
import {BrandVig} from '../kit3d';

// ---------------------------------------------------------------- brand marks (rough text plates, rule 3b; colours to confirm, sources.md S28)
const MARKS: Record<string, [string, string, string]> = {SPACEX: ['SPACEX', '#0A0A0C', '#FFFFFF'], TESLA: ['TESLA', '#E82127', '#FFFFFF'], SOLARCITY: ['SOLARCITY', '#0B1230', '#FCA311'],
  PAYPAL: ['PAYPAL', '#003087', '#FFFFFF'], EBAY: ['eBay', '#FFFFFF', '#1B2340'], COMPAQ: ['COMPAQ', '#F4EFE2', '#B22234'], TWITTER: ['TWITTER', '#FFFFFF', '#1DA1F2'], ZIP2: ['ZIP2', '#0B1230', '#FCA311']};
export const markTex = (k: string) => { const [txt, bg, fg] = MARKS[k]; return drawTex('mark/' + k, 600, 220, (g, w, h) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.strokeStyle = fg; g.lineWidth = 8; g.strokeRect(10, 10, w - 20, h - 20); let fs = 130; g.font = `${fs}px "${FONT.title}"`; while (g.measureText(txt).width > w - 70 && fs > 30) { fs -= 4; g.font = `${fs}px "${FONT.title}"`; } g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 6); }); };
export const MarkSign: React.FC<{k: string; pos: V3; size?: [number, number]; rot?: V3}> = ({k, pos, size = [1.8, 0.66], rot = [0, 0, 0]}) =>
  <mesh position={pos} rotation={rot}><planeGeometry args={size} /><meshBasicMaterial map={markTex(k)} toneMapped={false} side={THREE.DoubleSide} /></mesh>;
const Door: React.FC<{pos: V3; open?: number; col?: string; glass?: boolean; light?: string}> = ({pos, open = 0, col = '#6A4A2E', glass = false, light = '#FFF3D0'}) => <group position={pos}>
  <mesh position={[0, 1.05, -0.04]}><planeGeometry args={[1.0, 2.1]} /><meshBasicMaterial color={light} /></mesh>
  <Box pos={[-0.55, 0, 0]} size={[0.1, 2.2, 0.16]} r={0.01} color="#EDE8DC" /><Box pos={[0.55, 0, 0]} size={[0.1, 2.2, 0.16]} r={0.01} color="#EDE8DC" /><Box pos={[0, 2.1, 0]} size={[1.2, 0.1, 0.16]} r={0.01} color="#EDE8DC" />
  <group position={[-0.5, 0, 0.04]} rotation={[0, -open * 1.5, 0]}><Box pos={[0.5, 0, 0]} size={[1.0, 2.1, 0.06]} r={0.01} color={col} />{glass && <Box pos={[0.5, 1.2, 0.04]} size={[0.5, 0.6, 0.01]} r={0} color="#CFE3F0" opacity={0.7} />}<Ball pos={[0.88, 1.0, 0.07]} r={0.04} color={GOLD} metal={0.7} /></group></group>;
export const ClosedDoor: React.FC<{glass?: boolean; col?: string}> = ({glass = false, col = '#6A4A2E'}) => <>
  <Ground size={[8, 6]} at={[0, 1]} color="#8A7A66" rough={0.8} /><Wall pos={[0, 1.6, -1]} size={[8, 3.2]} top="#E4DCCB" bot="#CFC5B0" /><Door pos={[0, 0, -0.95]} col={col} glass={glass} light="#2A2A30" />
  <pointLight position={[0, 2.6, 1.5]} intensity={8} distance={7} decay={2} color="#FFF3DC" /></>;

// ---------------------------------------------------------------- 1 corridor with three doors
export const Corridor3: React.FC<{open?: [number, number, number]; carts?: V3[]}> = ({open = [0, 0, 0], carts = []}) => <>
  <Ground size={[14, 18]} at={[0, -5]} color="#B8AE9C" rough={0.5} /><Ground size={[2.6, 18]} at={[0, -5]} y={0.01} color="#2E3A5A" rough={1} />
  <Wall pos={[0, 2.4, -14]} size={[14, 4.8]} top="#E8E2D2" bot="#CFC7B2" /><Wall pos={[-7, 2.4, -5]} rot={[0, Math.PI / 2, 0]} size={[18, 4.8]} top="#E2DCCB" bot="#CAC1AC" /><Wall pos={[7, 2.4, -5]} rot={[0, -Math.PI / 2, 0]} size={[18, 4.8]} top="#E2DCCB" bot="#CAC1AC" />
  <Wall pos={[0, 4.8, -5]} rot={[Math.PI / 2, 0, 0]} size={[14, 18]} top="#F4EEE2" bot="#F4EEE2" />
  {([['SPACEX', 0, '#9FB8D8'], ['TESLA', -4.2, '#FFD9D0'], ['SOLARCITY', 4.2, '#FFF1B8']] as [string, number, string][]).map(([k, x, lc], i) => <group key={k}>
    <Door pos={[x, 0, -13.9]} open={open[i === 0 ? 0 : i === 1 ? 1 : 2]} light={lc} /><MarkSign k={k} pos={[x, 3.1, -13.9]} size={[1.9, 0.7]} /></group>)}
  {[-4, -8, -12].map((z) => <group key={z}><Box pos={[0, 4.6, z]} size={[3.2, 0.1, 0.5]} r={0.02} color="#FFFFFF" emissive="#FFF3D0" glow={0.7} cast={false} /><Glow pos={[0, 4.4, z]} size={2.6} color="#FFF3D0" a={0.18} /></group>)}
  {carts.map((p, i) => <CashCart key={i} pos={p} rot={Math.PI} load={3} />)}
  <pointLight position={[0, 4, -7]} intensity={55} distance={26} decay={2} color="#FFF1D8" /></>;

// ---------------------------------------------------------------- 2 vault room (door in the front wall, full / empty shelves, carts)
export const VaultRoom: React.FC<{fill?: number; door?: number; carts?: {pos: V3; load?: number}[]}> = ({fill = 1, door = 1, carts = []}) => <>
  <Ground size={[14, 22]} at={[0, -5]} color="#CFC6B2" rough={0.35} />
  <Ground size={[8, 11]} at={[0, -8.5]} y={0.012} color="#4A4F5C" rough={0.5} />
  <Wall pos={[0, 3, -14]} size={[8, 6]} top="#6A7080" bot="#4A4F5C" /><Wall pos={[-4, 3, -8.5]} rot={[0, Math.PI / 2, 0]} size={[11, 6]} top="#6A7080" bot="#4A4F5C" /><Wall pos={[4, 3, -8.5]} rot={[0, -Math.PI / 2, 0]} size={[11, 6]} top="#6A7080" bot="#4A4F5C" />
  <Wall pos={[0, 6, -8.5]} rot={[Math.PI / 2, 0, 0]} size={[8, 11]} top="#5A6070" bot="#5A6070" />
  {/* safe-deposit boxes on both side walls */}
  {[-3.9, 3.9].map((x) => Array.from({length: 6}, (_, r) => Array.from({length: 7}, (_, c) => <Box key={`${x}${r}${c}`} pos={[x * 0.985, 0.7 + r * 0.5, -4.5 - c * 1.2]} size={[0.06, 0.4, 0.95]} r={0.01} color={(r + c) % 2 ? '#8A92A4' : '#9AA2B4'} metal={0.5} />)))}
  {/* cash shelves on the back wall */}
  {[0.4, 1.3, 2.2, 3.1].map((y, r) => <Box key={y} pos={[0, y, -13.4]} size={[7, 0.06, 1.0]} r={0.01} color="#5E6678" metal={0.4} />)}
  {[0.4, 1.3, 2.2, 3.1].map((y, r) => Array.from({length: 9}, (_, i) => (i / 9 < fill - r * 0.02) && <group key={`${r}${i}`}><Box pos={[-3.2 + i * 0.8, y + 0.06, -13.4]} size={[0.62, 0.5, 0.7]} r={0.02} color="#9CC48A" /><Box pos={[-3.2 + i * 0.8, y + 0.06, -13.4]} size={[0.12, 0.505, 0.705]} r={0} color={GOLD} /></group>))}
  <Glow pos={[0, 2.2, -12]} size={8} color="#FFD58A" a={0.18 * fill} />
  {/* the thick round door in the FRONT wall (z = -2), opened by `door` 0..1 */}
  <Box pos={[-3.3, 0, -2]} size={[1.4, 6, 0.9]} r={0.02} color="#8A92A4" metal={0.4} /><Box pos={[3.3, 0, -2]} size={[1.4, 6, 0.9]} r={0.02} color="#8A92A4" metal={0.4} /><Box pos={[0, 4.4, -2]} size={[8, 1.6, 0.9]} r={0.02} color="#8A92A4" metal={0.4} /><Box pos={[0, 0, -2]} size={[5.2, 0.5, 0.9]} r={0.02} color="#8A92A4" metal={0.4} />
  <group position={[2.6, 2.4, -1.6]} rotation={[0, door * 1.4, 0]}><group position={[-2.6, 0, 0]}><mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[2.4, 2.4, 0.5, 64]} /><meshStandardMaterial color="#B9C0CE" metalness={0.55} roughness={0.35} /></mesh>
    {Array.from({length: 4}, (_, k) => <mesh key={k} position={[0, 0, 0.3]} rotation={[0, 0, k * Math.PI / 4]}><boxGeometry args={[2.2, 0.12, 0.1]} /><meshStandardMaterial color="#5E6678" metalness={0.6} /></mesh>)}<mesh position={[0, 0, 0.34]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.3, 0.3, 0.14, 32]} /><meshStandardMaterial color="#D9DEE8" metalness={0.7} roughness={0.25} /></mesh></group></group>
  {carts.map((c, i) => <CashCart key={i} pos={c.pos} rot={Math.PI / 2} load={c.load ?? 3} />)}
  <pointLight position={[0, 5, -8]} intensity={110} distance={22} decay={2} color="#FFE9C8" /><pointLight position={[0, 4, 2]} intensity={50} distance={16} decay={2} color="#FFF3DC" /></>;

// ---------------------------------------------------------------- 3 nursery (night, quiet)
export const Nursery: React.FC<{t: number}> = ({t}) => <>
  <Ground size={[8, 8]} color="#4A4260" rough={1} /><Wall pos={[0, 1.6, -3]} size={[8, 3.2]} top="#2A3358" bot="#1E2646" /><Wall pos={[-3.5, 1.6, 0]} rot={[0, Math.PI / 2, 0]} size={[7, 3.2]} top="#262E50" bot="#1A2140" />
  {/* crib: frame, mattress, bars on three sides, empty */}
  <Box pos={[0, 0.4, -1.8]} size={[1.3, 0.1, 2.0]} r={0.02} color="#D8C8A8" /><Box pos={[0, 0.5, -1.8]} size={[1.2, 0.12, 1.9]} r={0.04} color="#F4F0E8" />
  {Array.from({length: 11}, (_, i) => <group key={i}><Cyl pos={[-0.62, 0.5, -2.7 + i * 0.18]} r={0.015} h={0.8} color="#D8C8A8" /><Cyl pos={[0.62, 0.5, -2.7 + i * 0.18]} r={0.015} h={0.8} color="#D8C8A8" /></group>)}
  {[-0.62, 0.62].map((x) => <Box key={x} pos={[x, 1.3, -1.8]} size={[0.04, 0.04, 1.9]} r={0} color="#D8C8A8" />)}<Box pos={[0, 0.4, -2.78]} size={[1.3, 1.0, 0.05]} r={0.01} color="#D8C8A8" />
  {/* mobile of stars over the crib, swaying */}
  <Cyl pos={[0, 2.3, -1.8]} r={0.01} h={0.9} color="#C9CED8" />{[0, 1, 2, 3].map((k) => <Ball key={k} pos={[Math.cos(k * 1.57 + t) * 0.35, 2.2 - (k % 2) * 0.12, -1.8 + Math.sin(k * 1.57 + t) * 0.35]} r={0.07} color={GOLD} emissive={GOLD} glow={0.6} cast={false} />)}
  {/* shelf with a paper crane, rocking chair, night light + moon window */}
  <Box pos={[2.1, 1.3, -2.9]} size={[1.2, 0.05, 0.3]} r={0.01} color="#C9A06A" /><Box pos={[1.9, 1.38, -2.9]} size={[0.16, 0.12, 0.16]} r={0.02} color="#F4EFE2" /><Box pos={[2.2, 1.32, -2.9]} size={[0.3, 0.05, 0.2]} r={0.01} color="#2E5A8A" />
  <Box pos={[-2.3, 0, -0.8]} size={[0.7, 0.45, 0.7]} r={0.05} color="#7A5A44" /><Box pos={[-2.65, 0.45, -0.8]} size={[0.12, 0.8, 0.7]} r={0.04} color="#7A5A44" />
  <Ball pos={[1.5, 0.2, -2.5]} r={0.16} color="#FFE7B0" emissive="#FFC060" glow={2} cast={false} /><Glow pos={[1.5, 0.25, -2.4]} size={3.6} color="#FFC060" a={0.5} />
  <Box pos={[-1.8, 1.7, -2.97]} size={[1.2, 1.4, 0.04]} r={0} color="#1B2650" emissive="#9FB2F0" glow={0.35} /><Ball pos={[-1.5, 2.1, -2.93]} r={0.16} color="#F4F4EE" emissive="#F4F4EE" glow={1} cast={false} />
  <pointLight position={[1.5, 0.6, -2.4]} intensity={6} distance={5} decay={2} color="#FFC060" /></>;

// ---------------------------------------------------------------- 4 shop office (glass corner office + payroll window + boardroom desk) - the person's desk is in the scene, the glass in `front`
export const ShopOffice: React.FC<{ring?: number; calendar?: string}> = ({ring = 0, calendar = 'DEC 2008'}) => <>
  <Ground size={[12, 10]} color="#8C8E94" rough={0.6} /><Wall pos={[0, 1.7, -4]} size={[12, 3.4]} top="#D8D2C2" bot="#B8B2A0" /><Wall pos={[-4, 1.7, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 3.4]} top="#D0CAB8" bot="#B0AA98" />
  <Box pos={[0, 0, -2.6]} size={[2.2, 0.76, 1.0]} r={0.03} color="#6B4429" /><Box pos={[0, 0.76, -2.6]} size={[2.3, 0.05, 1.1]} r={0.02} color="#3E2717" /><Box pos={[0, 0, -3.4]} size={[0.6, 0.5, 0.6]} r={0.05} color="#2A3350" /><Box pos={[0, 0.5, -3.65]} size={[0.6, 0.7, 0.08]} r={0.04} color="#2A3350" />
  <DeskPhone pos={[-0.7, 0.81, -2.55]} ring={ring} /><Box pos={[0.4, 0.81, -2.4]} size={[0.3, 0.012, 0.15]} r={0} color="#EAF4FC" />{/* checkbook */}
  <Cyl pos={[0.9, 0.81, -2.7]} r={0.07} h={0.02} color="#2A2E3A" /><Cyl pos={[0.9, 0.83, -2.7]} r={0.012} h={0.36} color="#2A2E3A" /><Ball pos={[0.85, 1.2, -2.65]} r={0.07} color="#FFE7B0" emissive="#FFC060" glow={2} cast={false} />
  {/* payroll window with counter + sliding tray (left), whiteboard, calendar, Christmas lights */}
  <Box pos={[-3.2, 0, -2.0]} size={[0.9, 1.0, 2.6]} r={0.03} color="#8A6A44" /><Box pos={[-3.2, 1.0, -2.0]} size={[1.0, 0.05, 2.7]} r={0.01} color="#3E2717" />
  <Box pos={[-3.9, 1.9, -2.0]} size={[0.05, 1.3, 2.4]} r={0} color="#CFE3F0" opacity={0.35} /><MarkSign k="TESLA" pos={[-3.88, 2.9, -2.0]} size={[1.1, 0.4]} rot={[0, Math.PI / 2, 0]} />
  <Box pos={[2.2, 1.9, -3.97]} size={[2.4, 1.4, 0.05]} r={0} color="#F4F4F2" /><Box pos={[-2.0, 2.4, -3.97]} size={[0.6, 0.7, 0.03]} r={0} color="#FFFFFF" />
  {Array.from({length: 18}, (_, i) => <Ball key={i} pos={[-5.5 + i * 0.65, 3.1 - Math.abs(Math.sin(i * 0.9)) * 0.2, -3.9]} r={0.06} color={['#E63946', '#FFD58A', '#9CC48A', '#9FB2F0'][i % 4]} emissive={['#E63946', '#FFD58A', '#9CC48A', '#9FB2F0'][i % 4]} glow={1.2} cast={false} />)}
  <pointLight position={[0, 3, -1]} intensity={60} distance={14} decay={2} color="#FFF1D8" /></>;
export const DeskPhone: React.FC<{pos: V3; ring?: number}> = ({pos, ring = 0}) => <group position={pos} rotation={[0, 0, Math.sin(ring * 60) * 0.03 * (ring > 0 ? 1 : 0)]}>
  <Box pos={[0, 0, 0]} size={[0.3, 0.09, 0.22]} r={0.03} color="#1E1E22" /><Box pos={[0, 0.09, 0]} size={[0.28, 0.05, 0.07]} r={0.02} color="#1E1E22" rot={[0, 0, ring > 0 ? 0.05 : 0]} /><Box pos={[0.06, 0.1, 0.07]} size={[0.14, 0.01, 0.08]} r={0} color="#8A92A4" />
  <Box pos={[0.2, 0, 0.05]} size={[0.1, 0.012, 0.012]} r={0} color="#1E1E22" /></group>;

// ---------------------------------------------------------------- 5 fax machine with a page feeding out (progress 0..1)
export const FaxMachine: React.FC<{pos: V3; feed?: number; paperTex?: THREE.Texture | null}> = ({pos, feed = 0, paperTex}) => <group position={pos}>
  <Box pos={[0, 0.8, 0]} size={[0.9, 0.3, 0.6]} r={0.04} color="#D8D4C6" /><Box pos={[0, 0, 0]} size={[1.0, 0.8, 0.7]} r={0.03} color="#BDB8A8" />
  <Box pos={[0.25, 1.1, 0.05]} size={[0.36, 0.06, 0.2]} r={0.01} color="#2A2E3A" emissive="#9FE0A8" glow={0.4} /><Box pos={[-0.2, 1.1, 0.12]} size={[0.3, 0.02, 0.16]} r={0.01} color="#B8B2A0" />
  <Box pos={[0, 1.1, 0.12]} size={[0.66, 0.02, 0.5]} r={0} color="#B8B2A0" /><Box pos={[0, 1.12, 0.1 + feed * 0.2]} size={[0.62, 0.012, 0.45 * feed]} r={0} color="#F6F3EA" />
  {paperTex && feed > 0.2 && <mesh position={[0, 0.9 + feed * 0.1, 0.42 + feed * 0.55]} rotation={[-1.2, 0, 0]}><planeGeometry args={[0.6, 0.72]} /><meshBasicMaterial map={paperTex} toneMapped={false} side={THREE.DoubleSide} /></mesh>}</group>;

// ---------------------------------------------------------------- 6 class photo texture (1980s: rows of faceless kids, one circled) + framed photo
export const classPhotoTex = () => drawTex('classphoto', 1200, 750, (g, w, h) => {
  g.fillStyle = '#C9B79A'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#DCCBAE'); gr.addColorStop(1, '#B8A688'); g.fillStyle = gr; g.fillRect(40, 40, w - 80, h - 80);
  g.fillStyle = '#A8B88A'; g.fillRect(40, 440, w - 80, h - 480);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 9 - r; i++) { const x = 140 + i * (w - 280) / (8 - r) + (r % 2) * 20, y = 200 + r * 140; g.fillStyle = ['#1F2E55', '#5A4A3A', '#3A5A4A', '#7A3E3E'][(i + r) % 4]; g.beginPath(); g.roundRect(x - 34, y + 20, 68, 100, 18); g.fill(); g.fillStyle = ['#E8C4A0', '#C99A70', '#F0D2B4'][(i * 2 + r) % 3]; g.beginPath(); g.arc(x, y, 30, 0, 7); g.fill(); g.fillStyle = ['#3A2A1E', '#7A5638', '#C9A24A', '#1E1A18'][(i + r * 2) % 4]; g.beginPath(); g.arc(x, y - 8, 31, Math.PI, 0); g.fill(); }
  g.strokeStyle = '#E63946'; g.lineWidth = 10; g.beginPath(); g.ellipse(140 + 2 * (w - 280) / 8 + 20, 340, 56, 72, 0, 0, 7); g.stroke();
  g.fillStyle = '#F4EFE2'; g.fillRect(40, h - 100, w - 80, 60); g.font = `34px "${FONT.type}"`; g.fillStyle = '#1B2340'; g.textAlign = 'center'; g.fillText('PRETORIA BOYS · CLASS OF 1983', w / 2, h - 58); });
export const Frame: React.FC<{pos: V3; size?: [number, number]; tex?: THREE.Texture | null; down?: boolean; rot?: V3}> = ({pos, size = [0.5, 0.38], tex, down = false, rot = [0, 0, 0]}) => <group position={pos} rotation={down ? [-Math.PI / 2 + 0.1, 0, 0.3] : rot}>
  <Box pos={[0, 0, 0]} size={[size[0] + 0.06, size[1] + 0.06, 0.03]} r={0.01} color="#5A3E28" />{tex && !down && <mesh position={[0, size[1] / 2, 0.02]}><planeGeometry args={size} /><meshBasicMaterial map={tex} toneMapped={false} /></mesh>}</group>;

// ---------------------------------------------------------------- 7 kitchen (table, chairs, window, plate)
export const Kitchen: React.FC<{plate?: boolean}> = ({plate = true}) => <>
  <Ground size={[9, 8]} color="#A88C68" rough={0.7} /><Wall pos={[0, 1.6, -3]} size={[9, 3.2]} top="#F0E6CC" bot="#D8CCAE" /><Wall pos={[-3.5, 1.6, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 3.2]} top="#E8DEC2" bot="#D0C4A6" />
  <Box pos={[0, 0, -1.2]} size={[1.9, 0.76, 1.1]} r={0.03} color="#8A5A34" /><Box pos={[0, 0.76, -1.2]} size={[2.0, 0.05, 1.2]} r={0.02} color="#E8E2D0" />
  {[[-1.5, -1.2], [1.5, -1.2]].map(([x, z], i) => <group key={i}><Box pos={[x, 0, z]} size={[0.5, 0.46, 0.5]} r={0.04} color="#7A5A44" /><Box pos={[x + (i ? 0.22 : -0.22), 0.46, z]} size={[0.06, 0.55, 0.5]} r={0.03} color="#7A5A44" /></group>)}
  {plate && <Plate pos={[0, 0.81, -1.2]} txt="$234" full />}<Cyl pos={[-0.7, 0.81, -1.0]} r={0.05} h={0.12} color="#CFE3F0" opacity={0.7} /><Box pos={[0.75, 0.81, -1.2]} size={[0.03, 0.012, 0.22]} r={0} color="#C9CED8" metal={0.6} />
  <Box pos={[-1.0, 1.8, -2.97]} size={[1.6, 1.2, 0.04]} r={0} color="#BFD8EC" emissive="#FFFFFF" glow={0.3} /><Box pos={[-1.0, 1.8, -2.93]} size={[0.04, 1.2, 0.02]} r={0} color="#F4F4F0" /><Box pos={[-1.0, 1.8, -2.93]} size={[1.6, 0.04, 0.02]} r={0} color="#F4F4F0" />
  <Box pos={[2.2, 0, -2.6]} size={[1.0, 0.9, 0.6]} r={0.03} color="#E8E2D0" /><Box pos={[2.2, 0.9, -2.6]} size={[1.05, 0.05, 0.65]} r={0.01} color="#8A8E96" />
  <pointLight position={[0, 2.8, 0]} intensity={14} distance={9} decay={2} color="#FFF3DC" /></>;

// ---------------------------------------------------------------- 8 court desk (judge's bench corner)
export const CourtDesk: React.FC = () => <>
  <Ground size={[10, 8]} color="#7A5A3A" rough={0.6} /><Wall pos={[0, 2, -3.2]} size={[10, 4]} top="#5A4A3A" bot="#3E3226" />
  <Box pos={[0, 0, -1.4]} size={[3.4, 1.2, 1.0]} r={0.04} color="#5A3A22" /><Box pos={[0, 1.2, -1.4]} size={[3.5, 0.08, 1.1]} r={0.02} color="#3E2717" />
  <Box pos={[0.9, 1.28, -1.3]} size={[0.5, 0.1, 0.5]} r={0.03} color="#3E2717" /><Cyl pos={[0.9, 1.38, -1.3]} r={0.04} h={0.3} color="#7A4A22" rot={[0, 0, 1.2]} /><Box pos={[-0.8, 1.28, -1.2]} size={[0.8, 0.2, 0.16]} r={0.02} color={GOLD} metal={0.5} />
  <Box pos={[-0.3, 1.3, -1.5]} size={[0.5, 0.04, 0.6]} r={0.01} color="#F4EFE2" />
  <Cyl pos={[-2.3, 0, -2.4]} r={0.03} h={2.8} color="#C9A24A" metal={0.6} /><mesh position={[-1.95, 2.3, -2.4]}><planeGeometry args={[0.7, 0.9]} /><meshBasicMaterial toneMapped={false} side={THREE.DoubleSide} map={drawTex('flagus2', 160, 200, (g, w, h) => { for (let k = 0; k < 13; k++) { g.fillStyle = k % 2 ? '#FFF' : '#B22234'; g.fillRect(0, k * h / 13, w, h / 13 + 1); } g.fillStyle = '#3C3B6E'; g.fillRect(0, 0, w * 0.45, h * 7 / 13); })} /></mesh>
  <mesh position={[0.6, 2.7, -3.17]}><circleGeometry args={[0.55, 40]} /><meshBasicMaterial toneMapped={false} map={drawTex('seal', 200, 200, (g, w, h) => { g.fillStyle = '#C9A24A'; g.beginPath(); g.arc(100, 100, 98, 0, 7); g.fill(); g.fillStyle = '#1B2340'; g.beginPath(); g.arc(100, 100, 78, 0, 7); g.fill(); g.fillStyle = '#C9A24A'; g.font = `44px "${FONT.title}"`; g.textAlign = 'center'; g.fillText('LAW', 100, 114); })} /></mesh>
  <pointLight position={[0, 3, 1]} intensity={14} distance={9} decay={2} color="#FFE9C8" /></>;

// ---------------------------------------------------------------- 9 airplane cabin (window + seat back + tray)
export const Airplane: React.FC<{t: number}> = ({t}) => <>
  <Ground size={[6, 8]} color="#6A6E7A" rough={1} /><Wall pos={[-1.6, 1.4, 0]} rot={[0, Math.PI / 2, 0]} size={[8, 2.8]} top="#E8E8EC" bot="#CBCBD4" />
  <mesh position={[-1.585, 1.3, -0.8]} rotation={[0, Math.PI / 2, 0]}><planeGeometry args={[0.52, 0.7]} /><meshBasicMaterial color="#F4F4F2" /></mesh><mesh position={[-1.57, 1.3, -0.8]} rotation={[0, Math.PI / 2, 0]}><planeGeometry args={[0.42, 0.56]} /><meshBasicMaterial toneMapped={false} map={drawTex('skywin', 128, 160, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#5FA8E8'); gr.addColorStop(1, '#CFE6FF'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#FFF'; [[30, 100, 50], [90, 120, 40], [60, 60, 30]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x - (t * 20) % 150 + 20, y, r / 2, 0, 7); g.fill(); }); })} /></mesh>
  <Box pos={[1.1, 0, 1.8]} size={[1.0, 1.3, 0.35]} r={0.1} color="#3A4A7A" /><Box pos={[1.1, 0.6, 2.0]} size={[0.9, 0.04, 0.5]} r={0.01} color="#C9CED8" /><Box pos={[0, 0, -0.9]} size={[1.0, 0.5, 0.5]} r={0.06} color="#3A4A7A" /><Box pos={[0, 0.5, -1.2]} size={[1.0, 0.9, 0.18]} r={0.08} color="#3A4A7A" />
  <Box pos={[-1.2, 2.7, -0.2]} size={[0.5, 0.1, 3]} r={0.04} color="#F4F4F2" /><pointLight position={[-0.5, 2.2, 0]} intensity={6} distance={6} decay={2} color="#FFF3DC" /></>;

// ---------------------------------------------------------------- 10 campus gate (brick pillars, iron gate, plaque, bin)
export const CampusGate: React.FC = () => <>
  <Ground size={[30, 24]} at={[0, -4]} color="#8FB070" rough={1} /><Ground size={[6, 24]} at={[0, -4]} y={0.012} color="#B8AE9C" />
  <Wall pos={[0, 5, -16]} size={[30, 10]} top="#BFD8EC" bot="#E8EEF4" />
  {[-3, 3].map((x) => <group key={x}><Box pos={[x, 0, -3]} size={[1.0, 3.6, 1.0]} r={0.04} color="#A8573A" /><Box pos={[x, 3.6, -3]} size={[1.25, 0.25, 1.25]} r={0.03} color="#E8E2D0" /><Ball pos={[x, 4.0, -3]} r={0.22} color="#E8E2D0" /></group>)}
  {Array.from({length: 11}, (_, i) => <Cyl key={i} pos={[-2.5 + i * 0.5, 0, -3]} r={0.03} h={3.0} color="#1E1E22" />)}<Box pos={[0, 2.9, -3]} size={[5, 0.08, 0.08]} r={0} color="#1E1E22" /><Box pos={[0, 0.3, -3]} size={[5, 0.08, 0.08]} r={0} color="#1E1E22" />
  <mesh position={[0, 3.55, -2.98]}><planeGeometry args={[3, 0.5]} /><meshBasicMaterial toneMapped={false} map={drawTex('gatesign', 600, 100, (g, w, h) => { g.fillStyle = '#1B2A55'; g.fillRect(0, 0, w, h); g.font = `46px "${FONT.title}"`; g.fillStyle = GOLD; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('GRADUATE SCHOOL', w / 2, h / 2 + 4); })} /></mesh>
  <Cyl pos={[4.2, 0, 0.5]} r={0.24} rTop={0.27} h={0.8} color="#4A5A4A" /><Cyl pos={[4.2, 0.8, 0.5]} r={0.28} h={0.04} color="#2E3A2E" />
  {[[-9, -8], [9, -9], [-12, 2], [12, 3]].map(([x, z], i) => <group key={i}><Cyl pos={[x, 0, z]} r={0.25} rTop={0.18} h={3} color="#6A4A2E" /><Ball pos={[x, 4.2, z]} r={1.8} color="#4E8A48" rough={1} /></group>)}</>;

// ---------------------------------------------------------------- 11 school hall (lockers, notice board, clock, doors)
export const SchoolHall: React.FC = () => <>
  <Ground size={[8, 22]} at={[0, -6]} color="#C9C2B0" rough={0.5} /><Wall pos={[0, 1.6, -17]} size={[8, 3.2]} top="#E8E0C8" bot="#CFC7AE" /><Wall pos={[0, 3.2, -6]} rot={[Math.PI / 2, 0, 0]} size={[8, 22]} top="#F2ECDC" bot="#F2ECDC" />
  {[-3.9, 3.9].map((x, sd) => <group key={x}><Wall pos={[x, 1.6, -6]} rot={[0, sd ? -Math.PI / 2 : Math.PI / 2, 0]} size={[22, 3.2]} top="#D8D2BE" bot="#BEB8A2" />
    {Array.from({length: 14}, (_, i) => <Box key={i} pos={[x * 0.97, 0, -1 - i * 1.0]} size={[0.5, 2.0, 0.86]} r={0.02} color={i % 3 === 0 ? '#3A6A8A' : i % 3 === 1 ? '#4A7A5A' : '#3A5A8A'} />)}</group>)}
  <Box pos={[-3.4, 1.6, -9]} size={[0.06, 1.0, 1.6]} r={0.01} color="#8A6A44" /><Box pos={[-3.36, 1.6, -9]} size={[0.04, 0.85, 1.45]} r={0} color="#C9A06A" />{[0, 1, 2].map((i) => <Box key={i} pos={[-3.32, 1.7 - (i % 2) * 0.3, -9.4 + i * 0.4]} size={[0.01, 0.3, 0.26]} r={0} color={['#F4EFE2', '#FFE48A', '#DCE8F4'][i]} />)}
  <group position={[0, 2.8, -16.9]}><mesh><circleGeometry args={[0.3, 32]} /><meshStandardMaterial color="#F4EFE2" /></mesh><mesh position={[0, 0, -0.01]}><circleGeometry args={[0.34, 32]} /><meshStandardMaterial color="#2A2E3A" /></mesh><mesh position={[0, 0.08, 0.01]}><boxGeometry args={[0.025, 0.18, 0.01]} /><meshStandardMaterial color="#1B2340" /></mesh></group>
  {[0.7, 3.1, 5.6].map((z, i) => <Box key={i} pos={[-3.88, 0, -14 + z]} size={[0.06, 2.1, 0.9]} r={0.01} color="#7A5A3A" />)}
  {[-5, -10, -15].map((z) => <group key={z}><Box pos={[0, 3.0, z]} size={[1.6, 0.08, 0.3]} r={0.02} color="#FFF" emissive="#FFF3D0" glow={0.6} cast={false} /><Glow pos={[0, 2.9, z]} size={2.4} color="#FFF3D0" a={0.15} /></group>)}
  <pointLight position={[0, 2.0, -6]} intensity={16} distance={20} decay={2} color="#FFF3DC" /></>;

// ---------------------------------------------------------------- 12 Twitter tower (night street, crane, sign hoist 0..1)
export const TwitterTower: React.FC<{hoist: number}> = ({hoist}) => <>
  <Ground size={[60, 40]} at={[0, -8]} color="#2A2B33" rough={0.9} /><Ground size={[60, 6]} at={[0, 4]} y={0.01} color="#34353E" />
  <Tower pos={[0, 0, -12]} size={[9, 26, 8]} seed={41} lit={0.55} /><Skyline n={22} x={[-45, 45]} z={[-50, -22]} h={[20, 70]} seed={6} />
  <Tower pos={[-14, 0, -14]} size={[9, 30, 8]} seed={42} /><Tower pos={[15, 0, -15]} size={[10, 34, 8]} seed={43} />
  {/* crane: mast, jib, cable, the hoisted sign */}
  <Box pos={[6.2, 0, -7.6]} size={[0.5, 30, 0.5]} r={0.02} color="#E8A020" /><Box pos={[2, 30, -7.6]} size={[12, 0.4, 0.4]} r={0.02} color="#E8A020" /><Cyl pos={[-1.2, lerp(30, 17.4, 1), -7.6]} r={0.02} h={0} color="#3A3A3A" />
  <Cyl pos={[-1.2, lerp(30, 28 - hoist * 12, 1) , -7.6]} r={0.02} h={Math.max(0.1, 30 - (28 - hoist * 12))} color="#3A3A3A" />
  <mesh position={[-1.2, 28 - hoist * 12 - 0.9, -7.45]}><planeGeometry args={[3.2, 1.8]} /><meshBasicMaterial map={markTex('TWITTER')} toneMapped={false} side={THREE.DoubleSide} /></mesh>
  <Glow pos={[-1.2, 28 - hoist * 12 - 0.9, -7.2]} size={6} color="#1DA1F2" a={0.4} />
  {[-9, -3, 3, 9].map((x) => <group key={x}><Cyl pos={[x, 0, 2.2]} r={0.06} h={4.6} color="#2A2E3A" /><Glow pos={[x, 4.7, 2.2]} size={2.4} color="#FFD58A" a={0.8} /><pointLight position={[x, 4.6, 2.2]} intensity={20} distance={9} decay={2} color="#FFC060" /></group>)}</>;

// ---------------------------------------------------------------- FX: rocket launch + fail, confetti, clapping silhouettes
export const RocketLaunch: React.FC<{t: number; pos: V3; failAt?: number}> = ({t, pos, failAt = 1.6}) => {
  const lift = t < 0 ? 0 : Math.min(t, failAt) ** 2 * 1.8, wob = t > 0.5 ? Math.sin(t * 9) * 0.05 * (t - 0.5) : 0; const boom = t - failAt; const gone = boom > 0;
  return <group>
    {!gone && <group position={[pos[0], pos[1] + lift, pos[2]]} rotation={[0, 0, wob]}><Rocket pos={[0, 0, 0]} h={6.5} />{t > 0 && <><Glow pos={[0, -0.2, 0]} size={5} color="#FFB347" a={0.9} /><Cyl pos={[0, 0, 0]} r={0.25} rTop={0.6} h={-1.4 - Math.sin(t * 30) * 0.2} color="#FFD58A" emissive="#FF9A2E" glow={1.5} cast={false} /></>}</group>}
    {t > 0 && Array.from({length: 10}, (_, i) => <Ball key={'s' + i} pos={[pos[0] + (seeded(i) - 0.5) * (1 + t * 2), pos[1] + 0.4 + i * 0.25, pos[2] + (seeded(i + 9) - 0.5) * (1 + t)]} r={0.4 + t * 0.35} color="#D8D8DC" opacity={Math.max(0, 0.7 - i * 0.04 - boom * 0.2)} cast={false} />)}
    {gone && <><Ball pos={[pos[0], pos[1] + lift + 2, pos[2]]} r={Math.min(3.5, boom * 6)} color="#FFB347" emissive="#FF7A1E" glow={1.6} opacity={Math.max(0, 1 - boom * 0.8)} cast={false} /><Glow pos={[pos[0], pos[1] + lift + 2, pos[2]]} size={14} color="#FFB347" a={Math.max(0, 1 - boom * 0.7)} />
      {Array.from({length: 14}, (_, i) => <Box key={'d' + i} pos={[pos[0] + Math.cos(i) * boom * 3 * (1 + seeded(i)), pos[1] + lift + 2 + Math.sin(i * 1.7) * boom * 2.5 - boom * boom * 2.2, pos[2] + Math.sin(i) * boom * 2]} rot={[boom * 5 + i, boom * 3, i]} size={[0.25, 0.25, 0.5]} r={0.02} color={i % 2 ? '#F4F4F2' : '#1A1A1E'} cast={false} />)}</>}
  </group>; };
export const Confetti: React.FC<{t: number; n?: number; area?: [number, number, number, number]; y0?: number}> = ({t, n = 60, area = [-6, 6, -6, 2], y0 = 7}) => <>{Array.from({length: n}, (_, i) => {
  const sp = 0.6 + seeded(i) * 0.8, y = y0 - ((t * sp * 2 + seeded(i + 3) * y0) % y0); return <Box key={i} pos={[lerp(area[0], area[1], seeded(i + 7)) + Math.sin(t * 2 + i) * 0.3, y, lerp(area[2], area[3], seeded(i + 11))]} rot={[t * 3 + i, t * 2, i]} size={[0.14, 0.02, 0.1]} r={0} color={['#FCA311', '#FFFFFF', '#F35B04', '#9FB2F0'][i % 4]} emissive={['#FCA311', '#FFFFFF', '#F35B04', '#9FB2F0'][i % 4]} glow={0.55} cast={false} />; })}</>;
export const ClapSilhouette: React.FC<{pos: V3; t: number; seed?: number; col?: string}> = ({pos, t, seed = 0, col = '#141B38'}) => {
  const a = Math.sin(t * 9 + seed * 2) * 0.5; return <group position={pos}><Silhouette pos={[0, 0, 0]} seed={seed} col={col} />
    {[-1, 1].map((s) => <Box key={s} pos={[s * (0.12 + Math.abs(a) * 0.05), 1.0, 0.2]} rot={[-1.0, 0, s * a]} size={[0.09, 0.45, 0.09]} r={0.04} color={col} rough={1} />)}</group>; };
export {CashCart, Plate};

// ---------------------------------------------------------------- preview: 14 segments x 2 s, one per item
const K = (t: number, ks: [number, V3, V3, number][]) => cam3At(t, ks.map(([a, p, l, f]) => [a, {pos: p, look: l, fov: f}] as Cam3Key), eio);
const INL = {sun: [0, 6, 4] as V3, sunColor: '#FFF4DE', sunI: 1.0, sky: '#EDE6D6', bounce: '#B8A88E', ambI: 1.3};
export const ElonItemsPreview: React.FC = () => {
  const t = useCurrentFrame() / FPS, SEG = 2, seg = Math.min(13, Math.floor(t / SEG)), u = t - seg * SEG, o = u / SEG;
  const lt = (extra: any = {}) => ({...INL, fog: ['#E4DCCB', 18, 50] as [string, number, number], focus: [0, 0, -4] as V3, span: 10, ...extra});
  const W_ = (cam: any, scene: React.ReactNode, extra: any = {}, sky = '#E4DCCB', actors: any[] = []) => <World cam={cam} light={lt(extra)} sky={[sky, sky]} scene={scene} actors={actors} between={<BrandVig k={0.35} gold={0.05} />} />;
  switch (seg) {
    case 0: return W_(K(u, [[0, [0, 1.7, 3], [0, 1.8, -13], 50], [2, [0, 1.7, -3], [0, 1.8, -13], 46]]), <Corridor3 open={[eout(prog(u, 0.5, 1.3)), 0, 0]} />);
    case 1: return W_(K(u, [[0, [0, 2.6, 3.5], [0, 2.4, -12], 52], [2, [0, 2.4, 1.0], [0, 2.2, -12], 50]]), <VaultRoom fill={1} door={1} carts={[{pos: [-1.2, 0, -5]}, {pos: [1.4, 0, -6.5]}]} />);
    case 2: return W_(K(u, [[0, [0, 2.6, 3.5], [0, 2.4, -12], 52], [2, [0, 2.4, 1.0], [0, 2.2, -12], 50]]), <VaultRoom fill={0.0} door={1} />);
    case 3: return W_(K(u, [[0, [1.2, 1.6, 2.4], [0, 0.9, -1.8], 52], [2, [0.5, 1.3, 1.3], [0, 0.7, -2.0], 46]]), <Nursery t={u} />, {sunI: 0.15, ambI: 0.55}, '#1E2646');
    case 4: return W_(K(u, [[0, [1.5, 2.0, 3.4], [-0.5, 1.0, -2.8], 52], [2, [0.8, 1.6, 1.4], [-0.4, 0.9, -2.7], 46]]), <ShopOffice ring={u} />);
    case 5: return W_(K(u, [[0, [0.9, 1.9, 3.4], [0.5, 0.7, 0], 40], [2, [0.6, 1.6, 2.7], [0.5, 0.7, 0], 38]]), <><Ground size={[6, 6]} color="#B8AE9C" /><FaxMachine pos={[0, 0, 0]} feed={eout(o)} /><DeskPhone pos={[1.2, 0.5, 0]} ring={u} /><Box pos={[1.2, 0, 0]} size={[0.8, 0.5, 0.6]} color="#6B4429" /></>);
    case 6: return W_(K(u, [[0, [0, 1.4, 2.4], [0, 1.2, 0], 40], [2, [0, 1.3, 1.5], [0, 1.2, 0], 36]]), <><Ground size={[6, 6]} color="#B8AE9C" /><Wall pos={[0, 1.6, -0.3]} size={[6, 3.2]} top="#E4DCCB" bot="#CFC5B0" /><Frame pos={[0, 0.9, 0]} size={[1.2, 0.75]} tex={classPhotoTex()} /></>);
    case 7: return W_(K(u, [[0, [2.4, 2.4, 4.4], [0, 0.9, -1.2], 50], [2, [1.2, 1.8, 3.2], [0, 0.9, -1.2], 44]]), <Kitchen />);
    case 8: return W_(K(u, [[0, [0, 2.0, 4.8], [0, 1.4, -1.4], 50], [2, [0.6, 1.8, 3.4], [0, 1.4, -1.4], 44]]), <CourtDesk />);
    case 9: return W_(K(u, [[0, [0.9, 1.7, 3.0], [-1.4, 1.2, -0.8], 56], [2, [0.2, 1.5, 2.2], [-1.4, 1.2, -0.8], 52]]), <Airplane t={u} />);
    case 10: return W_(K(u, [[0, [0, 2.0, 9], [0, 2.4, -3], 50], [2, [0, 1.8, 6], [0, 2.4, -3], 46]]), <CampusGate />, {sunI: 2.0}, '#BFD8EC');
    case 11: return W_(K(u, [[0, [0, 1.6, 1], [0, 1.4, -14], 56], [2, [0, 1.6, -3], [0, 1.4, -14], 52]]), <SchoolHall />);
    case 12: return W_(K(u, [[0, [-2, 8, 14], [-1.2, 20, -8], 50], [2, [-1.5, 12, 10], [-1.2, 21, -8], 40]]), <TwitterTower hoist={eio(o)} />, {sunI: 0.2, ambI: 0.6}, '#0B1230');
    default: return W_(K(u, [[0, [0, 3, 12], [0, 3, -2], 50], [2, [0, 3, 10], [0, 3, -2], 50]]), <><Ground size={[30, 20]} color="#2A2B33" /><RocketLaunch t={u * 1.4} pos={[0, 0, -3]} failAt={1.6} /><Confetti t={u} area={[-5, 5, -2, 4]} />{[-3, -1.8, -0.6, 0.6, 1.8, 3].map((x, i) => <ClapSilhouette key={i} pos={[x, 0, 4]} t={u} seed={i} />)}</>, {sunI: 0.6}, '#2A3358');
  }
};

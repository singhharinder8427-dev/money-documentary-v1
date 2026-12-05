/* "How Elon Musk Became the First Trillionaire" - 3D places (step 2, 5 Dec 2026). Claude's own designs (CLAUDE.md 3f).
 * HERO OBJECT: the richest-people split-flap scoreboard in a bank lobby. It returns 8+ times; the rows flip between years. */
import React from 'react';
import {AbsoluteFill, staticFile, useCurrentFrame} from 'remotion';
import * as THREE from 'three';
import {World, cam3At, Cam3Key, V3, FPS, W, H, Actor3} from '../World3D';
import {BrandVig, Glow, drawTex, FONT, GOLD, ORANGE, seeded, LT, gridPaper} from '../kit3d';
import {Wall, Box, Cyl, Ball, Ground} from '../places';
import {clamp, eio, prog, smooth, lerp} from '../math';

// ------------------------------------------------------------------------------------------------ the richest-list TV (hero object)
// Owner, 5 Dec 2026: the split-flap board looked like a train station. A bank has a flat wall TV with financial news, so the
// hero object is a news-style TV graphic: navy, gold title bar, rows that slide up and numbers that roll when the list changes.
export type Row = [string, string];   // [name, net worth]
export const boardTex = (t: number, title: string, year: string, from: Row[], to: Row[], at: number, hi = 0) => {
  const u = t - at; const still = u < 0 || u > 1.6; const key = `tvL/${title}/${year}/${JSON.stringify(to)}/${u < 0 ? 'a' : u > 1.6 ? 'b' : Math.round(t * 30)}`;
  // LIGHT screen (owner, 5 Dec 2026, Elon video): graph paper, blue header, dark names, blue amounts, the leader's row tinted
  return drawTex(key, 1600, 900, (g, w, h) => {
    gridPaper(g, w, h, 56); g.fillStyle = LT.blue; g.fillRect(0, 0, w, 120); g.font = `72px "${FONT.label}"`; g.fillStyle = '#FFFFFF'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(title, 50, 64);
    g.font = `58px "${FONT.label}"`; g.textAlign = 'right'; g.fillText(year, w - 110, 66);
    g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(w - 60, 62, 15, 0, 7); g.fill(); g.fillStyle = LT.coral; g.beginPath(); g.arc(w - 60, 62, 10, 0, 7); g.fill();
    const rows = Math.max(from.length, to.length);
    for (let r = 0; r < rows; r++) {
      const v = clamp((u - r * 0.12) / 0.5); const A = from[r] ?? ['', ''], B = to[r] ?? ['', ''];
      const y0 = 160 + r * 132; const lead = r === hi && u > 0;
      g.fillStyle = lead ? LT.blueBg : r % 2 ? '#FFFFFF' : '#F3F5F9'; g.beginPath(); g.roundRect(40, y0 - 4, w - 80, 116, 14); g.fill();
      if (lead) { g.fillStyle = LT.blue; g.fillRect(40, y0 - 4, 14, 116); }
      g.save(); g.beginPath(); g.rect(40, y0 - 4, w - 80, 116); g.clip();
      for (const [R, off, isB] of [[A, -v * 120, false], [B, (1 - v) * 120, true]] as [Row, number, boolean][]) {
        if ((isB && v <= 0) || (!isB && v >= 1)) continue;
        g.font = `76px "${FONT.label}"`; g.textAlign = 'left'; g.fillStyle = LT.soft; g.fillText(`${r + 1}`, 84, y0 + 56 + off);
        g.fillStyle = LT.ink; g.fillText(R[0], 170, y0 + 56 + off); g.textAlign = 'right'; g.fillStyle = LT.blue; g.fillText(R[1], w - 84, y0 + 56 + off);
      }
      g.restore();
    }
    g.font = `40px "${FONT.label}"`; g.fillStyle = LT.soft; g.textAlign = 'left'; g.fillText('NET WORTH  ·  BLOOMBERG BILLIONAIRES INDEX', 50, h - 34);
  }, still);
};

const NAVYW = '#1D2B52', NAVYW2 = '#142041', WALNUT = '#6B4429', WALNUT2 = '#4A2E1B', MARBLE1 = '#EFE8DA', MARBLE2 = '#DDD2BE';
/** a classic bank branch (navy walls, walnut, brass, cream marble). Camera looks toward -z; the teller counter spans the back.
 *  `front` must hold the counter + glass (BankFront) so the tellers stand BEHIND it (waist-up). Units: metres. */
export const BankLobby: React.FC<{t: number; board: THREE.Texture}> = ({t, board}) => <>
  <Ground size={[26, 22]} at={[0, -3]} color="#FFFFFF" map={drawTex('marble2', 512, 512, (g) => {
    for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { g.fillStyle = (i + j) % 2 ? MARBLE1 : MARBLE2; g.fillRect(i * 64, j * 64, 64, 64); }
    g.strokeStyle = 'rgba(150,125,90,.28)'; g.lineWidth = 2; for (let k = 0; k < 26; k++) { g.beginPath(); const x = seeded(k) * 512, y = seeded(k + 9) * 512; g.moveTo(x, y); g.bezierCurveTo(x + 40, y + 10, x + 60, y + 50, x + 90, y + 70); g.stroke(); }
  })} rough={0.3} />
  {/* walls: navy upper, walnut wainscot below, gold trim line */}
  <Wall pos={[0, 4.5, -10]} size={[26, 9]} top="#22325E" bot={NAVYW2} />
  <Wall pos={[-11, 4.5, -3]} rot={[0, Math.PI / 2, 0]} size={[16, 9]} top="#203058" bot={NAVYW2} />
  <Wall pos={[11, 4.5, -3]} rot={[0, -Math.PI / 2, 0]} size={[16, 9]} top="#203058" bot={NAVYW2} />
  <Wall pos={[0, 8.8, -3]} rot={[Math.PI / 2, 0, 0]} size={[26, 16]} top="#F1EADB" bot="#F1EADB" />
  {[[-10.95, -3, Math.PI / 2], [10.95, -3, -Math.PI / 2]].map(([x, z, ry], i) => <group key={i}>
    <mesh position={[x as number, 0.75, z as number]} rotation={[0, ry as number, 0]}><planeGeometry args={[16, 1.5]} /><meshStandardMaterial color={WALNUT} roughness={0.6} /></mesh>
    <mesh position={[(x as number) * 0.999, 1.52, z as number]} rotation={[0, ry as number, 0]}><planeGeometry args={[16, 0.06]} /><meshStandardMaterial color={GOLD} metalness={0.6} roughness={0.35} /></mesh></group>)}
  {/* the bank's name in gold + the wall TV (hero object) above the tellers */}
  <mesh position={[0, 7.85, -9.97]}><planeGeometry args={[9, 1]} /><meshBasicMaterial transparent toneMapped={false} map={drawTex('bankname2', 1600, 176, (g, w, h) => {
    g.font = `128px "${FONT.title}"`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#7A5A20'; g.fillText('FIRST CITY BANK', w / 2 + 4, h / 2 + 8); g.fillStyle = GOLD; g.fillText('FIRST CITY BANK', w / 2, h / 2 + 4); })} /></mesh>
  <Box pos={[0, 3.35, -9.95]} size={[6.6, 3.8, 0.18]} r={0.06} color="#0A0C12" />
  <mesh position={[0, 5.25, -9.85]}><planeGeometry args={[6.3, 3.55]} /><meshBasicMaterial map={board} toneMapped={false} /></mesh>
  <Glow pos={[0, 5.2, -9.6]} size={9} color="#9FB2F0" a={0.14} />
  {/* behind the counter: a walnut back wall strip, teller stations, filing cabinets */}
  <mesh position={[0, 1.6, -9.98]}><planeGeometry args={[26, 3.2]} /><meshStandardMaterial color="#8A6040" roughness={0.7} /></mesh>
  {[-6.6, -2.2, 2.2, 6.6].map((x, n) => <group key={n}>
    <Box pos={[x + 1.3, 0, -9.6]} size={[0.8, 1.3, 0.5]} r={0.03} color="#8A92A4" metal={0.3} />
    <Ball pos={[x - 0.9, 2.15, -9.7]} r={0.14} color="#FFE7B0" emissive="#FFC060" glow={1.2} cast={false} />
  </group>)}
  {/* vault door on the left wall, open, gold inside */}
  <group position={[-10.9, 2.3, -6.2]} rotation={[0, Math.PI / 2, 0]}>
    <mesh><ringGeometry args={[1.55, 1.85, 64]} /><meshStandardMaterial color="#8A92A4" metalness={0.6} roughness={0.35} /></mesh>
    <mesh position={[0, 0, -0.04]}><circleGeometry args={[1.55, 64]} /><meshBasicMaterial color="#2A2010" /></mesh>
    {[-0.7, -0.1, 0.5].map((y) => <mesh key={y} position={[0, y, -0.02]}><planeGeometry args={[2.2, 0.06]} /><meshBasicMaterial color={GOLD} /></mesh>)}
    <group position={[1.55, 0, 0.2]} rotation={[0, 0.9, 0]}><group position={[-1.5, 0, 0.2]}>
      <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[1.5, 1.5, 0.36, 64]} /><meshStandardMaterial color="#B9C0CE" metalness={0.55} roughness={0.35} /></mesh>
      {Array.from({length: 4}, (_, k) => <mesh key={k} position={[0, 0, 0.2]} rotation={[0, 0, k * Math.PI / 4]}><boxGeometry args={[1.4, 0.08, 0.07]} /><meshStandardMaterial color="#5E6678" metalness={0.6} /></mesh>)}
      <mesh position={[0, 0, 0.24]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.2, 0.2, 0.1, 32]} /><meshStandardMaterial color="#D9DEE8" metalness={0.7} roughness={0.25} /></mesh>
    </group></group>
    <Glow pos={[0, 0, 0.3]} size={2.6} color="#FFD58A" a={0.4} />
  </group>
  {/* check-writing island with deposit slips + a pen on a chain */}
  <Box pos={[4.2, 0, -3.4]} size={[2.2, 1.05, 0.9]} r={0.05} color={WALNUT} />
  <Box pos={[4.2, 1.05, -3.4]} size={[2.35, 0.06, 1.0]} r={0.02} color="#3E2717" />
  {[-0.6, 0, 0.6].map((x) => <Box key={x} pos={[4.2 + x, 1.11, -3.4]} size={[0.32, 0.005, 0.2]} r={0} color="#F4EFE2" />)}
  {/* the queue rope + waiting customers live in BankFront: they stand IN FRONT of the counter, so they must share its depth layer */}
  {/* everyday US bank words: posters with simple icons on both side walls, hanging desk signs, brochure rack, standee */}
  {([['HOME LOANS', 'house', -10.93, -2.2, 1], ['STUDENT LOANS', 'cap', -10.93, 0.8, 1], ['AUTO LOANS', 'car', -10.93, 3.8, 1],
     ['SAVINGS & CDs', 'pig', 10.93, -3.2, -1], ['CHECKING', 'card', 10.93, 0.2, -1], ['CREDIT CARDS', 'card2', 10.93, 3.4, -1]] as [string, string, number, number, number][]).map(([txt, icon, x, z, sgn]) =>
    <mesh key={txt} position={[x, 3.4, z]} rotation={[0, sgn * Math.PI / 2, 0]}><planeGeometry args={[2.2, 2.9]} /><meshBasicMaterial toneMapped={false} map={posterTex(txt, icon)} /></mesh>)}
  {([['NEW ACCOUNTS', -6.0], ['LOANS · MORTGAGES', 6.0]] as [string, number][]).map(([txt, x]) => <group key={txt}>
    <Cyl pos={[x - 1, 4.0, -6.2]} r={0.01} h={4.8} color="#3E3020" /><Cyl pos={[x + 1, 4.0, -6.2]} r={0.01} h={4.8} color="#3E3020" />
    <mesh position={[x, 3.85, -6.2]}><planeGeometry args={[2.6, 0.55]} /><meshBasicMaterial toneMapped={false} side={THREE.DoubleSide} map={drawTex('hang' + txt, 620, 130, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.strokeStyle = GOLD; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.font = `64px "${FONT.label}"`; g.fillStyle = GOLD; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, w / 2, h / 2 + 3); })} /></mesh>
    <Box pos={[x, 0, -6.6]} size={[1.8, 0.78, 0.8]} r={0.04} color={WALNUT} /><Box pos={[x - 0.5, 0.78, -6.75]} size={[0.5, 0.35, 0.05]} r={0.01} color="#1A1D26" />
  </group>)}
  <Box pos={[6.4, 0, -2.0]} size={[0.9, 1.5, 0.35]} r={0.03} color={WALNUT2} />
  {[0, 1, 2].map((r) => [0, 1, 2].map((k) => <Box key={`${r}${k}`} pos={[6.1 + k * 0.3, 0.45 + r * 0.38, -1.8]} size={[0.24, 0.32, 0.02]} r={0} color={[GOLD, '#F4EFE2', '#9FB2D8'][(r + k) % 3]} />))}
  <mesh position={[5.2, 0.95, -0.6]} rotation={[0, -0.45, 0]}><planeGeometry args={[0.9, 1.9]} /><meshBasicMaterial toneMapped={false} side={THREE.DoubleSide} map={drawTex('standee', 300, 640, (g, w, h) => {
    g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.fillStyle = GOLD; g.fillRect(0, 0, w, 14); g.fillRect(0, h - 14, w, 14);
    g.font = `58px "${FONT.title}"`; g.fillStyle = GOLD; g.textAlign = 'center'; ['OPEN', 'AN', 'ACCOUNT', 'TODAY'].forEach((s2, i) => g.fillText(s2, w / 2, 150 + i * 80));
    g.fillStyle = '#F4EFE2'; g.beginPath(); g.roundRect(70, 480, 160, 100, 12); g.fill(); g.fillStyle = GOLD; g.fillRect(70, 505, 160, 18); })} /></mesh>
  {/* ATM + a navy bank sign on the right wall, a plant */}
  <Box pos={[10.6, 0.6, -6.5]} size={[0.6, 1.9, 1.1]} r={0.03} color="#2E3346" metal={0.3} />
  <mesh position={[10.28, 1.9, -6.5]} rotation={[0, -Math.PI / 2, 0]}><planeGeometry args={[0.7, 0.5]} /><meshBasicMaterial toneMapped={false} map={drawTex('atm', 280, 200, (g, w, h) => { g.fillStyle = '#0B3D66'; g.fillRect(0, 0, w, h); g.font = `64px "${FONT.label}"`; g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ATM', w / 2, h / 2); })} /></mesh>
  <Cyl pos={[9.6, 0, -9.0]} r={0.45} rTop={0.55} h={0.8} color="#7A4A30" /><Ball pos={[9.6, 1.6, -9.0]} r={0.85} scale={[1, 1.1, 1]} color="#3E7A45" rough={1} />
  {/* brass pendant lamps from the ceiling */}
  {[-6, 0, 6].map((x) => [-7, -2.5].map((z) => <group key={`${x}${z}`}><Cyl pos={[x, 7.4, z]} r={0.012} h={1.4} color="#3E3020" />
    <Ball pos={[x, 7.25, z]} r={0.32} color="#FFE7B0" emissive="#FFC060" glow={1.1} cast={false} /><Glow pos={[x, 7.2, z]} size={2.2} color="#FFD58A" a={0.45} /></group>))}
  <pointLight position={[0, 6.5, -6]} intensity={70} distance={20} decay={2} color="#FFE2B0" />
  <pointLight position={[0, 6, 1]} intensity={40} distance={16} decay={2} color="#FFE2B0" />
</>;
/** the teller counter + glass windows, drawn IN FRONT of the tellers so they stand behind it (World `front` slot) */
export const BankFront: React.FC<{mon?: THREE.Texture | null; phones?: number; t?: number}> = ({mon, phones = 0, t = 0}) => <>
  {mon && <TellerMonitor tex={mon} />}
  {/* queue rope in front of the counter */}
  {[-4.6, -2.2, 0.2].map((x) => <group key={x}><Cyl pos={[x, 0, -5.4]} r={0.05} h={1.0} color={GOLD} metal={0.6} /><Ball pos={[x, 1.03, -5.4]} r={0.07} color={GOLD} metal={0.6} /></group>)}
  {[-3.4, -1.0].map((x) => <Box key={x} pos={[x, 0.78, -5.4]} size={[2.4, 0.07, 0.07]} r={0.03} color="#8E1B2A" />)}
  {/* faceless customers waiting (no faces - CLAUDE.md 4d) */}
  {[[-4.0, -4.8, 3], [-2.9, -4.7, 5], [-1.8, -4.85, 8]].map(([x, z, sd], i) => <Silhouette3 key={i} pos={[x, 0, z]} seed={sd} up={clamp(phones * 1.6 - i * 0.3)} t={t} />)}

  <Box pos={[0, 0, -8.5]} size={[18, 0.98, 0.8]} r={0.04} color={WALNUT} />
  <Box pos={[0, 0.98, -8.5]} size={[18.2, 0.08, 1.0]} r={0.02} color="#3E2717" />
  {[-8.8, -4.4, 0, 4.4, 8.8].map((x) => <Box key={x} pos={[x, 1.04, -8.5]} size={[0.12, 1.76, 0.12]} r={0.02} color={GOLD} metal={0.6} rough={0.35} />)}
  <Box pos={[0, 2.8, -8.5]} size={[18, 0.14, 0.14]} r={0.02} color={GOLD} metal={0.6} rough={0.35} />
  {[-6.6, -2.2, 2.2, 6.6].map((x, n) => <group key={n}>
    <mesh position={[x, 1.92, -8.42]}><planeGeometry args={[4.2, 1.7]} /><meshStandardMaterial color="#E8F2F8" transparent opacity={0.1} roughness={0.05} metalness={0.2} depthWrite={false} /></mesh>
    <mesh position={[x, 1.1, -8.41]}><planeGeometry args={[1.2, 0.12]} /><meshBasicMaterial color="#0B0E16" /></mesh>
    <mesh position={[x, 3.15, -8.45]}><planeGeometry args={[1.5, 0.42]} /><meshBasicMaterial toneMapped={false} map={drawTex(`teller${n}`, 300, 96, (g, w, h) => { g.fillStyle = '#0B1230'; g.fillRect(0, 0, w, h); g.strokeStyle = GOLD; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6); g.font = `56px "${FONT.label}"`; g.fillStyle = GOLD; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(`TELLER ${n + 1}`, w / 2, h / 2 + 3); })} /></mesh>
    {[0, 1, 2].map((k) => <Box key={k} pos={[x + 0.9, 1.02 + k * 0.035, -8.3]} size={[0.32, 0.035, 0.15]} r={0.005} color="#8FBF7A" />)}
  </group>)}
</>;
/** the teller's terminal on the counter at window 1 (front layer: it hides the teller where it stands in front of her). The screen
 *  faces the teller; the insert camera looks over her shoulder at it (monitorTex). Screen 0.56 x 0.35 m, centre about (-5.75, 1.38, -8.7). */
export const MON = {pos: [-5.75, 1.06, -8.7] as V3, ry: -1.91};
const TellerMonitor: React.FC<{tex: THREE.Texture}> = ({tex}) => <group position={MON.pos} rotation={[0, MON.ry, 0]}>
  <Box pos={[0, 0, 0]} size={[0.26, 0.02, 0.18]} r={0.008} color="#3A3F4C" /><Box pos={[0, 0.02, -0.02]} size={[0.05, 0.12, 0.04]} r={0.01} color="#3A3F4C" />
  <Box pos={[0, 0.11, -0.03]} size={[0.62, 0.41, 0.045]} r={0.015} color="#2B2F3A" />
  <mesh position={[0, 0.315, -0.005]}><planeGeometry args={[0.56, 0.35]} /><meshBasicMaterial map={tex} toneMapped={false} /></mesh></group>;
/** a bank wall poster: navy card, gold frame, a simple icon, the product name (everyday US bank words) */
const posterTex = (txt: string, icon: string) => drawTex('poster/' + txt, 440, 580, (g, w, h) => {
  g.fillStyle = '#F4EFE2'; g.fillRect(0, 0, w, h); g.fillStyle = '#0B1230'; g.fillRect(14, 14, w - 28, h - 28);
  g.strokeStyle = GOLD; g.lineWidth = 6; g.strokeRect(30, 30, w - 60, h - 60);
  const cx = w / 2, cy = 230; g.fillStyle = GOLD; g.strokeStyle = GOLD; g.lineWidth = 12; g.lineJoin = 'round';
  if (icon === 'house') { g.beginPath(); g.moveTo(cx - 100, cy); g.lineTo(cx, cy - 90); g.lineTo(cx + 100, cy); g.closePath(); g.fill(); g.fillRect(cx - 75, cy, 150, 95); g.fillStyle = '#0B1230'; g.fillRect(cx - 20, cy + 35, 40, 60); }
  if (icon === 'cap') { g.beginPath(); g.moveTo(cx - 120, cy - 20); g.lineTo(cx, cy - 75); g.lineTo(cx + 120, cy - 20); g.lineTo(cx, cy + 35); g.closePath(); g.fill(); g.fillRect(cx - 65, cy + 5, 130, 60); g.beginPath(); g.moveTo(cx + 95, cy - 10); g.lineTo(cx + 95, cy + 70); g.stroke(); }
  if (icon === 'car') { g.beginPath(); g.roundRect(cx - 120, cy - 10, 240, 70, 20); g.fill(); g.beginPath(); g.roundRect(cx - 70, cy - 65, 140, 70, 24); g.fill(); g.fillStyle = '#0B1230'; [cx - 70, cx + 70].forEach((x) => { g.beginPath(); g.arc(x, cy + 62, 28, 0, 7); g.fill(); }); }
  if (icon === 'pig') { g.beginPath(); g.ellipse(cx, cy, 120, 85, 0, 0, 7); g.fill(); g.fillRect(cx - 80, cy + 60, 30, 45); g.fillRect(cx + 50, cy + 60, 30, 45); g.beginPath(); g.moveTo(cx - 60, cy - 70); g.lineTo(cx - 30, cy - 120); g.lineTo(cx - 5, cy - 75); g.fill(); g.fillStyle = '#0B1230'; g.fillRect(cx - 30, cy - 70, 60, 10); }
  if (icon === 'card' || icon === 'card2') { g.beginPath(); g.roundRect(cx - 130, cy - 80, 260, 165, 18); g.fill(); g.fillStyle = '#0B1230'; g.fillRect(cx - 130, cy - 45, 260, 32); if (icon === 'card2') { g.fillStyle = '#F4EFE2'; g.fillRect(cx - 100, cy + 30, 60, 40); } }
  g.font = `${txt.length > 11 ? 54 : 64}px "${FONT.label}"`; g.fillStyle = '#F4EFE2'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, cx, 430);
  g.font = `34px "${FONT.label}"`; g.fillStyle = GOLD; g.fillText('ASK A BANKER', cx, 500);
});
/** a faceless waiting customer: rounded coat body + head + legs, muted colours */
const Silhouette3: React.FC<{pos: V3; seed: number; up?: number; t?: number}> = ({pos, seed, up = 0, t = 0}) => {
  const cols = ['#3A4466', '#5A4A5E', '#4E5A48', '#6A5640'], c = cols[seed % cols.length], hgt = 1.0 + seeded(seed) * 0.12;
  // up > 0: the customer lifts a phone above the head to film the TV (arm from the shoulder to the phone; a flash now and then)
  const S: V3 = [0.2, 0.78 + 0.62 * hgt, 0], P: V3 = [0.16, lerp(1.15, 2.05, smooth(up)), lerp(-0.12, -0.26, smooth(up))];
  const dy = P[1] - S[1], dz = P[2] - S[2], len = Math.hypot(dy, dz), flash = up > 0.9 && ((t * 1.3 + seeded(seed) * 5) % 1) < 0.07;
  return <group position={pos}>
    {up > 0.01 && <><Box pos={S} rot={[Math.atan2(dz, dy), 0, 0]} size={[0.075, len, 0.075]} r={0.035} color={c} rough={1} />
      {/* the phone faces its owner, so from behind we see the lit screen filming the TV (white page, red BREAKING band) */}
      <group position={P} rotation={[0.25, 0, 0]}><Box pos={[0, 0, 0]} size={[0.09, 0.17, 0.016]} r={0.008} color="#15171E" />
        <mesh position={[0, 0.085, 0.0095]}><planeGeometry args={[0.078, 0.15]} /><meshBasicMaterial color="#F4F6FA" toneMapped={false} /></mesh>
        <mesh position={[0, 0.142, 0.0105]}><planeGeometry args={[0.078, 0.028]} /><meshBasicMaterial color={LT.coral} toneMapped={false} /></mesh></group>
      {flash && <Glow pos={[P[0], P[1] + 0.08, P[2] - 0.05]} size={0.9} color="#FFFFFF" a={0.9} />}</>}
    {[-0.09, 0.09].map((x) => <Box key={x} pos={[x, 0, 0]} size={[0.13, 0.82, 0.14]} r={0.05} color="#23262F" rough={1} />)}
    <Box pos={[0, 0.78, 0]} size={[0.5, 0.75 * hgt, 0.3]} r={0.14} color={c} rough={1} />
    <Ball pos={[0, 0.78 + 0.75 * hgt + 0.2, 0]} r={0.17} color="#2A2422" rough={1} />
  </group>;
};

// ------------------------------------------------------------------------------------------------ preview (owner check stills)
// Jan 7, 2021 (Bloomberg index): Musk ~$188.5B passed Bezos ~$187B; rows 3-5 approximate, preview only - the video uses sourced figures.
const ROWS_2020: Row[] = [['BEZOS', '$187B'], ['MUSK', '$185B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
const ROWS_2021: Row[] = [['MUSK', '$188B'], ['BEZOS', '$187B'], ['GATES', '$132B'], ['ARNAULT', '$114B'], ['ZUCKERBERG', '$103B']];
const pv = (n: string) => staticFile(`elon-trillionaire/preview/${n}.png`);
const act = (n: string, at: V3): Actor3 => ({at, src: pv(n), heightM: 1.72, figPx: 942, imgW: 1300, imgH: 1150, footX: 650, footY: 1100, key: n});
export const ElonLobbyPreview: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const board = boardTex(t, "WORLD'S RICHEST", 'JAN 2021', ROWS_2020, ROWS_2021, 2.0, 0);
  const K = (ks: [number, V3, V3, number][]) => cam3At(t, ks.map(([a, p, l, f]) => [a, {pos: p, look: l, fov: f}] as Cam3Key), eio);
  const cam = K([[0, [7.5, 2.0, 7.5], [-3.5, 2.6, -6], 52], [2.4, [1.2, 1.75, 0.6], [-0.5, 2.6, -9], 40], [6, [0.2, 3.0, -3.6], [0, 5.0, -10], 36]]);
  return <World cam={cam} light={{sun: [-4, 7, 6], sunColor: '#FFF3DC', sunI: 1.6, sky: '#FFF6E6', bounce: '#C8B494', ambI: 1.15, fog: ['#1D2B52', 24, 70], focus: [0, 0, -4], span: 12}}
    sky={['#1D2B52', '#1D2B52']} scene={<><BankLobby t={t} board={board} /><BankFront /></>}
    actors={[{...act('clerk', [-6.6, 0.42, -9.0]), hideBelowM: 0.6}, {...act('banker', [2.2, 0.42, -9.0]), hideBelowM: 0.6}, act('saver', [-0.7, 0, -4.9]), act('guard', [9.4, 0, -1.8])]}
    between={<BrandVig subject={[W / 2, H * 0.38]} k={0.55} gold={0.1} />} />;
};

/* Reusable 3D place pieces in the channel's flat-vector look (soft gradients, no outlines, warm lights on navy nights).
 * Every piece is plain three.js meshes with code-drawn textures, so any video can reuse it (ASSET_LIBRARY.md, "engine3d"). */
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {Box, Cyl, Ball, Ground, V3} from './World3D';
import {drawTex, Glow, FONT, NAVY, GOLD, seeded} from './kit3d';

/** lit-window facade texture: rows x cols of windows, lit = share of warm lit ones (also used as emissive map) */
export const windowsTex = (seed: number, cols: number, rows: number, lit = 0.45, wall = '#2E3770', glass = '#1A2148', warm = '#FFC060') =>
  drawTex(`win/${seed}/${cols}/${rows}/${lit}/${wall}`, 256, 512, (g, w, h) => {
    g.fillStyle = wall; g.fillRect(0, 0, w, h); const cw = w / cols, rh = h / rows;
    for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
      const on = seeded(seed * 97 + j * 13 + i * 7) < lit; g.fillStyle = on ? warm : glass;
      g.fillRect(i * cw + cw * 0.22, j * rh + rh * 0.2, cw * 0.56, rh * 0.55);
    }
  });
/** the same facade with only the lit windows (black elsewhere) = emissive map, so lit windows glow at night */
export const windowsGlow = (seed: number, cols: number, rows: number, lit = 0.45, warm = '#FFC060') =>
  drawTex(`wing/${seed}/${cols}/${rows}/${lit}`, 256, 512, (g, w, h) => {
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h); const cw = w / cols, rh = h / rows;
    for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) if (seeded(seed * 97 + j * 13 + i * 7) < lit) { g.fillStyle = warm; g.fillRect(i * cw + cw * 0.22, j * rh + rh * 0.2, cw * 0.56, rh * 0.55); }
  });

/** one night building with glowing windows (box standing on pos) */
export const Tower: React.FC<{pos: V3; size: V3; seed: number; wall?: string; lit?: number; glow?: number}> = ({pos, size, seed, wall = '#2E3770', lit = 0.42, glow = 1.1}) => {
  const cols = Math.max(2, Math.round(size[0] / 2.2)), rows = Math.max(3, Math.round(size[1] / 3));
  const map = windowsTex(seed, cols, rows, lit, wall), em = windowsGlow(seed, cols, rows, lit);
  return <Box pos={pos} size={size} r={0.05} color="#FFFFFF" map={map} emissive="#FFFFFF" glow={glow} rough={0.92} emap={em} />;
};
/** a whole night skyline: n buildings scattered in a band (x0..x1, z0..z1) */
export const Skyline: React.FC<{n: number; x: [number, number]; z: [number, number]; h: [number, number]; w?: [number, number]; seed?: number; wall?: string; lit?: number}> =
  ({n, x, z, h, w = [5, 12], seed = 1, wall = '#2E3770', lit = 0.4}) => {
    const items = useMemo(() => Array.from({length: n}, (_, i) => {
      const r = (k: number) => seeded(seed * 1000 + i * 7 + k);
      return {pos: [x[0] + (x[1] - x[0]) * r(1), 0, z[0] + (z[1] - z[0]) * r(2)] as V3, size: [w[0] + (w[1] - w[0]) * r(3), h[0] + (h[1] - h[0]) * Math.pow(r(4), 1.6), w[0] + (w[1] - w[0]) * r(5)] as V3, s: seed * 50 + i};
    }), [n, seed]);
    return <>{items.map((b, i) => <Tower key={i} pos={b.pos} size={b.size} seed={b.s} wall={wall} lit={lit} />)}</>;
  };

/** a material with a custom emissive map (Box/Cyl take the usual Mat props; this is for raw meshes) */
export const EmMat: React.FC<{map?: THREE.Texture | null; color?: string; emissive?: string; glow?: number; rough?: number; metal?: number; transparent?: boolean; opacity?: number; side?: THREE.Side}> =
  ({map, color = '#FFFFFF', emissive = '#000000', glow = 0, rough = 0.9, metal = 0, transparent = false, opacity = 1, side = THREE.FrontSide}) =>
    <meshStandardMaterial map={map ?? null} color={color} emissive={emissive} emissiveMap={glow > 0 ? (map ?? null) : null} emissiveIntensity={glow} roughness={rough} metalness={metal} transparent={transparent} opacity={opacity} side={side} />;

/** text drawn on an upright plane (signs, marquees, labels). lines = [[text, font, px, colour]]; bg = panel colour or null */
export const Sign: React.FC<{pos: V3; rot?: V3; size: [number, number]; lines: [string, string, number, string][]; bg?: string | null; glow?: number; px?: number}> =
  ({pos, rot = [0, 0, 0], size, lines, bg = null, glow = 0, px = 160}) => {
    const W_ = Math.round(size[0] * px), H_ = Math.round(size[1] * px);
    const tex = drawTex(`sign/${JSON.stringify(lines)}/${bg}/${W_}x${H_}`, W_, H_, (g, w, h) => {
      if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
      const total = lines.reduce((a, l) => a + l[2] * 1.15, 0); let y = (h - total) / 2;
      for (const [s, font, size0, col] of lines) { g.font = `${size0}px "${font}"`; const size_ = Math.min(size0, size0 * (w * 0.92) / Math.max(1, g.measureText(s).width)); g.font = `${size_}px "${font}"`; g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'top'; g.fillText(s, w / 2, y + size_ * 0.08); y += size_ * 1.15; }
    });
    return <mesh position={pos} rotation={rot}><planeGeometry args={size} />
      <meshStandardMaterial map={tex} transparent={!bg} emissive="#FFFFFF" emissiveMap={tex} emissiveIntensity={glow} roughness={0.85} side={THREE.DoubleSide} /></mesh>;
  };

/** a ring of marquee bulbs around a rectangle (x0..x1, y0..y1) at depth z; chase = running light phase */
export const Bulbs: React.FC<{x: [number, number]; y: [number, number]; z: number; step?: number; t: number}> = ({x, y, z, step = 0.32, t}) => {
  const pts: V3[] = [];
  for (let xx = x[0]; xx <= x[1] + 1e-6; xx += step) { pts.push([xx, y[0], z]); pts.push([xx, y[1], z]); }
  for (let yy = y[0] + step; yy < y[1] - 1e-6; yy += step) { pts.push([x[0], yy, z]); pts.push([x[1], yy, z]); }
  return <>{pts.map((p, i) => { const on = 0.55 + 0.45 * Math.max(0, Math.sin(t * 6 - i * 0.7)); return <group key={i}>
    <Ball pos={p} r={0.055} color="#FFE7B0" emissive="#FFD58A" glow={1.6 * on} cast={false} />
    {i % 3 === 0 ? <Glow pos={[p[0], p[1], p[2] + 0.05]} size={0.45} color="#FFD58A" a={0.35 * on} /> : null}</group>; })}</>;
};

/** a generic silhouette person (no face - CLAUDE.md 4d): navy body + head, standing on pos, facing +z */
export const Silhouette: React.FC<{pos: V3; h?: number; col?: string; seed?: number}> = ({pos, h = 1.75, col = '#141B38', seed = 0}) => {
  const k = h / 1.75, lean = (seeded(seed) - 0.5) * 0.1;
  return <group position={pos} rotation={[0, 0, lean]}>
    <Box pos={[0, 0, 0]} size={[0.46 * k, 1.05 * k, 0.28 * k]} r={0.12 * k} color={col} rough={1} />
    <Ball pos={[0, 1.28 * k, 0]} r={0.17 * k} color={col} rough={1} />
  </group>;
};

/** soft flat-vector floor / wall with a vertical gradient (light top, darker bottom) */
export const Wall: React.FC<{pos: V3; rot?: V3; size: [number, number]; top: string; bot: string; glow?: number}> = ({pos, rot = [0, 0, 0], size, top, bot, glow = 0}) => {
  const tex = drawTex(`wall/${top}/${bot}`, 4, 256, (g, w, h) => { const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, top); r.addColorStop(1, bot); g.fillStyle = r; g.fillRect(0, 0, w, h); });
  return <mesh position={pos} rotation={rot} receiveShadow><planeGeometry args={size} /><meshStandardMaterial map={tex} roughness={0.95} emissive="#FFFFFF" emissiveMap={tex} emissiveIntensity={glow} side={THREE.DoubleSide} /></mesh>;
};

export {Box, Cyl, Ball, Ground, NAVY, GOLD, FONT};

/* "How Elon Musk Became the First Trillionaire" - the whole video, 70 shots (shot_plan.md), one composition. Data-driven: each shot = lines it covers,
 * a place, two/three camera poses eased over the shot, the cast standing in the place, and 2D overlays that live ON story objects (paper props with counters,
 * date tags, typed cards, stamps). Hard cuts on sentence ends; the hero TV in the bank lobby returns in 11 shots, changed every time. */
import React from 'react';
import {AbsoluteFill, Audio, Img, staticFile, useCurrentFrame} from 'remotion';
import * as THREE from 'three';
import {World, cam3At, Cam3Key, V3, FPS, W, H, Actor3} from '../World3D';
import {BrandVig, Captions, LowerThird, LightTag, Glow, drawTex, FONT, GOLD, ORANGE, NAVY, LT, gridCss, useImages} from '../kit3d';
import {Ground, Box, Wall} from '../places';
import {eio, eout, prog, lerp, clamp, bump} from '../math';
import {BankLobby, BankFront, MON} from './ElonPlaces';
import {PretoriaStreet, SchoolStairs, HospitalRoom, KidBedroom} from './ElonChildhood';
import {Farm, Sawmill, Dorm, Zip2Office, LaunchPad, TeslaShop, NasaOffice, NasaDesk, ShareholderHall, NasdaqTower, CashCart, Plate, Roadster} from './ElonPlaces2';
import {Corridor3, VaultRoom, Nursery, ShopOffice, FaxMachine, DeskPhone, Frame, classPhotoTex, Kitchen, CourtDesk, Airplane, CampusGate, SchoolHall, TwitterTower, RocketLaunch, Confetti, ClapSilhouette, ClosedDoor, MarkSign} from './ElonItems';
import {Timing, BASE, ts, cast, castImg, Paper, PaperSpec, DateTag, TypedCard, Stamp, BigCounter, Chapter, tvTex, monitorTex, TVSpec, R20, R21, R22, R22b, R26, CounterPlate, money} from './ElonKit';

type Pose = [V3, V3, number, number?];   // [position, look-at, fov, optional key time 0..1 within the shot (default: evenly spaced)]
const c = (px: number, py: number, pz: number, lx: number, ly: number, lz: number, f: number, at?: number): Pose => [[px, py, pz], [lx, ly, lz], f, at];
type Ctx = {t: number; u: number; k: number; T: Timing; tv: THREE.Texture | null};
type Place = {scene: React.ReactNode; front?: React.ReactNode; light: any; sky: [string, string]; vig?: [number, number]; actors?: Actor3[]};
type Overlay = PaperSpec | {k: 'date'; at: string; text: string; hold?: number; col?: string} | {k: 'card'; at: string; text: string; gold?: string; x?: number; y?: number; w?: number; px?: number; dark?: boolean; hold?: number} |
  {k: 'stamp'; at: string; txt: string; x?: number; y?: number; col?: string} | {k: 'tag'; key: string; at: string} | {k: 'sign'; at: string; text: string; bg: string; fg: string; x: number; y: number; w?: number} | {k: 'count'; at: string; to: number; from?: number; col?: string; x?: number; y?: number; px?: number; unit?: string};
type Shot = {id: number; a: string; place: string; cam: Pose[]; tv?: TVSpec; ov?: Overlay[]; x?: (c: Ctx) => any; hold?: boolean; ac?: [string, V3, number?][]};

// ------------------------------------------------------------------------------------------------ lights
const DAY = {sun: [-5, 8, 6] as V3, sunColor: '#FFF4DE', sunI: 2.2, sky: '#CFE6FF', bounce: '#B8A88E', ambI: 1.2};
const IN = {sun: [-3, 7, 5] as V3, sunColor: '#FFF1D8', sunI: 1.0, sky: '#F4EEE0', bounce: '#B8A88E', ambI: 1.1};
const NIGHT = {sun: [-3, 6, 5] as V3, sunColor: '#9FB2F0', sunI: 0.8, sky: '#5A68B0', bounce: '#2A2350', ambI: 0.95};
const LOBBY = {sun: [-4, 7, 6] as V3, sunColor: '#FFF3DC', sunI: 1.6, sky: '#FFF6E6', bounce: '#C8B494', ambI: 1.15, fog: ['#1D2B52', 24, 70], focus: [0, 0, -4] as V3, span: 12};
const room = (extra: any = {}, fog = '#E4E0D4', span = 5) => ({...IN, fog: [fog, 9, 22], focus: [0, 0, -1.5] as V3, span, ...extra});
const flat = (col: string): [string, string] => [col, col];

// ------------------------------------------------------------------------------------------------ the places (each returns scene + light + sky)
const PL: Record<string, (x: Ctx & {A: Actor3[]; o: any}) => Place> = {
  lobby: ({t, tv, A, o}) => ({scene: <BankLobby t={t} board={tv ?? tvTexDefault} />, front: <BankFront mon={o.mon ?? null} phones={o.phones ?? 0} t={t} />, light: LOBBY, sky: flat('#1D2B52'), vig: [0.55, 0.1], actors: A}),
  street: ({t, A}) => ({scene: <PretoriaStreet t={t} />, light: {...DAY, fog: ['#CFE6FF', 30, 90], focus: [0, 0, -3], span: 14}, sky: ['#7FB8F0', '#CFE6FF'], vig: [0.4, 0.08], actors: A}),
  stairs: ({t, A}) => ({scene: <SchoolStairs t={t} />, light: {...DAY, sunI: 1.6, fog: ['#E8E0C8', 12, 40], focus: [0, 0, -3], span: 8}, sky: flat('#E8E0C8'), vig: [0.6, 0.05], actors: A}),
  hospital: ({t, A}) => ({scene: <HospitalRoom t={t} />, light: {...DAY, sunI: 1.2, ambI: 1.1, fog: ['#D8E6DA', 8, 20], focus: [0, 0, -1.5], span: 4}, sky: flat('#D8E6DA'), vig: [0.6, 0.05], actors: A}),
  bedroom: ({t, A}) => ({scene: <KidBedroom t={t} />, light: {...DAY, sunI: 0.9, ambI: 0.9, fog: ['#E4D7B8', 8, 20], focus: [0, 0, -1.5], span: 4}, sky: flat('#E4D7B8'), vig: [0.55, 0.06], actors: A}),
  farm: ({A}) => ({scene: <Farm />, light: {...DAY, fog: ['#CFE6FF', 40, 130], focus: [0, 0, -8], span: 22}, sky: ['#7FB8F0', '#CFE6FF'], actors: A}),
  sawmill: ({u, A}) => ({scene: <Sawmill t={u} />, light: {...DAY, sunI: 1.6, ambI: 1.5, fog: ['#B89C6C', 20, 60], focus: [0, 0, -6], span: 14}, sky: flat('#CFE6FF'), actors: A}),
  dorm: ({A}) => ({scene: <Dorm />, light: room(), sky: flat('#E4E0D4'), actors: A}),
  zip2: ({A}) => ({scene: <Zip2Office />, light: room({}, '#E2DED2'), sky: flat('#E2DED2'), actors: A}),
  pad: ({u, A, o}) => ({scene: <LaunchPad t={u} fire={!!o.fire} tally={o.tally ?? ''} />, light: {...DAY, fog: ['#9FD8EC', 50, 160], focus: [0, 0, -4], span: 20}, sky: ['#7FC4EC', '#BFE6F4'], actors: A}),
  tesla: ({A, o}) => ({scene: <><TeslaShop />{o.frameDown && <Frame pos={[-0.4, 0.68, -1.2]} down />}</>, light: {...NIGHT, sunI: 1.0, ambI: 1.6, fog: ['#6A6C78', 30, 80], focus: [0, 0, -4], span: 12}, sky: flat('#6A6C78'), actors: A}),
  nasa: ({A}) => ({scene: <NasaOffice />, front: <NasaDesk />, light: room({}, '#E4E4EA'), sky: flat('#E4E4EA'), vig: [0.5, 0.06], actors: A}),
  hall: ({A, o}) => ({scene: <ShareholderHall cards={o.cards ?? 0} />, light: {...NIGHT, sunI: 0.5, ambI: 1.0, fog: ['#202A48', 24, 60], focus: [0, 0, -5], span: 14}, sky: flat('#202A48'), actors: A}),
  nasdaq: ({u, A, o}) => ({scene: <><NasdaqTower t={u} show={o.show} />{o.party && <><Confetti t={u} area={[-6, 6, -2, 4]} y0={9} /></>}{o.burst !== undefined && o.burst >= 0 && <Confetti t={o.burst + 2} n={90} area={[-7, 7, -3, 4]} y0={11} />}</>, light: {...NIGHT, fog: ['#2A2440', 40, 120], focus: [0, 0, -4], span: 16}, sky: ['#0B1230', '#3A2E6E'], vig: [0.7, 0.1], actors: A}),
  corridor: ({u, k, A, o}) => ({scene: <Corridor3 open={o.open ?? [0, 0, 0]} />, light: {...IN, fog: ['#E4DCCB', 18, 50], focus: [0, 0, -6], span: 14}, sky: flat('#E4DCCB'), actors: A}),
  vault: ({A, o}) => ({scene: <VaultRoom fill={o.fill ?? 1} door={o.door ?? 1} carts={o.carts ?? []} />, light: {...IN, sunI: 0.7, fog: ['#6A7080', 18, 50], focus: [0, 0, -8], span: 12}, sky: flat('#4A4F5C'), vig: [0.5, 0.08], actors: A}),
  nursery: ({u}) => ({scene: <Nursery t={u} />, light: {...IN, sunI: 0.15, ambI: 0.55, fog: ['#1E2646', 8, 20], focus: [0, 0, -1.5], span: 6}, sky: flat('#1E2646'), vig: [0.7, 0.1]}),
  shopoffice: ({u, A, o}) => ({scene: <ShopOffice ring={o.ring ?? 0} />, light: room({}, '#E4DCCB', 8), sky: flat('#E4DCCB'), actors: A}),
  fax: ({u, o, A}) => ({scene: <><Ground size={[8, 8]} color="#6A6C78" /><Wall pos={[0, 1.6, -1.2]} size={[8, 3.2]} top="#8A8C98" bot="#6A6C78" /><Box pos={[0, 0, 0]} size={[1.6, 0.8, 0.9]} color="#6B4429" /><FaxMachine pos={[0, 0.8, 0]} feed={o.feed ?? 0} /><Box pos={[1.6, 0, 0]} size={[0.9, 0.6, 0.6]} color="#4A2E1B" /><DeskPhone pos={[1.6, 0.6, 0]} ring={o.ring ?? 0} />
    {[-2.2, 2.2].map((x, i) => <Glow key={i} pos={[x, 2.4, -1.1]} size={2} color="#FFD58A" a={0.5} />)}</>, light: {...IN, sunI: 1.4, ambI: 1.4, fog: ['#6A6C78', 10, 30], focus: [0, 0, 0], span: 5}, sky: flat('#6A6C78'), vig: [0.6, 0.08], actors: A}),
  kitchen: ({o, A}) => ({scene: <Kitchen plate={o.plate ?? true} />, light: room({}, '#E8DEC2', 6), sky: flat('#E8DEC2'), vig: [0.5, 0.06], actors: A}),
  court: ({A}) => ({scene: <CourtDesk />, front: <><Box pos={[0, 0, -1.4]} size={[3.4, 1.2, 1.0]} r={0.04} color="#5A3A22" /><Box pos={[0, 1.2, -1.4]} size={[3.5, 0.08, 1.1]} r={0.02} color="#3E2717" /></>, light: room({sunI: 1.0}, '#5A4A3A', 7), sky: flat('#5A4A3A'), vig: [0.6, 0.08], actors: A}),
  plane: ({u, A}) => ({scene: <Airplane t={u} />, light: room({sunI: 0.8}, '#E8E8EC', 6), sky: flat('#E8E8EC'), vig: [0.5, 0.06], actors: A}),
  gate: ({A}) => ({scene: <CampusGate />, light: {...DAY, sunI: 2.0, fog: ['#BFD8EC', 30, 90], focus: [0, 0, -3], span: 12}, sky: ['#BFD8EC', '#E8EEF4'], vig: [0.4, 0.06], actors: A}),
  schoolhall: ({A}) => ({scene: <SchoolHall />, light: room({}, '#E8E0C8', 12), sky: flat('#E8E0C8'), actors: A}),
  twitter: ({u, k}) => ({scene: <TwitterTower hoist={clamp(k * 1.2)} />, light: {...NIGHT, sunI: 0.3, ambI: 0.7, fog: ['#0B1230', 30, 90], focus: [0, 8, -8], span: 24}, sky: ['#0B1230', '#3A2E6E'], vig: [0.7, 0.1]}),
  door: () => ({scene: <ClosedDoor />, light: room({sunI: 0.8}, '#2A2A30', 6), sky: flat('#2A2A30'), vig: [0.7, 0.1]}),
  launch: ({u, o, A}) => ({scene: <><LaunchPad t={u} fire={false} rocket={!o.rocket} tally={o.tally ?? '0 FOR 3'} />{o.rocket && <RocketLaunch t={o.rocket(u)} pos={[0, 0.25, -5]} failAt={1.6} />}</>, light: {...DAY, fog: ['#9FD8EC', 50, 160], focus: [0, 0, -4], span: 20}, sky: ['#7FC4EC', '#BFE6F4'], actors: A}),
};
let tvTexDefault: THREE.Texture;

// ------------------------------------------------------------------------------------------------ the 70 shots
const X = (n: string, at: string, o: Partial<PaperSpec> = {}): PaperSpec => ({k: 'paper', n, at, ...o});
const BANKER: V3 = [2.2, 0.42, -9.0], TELLER: V3 = [-6.6, 0.42, -9.0], SAVER: V3 = [-0.7, 0, -4.9];
const lobbyA = (T: Timing, t: number, who: string[] = ['teller', 'banker']): Actor3[] => who.map((w) => w === 'teller' ? cast(T, t, 'teller', TELLER, 1.72, {hide: 0.6}) : w === 'banker' ? cast(T, t, 'banker', BANKER, 1.72, {hide: 0.6}) : cast(T, t, 'shareholder', SAVER, 1.65, {over: true}));
// the hero TV comes back 13 times: every return gets its OWN camera (round 3, A6) - centre push, side trucks, crane, low tilt, pull-out
const TV_PUSH: Pose[] = [c(0.2, 2.6, 3.5, 0, 5.0, -10, 48), c(0.2, 3.1, -2.0, 0, 5.2, -10, 38)];
const TV_TRUCK_L: Pose[] = [c(2.6, 3.2, -2.5, 0, 5.1, -10, 36), c(-2.4, 3.2, -2.8, 0, 5.1, -10, 34)];
const TV_LEFT_LOW: Pose[] = [c(-5.0, 1.5, 1.0, 0, 4.8, -10, 46), c(-3.2, 1.8, -3.0, 0, 5.0, -10, 38)];
const TV_RIGHT: Pose[] = [c(5.5, 1.7, 1.0, 0, 4.8, -10, 46), c(3.4, 2.0, -3.0, 0, 5.0, -10, 38)];
const TV_CRANE: Pose[] = [c(0, 6.0, 3.0, 0, 4.4, -10, 42), c(0, 3.6, -2.5, 0, 5.0, -10, 36)];
const TV_TRUCK_R: Pose[] = [c(-2.6, 3.0, -2.2, 0, 5.1, -10, 36), c(2.4, 3.1, -2.8, 0, 5.1, -10, 34)];
const TV_LOW: Pose[] = [c(0, 1.2, 1.5, 0, 5.0, -10, 46), c(0, 1.6, -3.0, 0, 5.1, -10, 36)];
const TV_RIGHT_HIGH: Pose[] = [c(4.0, 5.2, 0.5, 0, 4.6, -10, 42), c(1.6, 3.6, -3.2, 0, 5.0, -10, 36)];
const TV_LEFT_HIGH: Pose[] = [c(-4.2, 4.8, 0.8, 0, 4.6, -10, 42), c(-1.8, 3.5, -3.0, 0, 5.0, -10, 36)];
const LOB_CTR: Pose[] = [c(-3.5, 1.6, -2.5, -6.6, 2.0, -9, 48), c(-5.0, 1.6, -5.5, -6.6, 2.0, -9, 38)];
const LOB_BNK: Pose[] = [c(4.5, 1.7, -2.5, 2.2, 2.3, -9, 48), c(3.2, 1.7, -5.5, 2.2, 2.3, -9, 38)];
const LOB_BNK_REV: Pose[] = [c(-1.4, 1.7, -4.2, 2.2, 2.2, -9, 42), c(-0.4, 1.7, -5.6, 2.2, 2.2, -9, 36)];
const LOB_Q: Pose[] = [c(-3.8, 1.8, 3.5, -0.7, 1.7, -6.5, 46), c(-2.8, 1.7, 1.5, -0.7, 1.6, -7, 42)];
const LOB_Q_R: Pose[] = [c(2.8, 1.6, -0.6, -1.0, 1.5, -6.5, 44), c(1.9, 1.6, -2.0, -1.0, 1.5, -6.5, 40)];
const LOB_Q_HIGH: Pose[] = [c(-4.6, 2.8, 0.4, -0.5, 1.4, -6.5, 46), c(-3.4, 2.3, -1.6, -0.5, 1.4, -6.5, 42)];
const PAD_ELON: V3 = [-1.6, 0, 2.5];
const TELLER_A: V3 = [-6.6, 0.42, -9.0], BANKER_A: V3 = [-8.3, 0.42, -9.35];   // banker clear of the window-1 wall lamp (x -7.5)
/** n001 on the Times Square screen: date, rocket on "rocket company", bell on "rings the opening bell", price on "Nasdaq"; flashes + confetti from the bell */
const nqX = (x: Ctx) => ({show: {date: 1, rocket: clamp((x.t - ts(x.T, 'n001+2.1')) / 1.1), bell: x.t > ts(x.T, 'n001+3.3') ? clamp((x.t - ts(x.T, 'n001+3.3')) / 1.4) + 0.001 : 0,
  price: x.t > ts(x.T, 'n001+4.75') ? clamp((x.t - ts(x.T, 'n001+4.75')) / 1.2) + 0.001 : 0, flash: x.t > ts(x.T, 'n001+3.6')}, burst: x.t - ts(x.T, 'n001+3.6')});
const openA = (T: Timing, t: number): Actor3[] => [cast(T, t, 'teller', TELLER_A, 1.72, {hide: 0.6}), cast(T, t, 'banker', BANKER_A, 1.78, {hide: 0.6})];
/** camera d metres in front of the teller's terminal screen, looking straight at it (over her shoulder) */
const monCam = (d: number): Pose => { const n: V3 = [Math.sin(MON.ry), 0, Math.cos(MON.ry)], m: V3 = [MON.pos[0], MON.pos[1] + 0.315, MON.pos[2]];
  return [[m[0] + n[0] * d, m[1] + 0.03, m[2] + n[2] * d], m, 34]; };
const SHOTS: Shot[] = [
  // OPENING (owner round 4, 5 Dec 2026: "still a slideshow" -> every shot shows the action of its line, on the word; light graphics)
  // n001: the Nasdaq screen tells the line in 3 cuts - date + rocket (push in), the bell (in the crowd), the price (push into the page)
  {id: 1, a: 'n001', place: 'nasdaq', cam: [c(3, 2.6, 24, 0, 8, -8, 56), c(1.2, 4.0, 13.5, 0, 9.6, -6.6, 40)], x: nqX},
  // cut-in on the bell: low among the crowd, phones flashing, confetti
  {id: 101, a: 'n001+3.42', place: 'nasdaq', cam: [c(-0.6, 1.4, 11.0, 0, 8.0, -6.6, 56), c(-0.4, 1.45, 10.4, 0, 8.1, -6.6, 56)], x: nqX},
  // straight on: the price jumps; the camera pushes in until the SPCX page fills the frame (same page as the bank TV in S02)
  {id: 102, a: 'n001+4.77', place: 'nasdaq', cam: [c(0, 8.6, 15.5, 0, 10.6, 0.4, 34), c(0, 10.94, 10.1, 0, 10.94, 0.4, 34)], x: nqX},
  // n002: out of the bank TV (same teal screen) -> the closing-bell clock runs to 4:00 -> Musk's portrait on "one man" -> the counter crosses $1 trillion on "trillion"
  {id: 2, a: 'n002', place: 'lobby', cam: [c(0, 5.21, -6.01, 0, 5.21, -9.85, 34, 0), c(0.15, 4.7, -3.4, 0, 5.1, -10, 40, 0.28), c(0.35, 4.3, -1.9, 0, 5.0, -10, 42, 1)],
    tv: {m: 'worth', spcx: 'n002', clock: 'n002+0.2', man: 'n002+1.5', count: 'n002+1.9', badge: 'n002+3.15', to: 1100000000000}},
  // n003: behind the waiting customers - the TV flashes FIRST PERSON EVER, they lift their phones to film it
  {id: 3, a: 'n003', place: 'lobby', cam: [c(-3.6, 1.35, -1.9, -1.2, 4.7, -10, 46), c(-3.2, 1.45, -2.7, -0.8, 4.9, -10, 42)], tv: {m: 'first', at: 'n003+0.15'}, x: (x) => ({phones: clamp((x.t - ts(x.T, 'n003+0.5')) / 1.5)})},
  // n004 / n005: the teller squints at her terminal and points ("Is that a typo?"); the banker behind her raises a counting hand ("Count the zeros.");
  // insert over her shoulder: the 12 zeros light up one by one
  {id: 4, a: 'n004', place: 'lobby', cam: [c(-4.5, 1.8, -5.0, -6.4, 1.75, -9.0, 34), c(-5.25, 1.78, -5.8, -6.5, 1.75, -9.0, 30)], x: (x) => ({mon: monitorTex(x.t, 1e9), actors: openA(x.T, x.t)})},
  {id: 41, a: 'n005', place: 'lobby', cam: [c(-8.6, 1.85, -5.6, -8.0, 1.9, -9.4, 32), c(-8.45, 1.85, -6.2, -8.0, 1.9, -9.4, 28)], x: (x) => ({mon: monitorTex(x.t, 1e9), actors: openA(x.T, x.t)})},
  {id: 42, a: 'n005+0.65', place: 'lobby', cam: [monCam(0.74), monCam(0.6)], x: (x) => ({mon: monitorTex(x.t, ts(x.T, 'n005+0.75'))})},
  // n006: back on the hero TV - REWIND: the year runs 2026 -> 1981 and the money runs back to $0; the class photo; push in; our kid circled on "he";
  // the boys beside him shove him on "other kids", a paper ball bonks him on "pick on"
  {id: 5, a: 'n006', place: 'lobby', cam: [c(0.2, 3.7, -1.6, 0, 5.2, -10, 40, 0), c(0, 5.1, -5.7, 0, 5.2, -10, 40, 0.33), c(-0.45, 4.75, -7.0, -0.5, 4.8, -10, 38, 1)],
    tv: {m: 'kid', rew: 'n006', photo: 'n006+1.45', circle: 'n006+1.9', shove: 'n006+2.75', bonk: 'n006+3.3'}, ov: [{k: 'tag', key: 'elon_kid', at: 'n006+2.1'}]},
  // n007: pull back out of the TV: the photo (THERE, 1981) -> a dotted road -> the trillion (HERE, 2026)
  // camera follows the road: on the photo (THERE) -> pans along the arrow -> lands on the trillion (HERE) on "here", before the title
  {id: 6, a: 'n007', place: 'lobby', cam: [c(-1.83, 5.02, -6.6, -1.83, 5.02, -9.85, 36, 0), c(-1.75, 5.02, -6.85, -1.75, 5.02, -9.85, 36, 0.218), c(1.6, 5.15, -6.6, 1.6, 5.15, -9.85, 36, 0.277), c(1.6, 5.15, -6.9, 1.6, 5.15, -9.85, 36, 1)], tv: {m: 'there', at: 'n007', there: 'n007+1.5', here: 'n007+2.25'}},
  {id: 7, a: 'n008', place: 'street', cam: [c(2, 5, 15, 0, 3, -4, 50), c(1.0, 1.8, 10.5, 0, 2.6, -4, 46)], ov: [{k: 'date', at: 'n008+0.2', text: '1971'}], ac: [['elon_kid', [-0.6, 0, 3.2], 1.35]]},
  {id: 8, a: 'n009', place: 'bedroom', cam: [c(0.6, 1.5, 2.2, -0.6, 1.1, -2.4, 56), c(0.7, 1.3, 0.6, 0.4, 1.0, -2.6, 42)], ac: [['elon_kid_read', [0.0, 0, -1.6], 1.35]]},
  {id: 9, a: 'n010', place: 'street', cam: [c(-2, 1.6, 12, 0, 1.6, -4, 42), c(2.4, 1.5, 7.0, 1.6, 1.2, -4, 42)], ac: [['elon_kid_sad', [1.6, 0, 3.4], 1.35]]},
  {id: 10, a: 'n012', place: 'door', cam: [c(0, 1.5, 4.5, 0, 1.3, -1, 42), c(0, 1.45, 3.2, 0, 1.3, -1, 38)], ov: [{k: 'card', at: 'n012+0.3', text: '"A TERRIBLE HUMAN BEING"  - Rolling Stone, 2017', gold: 'TERRIBLE', x: 0.5, y: 0.12, w: 1250, px: 46, dark: true}, {k: 'card', at: 'n012@.4', text: 'ERROL MUSK DISPUTES IT', x: 0.5, y: 0.84, w: 820, px: 46, dark: true}]},
  {id: 11, a: 'n013', place: 'schoolhall', cam: [c(0, 1.6, 1, 0, 1.3, -14, 56), c(0, 1.5, -2.4, 0, 1.2, -14, 52)], ac: [['elon_kid_sad', [0.4, 0, -6.0], 1.35]]},
  {id: 12, a: 'n014', place: 'stairs', cam: [c(1.2, 0.9, 3.6, 1.2, 2.6, -6, 52), c(1.1, 0.8, 2.8, 1.2, 2.2, -6, 48)], ac: [['elon_kid_hurt', [1.0, 0, 0.0], 1.35]]},
  {id: 13, a: 'n015', place: 'hospital', cam: [c(1.8, 1.6, 2.2, -0.3, 0.8, -1.8, 48), c(1.3, 1.4, 1.6, -0.6, 0.8, -1.6, 44)], ac: [['elon_kid_hurt', [-0.85, 0, -0.5], 1.35]]},
  {id: 14, a: 'n016', place: 'hospital', cam: [c(1.0, 1.3, 1.6, -1.2, 1.1, -2.2, 48), c(0.4, 1.3, 1.3, -1.2, 1.1, -2.2, 42)], ov: [{k: 'card', at: 'n016+0.4', text: 'BIOGRAPHER: HIS FATHER CALLED HIM WORTHLESS', gold: 'WORTHLESS', x: 0.5, y: 0.13, w: 1250, px: 46}, {k: 'card', at: 'n016@.6', text: 'ERROL MUSK DENIES IT', x: 0.5, y: 0.84, w: 900, px: 46}], ac: [['elon_kid_sad', [-0.85, 0, -0.5], 1.35]]},
  {id: 15, a: 'n017', place: 'bedroom', cam: [c(0.6, 1.5, 2.2, -0.6, 1.1, -2.4, 56), c(0.4, 1.35, 1.3, 0.4, 1.0, -2.6, 44)], ac: [['elon_kid_read', [-0.1, 0, -1.5], 1.35]]},
  {id: 16, a: 'n018', place: 'bedroom', cam: [c(0.9, 1.4, 1.0, 0.4, 1.0, -2.5, 46), c(0.7, 1.3, 0.2, 0.5, 1.0, -2.5, 40)], ov: [X('blastar_check', 'n018@.35', {x: 0.62, y: 0.5, s: 0.75, rot: -3, from: 'b', counter: {to: 500, at: 0.5, px: 60, dy: 12}}), {k: 'date', at: 'n018', text: 'AGE 12'}], ac: [['elon_kid_read', [-0.3, 0, -1.9], 1.35]]},
  {id: 17, a: 'n019', place: 'bedroom', cam: [c(1.2, 1.4, 1.2, 0.3, 1.0, -2.5, 46), c(1.0, 1.35, 0.6, 0.3, 1.0, -2.5, 42)], ov: [X('blastar_check', 'n019', {x: 0.8, y: 0.68, s: 0.5, rot: 4, from: 'pop'})], ac: [['elon_kid_happy', [-0.3, 0, -1.9], 1.35]]},
  {id: 18, a: 'n020', place: 'bedroom', cam: [c(-0.3, 1.5, 2.4, 0.4, 1.2, -2.8, 50), c(-0.6, 1.5, 0.8, 0.8, 1.4, -2.8, 42)], ac: [['elon_kid_read', [-0.9, 0, -2.3], 1.35]]},
  {id: 19, a: 'n021', place: 'plane', cam: [c(0.8, 1.4, 2.6, -1.2, 1.1, -0.8, 56), c(0.2, 1.4, 1.8, -1.3, 1.1, -0.8, 50)], ov: [{k: 'date', at: 'n021', text: 'JUN 1989'}, X('boarding_pass', 'n021+0.3', {x: 0.72, y: 0.6, s: 0.7, rot: -4, stamp: {txt: 'ONE WAY', at: 'n021@.6', dy: 22}}), {k: 'tag', key: 'elon_teen', at: 'n021+0.3'}], ac: [['elon_teen_set', [-0.7, 0, -0.1], 1.7]]},
  {id: 20, a: 'n022', place: 'farm', cam: [c(4, 1.8, 12, -2, 2.5, -14, 50), c(3, 1.7, 9.5, -2, 2.2, -14, 46)], ac: [['elon_teen', [0.5, 0, 6], 1.7]]},
  {id: 201, a: 'n022@.5', place: 'sawmill', cam: [c(2.0, 1.6, 1.8, -1.0, 1.1, -4, 50), c(1.4, 1.5, 0.8, -1.0, 1.1, -4, 46)], ac: [['elon_teen', [-1.2, 0, -2.6], 1.7]]},
  {id: 21, a: 'n023', place: 'dorm', cam: [c(1.5, 1.5, 3.6, 0.2, 1.3, -2.4, 54), c(1.2, 1.45, 3.0, 0.3, 1.3, -2.4, 50)], ac: [['elon_teen', [0.0, 0, -0.6], 1.7]]},
  {id: 22, a: 'n024', place: 'gate', cam: [c(0, 1.4, 9, 0, 2.2, -3, 50), c(0, 1.3, 6.5, 0, 2.2, -3, 46)], ov: [{k: 'date', at: 'n024', text: '1995'}, X('student_id', 'n024+1.2', {x: 0.66, y: 0.5, s: 0.62, rot: -6, from: 'pop', counter: {to: 2, at: 0.3, px: 54, dy: 28, unit: 'DAY '}})], ac: [['elon_teen_set', [-1.4, 0, 2.6], 1.7]]},
  {id: 23, a: 'n025', place: 'zip2', cam: [c(1.5, 1.6, 3.8, 0, 1.0, -2.2, 56), c(1.2, 1.5, 3.2, 0, 1.0, -2.2, 52)], ov: [{k: 'tag', key: 'elon_zip2', at: 'n025+0.4'}], ac: [['elon_zip2', [0.8, 0, -1.0], 1.85]]},
  {id: 24, a: 'n026', place: 'zip2', cam: [c(-0.8, 1.5, 3.0, 0.4, 1.0, -2.2, 50), c(0.2, 1.6, 2.4, 0.2, 1.1, -2.2, 46)], ac: [['elon_zip2_tired', [0.8, 0, -1.0], 1.85]]},
  {id: 25, a: 'n027', place: 'zip2', cam: [c(2.2, 1.6, 2.6, -0.5, 1.0, -2.0, 48), c(1.0, 1.4, 2.2, -1.2, 0.9, -1.6, 44)], ac: [['elon_zip2_tired', [-1.6, 0, -0.7], 1.85]]},
  {id: 26, a: 'n028', place: 'zip2', cam: [c(0, 1.8, 3.0, -1.6, 2.4, -3.3, 40), c(-0.2, 1.9, 1.8, -1.2, 2.2, -3.3, 38)], ov: [{k: 'date', at: 'n028', text: '1999'}, {k: 'sign', at: 'n028+0.3', text: 'COMPAQ', bg: '#F4EFE2', fg: '#B22234', x: 0.42, y: 0.4, w: 400}, {k: 'count', at: 'n028@.5', to: 307000000, x: 0.42, y: 0.54, px: 56}], ac: [['elon_zip2_rich', [-0.4, 0, -1.4], 1.85]]},
  {id: 27, a: 'n029', place: 'lobby', cam: LOB_BNK, x: (x) => lobbyA(x.T, x.t, ['teller', 'banker']), ov: [X('check_22m', 'n029', {x: 0.27, y: 0.6, s: 0.7, rot: -3, from: 'l', counter: {to: 22000000, at: 0.7, px: 54, dy: 8}}), {k: 'date', at: 'n029+0.4', text: 'AGE 28'}]},
  {id: 28, a: 'n030', place: 'lobby', cam: LOB_BNK_REV, x: (x) => lobbyA(x.T, x.t, ['teller', 'banker']), ov: [X('business_card', 'n031+0.2', {x: 0.28, y: 0.55, s: 0.55, rot: 3, from: 'pop'})]},
  {id: 29, a: 'n032', place: 'lobby', cam: TV_RIGHT, tv: {m: 'card', text: 'X.COM  >>  PAYPAL', gold: 'PAYPAL', at: 'n032+0.3'}, ov: [X('business_card', 'n032', {x: 0.5, y: 0.8, s: 0.42, from: 'b', rot: 2})]},
  {id: 30, a: 'n033', place: 'vault', cam: [c(0, 2.6, 3.5, 0, 2.4, -12, 52), c(0, 2.4, -1.0, 0, 2.2, -12, 50)], x: (x) => ({fill: 1, door: 1, carts: [{pos: [-1.2, 0, -1 - x.k * 7]}, {pos: [1.4, 0, -2 - x.k * 7], load: 2}]}), ov: [{k: 'date', at: 'n033', text: '2002'}, X('check_ebay', 'n033@.3', {x: 0.5, y: 0.7, s: 0.72, rot: -2, from: 'b', counter: {to: 1500000000, at: 0.4, px: 50, dy: 8}})]},
  {id: 31, a: 'n034', place: 'nursery', cam: [c(1.2, 1.6, 2.4, 0, 0.9, -1.8, 52), c(0.5, 1.3, 1.3, 0, 0.7, -2.0, 46)]},
  {id: 32, a: 'n035', place: 'vault', cam: [c(0, 3.0, 4.0, 0, 2.4, -12, 52), c(0, 2.4, 1.0, 0, 2.2, -12, 50)], x: () => ({fill: 1, door: 1, carts: [{pos: [-1.6, 0, -4]}, {pos: [0, 0, -5.5]}, {pos: [1.6, 0, -4]}]})},
  {id: 33, a: 'n036', place: 'vault', cam: [c(0, 2.4, -6, 0, 2.4, 4, 48), c(0, 2.4, -2, 0, 2.4, 4, 44)], x: (x) => ({fill: 1, door: 1, carts: [{pos: [-1.0, 0, -4 + x.k * 8]}, {pos: [1.0, 0, -5 + x.k * 8]}]}), ov: [{k: 'card', at: 'n036+0.2', text: 'ALL IN', x: 0.5, y: 0.2, w: 560, px: 110, dark: true}]},
  {id: 34, a: 'n037', place: 'corridor', cam: [c(0, 1.7, 3, 0, 1.8, -13, 50), c(0, 1.7, -8, 0, 1.8, -13, 44)], x: (x) => ({open: [clamp(prog(x.u, 1.4, 1.9)), clamp(prog(x.u, 0.7, 1.2)), clamp(prog(x.u, 2.1, 2.6))]})},
  {id: 35, a: 'n038', place: 'vault', cam: [c(0, 2.6, 3.5, 0, 2.4, -12, 52), c(0, 2.4, 0.5, 0, 2.2, -12, 48)], x: () => ({fill: 0.06, door: 1, carts: [{pos: [1.2, 0, -3], load: 1}]})},
  // the tally changes the moment each rocket fails (23-25); Elon reacts more each time
  {id: 36, a: 'n040', place: 'launch', cam: [c(5, 2.2, 12, 0, 3, -5, 54), c(4, 2.0, 10, 0, 3, -5, 50)], x: (x) => ({rocket: (u: number) => u - 1.0, tally: x.u - 1.0 > 1.65 ? '0 FOR 1' : '0 FOR 0'}), ov: [{k: 'date', at: 'n040', text: '2006'}], ac: [['elon', PAD_ELON, 1.85]]},
  {id: 37, a: 'n041', place: 'launch', cam: [c(3, 2.0, 9, 0, 3, -5, 52), c(2.2, 1.9, 8.0, 0, 3, -5, 50)], x: (x) => ({rocket: (u: number) => u + 0.5, tally: x.u + 0.5 > 1.65 ? '0 FOR 2' : '0 FOR 1'}), ov: [{k: 'date', at: 'n041', text: '2007'}], ac: [['elon_worried', PAD_ELON, 1.85]]},
  {id: 38, a: 'n042', place: 'launch', cam: [c(1.8, 1.3, 9.5, 0.5, 3.3, -5, 56), c(1.6, 1.1, 8.5, 0.5, 3.6, -5, 52)], x: (x) => ({rocket: (u: number) => u - 0.6, tally: x.u - 0.6 > 1.65 ? '0 FOR 3' : '0 FOR 2'}), ov: [{k: 'date', at: 'n042', text: 'AUG 2008'}], ac: [['elon_shock', PAD_ELON, 1.85]]},
  {id: 39, a: 'n043', place: 'tesla', cam: [c(6, 2.2, 6, -1, 1.6, -5, 56), c(5, 2.0, 5, -1, 1.5, -5, 52)], ac: [['elon_worried', [-1.2, 0, 0.5], 1.85]]},
  {id: 40, a: 'n044', place: 'tesla', cam: [c(1.8, 1.6, 3.0, -1.2, 1.0, -2.6, 44), c(1.0, 1.5, 2.0, -1.2, 1.0, -2.6, 40)], x: () => ({frameDown: true}), ac: [['elon_sad', [-1.6, 0, -2.4], 1.85]]},
  {id: 41, a: 'n045', place: 'tesla', cam: [c(6, 2.2, 6, -1, 1.6, -5, 56), c(3.6, 1.9, 3.8, -1, 1.5, -5, 52)], ov: [{k: 'date', at: 'n045', text: 'DEC 2008'}], ac: [['elon_worried', [-1.2, 0, 0.5], 1.85]]},
  {id: 42, a: 'n046', place: 'shopoffice', cam: [c(1.5, 2.0, 3.4, -0.5, 1.0, -2.8, 52), c(0.8, 1.6, 1.6, -0.4, 0.9, -2.7, 46)], x: (x) => ({}), ov: [{k: 'tag', key: 'elon_worried', at: 'n046+0.3'}, X('check_allin', 'n046@.45', {x: 0.36, y: 0.6, s: 0.62, rot: -3, from: 'b'})], ac: [['elon_worried', [1.6, 0, -2.0], 1.85]]},
  {id: 43, a: 'n047', place: 'lobby', cam: [c(7, 1.7, -2.5, 6, 2.3, -9, 48), c(5, 1.7, -5.5, 6, 2.3, -9, 38)], x: (x) => lobbyA(x.T, x.t, ['teller', 'banker']), ov: [X('loan_form_blank', 'n047+0.2', {x: 0.5, y: 0.62, s: 0.7, rot: -3, from: 'b', counter: {to: 5000000, at: 0.5, px: 48, dy: -4}, stamp: {txt: 'DENIED', at: 'n048@.7', dy: 18}})]},
  {id: 44, a: 'n049', place: 'shopoffice', cam: [c(1.8, 1.6, 1.6, 0.3, 1.0, -2.6, 46), c(1.2, 1.45, 0.8, 0.3, 1.0, -2.6, 40)], x: (x) => ({ring: x.u}), ov: [{k: 'date', at: 'n049+0.6', text: 'DEC 23'}], ac: [['elon_worried', [1.5, 0, -2.4], 1.85]]},
  {id: 45, a: 'n050', place: 'nasa', cam: [c(1.2, 1.6, 3.4, 0, 1.2, -2, 54), c(1.0, 1.5, 3.0, 0, 1.2, -2, 50)], x: (x) => [cast(x.T, x.t, 'nasa', [0, -0.05, -2.5], 1.75)]},
  {id: 46, a: 'n051', place: 'nasa', cam: [c(0.8, 2.0, 2.4, 0, 0.9, -2.0, 46), c(0.4, 1.8, 1.6, 0, 0.9, -2.0, 40)], x: (x) => [cast(x.T, x.t, 'nasa', [0, -0.05, -2.5], 1.75)], ov: [X('nasa_folder', 'n051+0.2', {x: 0.27, y: 0.6, s: 0.62, rot: -2, from: 'b', counter: {to: 1600000000, at: 0.9, px: 56, dy: 22}}), {k: 'date', at: 'n051+0.5', text: 'DEC 23, 2008', hold: 3}]},
  {id: 47, a: 'n052', place: 'kitchen', cam: [c(2.4, 2.2, 4.4, -0.3, 0.9, -1.2, 50), c(1.4, 1.8, 3.2, -0.3, 0.9, -1.2, 44)], x: () => ({plate: false}), ov: [X('tax_form', 'n052', {x: 0.62, y: 0.58, s: 0.55, rot: -2, from: 'b'}), {k: 'card', at: 'n052+0.2', text: 'THE MONEY THAT SAVED SPACEX CAME FROM AMERICAN TAXPAYERS', gold: 'TAXPAYERS', x: 0.5, y: 0.12, w: 1500, px: 50, dark: true}], ac: [['saver_think', [-1.0, 0, -0.3], 1.65]]},
  {id: 48, a: 'n053', place: 'fax', cam: [c(1.4, 1.7, 3.6, 0.0, 1.0, 0, 44), c(1.0, 1.55, 2.9, 0.0, 1.0, 0, 40)], x: (x) => ({feed: clamp((x.u - 0.8) / 2.0), ring: 0}), ov: [{k: 'date', at: 'n053', text: 'DEC 24'}, X('fax', 'n053+1.6', {x: 0.76, y: 0.52, s: 0.62, rot: 2, from: 'pop'})], ac: [['elon_relief', [-1.4, 0, 0.7], 1.85]]},
  {id: 49, a: 'n054', place: 'tesla', cam: [c(3, 1.8, 3, -1, 1.5, -5, 50), c(7, 2.4, 8, -1, 1.6, -5, 56)], ac: [['elon_relief', [-1.2, 0, 0.5], 1.85]]},
  {id: 50, a: 'n055', place: 'shopoffice', cam: [c(-0.5, 1.8, 3.2, -3.2, 1.2, -2.0, 48), c(-1.3, 1.7, 1.6, -3.2, 1.1, -2.0, 44)], ov: [X('payroll_stub', 'n055+0.6', {x: 0.76, y: 0.64, s: 0.62, rot: 3, from: 'r'})], ac: [['elon', [-2.3, 0, -0.8], 1.85]]},
  {id: 51, a: 'n056', place: 'shopoffice', cam: [c(1.6, 1.9, 1.8, 0.2, 0.9, -2.6, 44), c(1.2, 1.8, 1.0, 0.2, 0.9, -2.6, 40)], ov: [{k: 'date', at: 'n056+0.4', text: '2018'}, X('pay_contract', 'n056+0.2', {x: 0.33, y: 0.55, s: 0.55, rot: -2, from: 'b'})], ac: [['elon_proud', [1.4, 0, -2.2], 1.85]]},
  {id: 52, a: 'n057', place: 'lobby', cam: TV_CRANE, tv: {m: 'list', year: 'JAN 2021', from: R20, to: R21, at: 'n057+1.0', hi: 0}},
  {id: 53, a: 'n058', place: 'lobby', cam: LOB_Q, x: (x) => lobbyA(x.T, x.t, ['teller', 'banker', 'shareholder'])},
  {id: 54, a: 'n060', place: 'twitter', cam: [c(-2, 8, 14, -1.2, 20, -8, 50), c(-1.5, 12, 10, -1.2, 21, -8, 40)], x: (x) => ({}), ov: [{k: 'date', at: 'n060', text: '2022'}, X('check_twitter', 'n060@.45', {x: 0.5, y: 0.58, s: 0.75, rot: -3, from: 'b', counter: {to: 44000000000, at: 0.4, px: 50, dy: 8}})]},
  {id: 55, a: 'n061', place: 'lobby', cam: LOB_Q_R, x: (x) => lobbyA(x.T, x.t, ['teller', 'banker', 'shareholder']), ov: [X('stock_certificate', 'n062', {x: 0.22, y: 0.62, s: 0.42, rot: -4, from: 'l'})]},
  {id: 56, a: 'n063', place: 'lobby', cam: TV_TRUCK_R, tv: {m: 'list', year: 'DEC 2022', from: R22b, to: R22, at: 'n063+0.8', hi: 0}},
  {id: 57, a: 'n064', place: 'court', cam: [c(0, 1.8, 4.2, 0, 1.5, -1.4, 48), c(0.3, 1.7, 3.2, 0, 1.5, -1.4, 42)], ov: [{k: 'date', at: 'n064+0.2', text: 'JAN 2024'}, X('pay_contract_canceled', 'n064', {x: 0.72, y: 0.58, s: 0.55, rot: -2, from: 'b'})], ac: [['judge', [-0.4, 0.55, -2.3], 1.8]]},
  {id: 58, a: 'n065', place: 'hall', cam: [c(0.4, 2.7, 8.6, 0.4, 2.2, -11, 54), c(0.6, 2.5, 7.0, 0.6, 2.2, -11, 50)], x: (x) => ({cards: x.k > 0.35 ? 1 : 0}), ov: [{k: 'date', at: 'n065', text: 'NOV 2025'}, X('pay_contract', 'n065@.5', {x: 0.82, y: 0.56, s: 0.5, rot: 3, from: 'r', counter: {to: 1000000000000, at: 0.5, px: 46, dy: 32}})], ac: [['shareholder', [1.6, 0, 1.9], 1.65]]},
  {id: 59, a: 'n066', place: 'court', cam: [c(0.3, 1.7, 3.2, 0, 1.5, -1.4, 42), c(0, 1.8, 4.0, 0, 1.5, -1.4, 46)], ov: [X('pay_contract_restored', 'n066', {x: 0.72, y: 0.58, s: 0.55, rot: -2, from: 'b', counter: {to: 139000000000, at: 1.0, px: 46, dy: 30}})], ac: [['judge', [-0.4, 0.55, -2.3], 1.8]]},
  {id: 60, a: 'n067', place: 'pad', cam: [c(5, 2.2, 12, 0, 3, -5, 54), c(4, 2.0, 9, 0, 3, -5, 50)], ac: [['elon_proud', PAD_ELON, 1.85]]},
  {id: 61, a: 'n068', place: 'nasdaq', cam: [c(3, 3, 20, 0, 8, -6.6, 50), c(0.5, 5, 10, 0, 9, -6.6, 38)], x: () => ({party: true}), ov: [{k: 'date', at: 'n068', text: 'JUN 2026'}]},
  {id: 62, a: 'n069', place: 'lobby', cam: TV_LOW, tv: {m: 'counter', to: 1100000000000, at: 'n069+0.3', sub: 'NET WORTH · MUSK'}},
  {id: 63, a: 'n070', place: 'lobby', cam: LOB_Q_HIGH, x: (x) => lobbyA(x.T, x.t, ['teller', 'banker', 'shareholder']), ov: [X('stock_certificate', 'n071', {x: 0.8, y: 0.6, s: 0.42, rot: 3, from: 'r'})]},
  {id: 64, a: 'n072', place: 'lobby', cam: TV_RIGHT_HIGH, tv: {m: 'list', year: 'JUN 2026', from: R26, to: R26, at: 'n072', hi: 0}},
  {id: 65, a: 'n073', place: 'lobby', cam: TV_LEFT_HIGH, tv: {m: 'counter', to: 79700000000, at: 'n073+0.6', col: 'o', neg: true, sub: 'ONE-DAY LOSS · NOV 5 2026'}},
  {id: 66, a: 'n074', place: 'kitchen', cam: [c(1.6, 2.4, 2.4, -0.2, 0.8, -1.2, 44), c(1.0, 2.0, 1.6, -0.2, 0.8, -1.2, 38)], x: (x) => ({plate: x.u < 4.6}), ac: [['saver_shock', [-1.0, 0, -0.3], 1.65]]},
  {id: 67, a: 'n075', place: 'lobby', cam: [c(0.2, 3.0, -3.0, 0, 5.2, -10, 36), c(7.5, 2.0, 7.5, -1.5, 3.0, -7, 54)], tv: {m: 'list', year: 'DEC 2026', from: R26, to: R26, at: 'n075', hi: 0}},
  {id: 68, a: 'n076', place: 'stairs', cam: [c(1.2, 0.9, 3.6, 1.2, 2.6, -6, 52), c(1.1, 0.8, 2.6, 1.2, 2.4, -6, 48)], ov: [{k: 'card', at: 'n076+0.4', text: 'THE KID THEY THREW DOWN THE STAIRS NOW HAS MORE MONEY, ON PAPER, THAN ANYONE EVER', gold: 'ON PAPER', x: 0.5, y: 0.87, w: 1500, px: 40, dark: true}], ac: [['elon_proud', [-0.2, 0, -2.8], 1.85]]},
  {id: 69, a: 'n077', place: 'lobby', cam: TV_LEFT_LOW, tv: {m: 'card', text: 'ALL IN', gold: 'ALL IN', at: 'n077+0.4'}},
  {id: 70, a: 'n078', place: 'lobby', cam: [c(0.2, 3.0, -3.6, 0, 5.0, -10, 36), c(0.2, 2.6, 3.5, 0, 4.2, -10, 50)], tv: {m: 'counter', to: 1000000000000, from: 887000000000, at: 'n078+0.2', sub: 'NET WORTH · MUSK'}},
];
SHOTS.push({id: 71, a: 'END', place: 'lobby', cam: []});
SHOTS.pop();

const SignPlate: React.FC<{t: number; at: number; o: any}> = ({t, at, o}) => { if (t < at) return null; const k = eout(prog(t, at, at + 0.4));
  return <div style={{position: 'absolute', left: o.x * W, top: o.y * H, transform: `translate(-50%,-50%) translateY(${(1 - k) * -160}px) scale(${0.9 + 0.1 * k})`, opacity: k}}>
    <div style={{width: o.w ?? 340, padding: '6px 0', textAlign: 'center', background: o.bg, border: `5px solid ${o.fg}`, borderRadius: 6, font: `62px "${FONT.title}"`, color: o.fg, letterSpacing: 3, boxShadow: '0 10px 22px rgba(0,0,0,.45)'}}>{o.text}</div></div>; };
// ------------------------------------------------------------------------------------------------ composition
const K = (t: number, ps: Pose[]) => cam3At(t, ps.map(([p, l, f, a], i) => [a ?? i / Math.max(1, ps.length - 1), {pos: p, look: l, fov: f}] as Cam3Key), eio);
const shotAt = (T: Timing, t: number) => { let n = 0; for (let i = 0; i < SHOTS.length; i++) if (t >= ts(T, SHOTS[i].a) - 0.12) n = i; return n; };
export const ElonFull: React.FC<{timing: Timing; audio?: boolean; captions?: boolean}> = ({timing: T, audio = true, captions = true}) => {
  const ready = useImages([castImg('elon'), castImg('elon_kid'), castImg('elon_kid_hurt')]);
  const t = useCurrentFrame() / FPS, i = shotAt(T, t), S = SHOTS[i];
  const t0 = i === 0 ? 0 : ts(T, S.a) - 0.12, t1 = i === SHOTS.length - 1 ? (T.outro ? T.outro[0] : T.dur) : ts(T, SHOTS[i + 1].a) - 0.12;
  const u = t - t0, k = clamp(u / Math.max(0.1, t1 - t0)); const tv = S.tv ? tvTex(t, T, S.tv) : null;
  const ctx: Ctx = {t, u, k, T, tv}; const xo = S.x ? S.x(ctx) : {}; const A: Actor3[] = [...(Array.isArray(xo) ? xo : []), ...(S.ac ?? []).map(([key, at, h]) => cast(T, t, key, at, h ?? 1.75))];
  const o: any = Array.isArray(xo) ? {} : xo; if (o.actors) A.push(...o.actors); if (S.tv === undefined && S.place === 'lobby') tvTexDefault = tvTex(t, T, {m: 'list', year: 'LIVE', from: R21, to: R21, at: 'n001+999', hi: 0});
  if (S.tv) tvTexDefault = tv!;
  const P = PL[S.place]({...ctx, A, o}); const cam = K(k, S.cam.length ? S.cam : [c(0, 2, 5, 0, 2, 0, 50)]);
  const ev = (T.title && t >= T.title[0] && t < T.title[1]) ? 'title' : null; const ch = T.chapters.findIndex((e) => t >= e.t0 && t < e.t1);
  const outro = T.outro && t >= T.outro[0] && t < T.outro[1]; const endS = T.endscreen && t >= T.endscreen[0];
  const tags = S.ov?.filter((x) => x.k === 'tag') as any[] | undefined;
  return <AbsoluteFill style={{background: '#000'}}>
    {!endS && <World cam={cam} light={P.light} sky={P.sky} scene={P.scene} front={P.front} actors={P.actors ?? []} between={<BrandVig k={P.vig?.[0] ?? 0.4} gold={P.vig?.[1] ?? 0.06} />} />}
    {!endS && <AbsoluteFill>{S.ov?.map((x, j) => x.k === 'paper' ? <Paper key={j} t={t} T={T} o={x} /> : x.k === 'date' ? <DateTag key={j} t={t} at={ts(T, x.at)} text={x.text} hold={x.hold} col={x.col} /> :
      x.k === 'card' ? <TypedCard key={j} t={t} at={ts(T, x.at)} text={x.text} gold={x.gold} x={x.x} y={x.y} w={x.w} px={x.px} dark={x.dark} hold={x.hold} /> :
      x.k === 'sign' ? <SignPlate key={j} t={t} at={ts(T, x.at)} o={x} /> :
      x.k === 'stamp' ? <Stamp key={j} t={t} at={ts(T, x.at)} txt={x.txt} x={x.x} y={x.y} col={x.col} /> :
      x.k === 'count' ? <BigCounter key={j} t={t} at={ts(T, x.at)} to={x.to} from={x.from} col={x.col} x={x.x} y={x.y} px={x.px} unit={x.unit} hold={4.2} /> :
      T.tags[x.key].name ? <LightTag key={j} t={t} at={ts(T, x.at)} name={T.tags[x.key].name!} role={T.tags[x.key].role ?? ''} /> : <LowerThird key={j} t={t} at={ts(T, x.at)} src={T.tags[x.key].src} />)}</AbsoluteFill>}
    {!endS && T.chapters.map((e, j) => <Chapter key={j} t={t} t0={e.t0} t1={e.t1} title={e.title} n={j + 1} />)}
    {ev === 'title' && T.title && <AbsoluteFill style={{background: gridCss(), alignItems: 'center', justifyContent: 'center'}}><div style={{textAlign: 'center', transform: `scale(${0.94 + 0.06 * eout(prog(t, T.title[0], T.title[0] + 0.5))})`}}>
      <div style={{font: `64px "${FONT.label}"`, color: LT.soft, letterSpacing: 12}}>HOW ELON MUSK BECAME</div><div style={{font: `170px "${FONT.title}"`, color: LT.ink, marginTop: 10, lineHeight: 1.05}}>THE FIRST <span style={{color: LT.blue}}>TRILLIONAIRE</span></div>
      <div style={{height: 12, borderRadius: 6, width: 900 * eout(prog(t, T.title[0] + 0.2, T.title[0] + 0.8)), background: LT.coral, margin: '26px auto 0'}} /></div></AbsoluteFill>}
    {outro && <AbsoluteFill style={{background: gridCss(), alignItems: 'center', justifyContent: 'center'}}><div style={{font: `64px "${FONT.label}"`, color: LT.ink, textAlign: 'center', letterSpacing: 4, lineHeight: 1.4}}>NET WORTH CHANGES EVERY DAY.<br /><span style={{color: LT.blue}}>SOURCES IN THE DESCRIPTION.</span></div></AbsoluteFill>}
    {endS && T.endscreen && <Img src={staticFile(`${BASE}/endscreen/f_${String(Math.min(299, Math.floor((t - T.endscreen[0]) * 30))).padStart(5, '0')}.jpg`)} style={{width: W, height: H}} />}
    {captions && !endS && !ev && !outro && ch < 0 && <Captions t={t} caps={T.caps} />}
    {audio && <Audio src={staticFile(`${BASE}/mix.wav`)} />}
  </AbsoluteFill>;
};
export const SHOT_COUNT = SHOTS.length;

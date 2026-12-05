import React from 'react';
import {Composition, staticFile} from 'remotion';
import {FontGate} from './kit3d';
import {FPS, W, H} from './World3D';
import {JhoLowHook, Timing} from './scenes/JhoLowHook';
import {ElonLobbyPreview} from './scenes/ElonPlaces';
import {ElonChildhoodPreview} from './scenes/ElonChildhood';
import {ElonFull} from './scenes/ElonFull';
import {ElonItemsPreview} from './scenes/ElonItems';
import {ElonPlaces2Preview, ElonProps3DPreview} from './scenes/ElonPlaces2';
/* Dirty Dollar engine3d - one composition per 3D scene. Its timing comes from the Python bridge (bridge3d.py ->
 * public/<video>/<scene>/timing.json), so the picture always follows the real voice lengths. LOCKED output: 1920x1080, 30 fps. */
const scene = (video: string, name: string) => async () => {
  const T: Timing = await (await fetch(staticFile(`${video}/${name}/timing.json`))).json();
  return {durationInFrames: Math.ceil(T.dur * FPS), props: {timing: T}};
};
const Gate = (C: React.FC<any>) => (p: any) => <FontGate><C {...p} /></FontGate>;
export const Root: React.FC = () => (<>
  <Composition id="JhoLowHook" component={Gate(JhoLowHook)} width={W} height={H} fps={FPS} durationInFrames={300}
    defaultProps={{timing: null as any, audio: true, captions: true}} calculateMetadata={async ({props}) => { const r = await scene('jho-low', 'hook')(); return {durationInFrames: r.durationInFrames, props: {...props, ...r.props}}; }} />
  <Composition id="ElonLobbyPreview" component={Gate(ElonLobbyPreview)} width={W} height={H} fps={FPS} durationInFrames={Math.round(7 * FPS)} />
  <Composition id="ElonChildhoodPreview" component={Gate(ElonChildhoodPreview)} width={W} height={H} fps={FPS} durationInFrames={Math.round(10 * FPS)} />
  <Composition id="ElonPlaces2Preview" component={Gate(ElonPlaces2Preview)} width={W} height={H} fps={FPS} durationInFrames={Math.round(18 * FPS)} />
  <Composition id="ElonProps3DPreview" component={Gate(ElonProps3DPreview)} width={W} height={H} fps={FPS} durationInFrames={Math.round(3 * FPS)} />
<Composition id="ElonItemsPreview" component={Gate(ElonItemsPreview)} width={W} height={H} fps={FPS} durationInFrames={Math.round(28 * FPS)} />
<Composition id="ElonFull" component={Gate(ElonFull)} width={W} height={H} fps={FPS} durationInFrames={300} defaultProps={{timing: null as any, audio: true, captions: true}}
    calculateMetadata={async ({props}) => { const T = await (await fetch(staticFile('elon-trillionaire/full/timing.json'))).json(); return {durationInFrames: Math.ceil(((T.endscreen ? T.endscreen[1] : T.dur) + 0.2) * FPS), props: {...props, timing: T}}; }} />
</>);

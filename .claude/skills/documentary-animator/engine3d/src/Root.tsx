import React from 'react';
import {Composition, staticFile} from 'remotion';
import {FontGate} from './kit3d';
import {FPS, W, H} from './World3D';
import {JhoLowHook, Timing} from './scenes/JhoLowHook';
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
</>);

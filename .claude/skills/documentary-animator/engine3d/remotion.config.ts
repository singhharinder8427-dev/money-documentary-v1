import {Config} from '@remotion/cli/config';
import fs from 'fs';
// Dirty Dollar engine3d. Windows PC with an NVIDIA card: WebGL through ANGLE (fast). Cloud / no GPU: the software renderer.
const CANDS = [process.env.BROWSER, '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell'];
const b = CANDS.find((p) => p && fs.existsSync(p));
if (b) Config.setBrowserExecutable(b);
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(95);
Config.setChromiumOpenGlRenderer((process.env.GL as any) || (process.platform === 'win32' ? 'angle' : 'swangle'));

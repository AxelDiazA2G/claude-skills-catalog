// Render film.html to video: every frame is seek(t) + a screenshot, piped into ffmpeg.
//   node scripts/render.mjs                       final: FILM.W×H, 60 fps, 8 subframes (180° shutter), crf 16
//   node scripts/render.mjs --preview             960 wide, 30 fps, no motion blur, fast encode (about a minute)
// Options: --film film.html --fps 60 --sub 8 --shutter 0.5 --scale 1 --size 1920x1080 --workers 4
//          --crf 16 --preset slow --out build/silent.mp4 --from 0 --to DUR
// Motion blur: each output frame is the average (ffmpeg tmix) of SUB samples spread over `shutter` of the frame
// interval, centred on the frame time. The film is split into frame-aligned chunks rendered by separate Chromes
// at once, then joined losslessly. film.html is loaded from disk (file://): no web server is involved.
import { chromium } from 'playwright-core';
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, rmSync, existsSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = resolve(HERE, '..');
const argv = process.argv.slice(2), has = (k) => argv.includes('--' + k);
const opt = (k, d) => { const i = argv.indexOf('--' + k); return i >= 0 ? argv[i + 1] : d; };
const PREVIEW = has('preview');
const FILM = resolve(opt('film', resolve(ROOT, 'film.html')));
const FPS = +opt('fps', PREVIEW ? 30 : 60), SUB = +opt('sub', PREVIEW ? 1 : 8), SHUTTER = +opt('shutter', 0.5);
const SCALE = +opt('scale', 1), WORKERS = +opt('workers', 4);
const CRF = opt('crf', PREVIEW ? '23' : '16'), PRESET = opt('preset', PREVIEW ? 'veryfast' : 'slow');
const OUT = resolve(opt('out', resolve(ROOT, PREVIEW ? 'build/preview-silent.mp4' : 'build/silent.mp4')));
export const FF = process.env.FFMPEG || [resolve(ROOT, 'node_modules/ffmpeg-static/ffmpeg')].find(existsSync) || 'ffmpeg';

export async function openFilm(scale = 1) {
  let b;
  try { b = await chromium.launch({ channel: process.env.CHROME_CHANNEL || 'chrome' }); }
  catch { b = await chromium.launch(); }  // falls back to Playwright's own Chromium if Chrome is not installed
  const probe = await b.newPage();
  await probe.goto(pathToFileURL(FILM).href);
  const F = await probe.evaluate(async () => { await window.READY; const { W, H, DUR } = window.FILM; return { W, H, DUR }; });
  await probe.close();
  const p = await b.newPage({ viewport: { width: F.W, height: F.H }, deviceScaleFactor: scale });
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  p.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await p.goto(pathToFileURL(FILM).href);
  await p.evaluate(() => window.READY);
  return { b, p, F, errors };
}

const run = (cmd, a, onOut) => new Promise((ok, no) => {
  const c = spawn(cmd, a, { stdio: ['ignore', 'pipe', 'pipe'] }); let log = '';
  c.stdout.on('data', (d) => { log += d; onOut && onOut(String(d)); });
  c.stderr.on('data', (d) => { log += d; });
  c.on('close', (code) => code ? no(new Error(`${cmd} exited ${code}\n${log.slice(-1500)}`)) : ok(log));
});

async function worker() {
  const f0 = +opt('f0'), f1 = +opt('f1'), part = opt('part');
  const { b, p, F, errors } = await openFilm(SCALE);
  const [OW, OH] = opt('size', PREVIEW ? `960x${Math.round(960 * F.H / F.W / 2) * 2}` : `${F.W}x${F.H}`).split('x').map(Number);
  const vf = [`scale=${OW}:${OH}:flags=lanczos`];
  if (SUB > 1) vf.push(`tmix=frames=${SUB}`, `select='eq(mod(n\\,${SUB})\\,${SUB - 1})'`, `setpts=N/${FPS}/TB`);
  vf.push('scale=out_color_matrix=bt709:out_range=tv', 'format=yuv420p');
  const ff = spawn(FF, ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS * SUB), '-i', '-',
    '-vf', vf.join(','), '-r', String(FPS), '-c:v', 'libx264', '-preset', PRESET, '-crf', CRF,
    '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709', '-color_range', 'tv', part], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((r) => ff.on('close', r));
  for (let i = f0; i < f1; i++) {
    for (let s = 0; s < SUB; s++) {
      const t = Math.min(F.DUR - 1e-4, Math.max(0, (i + (SUB > 1 ? ((s + 0.5) / SUB - 0.5) * SHUTTER : 0)) / FPS));
      await p.evaluate((tt) => window.seek(tt), t);
      const img = await p.screenshot({ type: 'jpeg', quality: PREVIEW ? 88 : 95 });
      if (!ff.stdin.write(img)) await new Promise((r) => ff.stdin.once('drain', r));
    }
    if ((i - f0) % FPS === 0) console.log(`progress ${i} ${f0} ${f1}`);
  }
  ff.stdin.end(); await done; await b.close();
  if (errors.length) { console.error('page errors:\n' + [...new Set(errors)].join('\n')); process.exit(2); }
}

async function main() {
  mkdirSync(dirname(OUT), { recursive: true });
  const { b, F } = await openFilm(); await b.close();
  const from = +opt('from', 0), to = +opt('to', F.DUR);
  const a = Math.round(from * FPS), z = Math.round(to * FPS), n = Math.max(1, Math.min(WORKERS, Math.ceil((z - a) / FPS)));
  const t0 = Date.now(), prog = new Array(n).fill(0);
  console.log(`rendering ${((z - a) / FPS).toFixed(2)}s of ${FILM.split('/').pop()} at ${FPS} fps × ${SUB} subframes, ${n} Chromes`);
  const parts = Array.from({ length: n }, (_, k) => ({ f0: a + Math.round(k * (z - a) / n), f1: a + Math.round((k + 1) * (z - a) / n), part: `${OUT}.part${k}.mp4` }));
  const pass = argv.filter((x, i) => !['--from', '--to', '--out'].includes(argv[i - 1]) && !['--from', '--to', '--out'].includes(x));
  let last = 0;
  await Promise.all(parts.map((q, k) => {
    const go = () => run('node', [fileURLToPath(import.meta.url), ...pass, '--worker', '--f0', q.f0, '--f1', q.f1, '--part', q.part].map(String), (s) => {
      const m = s.match(/progress (\d+) (\d+) (\d+)/); if (!m) return;
      prog[k] = (+m[1] - +m[2]) / (+m[3] - +m[2]);
      const pc = prog.reduce((x, y) => x + y, 0) / n;
      if (pc - last > 0.1) { last = pc; console.log(`${Math.round(pc * 100)}% after ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
    });
    return go().catch((e) => { console.log(`chunk ${k} failed, retrying once: ${String(e.message).split('\n')[0]}`); return go(); });
  }));
  const list = `${OUT}.parts.txt`;
  writeFileSync(list, parts.map((q) => `file '${q.part}'`).join('\n') + '\n');
  await run(FF, ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', OUT]);
  parts.forEach((q) => rmSync(q.part, { force: true })); rmSync(list, { force: true });
  console.log(`wrote ${OUT} in ${((Date.now() - t0) / 60000).toFixed(1)} min`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) (has('worker') ? worker() : main()).catch((e) => { console.error(e); process.exit(1); });

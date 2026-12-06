// Stills for review, straight from seek(t): no video render needed.
//   node scripts/stills.mjs                  one still per named moment in FILM.keys (the beat map), into build/stills/sheet.png
//   node scripts/stills.mjs --times 3.1,8.02 exact times      --beats 2   every 2nd beat      --n 12   evenly spaced
//   --scale 0.5 (pixel density)  --cols 4  --out build/stills  --full (also keep full-size PNGs; they are always kept)
import { mkdirSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { openFilm } from './render.mjs';

const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = resolve(HERE, '..');
const argv = process.argv.slice(2), opt = (k, d) => { const i = argv.indexOf('--' + k); return i >= 0 ? argv[i + 1] : d; };
const OUT = resolve(opt('out', resolve(ROOT, 'build/stills'))), SCALE = +opt('scale', 0.5), COLS = +opt('cols', 4);
const { b, p, F, errors } = await openFilm(SCALE);
const meta = await p.evaluate(() => ({ keys: window.FILM.keys || [], spb: window.FILM.spb, t0: window.FILM.t0 || 0 }));
let shots;
if (opt('times')) shots = opt('times').split(',').map((t) => ({ t: +t, label: '' }));
else if (opt('beats')) { const k = +opt('beats'); shots = []; for (let n = 0; meta.t0 + n * meta.spb < F.DUR; n += k) shots.push({ t: meta.t0 + n * meta.spb + 0.02, label: `beat ${n}` }); }
else if (opt('n') || !meta.keys.length) { const n = +opt('n', 12); shots = Array.from({ length: n }, (_, i) => ({ t: +(0.05 + i * (F.DUR - 0.1) / (n - 1)).toFixed(3), label: '' })); }
else shots = meta.keys.map((k) => ({ t: k.t, label: k.label }));
rmSync(OUT, { recursive: true, force: true }); mkdirSync(OUT, { recursive: true });
const files = [];
for (const [i, s] of shots.entries()) {
  await p.evaluate((t) => window.seek(t), s.t);
  const f = `${OUT}/${String(i).padStart(2, '0')}_${s.t.toFixed(3)}.png`;
  await p.screenshot({ path: f }); files.push([f, `${s.t.toFixed(2)}s ${s.label}`]);
}
await b.close();
execFileSync('python3', [resolve(HERE, 'sheet.py'), `${OUT}/sheet.png`, String(COLS), ...files.flat()], { stdio: 'inherit' });
if (errors.length) { console.error('page errors:\n' + [...new Set(errors)].join('\n')); process.exit(2); }

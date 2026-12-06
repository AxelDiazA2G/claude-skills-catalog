// Dump the film's sound plan (window.FILM.audio(): music + one cue per event, all computed from the same beat
// map as the picture) to build/cues.json for scripts/mix.py.
import { writeFileSync, mkdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { openFilm } from './render.mjs';
const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const { b, p, F } = await openFilm(0.25);
const audio = await p.evaluate(() => window.FILM.audio());
await b.close();
mkdirSync(resolve(ROOT, 'build'), { recursive: true });
writeFileSync(resolve(ROOT, 'build/cues.json'), JSON.stringify({ dur: F.DUR, ...audio }, null, 1));
console.log(`cues: ${audio.cues.length} events, music ${audio.music ? audio.music.file + ' from ' + audio.music.offset.toFixed(3) + 's' : 'none'}`);

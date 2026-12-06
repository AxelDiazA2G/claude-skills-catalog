#!/usr/bin/env python3
"""Mix the music bed and every sound effect on its event, then loudness-normalise to -14 LUFS.

    python3 scripts/mix.py build/cues.json build/mix.wav

cues.json is written by `node scripts/cues.mjs` from the film's own beat map (window.FILM), so picture and
sound come from one source of truth:
    { "dur": 17.2,
      "music": { "file": "audio/music.mp3", "offset": 53.24, "gain_db": 0, "fade_out": [15.6, 17.2] },
      "sfx_dir": "audio/sfx",
      "cues": [ { "t": 3.0, "sfx": "bubble-pop", "gain_db": -8, "anchor": "peak", "pan": 0.1 }, ... ] }
`sfx` is a file stem in sfx_dir (a trailing * picks a seeded variant: "key*" → key-01 … key-12), or give
"file" with any path. `anchor` is peak (default: the hit lands on t), onset, or start.
"""
import json, os, subprocess, sys, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sfx import SR, ffmpeg, load, measure  # noqa: E402


def stereo(x):
    return np.stack([x, x], 1) if x.ndim == 1 else x


def db(g):
    return 10 ** (g / 20)


def main(cues_path, out_path):
    C = json.load(open(cues_path))
    root = os.path.dirname(os.path.abspath(cues_path))
    root = os.path.dirname(root) if os.path.basename(root) == 'build' else root
    P = lambda p: p if os.path.isabs(p) else os.path.join(root, p)
    dur = C['dur']
    N = int(dur * SR) + SR
    bus = np.zeros((N, 2), np.float32)

    m = C.get('music')
    if m:
        x = load(P(m['file']), 2)
        a = int(m.get('offset', 0) * SR)
        seg = x[a:a + N] * db(m.get('gain_db', 0))
        seg = seg.copy()
        fi = int(m.get('fade_in', 0.01) * SR)
        if fi:
            seg[:fi] *= np.linspace(0, 1, fi)[:, None]
        if m.get('fade_out'):
            f0, f1 = (int(v * SR) for v in m['fade_out'])
            f1 = min(f1, len(seg))
            seg[f0:f1] *= np.linspace(1, 0, f1 - f0)[:, None] ** 1.5
            seg[f1:] = 0
        bus[:len(seg)] += seg

    sdir = P(C.get('sfx_dir', 'audio/sfx'))
    meta_path = os.path.join(sdir, 'sfx.json')
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {}
    cache = {}
    for i, c in enumerate(C['cues']):
        if 'file' in c:
            f = P(c['file']); key = f
        else:
            name = c['sfx']
            if name.endswith('*'):
                vs = sorted(k for k in meta if re.fullmatch(re.escape(name[:-1]) + r'.*', k))
                if not vs:
                    sys.exit(f'no sfx matches {name}')
                name = vs[(i * 7 + int(c['t'] * 1000)) % len(vs)]
            if name not in meta:
                sys.exit(f'unknown sfx "{name}": run scripts/sfx.py measure {sdir}')
            f = os.path.join(sdir, meta[name]['file']); key = name
        if key not in cache:
            cache[key] = (stereo(load(f, 2)), meta.get(key) or measure(f))
        x, info = cache[key]
        anchor = {'peak': info['peak'], 'onset': info['onset'], 'start': 0}[c.get('anchor', 'peak')]
        s = int((c['t'] - anchor) * SR)
        g = db(c.get('gain_db', 0))
        pan = c.get('pan', 0)
        lr = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * np.sqrt(2)
        a, b = max(0, s), min(N, s + len(x))
        if b > a:
            bus[a:b] += x[a - s:b - s] * g * lr

    bus = bus[:int(dur * SR)]
    peak = float(np.abs(bus).max())
    ff = ffmpeg()
    if peak < 1e-6:  # nothing to mix yet (a film with no music or cues): write silence so the mux still works
        subprocess.run([ff, '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo', '-t', str(dur), '-c:a', 'pcm_s16le', out_path], check=True)
        print('no music or cues: wrote silence to', out_path); return
    raw = out_path.replace('.wav', '.f32')
    bus.astype('<f4').tofile(raw)  # float, so nothing clips before normalisation
    RAW = ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', raw]
    # two-pass EBU R128 loudness normalisation
    r = subprocess.run([ff, '-hide_banner', *RAW, '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run([ff, '-v', 'error', '-y', *RAW, '-af', af, '-ar', str(SR), '-c:a', 'pcm_s16le', out_path], check=True)
    os.remove(raw)
    print(f"mixed {len(C['cues'])} cues (bus peak {20 * np.log10(peak + 1e-9):.1f} dBFS), input {j['input_i']} LUFS "
          f"-> -14 LUFS, true peak <= -1 dBTP: {out_path}")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'build/cues.json', sys.argv[2] if len(sys.argv) > 2 else 'build/mix.wav')

#!/usr/bin/env python3
"""Beat grid, downbeats and the drop of a music track, with numpy only.

    python3 scripts/beats.py audio/music.mp3                 # prints a summary, writes audio/music.beats.json
    python3 scripts/beats.py a.mp3 b.mp3 c.mp3 --rank 120    # compare candidates, best match to 120 BPM first

The JSON holds bpm, spb (seconds per beat), beats[], downbeats[], drop (seconds), drop_beat (index into
beats), energy[] (dB per beat) and a list of the strongest energy rises. Use drop / spb to place the film:
if the film's drop is on beat D and the song's drop is at drop seconds, start the song at drop - D*spb.
"""
import json, os, shutil, subprocess, sys
import numpy as np

SR, HOP, NFFT = 22050, 256, 2048


def ffmpeg():
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (os.environ.get('FFMPEG'), os.path.join(here, '..', 'node_modules', 'ffmpeg-static', 'ffmpeg'), shutil.which('ffmpeg')):
        if c and os.path.exists(c):
            return c
    sys.exit('no ffmpeg: npm ci in the studio folder (ffmpeg-static) or set FFMPEG')


def load(path, sr=SR):
    raw = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def stft_mag(x):
    win = np.hanning(NFFT).astype(np.float32)
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    return np.abs(np.fft.rfft(x[idx] * win, axis=1))  # frames x bins


def onset_env(mag):
    lm = np.log1p(1000 * mag)
    flux = np.maximum(0, np.diff(lm, axis=0)).sum(1)
    flux = np.concatenate([[0], flux])
    flux -= np.convolve(flux, np.ones(64) / 64, 'same')  # remove slow trend
    return np.maximum(flux, 0)


def tempo(env, lo=70, hi=180, prior=120):
    """Autocorrelation of the onset envelope, read at the beat, 2-beat and bar lags, with a mild prior."""
    fps = SR / HOP
    e = env - env.mean()
    ac = np.fft.irfft(np.abs(np.fft.rfft(e, 2 * len(e))) ** 2)[:len(e)]
    ac /= ac[0]
    bpms = np.arange(lo, hi, 0.05)
    p = 60 * fps / bpms
    lags = np.arange(len(ac))
    sc = np.interp(p, lags, ac) + 0.5 * np.interp(2 * p, lags, ac) + 0.5 * np.interp(4 * p, lags, ac)
    sc *= np.exp(-0.5 * (np.log2(bpms / prior) / 0.9) ** 2)
    return float(bpms[int(np.argmax(sc))])


def grid(env, bpm):
    fps = SR / HOP
    p = 60 * fps / bpm
    ph = np.linspace(0, p, 200, endpoint=False)
    k = np.arange(0, len(env) - 1, p)
    sc = [np.interp(k[k + f < len(env) - 1] + f, np.arange(len(env)), env).sum() for f in ph]
    f0 = ph[int(np.argmax(sc))]
    beats = np.arange(f0, len(env) - 1, p) / fps
    # refine: least-squares fit of a straight grid to the strongest onset near each beat
    t_env = np.arange(len(env)) / fps
    snapped = []
    for b in beats:
        m = (t_env > b - 0.06) & (t_env < b + 0.06)
        if m.any() and env[m].max() > np.percentile(env, 75):
            snapped.append((b, t_env[m][np.argmax(env[m])]))
    if len(snapped) > 16:
        n = np.round((np.array([s[0] for s in snapped]) - beats[0]) / (p / fps))
        A = np.vstack([n, np.ones_like(n)]).T
        spb, t0 = np.linalg.lstsq(A, np.array([s[1] for s in snapped]), rcond=None)[0]
        beats = t0 + spb * np.arange(0, int((len(env) / fps - t0) / spb))
        bpm = 60 / spb
    return bpm, beats[beats >= 0]


def beat_energy(x, beats):
    out = []
    for a, b in zip(beats, np.append(beats[1:], beats[-1] + (beats[-1] - beats[-2]))):
        s = x[int(a * SR):int(b * SR)]
        out.append(10 * np.log10(np.mean(s ** 2) + 1e-10))
    return np.array(out)


def lowpass(x, hz=150):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[f > hz] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)


def analyse(path):
    x = load(path)
    env = onset_env(stft_mag(x))
    bpm = tempo(env)
    bpm, beats = grid(env, bpm)
    e = beat_energy(x, beats)
    lo = beat_energy(lowpass(x), beats)
    # downbeat phase: the bar offset whose first beats carry the most kick energy
    down = int(np.argmax([lo[o::4].mean() for o in range(4)]))
    downbeats = beats[down::4]
    # drop: biggest rise of (full + kick) energy, 8 beats after vs 8 before, on a downbeat
    score = []
    for i in range(8, len(beats) - 8):
        rise = (e[i:i + 8].mean() - e[i - 8:i].mean()) + 0.7 * (lo[i:i + 8].mean() - lo[i - 8:i].mean())
        score.append((rise if (i - down) % 4 == 0 else rise - 3, i))
    score.sort(reverse=True)
    di = score[0][1]
    rises = [{'beat': i, 't': round(float(beats[i]), 3), 'rise_db': round(float(s), 1)} for s, i in score[:6]]
    return {
        'file': os.path.basename(path), 'dur': round(len(x) / SR, 3), 'bpm': round(float(bpm), 2), 'spb': round(float(60 / bpm), 5),
        'first_beat': round(float(beats[0]), 4), 'bar_offset': down,
        'drop': round(float(beats[di]), 3), 'drop_beat': int(di), 'drop_rise_db': round(float(score[0][0]), 1),
        'rises': rises, 'beats': [round(float(b), 4) for b in beats], 'downbeats': [round(float(b), 4) for b in downbeats],
        'energy_db': [round(float(v), 1) for v in e], 'kick_db': [round(float(v), 1) for v in lo],
    }


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    rank = float(sys.argv[sys.argv.index('--rank') + 1]) if '--rank' in sys.argv else None
    if rank:
        args = [a for a in args if a != str(sys.argv[sys.argv.index('--rank') + 1])]
    res = []
    for p in args:
        try:
            r = analyse(p)
        except Exception as ex:  # keep going through a batch
            print(p, 'failed:', ex); continue
        json.dump(r, open(os.path.splitext(p)[0] + '.beats.json', 'w'))
        res.append(r)
        if not rank:
            print(f"{r['file']}: {r['bpm']} BPM, spb {r['spb']}s, first beat {r['first_beat']}s, bar offset {r['bar_offset']}")
            print(f"  drop at {r['drop']}s (beat {r['drop_beat']}, +{r['drop_rise_db']} dB). Other rises: " + ', '.join(f"{q['t']}s (+{q['rise_db']})" for q in r['rises'][1:4]))
    if rank:
        res.sort(key=lambda r: (abs(r['bpm'] - rank) > 6, -r['drop_rise_db']))
        for r in res:
            print(f"{r['file']:28s} {r['bpm']:6.1f} BPM  drop {r['drop']:6.2f}s (beat {r['drop_beat']:3d}) +{r['drop_rise_db']:4.1f} dB  dur {r['dur']:.0f}s")

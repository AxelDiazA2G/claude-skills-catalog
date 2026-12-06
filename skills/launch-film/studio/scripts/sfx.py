#!/usr/bin/env python3
"""Measure sound effects so every one can be placed by its peak, and cut single hits out of a recording.

    python3 scripts/sfx.py measure audio/sfx            # writes audio/sfx/sfx.json: onset, peak, dur, loudness per file
    python3 scripts/sfx.py split audio/sfx/typing.wav audio/sfx/key 12
                                                         # cuts the 12 cleanest keystrokes into key-01.wav … key-12.wav

`peak` is the time (s from the start of the file) where the smoothed envelope is loudest: that is the moment
the ear hears as "the hit", so the mixer lines it up with the event. `onset` is the first moment the sound is
within 20 dB of that peak; use it for sounds with a long tail whose start should meet the event (anchor: onset).
"""
import json, os, shutil, subprocess, sys
import numpy as np

SR = 48000


def ffmpeg():
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (os.environ.get('FFMPEG'), os.path.join(here, '..', 'node_modules', 'ffmpeg-static', 'ffmpeg'), shutil.which('ffmpeg')):
        if c and os.path.exists(c):
            return c
    sys.exit('no ffmpeg: npm ci in the studio folder (ffmpeg-static) or set FFMPEG')


def load(path, ch=1):
    raw = subprocess.run([ffmpeg(), '-v', 'error', '-i', path, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    return x.reshape(-1, ch) if ch > 1 else x


def envelope(x, ms=5):
    n = max(1, int(SR * ms / 1000))
    return np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same'))


def measure(path):
    x = load(path)
    e = envelope(x)
    pk = int(np.argmax(e))
    thr = e[pk] * 0.1  # -20 dB
    on = int(np.argmax(e > thr))
    loud = e > e[pk] * 0.01  # -40 dB
    end = len(e) - int(np.argmax(loud[::-1]))
    rms = 20 * np.log10(np.sqrt(np.mean(x[on:end] ** 2)) + 1e-9)
    return {'onset': round(on / SR, 4), 'peak': round(pk / SR, 4), 'end': round(end / SR, 4),
            'dur': round(len(x) / SR, 4), 'peak_db': round(float(20 * np.log10(e[pk] + 1e-9)), 1), 'rms_db': round(float(rms), 1)}


def cmd_measure(folder):
    out = {}
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith(('.wav', '.mp3', '.aif', '.aiff', '.m4a', '.ogg')):
            out[os.path.splitext(f)[0]] = dict(measure(os.path.join(folder, f)), file=f)
            m = out[os.path.splitext(f)[0]]
            print(f"{f:28s} onset {m['onset']:.3f}s  peak {m['peak']:.3f}s  end {m['end']:.2f}s  peak {m['peak_db']} dB")
    json.dump(out, open(os.path.join(folder, 'sfx.json'), 'w'), indent=1)
    print('wrote', os.path.join(folder, 'sfx.json'))


def cmd_split(path, prefix, n=12, pre_ms=4, len_ms=110):
    """Find isolated transients (keystrokes, taps) and keep the n loudest clean ones."""
    import wave
    x = load(path)
    e = envelope(x, 2)
    fl = np.maximum(0, np.diff(e, prepend=0))
    k = int(0.06 * SR)  # at least 60 ms apart
    cand = []
    thr = np.percentile(fl, 99.5)
    i = 0
    while i < len(fl):
        if fl[i] > thr:
            j = i + int(np.argmax(e[i:i + int(0.02 * SR)]))
            before = e[max(0, i - int(0.03 * SR)):i].mean() if i > 0 else 0
            cand.append((e[j] / (before + 1e-6), e[j], i))
            i += k
        else:
            i += 1
    cand.sort(reverse=True)  # cleanest (peak over what precedes it) first
    picks = sorted(c[2] for c in cand[:n])
    L, P = int(len_ms / 1000 * SR), int(pre_ms / 1000 * SR)
    fade = np.ones(L); fade[-int(0.03 * SR):] = np.linspace(1, 0, int(0.03 * SR)); fade[:P] = np.linspace(0, 1, P)
    for q, s in enumerate(picks, 1):
        seg = x[max(0, s - P):max(0, s - P) + L]
        seg = seg * fade[:len(seg)]
        seg = seg / (np.abs(seg).max() + 1e-9) * 0.8
        w = wave.open(f'{prefix}-{q:02d}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((seg * 32767).astype('<i2').tobytes()); w.close()
    print(f'cut {len(picks)} hits from {path} into {prefix}-NN.wav')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if sys.argv[1] == 'measure':
        cmd_measure(sys.argv[2])
    elif sys.argv[1] == 'split':
        cmd_split(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 12)

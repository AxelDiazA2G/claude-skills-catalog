#!/usr/bin/env python3
"""Turn storyboard frames plus a narration JSON into a narrated 1920x1080 animatic.

    uv run --with pillow --python 3.12 animatic.py NARRATION.json --frames frames/ --out cut-a.mp4

NARRATION.json:
{
  "title": "Cut A",
  "voices": {"host": "flux-alexis-en", "agent": "flux-kit-en"},
  "beats": [
    {"panel": "A1", "lines": [["host", "Spoken line."], ["agent", "Reply."]], "hold": 0.5},
    {"panel": "A2", "lines": [], "hold": 3.0}
  ]
}

Each line is synthesized with Deepgram TTS (cached by voice+text under <outdir>/.tts), the
panel PNG from frames.py is shown for as long as its lines run, and the current line is
burned in as a subtitle so a reviewer can follow the script. A beat with no lines is a
silent hold. Writes OUT.mp4, OUT.srt, and OUT.timing.json. Needs ffmpeg on PATH and a
Deepgram key ($DEEPGRAM_API_KEY, $DEEPGRAM_ENV_FILE, or the nearest .env above cwd).
"""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import textwrap
import urllib.parse
import urllib.request
import wave

SR = 24000
W, H = 1920, 1080
BAR_H = 64          # the label bar frames.py draws along the bottom
LINE_GAP = 0.35     # silence between lines in one beat
BEAT_LEAD = 0.45    # silence at the top of every beat, so the picture lands before the voice


# ---------------------------------------------------------------- key and TTS

def _from_env_file(p):
    try:
        for line in pathlib.Path(p).read_text().splitlines():
            if line.strip().startswith('DEEPGRAM_API_KEY='):
                v = line.split('=', 1)[1].strip().strip('"').strip("'")
                if v:
                    return v
    except OSError:
        pass
    return None


def api_key():
    if os.environ.get('DEEPGRAM_API_KEY'):
        return os.environ['DEEPGRAM_API_KEY']
    if os.environ.get('DEEPGRAM_ENV_FILE'):
        k = _from_env_file(os.environ['DEEPGRAM_ENV_FILE'])
        if k:
            return k
    here = pathlib.Path.cwd().resolve()
    for d in [here, *here.parents]:
        k = _from_env_file(d / '.env')
        if k:
            return k
    sys.exit('No Deepgram key: set DEEPGRAM_API_KEY, DEEPGRAM_ENV_FILE, or put it in a .env above cwd.')


def speak(text, voice, key, timeout=180):
    q = urllib.parse.urlencode({'model': voice, 'encoding': 'linear16', 'container': 'none', 'sample_rate': SR})
    req = urllib.request.Request(f'https://api.deepgram.com/v2/speak?{q}',
                                 data=json.dumps({'text': text}).encode(),
                                 headers={'Authorization': f'Token {key}', 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def tts_cached(text, voice, key, cache, tries=3):
    h = hashlib.sha1(f'{voice}\n{text}'.encode()).hexdigest()[:20]
    p = cache / f'{h}.pcm'
    if p.exists() and p.stat().st_size > 0:
        return p.read_bytes()
    last = None
    for attempt in range(tries):
        try:
            pcm = speak(text, voice, key, timeout=60)
            if pcm:
                p.write_bytes(pcm)
                return pcm
            last = RuntimeError('empty audio')
        except Exception as e:  # network drops and 5xx happen; the cache makes a rerun cheap
            last = e
            print(f'  tts retry {attempt+1}/{tries} for {voice}: {e}', flush=True)
    raise SystemExit(f'TTS failed after {tries} tries for line: {text[:60]}... ({last})')


def silence(sec):
    return b'\x00\x00' * int(SR * sec)


def dur(pcm):
    return len(pcm) / 2 / SR


# ---------------------------------------------------------------- subtitles

def font(size):
    from PIL import ImageFont
    for cand in (os.environ.get('SB_FONT'), '/System/Library/Fonts/Supplemental/Arial.ttf',
                 '/System/Library/Fonts/Helvetica.ttc', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size)
            except OSError:
                continue
    return ImageFont.load_default()


def sub_chunks(text, maxlen=150):
    """Split a spoken line into subtitle pages at sentence ends, each under ~maxlen chars."""
    import re
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    pages, cur = [], ''
    for part in parts:
        if cur and len(cur) + 1 + len(part) > maxlen:
            pages.append(cur); cur = part
        else:
            cur = f'{cur} {part}'.strip()
    if cur:
        pages.append(cur)
    out = []
    for pg in pages:  # a single sentence longer than maxlen still has to fit three lines
        while len(pg) > maxlen:
            cut = pg.rfind(' ', 0, maxlen)
            out.append(pg[:cut]); pg = pg[cut+1:]
        out.append(pg)
    return out


def subtitle_frame(base_png, speaker, text, out_png):
    """Composite one spoken line onto a panel frame, above the label bar."""
    from PIL import Image, ImageDraw
    im = Image.open(base_png).convert('RGB')
    d = ImageDraw.Draw(im, 'RGBA')
    f = font(40)
    fl = font(24)
    lines = textwrap.wrap(text, 70)[:3]
    lh = 50
    box_h = 24 + lh * len(lines) + 30
    y0 = H - BAR_H - 28 - box_h
    d.rounded_rectangle((120, y0, W - 120, y0 + box_h), radius=14, fill=(17, 17, 17, 225))
    d.text((150, y0 + 14), speaker.upper(), font=fl, fill=(200, 200, 200))
    for i, l in enumerate(lines):
        d.text((150, y0 + 40 + i * lh), l, font=f, fill=(255, 255, 255))
    im.save(out_png)


def srt_time(t):
    ms = int(round(t * 1000))
    return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'


# ---------------------------------------------------------------- build

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('narration')
    ap.add_argument('--frames', required=True, help='directory from frames.py')
    ap.add_argument('--out', required=True, help='output .mp4')
    ap.add_argument('--no-subtitles', action='store_true')
    ap.add_argument('--estimate', action='store_true', help='print predicted durations, no API calls')
    a = ap.parse_args()

    spec = json.load(open(a.narration))
    voices = spec.get('voices', {'host': 'flux-alexis-en'})
    default_voice = spec.get('default_voice', next(iter(voices)))
    out = pathlib.Path(a.out).resolve()
    work = out.parent / f'.{out.stem}.work'
    cache = out.parent / '.tts'
    work.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)

    if a.estimate:
        total = 0.0
        for b in spec['beats']:
            est = BEAT_LEAD + float(b.get('hold', 0))
            for _spk, line in b.get('lines', []):
                words = len(line.split()); sents = max(1, line.count('.') + line.count('?') + line.count('!'))
                est += words * 0.30 + sents * 0.70 + LINE_GAP
            total += est
            print(f'{b["panel"]:>4}  ~{est:5.1f}s')
        print(f'total ~{total:.0f}s ({total/60:.1f} min)')
        return

    key = api_key()
    audio = bytearray()
    concat = []      # (png_path, seconds)
    srt = []         # (start, end, speaker, text)
    timing = []
    t = 0.0

    def push(png, sec):
        nonlocal t
        concat.append((png, sec))
        t += sec

    for bi, b in enumerate(spec['beats']):
        pid = b['panel']
        base = (pathlib.Path(a.frames) / f'{pid}.png').resolve()  # concat lists resolve relative to the list file
        if not base.exists():
            sys.exit(f'missing frame {base}; run frames.py first')
        beat_start = t
        audio += silence(BEAT_LEAD); push(str(base), BEAT_LEAD)
        for li, (spk, line) in enumerate(b.get('lines', [])):
            voice = voices.get(spk, voices.get(default_voice))
            pcm = tts_cached(line, voice, key, cache)
            d = dur(pcm)
            audio += pcm
            if a.no_subtitles:
                srt.append((t, t + d, spk, line)); push(str(base), d)
            else:
                pages = sub_chunks(line)
                total = sum(len(pg) for pg in pages) or 1
                for ci, pg in enumerate(pages):  # each page gets airtime in proportion to its length
                    cd = d * len(pg) / total
                    png = str(work / f'{pid}-{li}-{ci}.png')
                    subtitle_frame(base, spk, pg, png)
                    srt.append((t, t + cd, spk, pg)); push(png, cd)
            audio += silence(LINE_GAP); push(concat[-1][0], LINE_GAP)
            print(f'{pid:>4} {spk:>6} {d:5.1f}s  {line[:70]}', flush=True)
        hold = float(b.get('hold', 0))
        if hold:
            audio += silence(hold); push(str(base), hold)
        timing.append(dict(panel=pid, start=round(beat_start, 2), end=round(t, 2), seconds=round(t - beat_start, 2)))

    wav = work / 'narration.wav'
    with wave.open(str(wav), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(audio))

    lst = work / 'frames.txt'
    with open(lst, 'w') as f:
        for png, sec in concat:
            f.write(f"file '{png}'\nduration {sec:.3f}\n")
        f.write(f"file '{concat[-1][0]}'\n")   # concat demuxer needs the last file repeated

    cmd = ['ffmpeg', '-y', '-loglevel', 'warning', '-f', 'concat', '-safe', '0', '-i', str(lst), '-i', str(wav),
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-fps_mode', 'vfr',
           '-vf', f'scale={W}:{H}', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(out)]
    subprocess.run(cmd, check=True)

    with open(out.with_suffix('.srt'), 'w') as f:
        for i, (s, e, spk, line) in enumerate(srt, 1):
            f.write(f'{i}\n{srt_time(s)} --> {srt_time(e)}\n[{spk}] {line}\n\n')
    json.dump(dict(title=spec.get('title'), total_seconds=round(t, 2), beats=timing),
              open(out.with_suffix('.timing.json'), 'w'), indent=1)
    print(f'\n{out}  {t:.1f}s ({t/60:.1f} min), {len(srt)} lines, {len(spec["beats"])} beats')


if __name__ == '__main__':
    main()

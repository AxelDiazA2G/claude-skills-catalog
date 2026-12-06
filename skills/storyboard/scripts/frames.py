#!/usr/bin/env python3
"""Export every storyboard panel as a 1920x1080 PNG, for animatics and slides.

    frames.py BEATS.py --outdir frames/ [--only A] [--label animatic]

Writes frames/<pid>.png (A1.png, A2.png, ...) plus frames/index.json mapping pid to
title, timecode, and cut. Uses headless Chrome; set CHROME to override the binary.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sblib  # noqa: E402
from render import load_beats  # noqa: E402

CHROME_CANDIDATES = [
    os.environ.get('CHROME'),
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    shutil.which('google-chrome'), shutil.which('chromium'), shutil.which('chrome'),
]


def chrome():
    for c in CHROME_CANDIDATES:
        if c and os.path.exists(c):
            return c
    sys.exit('no Chrome binary found; set CHROME=/path/to/chrome')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('beats')
    ap.add_argument('--outdir', required=True)
    ap.add_argument('--only', help='cut letter, render just that cut')
    ap.add_argument('--label', default='animatic', help='corner label on every frame')
    a = ap.parse_args()
    mod = load_beats(a.beats)
    os.makedirs(a.outdir, exist_ok=True)
    ch = chrome()
    index = {}
    with tempfile.TemporaryDirectory() as td:
        for pid, letter, name, p in sblib.panel_ids(mod.CUTS):
            if a.only and letter != a.only:
                continue
            src = os.path.join(td, f'{pid}.html')
            open(src, 'w').write(sblib.frame_html(pid, name, p, a.label))
            out = os.path.abspath(os.path.join(a.outdir, f'{pid}.png'))
            subprocess.run([ch, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                            '--window-size=1920,1080', f'--screenshot={out}', f'file://{src}'],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            index[pid] = dict(cut=letter, cut_name=name, title=p['title'], t=p['t'],
                              shot=p['action'], audio=p['audio'], screen=p['screen'])
            print(pid, p['title'])
    json.dump(index, open(os.path.join(a.outdir, 'index.json'), 'w'), indent=1)
    print(f'{len(index)} frames in {a.outdir}')


if __name__ == '__main__':
    main()

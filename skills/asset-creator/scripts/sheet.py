#!/usr/bin/env python3
"""Contact sheet for code-drawn assets (asset-creator skill).

Lays out SVG files as rows: each figure at full size, as a black silhouette, in greyscale, and at
the on-screen use sizes you list (on a backdrop colour), then renders the sheet with headless Chrome.

Usage:
  sheet.py out.png fig1.svg [fig2.svg ...] [--sizes 130,400] [--bg "#B9D7EE"] [--title "Painter concepts"]
           [--labels "A neutral,A scared,..."] [--width 1600]

Each SVG should carry a viewBox; width and height attributes are overridden. Inline SVGs are sized
with CSS (never by cropping the window), and --virtual-time-budget lets layout settle before the
screenshot.
"""
import argparse, glob, html, os, re, shutil, subprocess, sys, tempfile

def chrome():
    for c in (shutil.which("chromium"), shutil.which("chromium-browser"), shutil.which("google-chrome"),
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              *sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium"))),
              *sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux/chrome"))):
        if c and os.path.exists(c):
            return c
    sys.exit("no Chrome/Chromium found; install one or render the HTML another way")

def inline(svg, h, flt=""):
    s = open(svg).read()
    s = re.sub(r"<\?xml[^>]*>", "", s)
    s = re.sub(r"(<svg\b[^>]*?)\s(width|height)=\"[^\"]*\"", r"\1", s)
    s = re.sub(r"(<svg\b[^>]*?)\s(width|height)=\"[^\"]*\"", r"\1", s)
    return s.replace("<svg", f'<svg style="height:{h}px;width:auto;display:block;{flt}"', 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("svgs", nargs="+")
    ap.add_argument("--sizes", default="130,400"); ap.add_argument("--bg", default="#B9D7EE")
    ap.add_argument("--title", default=""); ap.add_argument("--labels", default="")
    ap.add_argument("--width", type=int, default=1600); ap.add_argument("--full", type=int, default=420)
    a = ap.parse_args()
    sizes = [int(s) for s in a.sizes.split(",") if s]
    labels = a.labels.split(",") if a.labels else [os.path.basename(s) for s in a.svgs]
    rows = []
    for svg, lab in zip(a.svgs, labels):
        cells = [("full", inline(svg, a.full), "#FFFFFF"),
                 ("silhouette", inline(svg, a.full, "filter:brightness(0)"), "#FFFFFF"),
                 ("greyscale", inline(svg, a.full, "filter:grayscale(1)"), "#FFFFFF")]
        cells += [(f"{s} px", inline(svg, s), a.bg) for s in sizes]
        rows.append((lab, cells))
    doc = ['<!doctype html><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#E9EEF2;font:14px system-ui;color:#2B2440}'
           'h1{font-size:20px;margin:0 0 12px}h2{font-size:15px;margin:14px 0 6px}.row{display:flex;gap:16px;align-items:flex-end;background:#fff;padding:12px;border-radius:10px}'
           'figure{margin:0;text-align:center}figcaption{font-size:11px;color:#555;margin-top:4px}.cell{padding:4px;border-radius:6px}</style>']
    if a.title: doc.append(f"<h1>{html.escape(a.title)}</h1>")
    for lab, cells in rows:
        doc.append(f"<h2>{html.escape(lab)}</h2><div class='row'>")
        for name, svg, bg in cells:
            doc.append(f"<figure><div class='cell' style='background:{bg}'>{svg}</div><figcaption>{name}</figcaption></figure>")
        doc.append("</div>")
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False); tmp.write("".join(doc)); tmp.close()
    tallest = max([a.full] + sizes)
    height = 120 + len(rows) * (tallest + 110)
    a.width = max(a.width, 140 + 3 * int(a.full * 1.3) + sum(int(z * 0.95) for z in sizes) + 40 * (3 + len(sizes)))
    subprocess.run([chrome(), "--headless", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=3000",
                    f"--screenshot={os.path.abspath(a.out)}", f"--window-size={a.width},{height}", f"file://{tmp.name}"],
                   check=True, stderr=subprocess.DEVNULL)
    print(f"wrote {a.out} ({len(rows)} rows); open it and inspect the pixels, not the SVG source")

if __name__ == "__main__":
    main()

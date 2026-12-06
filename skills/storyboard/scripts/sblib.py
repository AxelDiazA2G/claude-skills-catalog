"""Storyboard library: crude SVG sketch primitives plus the page and frame renderers.

A beats module imports this (``from sblib import *``), composes one sketch per story
beat out of the primitives, and hands ``render.py`` a ``CUTS`` list. Everything draws
into a 320x180 viewBox (16:9) as stroke-only line art; a small turbulence filter
roughens the strokes so the result reads as pencil rather than diagram.

Conventions the primitives share:
  - (x, y) is the top-left of a thing unless the docstring says otherwise.
  - ``s`` is a scale factor. Radios are 30x60 at s=1, people are ``h`` tall.
  - class ``body`` fills with the page background (so it occludes what is behind it),
    ``fill`` is a light gray wash, ``thin`` is a hairline, ``x``/``ok`` are red and green marks.
  - ``txt`` is plain text, ``mono`` is monospace, ``caption`` is the on-screen text bar,
    ``tag`` is a boxed corner label (RE-ENACTMENT, a date stamp).
"""
import html
import math
import re

VIEW_W, VIEW_H = 320, 180

# ------------------------------------------------------------------ text and marks

def txt(x, y, s, size=10, anchor='start', cls='txt', weight='normal'):
    """Plain text. cls='mono' for monospace."""
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'class="{cls}" font-weight="{weight}">{html.escape(s)}</text>')

def caption(s, y=168, size=10):
    """ON SCREEN text: a dark bar with light text, centered, default along the bottom."""
    w = min(300, 12 + len(s) * size * 0.56)
    x = 160 - w / 2
    return (f'<rect x="{x:.0f}" y="{y-12}" width="{w:.0f}" height="17" rx="2" class="cap"/>'
            + txt(160, y, s, size, 'middle', 'captxt', 'bold'))

def tag(s, x=6, y=14):
    """Boxed corner label: RE-ENACTMENT, ORIGINAL CAPTURE, a date stamp. y=176 for bottom-left."""
    return (f'<rect x="{x-2}" y="{y-10}" width="{len(s)*5.6+8:.0f}" height="13" rx="2" class="tagbox"/>'
            + txt(x + 2, y, s, 8, 'start', 'tagtxt', 'bold'))

def xmark(x, y, s=8):
    """Red scribbled X centered at (x, y)."""
    return f'<path d="M{x-s} {y-s} L{x+s} {y+s} M{x+s} {y-s} L{x-s} {y+s}" class="x"/>'

def check(x, y, s=8):
    """Green check mark centered near (x, y)."""
    return f'<path d="M{x-s} {y} l{s*0.7} {s*0.7} l{s*1.3} {-s*1.6}" class="ok"/>'

def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1 = x2 - 7 * math.cos(a - 0.4); hy1 = y2 - 7 * math.sin(a - 0.4)
    hx2 = x2 - 7 * math.cos(a + 0.4); hy2 = y2 - 7 * math.sin(a + 0.4)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
            f'<polyline points="{hx1:.1f},{hy1:.1f} {x2},{y2} {hx2:.1f},{hy2:.1f}"/>')

def bubble(x, y, w, h, s, size=8, tail='bl'):
    """Speech bubble. Lines split on '|'. tail: 'bl', 'br', or None."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="body"/>'
    if tail == 'bl':
        out += f'<path d="M{x+14} {y+h} l-6 9 l14 -9" class="body"/>'
    elif tail == 'br':
        out += f'<path d="M{x+w-14} {y+h} l6 9 l-14 -9" class="body"/>'
    lines = s.split('|')
    for i, l in enumerate(lines):
        out += txt(x + w / 2, y + h / 2 + (i - (len(lines) - 1) / 2) * (size + 2) + size * 0.35, l, size, 'middle')
    return out

def sound(x, y, n=3, d=1, s=1.0):
    """Sound arcs radiating right (d=1) or left (d=-1) from (x, y)."""
    out = ''
    for i in range(n):
        r = (8 + i * 7) * s
        out += (f'<path d="M{x+d*r*0.4:.1f} {y-r:.1f} a{r} {r} 0 0 {1 if d>0 else 0} '
                f'0 {2*r:.1f}"/>')
    return out

def rf(x1, y1, x2, y2, amp=4, n=8):
    """Zigzag RF link between two antenna tips."""
    pts = []
    for i in range(n + 1):
        t = i / n
        px = x1 + (x2 - x1) * t
        py = y1 + (y2 - y1) * t + (amp if i % 2 else -amp)
        pts.append(f'{px:.1f},{py:.1f}')
    return f'<polyline points="{" ".join(pts)}"/>'

def cable(pts):
    """Smooth cable through control points: [start, ctrl, end, ctrl, end, ...]."""
    return f'<path d="M{pts[0][0]} {pts[0][1]} ' + ' '.join(
        f'Q{c[0]} {c[1]} {p[0]} {p[1]}' for c, p in zip(pts[1::2], pts[2::2])) + '"/>'

def led(x, y, color, r=3.5, rays=True):
    """Indicator dot. color 'red' or 'yel'."""
    out = f'<circle cx="{x}" cy="{y}" r="{r}" class="led-{color}"/>'
    if rays:
        for dx, dy in ((-1, -1), (1, -1), (0, -1.3), (-1.3, 0), (1.3, 0)):
            out += (f'<line x1="{x+dx*(r+2):.1f}" y1="{y+dy*(r+2):.1f}" '
                    f'x2="{x+dx*(r+6):.1f}" y2="{y+dy*(r+6):.1f}"/>')
    return out

# ------------------------------------------------------------------ objects

def radio(x, y, s=1.0, color=None, rays=True):
    """Handheld radio, body 30x60 at s=1, top-left at (x, y), antenna above. color lights the LED."""
    w, h = 30 * s, 60 * s
    out = f'<g transform="translate({x},{y})">'
    out += f'<line x1="{w*0.3}" y1="0" x2="{w*0.3}" y2="{-22*s}"/>'
    out += f'<rect x="0" y="0" width="{w}" height="{h}" rx="{4*s}" class="body"/>'
    for i in range(4):
        yy = 10 * s + i * 5 * s
        out += f'<line x1="{w*0.25}" y1="{yy}" x2="{w*0.75}" y2="{yy}"/>'
    out += f'<rect x="{w*0.3}" y="{h*0.62}" width="{w*0.4}" height="{h*0.12}" rx="1"/>'
    out += f'<rect x="{-4*s}" y="{h*0.25}" width="{4*s}" height="{h*0.22}" rx="1"/>'
    out += f'<circle cx="{w*0.75}" cy="{-5*s}" r="{3*s}"/>'
    if color:
        out += led(w * 0.55, 6 * s, color, 2.5 * s, rays)
    out += '</g>'
    return out

def hand_radio(x, y, s=1.0, color='red', thumb=True):
    """A hand gripping a radio, thumb on the PTT when thumb=True."""
    out = radio(x, y, s, color)
    w, h = 30 * s, 60 * s
    for i in range(4):
        yy = y + h * 0.35 + i * 8 * s
        out += (f'<path d="M{x+w+4*s} {yy} q{-w*0.6} {-3*s} {-w*0.9} {4*s} '
                f'q{4*s} {5*s} {w*0.7} {2*s}"/>')
    out += (f'<path d="M{x+w+4*s} {y+h*0.3} q{14*s} {20*s} {6*s} {h*0.9} '
            f'q{-8*s} {18*s} {-30*s} {22*s}"/>')
    if thumb:
        out += (f'<ellipse cx="{x-6*s}" cy="{y+h*0.36}" rx="{5*s}" ry="{9*s}" '
                f'transform="rotate(-15 {x-6*s} {y+h*0.36})" class="fill"/>')
    return out

def person(x, y, h=60, arms='down', hat=False, harness=False):
    """Stick figure with feet at (x, y). arms: 'down', 'radio' (hand to mouth), 'hip', 'work'."""
    r = h * 0.11
    hy = y - h + r
    out = f'<circle cx="{x}" cy="{hy}" r="{r}"/>'
    out += f'<line x1="{x}" y1="{hy+r}" x2="{x}" y2="{y-h*0.4}"/>'
    sh = hy + r + h * 0.08
    if arms == 'down':
        out += f'<line x1="{x}" y1="{sh}" x2="{x-h*0.18}" y2="{sh+h*0.3}"/>'
        out += f'<line x1="{x}" y1="{sh}" x2="{x+h*0.18}" y2="{sh+h*0.3}"/>'
    elif arms == 'radio':
        out += f'<line x1="{x}" y1="{sh}" x2="{x-h*0.18}" y2="{sh+h*0.3}"/>'
        out += f'<path d="M{x} {sh} l{h*0.18} {h*0.12} l{-h*0.1} {-h*0.22}"/>'
    elif arms == 'hip':
        out += f'<line x1="{x}" y1="{sh}" x2="{x-h*0.18}" y2="{sh+h*0.3}"/>'
        out += f'<path d="M{x} {sh} l{h*0.2} {h*0.18} l{-h*0.12} {h*0.12}"/>'
    elif arms == 'work':
        out += f'<line x1="{x}" y1="{sh}" x2="{x+h*0.22}" y2="{sh+h*0.2}"/>'
        out += f'<line x1="{x}" y1="{sh}" x2="{x+h*0.2}" y2="{sh+h*0.28}"/>'
    out += f'<line x1="{x}" y1="{y-h*0.4}" x2="{x-h*0.15}" y2="{y}"/>'
    out += f'<line x1="{x}" y1="{y-h*0.4}" x2="{x+h*0.15}" y2="{y}"/>'
    if hat:
        out += f'<path d="M{x-r*1.3} {hy-r*0.5} h{r*2.6} M{x-r*0.9} {hy-r*0.5} q{r*0.9} {-r*1.4} {r*1.8} 0"/>'
    if harness:
        out += f'<path d="M{x-h*0.08} {sh} L{x+h*0.08} {y-h*0.42} M{x+h*0.08} {sh} L{x-h*0.08} {y-h*0.42}"/>'
    return out

def garage(x, y, w=150, h=70, pitch=0.5):
    """Gable-end building, bottom-left at (x, y). Returns (svg, ridge_point)."""
    ridge = (x + w / 2, y - h - w * pitch / 2)
    out = f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" class="body"/>'
    out += f'<polygon points="{x-6},{y-h} {ridge[0]},{ridge[1]} {x+w+6},{y-h}" class="body"/>'
    out += f'<rect x="{x+w*0.3}" y="{y-h*0.75}" width="{w*0.4}" height="{h*0.75}"/>'
    for i in range(1, 4):
        yy = y - h - (w * pitch / 2) * i / 4
        span = (w / 2) * (1 - i / 4)
        out += f'<line x1="{ridge[0]-span:.1f}" y1="{yy:.1f}" x2="{ridge[0]+span:.1f}" y2="{yy:.1f}" class="thin"/>'
    return out, ridge

def roof_side(x, y, w=200, drop=60):
    """A roof slope in profile, from (x, y) down to a gutter lip at the right."""
    out = f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y+drop}"/>'
    out += f'<path d="M{x+w} {y+drop} q6 4 10 -2"/>'
    for i in range(1, 6):
        t = i / 6
        out += f'<line x1="{x+w*t:.1f}" y1="{y+drop*t:.1f}" x2="{x+w*t-8:.1f}" y2="{y+drop*t+6:.1f}" class="thin"/>'
    return out

def ladder(x, y, h=80, lean=14, rungs=6):
    """Ladder with its feet at (x, y), leaning right by ``lean``."""
    out = f'<line x1="{x}" y1="{y}" x2="{x+lean}" y2="{y-h}"/>'
    out += f'<line x1="{x+12}" y1="{y}" x2="{x+12+lean}" y2="{y-h}"/>'
    for i in range(1, rungs):
        t = i / rungs
        out += f'<line x1="{x+lean*t:.1f}" y1="{y-h*t:.1f}" x2="{x+12+lean*t:.1f}" y2="{y-h*t:.1f}"/>'
    return out

def laptop(x, y, w=50):
    """Open laptop, bottom-left of the base at (x, y)."""
    h = w * 0.6
    out = f'<path d="M{x} {y} l{w*0.1} {-h*0.15} h{w*0.8} l{w*0.1} {h*0.15} z" class="body"/>'
    out += f'<rect x="{x+w*0.1}" y="{y-h*0.15-h*0.85}" width="{w*0.8}" height="{h*0.85}" rx="2" class="body"/>'
    return out

def phone(x, y, w=18, h=32, face_down=False, lit=False):
    """A phone. face_down shades it and shows the camera; lit stacks notification rows."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="{"fill" if face_down else "body"}"/>'
    if face_down:
        out += f'<circle cx="{x+w*0.3}" cy="{y+h*0.15}" r="2"/>'
    else:
        out += f'<line x1="{x+w*0.35}" y1="{y+h-3}" x2="{x+w*0.65}" y2="{y+h-3}"/>'
    if lit:
        for i in range(3):
            out += f'<rect x="{x+3}" y="{y+5+i*8}" width="{w-6}" height="5" rx="1" class="thin"/>'
            out += f'<circle cx="{x+w-3}" cy="{y+7+i*8}" r="2.5" class="led-red"/>'
    return out

def terminal(x, y, w, h, lines, size=7, title=None):
    """Terminal or code window with a title bar and monospace lines."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="body"/>'
    out += f'<line x1="{x}" y1="{y+9}" x2="{x+w}" y2="{y+9}"/>'
    out += f'<circle cx="{x+5}" cy="{y+4.5}" r="1.5"/><circle cx="{x+10}" cy="{y+4.5}" r="1.5"/>'
    if title:
        out += txt(x + w / 2, y + 7, title, 6, 'middle', 'mono')
    for i, l in enumerate(lines):
        out += txt(x + 4, y + 9 + (i + 1) * (size + 3), l, size, 'start', 'mono')
    return out

def cloud(x, y, s=1.0):
    """A cloud, about 62x36 at s=1, top-left near (x, y)."""
    return (f'<path transform="translate({x},{y}) scale({s})" class="body" '
            f'd="M0 20 a12 12 0 0 1 14 -14 a14 14 0 0 1 26 -2 a12 12 0 0 1 16 14 a9 9 0 0 1 -6 16 h-44 a10 10 0 0 1 -6 -14 z"/>')

def usb_plug(x, y, s=1.0):
    """A fat USB interface plug with two radio pins and a USB-C socket (the AIOC shape)."""
    out = f'<g transform="translate({x},{y}) scale({s})">'
    out += '<rect x="0" y="0" width="34" height="22" rx="4" class="body"/>'
    out += '<line x1="34" y1="6" x2="44" y2="6"/><line x1="34" y1="15" x2="41" y2="15"/>'
    out += '<rect x="-8" y="7" width="8" height="8" rx="2"/>'
    out += '<circle cx="12" cy="11" r="2" class="thin"/><circle cx="22" cy="11" r="2" class="thin"/>'
    out += '</g>'
    return out

def minis(quads):
    """Four labeled mini frames in a 2x2 grid. quads: [(label, svg), ...] drawn in 154x84 boxes."""
    out = ''
    pos = [(4, 4), (162, 4), (4, 92), (162, 92)]
    for (lab, svg), (px, py) in zip(quads, pos):
        out += f'<rect x="{px}" y="{py}" width="154" height="84" rx="2" class="thin"/>'
        out += f'<g transform="translate({px},{py})">{svg}</g>'
        out += txt(px + 4, py + 80, lab, 7, 'start', 'txt', 'bold')
    return out

def desk(text=None, radios=True, h=120):
    """A person to camera behind a desk edge, optional radios and laptop, optional speech bubble."""
    out = '<line x1="10" y1="150" x2="310" y2="150"/>'
    out += person(160, 150, h, 'down')
    if radios:
        out += radio(40, 110, 0.6, None) + radio(80, 110, 0.6, None)
        out += laptop(230, 148, 56)
    if text:
        out += bubble(200, 20, 108, 34, text, 7, 'bl')
    return out

def table(x, y, cols, rows, colw=None, size=8, highlight=None):
    """A ruled table. cols: header strings; rows: lists of strings. highlight: row index to shade."""
    n = len(cols)
    colw = colw or [(300 - 40) / n] * n
    w = sum(colw); rh = 24
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{rh*(len(rows)+1)}" class="thin"/>'
    out += f'<line x1="{x}" y1="{y+rh}" x2="{x+w}" y2="{y+rh}"/>'
    cx = x
    for i, c in enumerate(cols):
        if i:
            out += f'<line x1="{cx}" y1="{y}" x2="{cx}" y2="{y+rh*(len(rows)+1)}"/>'
        out += txt(cx + colw[i] / 2, y + rh * 0.7, c, size, 'middle', 'txt', 'bold')
        cx += colw[i]
    for r, row in enumerate(rows):
        yy = y + rh * (r + 1)
        if highlight == r:
            out += f'<rect x="{x+2}" y="{yy+2}" width="{w-4}" height="{rh-4}" class="fill"/>'
        cx = x
        for i, c in enumerate(row):
            out += txt(cx + colw[i] / 2, yy + rh * 0.7, c, size, 'middle', 'mono')
            cx += colw[i]
    return out

# ------------------------------------------------------------------ beats and pages

def beat(t, title, sketch, shot, audio, screen='none'):
    """One storyboard panel. t is a timecode string, sketch is composed SVG."""
    return dict(t=t, title=title, sketch=sketch, action=shot, audio=audio, screen=screen)

SVG_DEFS = ('<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="3" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>'
            '</filter></defs>')

def sketch_svg(sketch, cls='sk'):
    return (f'<svg viewBox="0 0 {VIEW_W} {VIEW_H}" xmlns="http://www.w3.org/2000/svg" class="{cls}">{SVG_DEFS}'
            f'<g filter="url(#rough)">{sketch}</g></svg>')

def panel_html(pid, p):
    return (f'<div class="panel" id="{pid}"><div class="meta-row"><span class="num">{pid}</span>'
            f'<span class="tc">{html.escape(p["t"])}</span></div>'
            f'<div class="frame">{sketch_svg(p["sketch"])}</div>'
            f'<h3>{html.escape(p["title"])}</h3>'
            f'<p><b>Shot</b> {html.escape(p["action"])}</p>'
            f'<p><b>Audio</b> {html.escape(p["audio"])}</p>'
            f'<p><b>On screen</b> {html.escape(p["screen"])}</p></div>')

def panel_ids(cuts):
    """[(pid, letter, cut_name, panel), ...] in document order. pid is letter + 1-based index."""
    out = []
    for letter, name, _sub, panels in cuts:
        for i, p in enumerate(panels):
            out.append((f'{letter}{i+1}', letter, name, p))
    return out

PER_PAGE = 6

SKETCH_CSS = r"""
  .sk { color: var(--heading); }
  .sk line, .sk path, .sk polyline, .sk polygon, .sk rect, .sk circle, .sk ellipse {
    stroke: var(--heading); stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }
  .sk .thin { stroke-width: 1; }
  .sk .body { fill: var(--bg); }
  .sk .fill { fill: var(--code-bg); }
  .sk .x { stroke: #b23a2f; stroke-width: 2.4; }
  .sk .ok { stroke: #3a7d44; stroke-width: 2.4; }
  .sk .led-red { fill: #d23b2f; stroke: var(--heading); stroke-width: 1; }
  .sk .led-yel { fill: #e2b83a; stroke: var(--heading); stroke-width: 1; }
  .sk text { fill: var(--heading); stroke: none; font-family: system-ui, -apple-system, sans-serif; }
  .sk text.mono { font-family: 'SF Mono', ui-monospace, Menlo, monospace; }
  .sk .cap { fill: var(--heading); stroke: none; }
  .sk text.captxt { fill: var(--bg); }
  .sk .tagbox { fill: var(--bg); stroke: var(--heading); stroke-width: 1; }
  .sk text.tagtxt { letter-spacing: 0.04em; }
"""

PAGE_CSS = r"""
  /* storyboard grid: overrides the prose column for this doc only */
  body { max-width: 1320px; }
  .lede { font-family: system-ui, sans-serif; font-size: 0.9rem; color: var(--muted2); }
  .muted { color: var(--faint); }
  .cover-index { margin: 1.2rem 0; }
  .cover-row { display: flex; gap: 1rem; padding: 0.6rem 0; border-top: 1px solid var(--rule); font-family: system-ui, sans-serif; font-size: 0.9rem; }
  .cover-letter { font-weight: 700; min-width: 4rem; }
  .cover-end { break-after: page; page-break-after: always; }
  .page { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.7rem 0.9rem; margin: 1.5rem 0 2.5rem;
          break-after: page; page-break-after: always; }
  .page:last-of-type { break-after: auto; page-break-after: auto; }
  .page-head { grid-column: 1 / -1; display: flex; justify-content: space-between; gap: 1rem; font-family: system-ui, sans-serif;
               font-size: 0.78rem; color: var(--muted); border-bottom: 1px solid var(--rule); padding-bottom: 0.25rem; }
  .panel { border: 1px solid var(--rule); border-radius: 6px; padding: 0.5rem 0.6rem 0.55rem; break-inside: avoid; page-break-inside: avoid;
           background: var(--bg); }
  .meta-row { display: flex; justify-content: space-between; font-family: system-ui, sans-serif; font-size: 0.75rem; margin-bottom: 0.3rem; }
  .num { font-weight: 700; color: var(--heading); } .tc { color: var(--muted); font-variant-numeric: tabular-nums; }
  .frame { border: 2px solid var(--heading); border-radius: 3px; aspect-ratio: 16 / 9; overflow: hidden; background: var(--bg); }
  .frame svg { width: 100%; height: 100%; display: block; }
  .panel h3 { margin: 0.4rem 0 0.25rem; font-size: 0.92rem; }
  .panel p { font-size: 0.78rem; line-height: 1.35; margin: 0.12rem 0; }
  .panel p b { font-family: system-ui, sans-serif; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); margin-right: 0.2rem; }
""" + SKETCH_CSS + r"""
  @media (max-width: 900px) { .page { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  @media (max-width: 560px) { .page { grid-template-columns: 1fr; } }
  @page { size: letter landscape; margin: 0.45in; }
  @media print {
    /* The template's print block sets light vars on :root, but html[data-theme="dark"] is more
       specific and wins, so a dark-mode viewer prints dark. Re-assert light here for this doc. */
    html[data-theme="dark"] { --bg:#fff; --text:#1a1a1a; --heading:#111; --muted:#555; --muted2:#444; --faint:#666;
      --rule:#ddd; --code-bg:#f2f2f2; --setup-bg:#f6f6f4; --watch-bg:#fbf7ec; }
    body { max-width: none; margin: 0; padding: 0; font-size: 10pt; }
    .page { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; gap: 0.3rem 0.5rem; margin: 0; }
    h1 { font-size: 1.4rem; }
    .page-head { font-size: 8pt; padding-bottom: 0.1rem; }
    .panel { padding: 0.3rem 0.4rem 0.35rem; border-color: #bbb; }
    .panel h3 { font-size: 9.5pt; margin: 0.25rem 0 0.15rem; }
    .panel p { font-size: 7.3pt; line-height: 1.28; }
    .panel p b { font-size: 6.2pt; }
    .meta-row { font-size: 7.5pt; margin-bottom: 0.15rem; }
    .frame { border-width: 1.5px; }
    .sk .led-red { fill: #d23b2f; } .sk .led-yel { fill: #e2b83a; }
    .sk .fill { fill: #eee; } .sk .cap { fill: #111; } .sk text.captxt { fill: #fff; }
  }
"""

def render_document(title, lede, cuts, template_path, out_path, legend=None, source_note=None):
    """Write the print-ready storyboard grid into the canonical template."""
    body = [f'<h1>{html.escape(title)}</h1>', f'<p class="lede">{lede}</p>', '<div class="cover-index">']
    for letter, name, sub, panels in cuts:
        pages = -(-len(panels) // PER_PAGE)
        body.append(f'<div class="cover-row"><span class="cover-letter">Cut {html.escape(letter)}</span><span><strong>{html.escape(name)}</strong><br>'
                    f'<span class="muted">{html.escape(sub)}</span><br><span class="muted">{len(panels)} panels, {pages} page{"s" if pages != 1 else ""}</span></span></div>')
    body.append('</div>')
    body.append('<p class="lede">' + (legend or
                'Legend: red dot is a radio transmitting, yellow is receiving. A boxed label in a corner is a shot '
                'label (RE-ENACTMENT, ORIGINAL CAPTURE, date stamp). A dark bar across the frame is on-screen text.') + '</p>')
    body.append('<div class="cover-end"></div>')
    for letter, name, sub, panels in cuts:
        pages = [panels[i:i + PER_PAGE] for i in range(0, len(panels), PER_PAGE)]
        for pi, page in enumerate(pages):
            body.append('<section class="page">')
            body.append(f'<div class="page-head"><span>Cut {html.escape(letter)} . {html.escape(name)}</span>'
                        f'<span class="muted">{html.escape(sub)}</span><span>page {pi+1} of {len(pages)}</span></div>')
            for j, p in enumerate(page):
                body.append(panel_html(f'{letter}{pi*PER_PAGE+j+1}', p))
            body.append('</section>')
    t = open(template_path).read()
    t = t.replace('<title>DOCUMENT TITLE</title>', f'<title>{html.escape(title)}</title>')
    t = re.sub(r'<!-- ===== CONTENT START ===== -->.*?<!-- ===== CONTENT END ===== -->',
               lambda m: '<!-- ===== CONTENT START ===== -->\n' + '\n'.join(body) + '\n<!-- ===== CONTENT END ===== -->', t, flags=re.S)
    t = re.sub(r'<!--\n  Canonical print-ready.*?-->\n',
               f'<!-- {source_note or "Generated by the storyboard skill. Regenerate; do not hand-edit."} -->\n', t, count=1, flags=re.S)
    t = t.replace('/* ===== Document-specific styles may be ADDED below this line ===== */',
                  '/* ===== Document-specific styles may be ADDED below this line ===== */' + PAGE_CSS)
    open(out_path, 'w').write(t)
    return sum(len(c[3]) for c in cuts)

FRAME_CSS = r"""
  :root { --bg:#fff; --heading:#111; --code-bg:#f2f2f2; --muted:#555; }
  html, body { margin:0; padding:0; background:#fff; width:1920px; height:1080px; overflow:hidden; }
  .stage { position:relative; width:1920px; height:1080px; background:#fff; }
  .stage svg { position:absolute; inset:0; width:1920px; height:1080px; display:block; }
  .bar { position:absolute; left:0; right:0; bottom:0; height:64px; display:flex; align-items:center; justify-content:space-between;
         padding:0 36px; box-sizing:border-box; font-family:system-ui,-apple-system,sans-serif; font-size:26px; color:#333;
         background:rgba(255,255,255,0.88); border-top:2px solid #ddd; }
  .bar b { color:#111; margin-right:14px; }
  .bar .tc { font-variant-numeric:tabular-nums; color:#666; }
"""

def frame_html(pid, cut_name, p, label='animatic'):
    """A standalone 1920x1080 page for one panel: the sketch full-frame with a label bar."""
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FRAME_CSS}{SKETCH_CSS}</style></head><body>'
            f'<div class="stage">{sketch_svg(p["sketch"])}'
            f'<div class="bar"><span><b>{pid}</b>{html.escape(p["title"])}</span>'
            f'<span class="tc">{html.escape(label)} . {html.escape(cut_name)} . {html.escape(p["t"])}</span></div>'
            f'</div></body></html>')

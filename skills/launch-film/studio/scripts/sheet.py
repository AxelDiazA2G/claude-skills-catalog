#!/usr/bin/env python3
"""Tile images into a captioned contact sheet: sheet.py out.png COLS img1 caption1 img2 caption2 ..."""
import sys
from PIL import Image, ImageDraw, ImageFont

out, cols, rest = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
pairs = list(zip(rest[::2], rest[1::2]))
ims = [Image.open(p).convert('RGB') for p, _ in pairs]
w = 480
ims = [im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) for im in ims]
h = max(im.height for im in ims)
cap = 30
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (w + 8) + 8, rows * (h + cap + 8) + 8), (32, 32, 34))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 18)
except OSError:
    font = ImageFont.load_default()
for i, (im, (_, c)) in enumerate(zip(ims, pairs)):
    x, y = 8 + (i % cols) * (w + 8), 8 + (i // cols) * (h + cap + 8)
    sheet.paste(im, (x, y + cap))
    d.text((x + 2, y + 5), c, fill=(235, 235, 235), font=font)
sheet.save(out)
print('sheet', out, f'({len(ims)} stills)')

#!/usr/bin/env python3
"""Side-by-side check against the reference, shot by shot (reanimate verify step for a mixed clone: the content differs,
so the shots are compared at the same phase of each move rather than pixel by pixel).

usage: python3 tools/pair_sheet.py REF.mp4 OURS.mp4 OUT.png
Each row: one shot type, 6 moments at the same offsets from the start of the move in both videos (ref top, ours below).
"""
import subprocess, sys
from PIL import Image, ImageDraw

ref, ours, out = sys.argv[1:4]
# (label, reference start, our start, offsets in seconds after the start)
ROWS = [
    ("hook: pull-back, fan, starburst", 0.0, 0.0, (0.0, 0.15, 0.3, 0.5, 0.8, 1.3)),
    ("fan (ours on «پنج»)", 0.4, 1.07, (0.0, 0.1, 0.2, 0.35, 0.6, 0.9)),
    ("negative flash", 1.40, 1.99, (0.0, 0.05, 0.1, 0.15, 0.2, 0.3)),
    ("tall cards + pick", 8.45, 2.06, (0.0, 0.05, 0.15, 0.5, 0.9, 1.3)),
    ("flashlight + cone", 1.60, 3.52, (0.0, 0.15, 0.4, 0.8, 1.4, 2.0)),
    ("text-only blur-in", 11.95, 5.80, (0.0, 0.05, 0.1, 0.3, 0.8, 1.6)),
    ("tile + starburst + line", 13.35, 8.07, (0.0, 0.1, 0.3, 0.6, 1.0, 1.4)),
    ("camera swipe to next tile", 15.55, 13.13, (0.0, 0.1, 0.2, 0.3, 0.45, 0.7)),
    ("result cards", 23.15, 30.40, (0.0, 0.1, 0.2, 0.4, 0.7, 1.0)),
    ("folder", 24.65, 34.95, (0.0, 0.1, 0.2, 0.35, 0.8, 1.5)),
    ("typed ending", 29.75, 37.10, (0.0, 0.3, 0.8, 1.5, 2.5, 4.0)),
]
W, H = 150, 266


def grab(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", path, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (W, H), raw) if len(raw) == W * H * 3 else Image.new("RGB", (W, H), "grey")


sheet = Image.new("RGB", (220 + 6 * (W + 4), len(ROWS) * (2 * H + 30)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for r, (label, rs, os_, offs) in enumerate(ROWS):
    y = r * (2 * H + 30)
    d.text((6, y + 8), label, fill=(255, 230, 120)); d.text((6, y + 40), f"ref  {rs:.2f}s", fill=(200, 200, 200)); d.text((6, y + H + 40), f"ours {os_:.2f}s", fill=(200, 200, 200))
    for j, o in enumerate(offs):
        x = 220 + j * (W + 4)
        sheet.paste(grab(ref, rs + o), (x, y + 24)); sheet.paste(grab(ours, os_ + o), (x, y + 24 + H + 2))
        d.text((x + 4, y + 26), f"+{o:.2f}", fill=(255, 255, 0))
sheet.save(out); print(out)

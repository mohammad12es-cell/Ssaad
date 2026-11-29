#!/usr/bin/env python3
"""Measure how long each move lasts in a video, from frame differences: the reanimate timing check between the
reference and our render (the content differs, so pixels are not compared; the timing and shape of each move are).

usage: python3 tools/motion_timing.py VIDEO START END [--fps 30] [--crop x:y:w:h]
Prints the motion-energy curve and every burst of motion (start, end, duration, peak) in that window.
"""
import subprocess, sys
import numpy as np

path, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
fps = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 30
crop = sys.argv[sys.argv.index("--crop") + 1] if "--crop" in sys.argv else None
vf = (f"crop={crop}," if crop else "") + f"fps={fps},scale=90:160,format=gray"
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", path, "-vf", vf, "-f", "rawvideo", "-"], capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.float32)
d = np.abs(np.diff(f, axis=0)).mean((1, 2))
thr = max(1.0, np.median(d) * 2.5)
bursts, on = [], None
for i, v in enumerate(d):
    if v > thr and on is None: on = i
    if (v <= thr or i == len(d) - 1) and on is not None:
        seg = d[on:i + 1]; bursts.append((a + on / fps, a + (i + 1) / fps, (i + 1 - on) / fps, float(seg.max()))); on = None
print(f"{path} {a:.2f}-{b:.2f}s  threshold {thr:.1f}")
for s, e, du, pk in bursts:
    if du >= 2 / fps: print(f"  move {s:6.2f} -> {e:6.2f}  {du * 1000:5.0f} ms  peak {pk:5.1f}")

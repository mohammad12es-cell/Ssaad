#!/usr/bin/env python3
"""The five edit styles of one raw clip, for the 2026-11-29 reel (assets/video/, not committed; this script rebuilds it).

The raw clip is the free Mixkit breakdance clip 452 (Mixkit Stock Video Free License), already tracked and reframed to
9:16 by ../2026-11-28-reframe/tools/footage_v3.py (run that first: it writes dancer_after.mp4 and dancer_before.mp4).

usage: python3 tools/styles_footage.py
  raw.mp4         the raw clip: a static centre crop, flat                     (the "before")
  cinematic.mp4   teal-orange grade, black bars, half-speed slow motion
  hype.mp4        a cut every beat (0.6 s at 100 BPM) with a punch-in zoom on each
  kinetic.mp4     the reframed clip, darker, so the big words on top read
  retro.mp4       VHS: grain, a red/blue channel shift, faded colour, a vignette
  edited.mp4      the reframed, graded clip                                     (the "after")
  thumbs/*.jpg    stills from earlier @shahcutt reels for the proof beat
"""
import os, subprocess, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = os.path.join(R, "assets", "video"); os.makedirs(V, exist_ok=True)
SRC = os.path.join(R, "..", "2026-11-28-reframe", "assets", "video")
OUT = os.path.join(R, "..", "..", "..", "output")
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-g", "12", "-an", "-movflags", "+faststart", "-r", "24000/1001"]
S = "scale=540:960"


def ff(args, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + args + ENC + [os.path.join(V, out)], check=True); print("wrote", out)


def main():
    after, before = os.path.join(SRC, "dancer_after.mp4"), os.path.join(SRC, "dancer_before.mp4")
    if not (os.path.exists(after) and os.path.exists(before)):
        sys.exit("run ../2026-11-28-reframe/tools/footage_v3.py first (it builds dancer_after.mp4 / dancer_before.mp4)")
    ff(["-ss", "0", "-t", "12", "-i", before, "-vf", "scale=540:960,eq=saturation=0.85:contrast=0.94"], "raw.mp4")
    ff(["-ss", "0", "-t", "12", "-i", after, "-vf", S], "edited.mp4")
    ff(["-ss", "5.0", "-t", "4.0", "-i", after, "-vf",
        f"setpts=2.0*PTS,{S},colorbalance=rs=-.06:gs=-.01:bs=.09:rh=.07:gh=.01:bh=-.08,eq=contrast=1.16:saturation=1.05,"
        "drawbox=x=0:y=0:w=iw:h=ih*0.13:color=black:t=fill,drawbox=x=0:y=ih*0.87:w=iw:h=ih*0.13:color=black:t=fill"], "cinematic.mp4")
    # hype: 14 cuts of 0.6 s (100 BPM) from moments with fast moves, each punching in from 100% to 116%
    cuts = [8.0, 29.0, 10.4, 33.6, 5.4, 35.0, 9.2, 30.4, 11.0, 34.4, 7.6, 36.2, 8.8, 32.2]
    parts = []
    for i, st in enumerate(cuts):
        p = os.path.join(V, f"_h{i}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{st}", "-t", "0.6", "-i", after, "-vf",
                        "scale=w='540*(1.0+0.16*min(t/0.25\\,1))':h=-2:eval=frame,crop=540:960,eq=contrast=1.12:saturation=1.25"] + ENC + [p], check=True)
        parts.append(p)
    lst = os.path.join(V, "_h.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    ff(["-f", "concat", "-safe", "0", "-i", lst], "hype.mp4")
    for p in parts: os.remove(p)
    os.remove(lst)
    ff(["-ss", "16", "-t", "8", "-i", after, "-vf", f"{S},eq=brightness=-0.1:contrast=1.08:saturation=0.85"], "kinetic.mp4")
    ff(["-ss", "24", "-t", "8", "-i", after, "-vf",
        f"{S},eq=saturation=0.7:contrast=0.9:brightness=0.03,curves=preset=vintage,rgbashift=rh=-6:bh=6,noise=alls=22:allf=t,vignette=angle=PI/4"], "retro.mp4")
    th = os.path.join(V, "thumbs"); os.makedirs(th, exist_ok=True)
    for name, t in (("2026-11-22-hook", 3), ("2026-11-23-edit", 6), ("2026-11-23-story", 8), ("2026-11-27-proof", 5), ("2026-11-28-reframe", 9)):
        src = os.path.join(OUT, f"shahcutt-{name}.mp4")
        if os.path.exists(src):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t}", "-i", src, "-frames:v", "1", "-vf", "scale=360:640", os.path.join(th, f"{name}.jpg")], check=True)
    print("thumbs written")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Footage for v3. Downloads the free Mixkit clips (Mixkit Stock Video Free License: free for commercial use, no
attribution needed) into assets/video/src/ and makes everything the composition plays (assets/video/ is not committed;
this script rebuilds it).

usage: python3 tools/footage_v3.py FAST_SWITCH_S
  FAST_SWITCH_S  seconds into the "fast" shot where the voice says «فستر موشن»: before it the crop lags behind the
                 dancer (Default tracking on fast motion), after it the crop locks on (Faster Motion).

  dancer_before.mp4  the raw clip as a static centre crop (the "manual crop": she drifts out of frame), flat, 480x854
  dancer_after.mp4   the clip auto-reframed: a 9:16 window that follows her, smoothed, graded warm, 608x1080
  dancer_fast.mp4    source 8.0-11.3 s reframed with a lagging, then locked, crop (for the Faster Motion shot)
  dancer_bg.mp4      the clip full-frame, blurred and dark, for the frame's backdrop
  film.mp4 hourglass.mp4 tv.mp4 editor.mp4   black-and-white B-roll, 9:16, warm monochrome with grain
  screen_bw.jpg dancer_bw.jpg                 stills for the paper collage (an editing timeline) and the rotating frame
"""
import json, os, subprocess, sys
import numpy as np

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
V = os.path.join(R, "assets", "video"); SRC = os.path.join(V, "src"); os.makedirs(SRC, exist_ok=True)
CLIPS = {"dancer": 452, "film": 47099, "hourglass": 28901, "tv": 46291, "editor": 21546, "screen": 50605}
FPS = 24000 / 1001
W, H = 1920, 1080; CW = 608                                    # a 9:16 window of the 1080p frame
WARM = "eq=contrast=1.12:saturation=1.08:brightness=-0.035,colorbalance=rs=.05:gs=.01:bs=-.07:rm=.04:gm=0:bm=-.05:rh=.03:bh=-.05,vignette=angle=PI/5"
MONO = "hue=s=0,eq=contrast=1.22:brightness=-0.02,colorchannelmixer=rr=1.0:gg=0.955:bb=0.86,noise=alls=7:allf=t"
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-g", "12", "-an", "-movflags", "+faststart"]


def get(name):
    p = os.path.join(SRC, f"{name}.mp4")
    if not os.path.exists(p):
        i = CLIPS[name]
        for res in (1080, 720):                                  # not every clip has a 1080p file
            if subprocess.run(["curl", "-s", "-f", "-m", "300", "-A", "Mozilla/5.0", "-o", p, f"https://assets.mixkit.co/videos/{i}/{i}-{res}.mp4"]).returncode == 0: break
        else: sys.exit(f"could not download Mixkit clip {i}")
    return p


def frames(path, w, h, ss=0.0, t=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", path] + (["-t", f"{t}"] if t else []) + ["-vf", f"scale={w}:{h}", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.wait()


def track(path):
    """x of the yellow top (the dancer's body) in each frame, 0..1, outliers removed"""
    xs = []
    for f in frames(path, 480, 270):
        r, g, b = (f[..., i].astype(np.int16) for i in range(3))
        m = (r > 140) & (g > 95) & (b < 110) & (r - b > 70) & (g - b > 35)
        ys, xx = np.nonzero(m)
        xs.append(xx.mean() / 480 if len(xx) > 25 else np.nan)
    x = np.array(xs)
    idx = np.arange(len(x)); ok = ~np.isnan(x); x = np.interp(idx, idx[ok], x[ok])
    k = 7; xp = np.pad(x, k, mode="edge"); x = np.array([np.median(xp[i:i + 2 * k + 1]) for i in range(len(x))])
    return x


def gauss(x, sigma_frames):
    k = int(sigma_frames * 3); t = np.arange(-k, k + 1); w = np.exp(-0.5 * (t / sigma_frames) ** 2); w /= w.sum()
    return np.convolve(np.pad(x, k, mode="edge"), w, "valid")


def follow(x, tau_frames):
    y = np.empty_like(x); y[0] = x[0]; a = 1 / max(1.0, tau_frames)
    for i in range(1, len(x)): y[i] = y[i - 1] + (x[i] - y[i - 1]) * a
    return y


def crop_video(src, out, centres, ss, grade, size):
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{CW}x{H}", "-r", "24000/1001", "-i", "-",
                            "-vf", f"{grade},scale={size}" if grade else f"scale={size}"] + ENC + [out], stdin=subprocess.PIPE)
    for i, f in enumerate(frames(src, W, H, ss, len(centres) / FPS)):
        if i >= len(centres): break
        cx = int(round(np.clip(centres[i] * W, CW / 2, W - CW / 2) - CW / 2))
        enc.stdin.write(np.ascontiguousarray(f[:, cx:cx + CW]).tobytes())
    enc.stdin.close(); enc.wait(); print("wrote", os.path.basename(out))


def mono(name, out, ss, t, xc=0.5, extra=""):
    src = get(name)
    vf = f"crop=ih*9/16:ih:(iw-ih*9/16)*{xc}:0,scale=608:1080,{MONO}{extra}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{t}", "-i", src, "-vf", vf, "-r", "24000/1001"] + ENC + [os.path.join(V, out)], check=True)
    print("wrote", out)


def main():
    fast_switch = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1][0].isdigit() else 1.7
    d = get("dancer")
    if "--broll" in sys.argv: return broll(d)
    x = track(d); n = len(x)
    json.dump({"fps": FPS, "x": [round(float(v), 4) for v in x]}, open(os.path.join(V, "track.json"), "w"))
    crop_video(d, os.path.join(V, "dancer_after.mp4"), gauss(x, 0.35 * FPS), 0.0, WARM, "608:1080")
    a, b = int(8.0 * FPS), int(11.3 * FPS); seg = x[a:b]; sw = int(fast_switch * FPS)
    lag = follow(seg, 0.45 * FPS); tight = gauss(seg, 0.05 * FPS)
    mix = np.clip((np.arange(len(seg)) - sw) / (0.25 * FPS), 0, 1)
    crop_video(d, os.path.join(V, "dancer_fast.mp4"), lag * (1 - mix) + tight * mix, a / FPS, WARM, "608:1080")
    crop_video(d, os.path.join(V, "dancer_before.mp4"), np.full(n, 0.5), 0.0, "eq=saturation=0.82:contrast=0.93", "480:854")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d, "-vf", "crop=ih*9/16:ih,scale=180:320,gblur=sigma=9,eq=brightness=-0.42:saturation=0.7,colorbalance=rs=.12:gs=.04:bs=-.1,fps=12",
                    ] + ENC + [os.path.join(V, "dancer_bg.mp4")], check=True); print("wrote dancer_bg.mp4")
    broll(d)


def broll(d):
    mono("film", "film.mp4", 1.0, 3.2, 0.5)
    mono("hourglass", "hourglass.mp4", 0.5, 3.4, 0.5)
    mono("tv", "tv.mp4", 0.5, 2.6, 0.5)
    mono("editor", "editor.mp4", 1.0, 3.2, 0.42)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", get("screen"), "-frames:v", "1", "-vf",
                    "scale=900:-1,hue=s=0,eq=contrast=1.25:brightness=0.02,colorchannelmixer=rr=1.0:gg=0.955:bb=0.86", os.path.join(V, "screen_bw.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8.6", "-i", d, "-frames:v", "1", "-vf", f"scale=900:-1,{MONO.replace(',noise=alls=7:allf=t', '')}", os.path.join(V, "dancer_bw.jpg")], check=True)
    print("stills written")


if __name__ == "__main__":
    main()

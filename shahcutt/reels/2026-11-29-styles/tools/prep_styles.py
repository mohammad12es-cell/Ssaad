#!/usr/bin/env python3
"""Textures for the 2026-11-29 reel, in the look of Shahin's third reference (warm paper, red, concrete).

usage: python3 tools/prep_styles.py   -> assets/img/paper.png (1080x1920), assets/img/concrete.png (320x760)
"""
import os
import numpy as np
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img"); os.makedirs(D, exist_ok=True)
rng = np.random.default_rng(41)


def noise(w, h, cells):
    g = (rng.random((cells[1], cells[0])) * 255).astype(np.uint8)
    return np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255.0


def fractal(w, h, base, octaves):
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        c = base * 2 ** o; out += amp * noise(w, h, (c, max(2, round(c * h / w)))); tot += amp; amp *= 0.55
    return out / tot


def save(a, name):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, name), optimize=True); print("wrote", name)


def main():
    W, H = 1080, 1920
    f = (fractal(W, H, 3, 6) - 0.5) * 2
    g = rng.normal(0, 1, (H, W)).astype(np.float32)
    yy = np.linspace(-1, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None]
    vig = 1 - 0.06 * (xx ** 2 + (yy * 0.85) ** 2) - 0.04 * np.clip(yy, 0, 1) ** 2
    base = np.array([0.905, 0.868, 0.812], np.float32)     # the reference paper: rgb(229,219,204) at the centre
    p = base[None, None] * (1 + 0.035 * f[..., None]) * vig[..., None] + 0.022 * g[..., None]
    save(p, "paper.png")
    W, H = 320, 760
    f = fractal(W, H, 5, 6); g = rng.normal(0, 1, (H, W)).astype(np.float32)
    pits = (rng.random((H, W)) > 0.996).astype(np.float32)
    shade = np.linspace(1.08, 0.72, W)[None]                      # lit from the left
    c = (0.62 + 0.16 * (f - 0.5)) * shade + 0.035 * g - 0.25 * pits
    save(np.repeat(c[..., None], 3, -1) * np.array([1.0, 0.99, 0.97]), "concrete.png")


if __name__ == "__main__":
    main()
